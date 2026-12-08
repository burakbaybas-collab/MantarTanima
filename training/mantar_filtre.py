"""Kullanıcının işaretlediği örneklerden "içinde mantar yok" filtresi öğrenir ve adaylara uygular (RunPod, GPU).

Girdi:
  training/mantaryok_etiket.csv        -> 600 örnek (kaynak, tur, dosya, mantar_yok 0/1), kullanıcı işaretlemesi
  temizlik/mantardegil_sonuc.csv.gz    -> ilk CLIP taramasında puanı >= 0.5 olan adaylar (denetim sürümünden)
Yöntem: CLIP ViT-L-14 görüntü vektörleri + ilk tarama puanı -> lojistik regresyon. Eşik, 5 katlı çapraz
doğrulamada kesinlik (silinenlerin gerçekten mantarsız olma oranı) >= %90 olacak şekilde seçilir.
Koruma: bir türün fotoğraflarının %40'ından fazlası silinecekse o türden hiçbir şey silinmez, rapora yazılır.

Çıktılar (FUNGILENS_KOK/temizlik):
  mantarfiltre_sonuc.csv.gz  -> adayların olasılığı ve karar
  mantarfiltre_ozet.txt      -> doğrulama ölçüleri, sayılar, korunan türler
  mantarfiltre_kontrol.html  -> silinecek ve sınırdaki fotoğraflardan rastgele örnekler (kontrol için)
"""
import base64
import csv
import gzip
import html as H
import io
import os
import random
import time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image, ImageFile

import temizlik as T
from mantar_yok_tara import letterbox

ImageFile.LOAD_TRUNCATED_IMAGES = True
OUT = T.OUT_DIR
BATCH = 256
THREADS = max(4, min(int(os.environ.get("TEMIZLIK_IS", "12")), (os.cpu_count() or 8) - 2))
HERE = Path(__file__).parent
MIN_PREC, MAX_SPECIES_FRAC = 0.90, 0.40


def load_clip():
    import open_clip
    import torch
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    model, _, _ = open_clip.create_model_and_transforms("ViT-L-14", pretrained="laion2b_s32b_b82k", device=dev)
    model.eval()
    mean = torch.tensor([0.48145466, 0.4578275, 0.40821073], device=dev).view(1, 3, 1, 1)
    std = torch.tensor([0.26862954, 0.26130258, 0.27577711], device=dev).view(1, 3, 1, 1)

    @torch.inference_mode()
    def embed(arrays):
        x = torch.from_numpy(np.stack(arrays)).to(dev).permute(0, 3, 1, 2).float() / 255.0
        x = (x - mean) / std
        with torch.autocast(dev, enabled=dev == "cuda"):
            f = model.encode_image(x)
        f = f.float()
        return (f / f.norm(dim=-1, keepdim=True)).cpu().numpy().astype(np.float16)
    print(f"CLIP ViT-L-14 hazır ({dev})", flush=True)
    return embed


def main():
    t0 = time.time()
    OUT.mkdir(parents=True, exist_ok=True)
    labels = {}
    with open(HERE / "mantaryok_etiket.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            labels[(r["kaynak"], r["tur"], r["dosya"])] = int(r["mantar_yok"])
    cand = {}
    with gzip.open(OUT / "mantardegil_sonuc.csv.gz", "rt", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            cand[(r["kaynak"], r["tur"], r["dosya"])] = float(r["puan"])
    haric = set()
    with open(HERE / "haric.csv", encoding="utf-8") as f:
        for r in csv.reader(f):
            if len(r) >= 3:
                haric.add((r[0], r[1], r[2]))
    want = {k for k in cand if k not in haric} | set(labels)
    print(f"Etiketli: {len(labels)} ({sum(labels.values())} mantar yok), aday: {len(want)}", flush=True)

    assets = T.release_assets()
    inat = sorted([a for a in assets if a[0].startswith("veri-inat-")], key=lambda a: int(a[0].split("-")[2].split(".")[0]))
    ft = sorted([a for a in assets if a[0].startswith("veri-ft.tar.part-")])
    extra = sorted([a for a in assets if a[0].startswith(("veri-yama", "gbif-veri-")) and a[2] > 0])
    for name, url, size in inat + ft + extra:
        p = T.DATA_DIR / name
        if not (p.exists() and p.stat().st_size == size):
            T.download(url, p)
    embed = load_clip()
    sources = [(n, lambda n=n: open(T.DATA_DIR / n, "rb")) for n, _, _ in inat]
    if ft:
        sources.append(("FungiTastic", lambda: io.BufferedReader(T.ConcatReader([T.DATA_DIR / n for n, _, _ in ft]), 1 << 20)))
    sources += [(n, lambda n=n: open(T.DATA_DIR / n, "rb")) for n, _, _ in extra]

    pool = ThreadPoolExecutor(THREADS)
    keys, vecs, thumbs, seen = [], [], {}, set()
    per_species = Counter()            # türün eğitimde kalan toplam fotoğrafı (haric dışı)

    def flush(batch):
        arrs = list(pool.map(lambda b: letterbox(b[1]), batch))
        keep = [(b[0], a) for b, a in zip(batch, arrs) if a is not None]
        if not keep:
            return
        e = embed([a for _, a in keep])
        for (k, a), v in zip(keep, e):
            keys.append(k)
            vecs.append(v)
            buf = io.BytesIO()
            Image.fromarray(a).resize((160, 160)).save(buf, "JPEG", quality=65)
            thumbs[k] = buf.getvalue()

    for name, opener in sources:
        batch, before = [], len(keys)
        with opener() as fobj:
            for src, sid, fn, data in T.iter_tar(fobj):
                k = (src, sid, fn)
                if k in seen:
                    continue
                seen.add(k)
                if k not in haric:
                    per_species[sid] += 1
                if k not in want:
                    continue
                batch.append((k, data))
                if len(batch) >= BATCH:
                    flush(batch)
                    batch = []
        if batch:
            flush(batch)
        print(f"  {name}: {len(keys) - before} aday vektörü (toplam {len(keys)})", flush=True)

    from sklearn.linear_model import LogisticRegression
    from sklearn.model_selection import StratifiedKFold
    X = np.asarray(vecs, dtype=np.float32)
    X = np.hstack([X, np.array([[cand.get(k, 0.5)] for k in keys], dtype=np.float32)])
    idx = {k: i for i, k in enumerate(keys)}
    lab = [(idx[k], y) for k, y in labels.items() if k in idx]
    li = np.array([i for i, _ in lab])
    ly = np.array([y for _, y in lab])
    best = None
    for C in (0.3, 1.0, 3.0, 10.0):
        oof = np.zeros(len(li))
        for tr, te in StratifiedKFold(5, shuffle=True, random_state=0).split(li, ly):
            m = LogisticRegression(C=C, max_iter=3000, class_weight="balanced").fit(X[li[tr]], ly[tr])
            oof[te] = m.predict_proba(X[li[te]])[:, 1]
        # en düşük eşik ki kesinlik >= MIN_PREC (en çok mantarsız fotoğrafı yakalar)
        cand_t = None
        for t in np.arange(0.30, 0.99, 0.01):
            sel = oof >= t
            if sel.sum() >= 10 and ly[sel].mean() >= MIN_PREC:
                cand_t = (t, ly[sel].mean(), (sel & (ly == 1)).sum() / ly.sum())
                break
        auc = float(np.mean([(oof[ly == 1][:, None] > oof[ly == 0][None, :]).mean()]))
        print(f"  C={C}: AUC {auc:.3f}, eşik {cand_t}", flush=True)
        if cand_t and (best is None or cand_t[2] > best[3]):
            best = (C, cand_t[0], cand_t[1], cand_t[2], auc)
    lines = [f"Etiketli örnek: {len(li)} ({int(ly.sum())} mantar yok)"]
    if best is None:
        lines.append(f"Hiçbir ayarda %{MIN_PREC * 100:.0f} kesinliğe ulaşılamadı; hiçbir şey silinmiyor.")
        t_sel, probs = 1.1, np.zeros(len(keys))
    else:
        C, t_sel, prec, rec, auc = best
        m = LogisticRegression(C=C, max_iter=3000, class_weight="balanced").fit(X[li], ly)
        probs = m.predict_proba(X)[:, 1]
        lines += [f"Seçilen ayar: C={C}, eşik {t_sel:.2f}",
                  f"Çapraz doğrulama: AUC {auc:.3f}, kesinlik %{prec * 100:.0f}, yakalama %{rec * 100:.0f}"]
    labeled = set(labels)
    remove = [i for i, k in enumerate(keys) if probs[i] >= t_sel and k not in labeled]
    by_sp = Counter(keys[i][1] for i in remove)
    protected = {s for s, n in by_sp.items() if n > MAX_SPECIES_FRAC * max(per_species[s], 1)}
    final = [i for i in remove if keys[i][1] not in protected]
    lines += [f"Aday: {len(keys)}", f"Filtrenin mantarsız dediği: {len(remove)}",
              f"Korunan türler yüzünden bırakılan: {len(remove) - len(final)}", f"Silinecek: {len(final)}",
              "", f"Korunan türler (fotoğraflarının %{MAX_SPECIES_FRAC * 100:.0f}'tan fazlası gidecekti):"]
    lines += [f"  {s}: {by_sp[s]}/{per_species[s]}" for s in sorted(protected, key=lambda s: -by_sp[s] / max(per_species[s], 1))]
    lines += ["", "En çok silinen türler:"]
    lines += [f"  {s}: {n}/{per_species[s]}" for s, n in Counter(keys[i][1] for i in final).most_common(30)]
    lines += ["", f"Süre: {(time.time() - t0) / 60:.0f} dk"]
    (OUT / "mantarfiltre_ozet.txt").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines), flush=True)

    fs = set(final)
    with gzip.open(OUT / "mantarfiltre_sonuc.csv.gz", "wt", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["kaynak", "tur", "dosya", "olasilik", "sil"])
        for i in np.argsort(-probs):
            k = keys[i]
            w.writerow([*k, f"{probs[i]:.3f}", int(i in fs)])

    rng = random.Random(3)
    near = [i for i, k in enumerate(keys) if t_sel - 0.15 <= probs[i] < t_sel and k not in labeled]
    groups = [("Silinecekler (rastgele 200)", rng.sample(final, min(200, len(final)))),
              ("Eşiğin hemen altında kalanlar, silinmeyecek (rastgele 100)", rng.sample(near, min(100, len(near))))]
    sections = []
    for title, ids in groups:
        cards = []
        for i in sorted(ids, key=lambda i: -probs[i]):
            k = keys[i]
            line = ",".join([*k, "mantar_var" if i in fs else "mantar_yok"])
            btn = "Mantar VAR" if i in fs else "Mantar yok"
            cards.append(f'<div class="c" data-l="{H.escape(line)}"><img src="data:image/jpeg;base64,{base64.b64encode(thumbs[k]).decode()}" '
                         f'loading="lazy" alt=""><div class="t"><b>{H.escape(k[1])}</b> %{probs[i] * 100:.0f}'
                         f'<br><span class="m">{H.escape(k[0])} · {H.escape(k[2])}</span></div>'
                         f'<button onclick="tg(this)">{btn}</button></div>')
        sections.append(f'<h2>{H.escape(title)}</h2><div class="g">{"".join(cards)}</div>')
    page = """<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>FungiLens mantar filtresi kontrolü</title>
<style>body{font-family:system-ui,sans-serif;margin:0;background:#f4f7f2;color:#222}
header{position:sticky;top:0;background:#17502a;color:#fff;padding:10px 12px;z-index:2}
header button{margin-top:6px;padding:8px 12px;border:0;border-radius:16px;background:#fff;color:#17502a;font-weight:600}
h2{font-size:15px;margin:14px 10px 4px}
.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(140px,1fr));gap:8px;padding:8px}
.c{background:#fff;border-radius:10px;overflow:hidden;border:2px solid transparent}
.c img{width:100%;aspect-ratio:1;object-fit:contain;background:#7c7468;display:block}.t{font-size:12px;padding:6px;line-height:1.35}
.m{color:#777;font-size:11px}.c button{width:100%;border:0;padding:8px;background:#eef3ea;color:#17502a;font-weight:600}
.c.x{border-color:#c0392b}.c.x button{background:#c0392b;color:#fff}</style></head><body>
<header><b>Filtre kontrolü</b> · işaretli: <span id="n">0</span><br>
<small>Üst bölüm silinecekler: içinde mantar GÖRÜNENLERE "Mantar VAR" deyin. Alt bölüm kalacaklar: mantar OLMAYANLARA "Mantar yok" deyin.</small><br>
<button onclick="cp()">İşaretlileri kopyala</button><span id="ok" style="margin-left:8px;font-size:13px"></span>
<textarea id="out" readonly style="display:none;width:100%;height:90px;margin-top:6px;font-size:12px"></textarea></header>
""" + "".join(sections) + """
<script>const K='fl_mantarfiltre';let s=new Set();try{s=new Set(JSON.parse(localStorage.getItem(K)||'[]'))}catch(e){}
document.querySelectorAll('.c').forEach(c=>{if(s.has(c.dataset.l))c.classList.add('x')});up();
function sv(){try{localStorage.setItem(K,JSON.stringify([...s]))}catch(e){}}
function up(){document.getElementById('n').textContent=s.size}
function tg(b){const c=b.parentElement,l=c.dataset.l;if(s.has(l)){s.delete(l);c.classList.remove('x')}else{s.add(l);c.classList.add('x')}sv();up()}
function cp(){const t=[...s].join('\\n'),o=document.getElementById('out'),k=document.getElementById('ok');o.value=t;const show=()=>{o.style.display='block';o.focus();o.select();k.textContent=s.size+' satır: kutudaki metni kopyalayın'};try{navigator.clipboard.writeText(t).then(()=>{k.textContent=s.size+' satır kopyalandı; sohbete yapıştırın'},show)}catch(e){show()}}
</script></body></html>"""
    (OUT / "mantarfiltre_kontrol.html").write_text(page, encoding="utf-8")


if __name__ == "__main__":
    main()
