"""Eğitim verisindeki mikroskop (spor, hif, kesit) görüntülerini bulur (RunPod, GPU).

CLIP ile her fotoğrafa "mikroskop görüntüsü mü, doğada mantar fotoğrafı mı?" diye bakılır.
Uygulamadaki mantar algılayıcısı kabuk ve cıvık mantarları da "mantar değil" saydığı için kullanılmaz.

Çıktılar (FUNGILENS_KOK/temizlik):
  mikroskop_sonuc.csv.gz   -> puanı >= 0.5 olan bütün fotoğraflar (kaynak, tür, dosya, puan)
  mikroskop_ozet.txt       -> sayılar
  mikroskop_inceleme.html  -> 0.5–0.9 arası (kararsız) en yüksek puanlı 400 fotoğraf, telefonda işaretlemek için
Puanı >= 0.9 olanlar haric.csv'ye doğrudan eklenir (iş akışı dışında, sohbette).
"""
import base64
import csv
import gzip
import html as H
import io
import os
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from PIL import Image, ImageFile

import temizlik as T  # indirme, paket okuma ve yollar

ImageFile.LOAD_TRUNCATED_IMAGES = True
OUT = T.OUT_DIR
BATCH = 256
THREADS = max(4, min(int(os.environ.get("TEMIZLIK_IS", "12")), (os.cpu_count() or 8) - 2))
AUTO, LOW, HTML_N = 0.90, 0.50, 400

MICRO = [
    "a microscope image of fungal spores",
    "a micrograph of spores under a light microscope",
    "microscopic view of hyphae and cells on a slide",
    "a stained microscope slide photograph",
    "spores at high magnification with a scale bar",
]
PHOTO = [
    "a photo of a mushroom in the forest",
    "a photo of a mushroom held in a hand",
    "a photo of a bracket fungus on a tree",
    "a photo of a crust fungus on dead wood",
    "a photo of a cup fungus on the ground",
    "a photo of a slime mold on wood",
    "a photo of a jelly fungus on a branch",
    "a close-up photo of mushroom gills",
    "a photo of mushrooms on a table",
]


def load_clip():
    import open_clip
    import torch
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    model, _, pre = open_clip.create_model_and_transforms("ViT-B-32", pretrained="laion2b_s34b_b79k", device=dev)
    tok = open_clip.get_tokenizer("ViT-B-32")
    model.eval()
    with torch.no_grad():
        t = model.encode_text(tok(MICRO + PHOTO).to(dev))
        t = t / t.norm(dim=-1, keepdim=True)
    mean = torch.tensor([0.48145466, 0.4578275, 0.40821073], device=dev).view(1, 3, 1, 1)
    std = torch.tensor([0.26862954, 0.26130258, 0.27577711], device=dev).view(1, 3, 1, 1)
    scale = model.logit_scale.exp()
    nm = len(MICRO)

    @torch.inference_mode()
    def score(arrays):
        x = torch.from_numpy(np.stack(arrays)).to(dev).permute(0, 3, 1, 2).float() / 255.0
        x = (x - mean) / std
        with torch.autocast(dev, enabled=dev == "cuda"):
            f = model.encode_image(x)
        f = f.float()
        f = f / f.norm(dim=-1, keepdim=True)
        p = (scale * f @ t.T).softmax(dim=-1)
        return p[:, :nm].sum(dim=1).cpu().numpy()
    print(f"CLIP hazır ({dev})", flush=True)
    return score


def main():
    t0 = time.time()
    OUT.mkdir(parents=True, exist_ok=True)
    assets = T.release_assets()
    inat = sorted([a for a in assets if a[0].startswith("veri-inat-")], key=lambda a: int(a[0].split("-")[2].split(".")[0]))
    ft = sorted([a for a in assets if a[0].startswith("veri-ft.tar.part-")])
    extra = sorted([a for a in assets if a[0].startswith(("veri-yama", "gbif-veri-")) and a[2] > 0])
    for name, url, size in inat + ft + extra:
        p = T.DATA_DIR / name
        if not (p.exists() and p.stat().st_size == size):
            T.download(url, p)
    score = load_clip()
    sources = [(n, lambda n=n: open(T.DATA_DIR / n, "rb")) for n, _, _ in inat]
    if ft:
        sources.append(("FungiTastic", lambda: io.BufferedReader(T.ConcatReader([T.DATA_DIR / n for n, _, _ in ft]), 1 << 20)))
    sources += [(n, lambda n=n: open(T.DATA_DIR / n, "rb")) for n, _, _ in extra]

    pool = ThreadPoolExecutor(THREADS)
    rows, thumbs, seen = [], {}, set()
    per_src, n_total = Counter(), 0

    def flush(batch):
        nonlocal n_total
        arrs = list(pool.map(lambda b: T.prep(b[3], 224), batch))
        keep = [(b, a) for b, a in zip(batch, arrs) if a is not None]
        if not keep:
            return
        sc = score([a for _, a in keep])
        for ((src, sid, fn, _), a), s in zip(keep, sc):
            n_total += 1
            if s >= LOW:
                rows.append((src, sid, fn, float(s)))
                per_src[src] += 1
                if s < AUTO:
                    buf = io.BytesIO()
                    Image.fromarray(a).resize((200, 200)).save(buf, "JPEG", quality=70)
                    thumbs[(src, sid, fn)] = buf.getvalue()

    for name, opener in sources:
        batch, before = [], n_total
        with opener() as fobj:
            for src, sid, fn, data in T.iter_tar(fobj):
                if (src, sid, fn) in seen:
                    continue
                seen.add((src, sid, fn))
                batch.append((src, sid, fn, data))
                if len(batch) >= BATCH:
                    flush(batch)
                    batch = []
        if batch:
            flush(batch)
        print(f"  {name}: {n_total - before} fotoğraf, mikroskop adayı toplam {len(rows)}", flush=True)

    rows.sort(key=lambda r: -r[3])
    with gzip.open(OUT / "mikroskop_sonuc.csv.gz", "wt", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["kaynak", "tur", "dosya", "puan"])
        w.writerows([[a, b, c, f"{d:.3f}"] for a, b, c, d in rows])
    auto = sum(r[3] >= AUTO for r in rows)
    by_sp = Counter(r[1] for r in rows if r[3] >= AUTO)
    lines = [f"Taranan fotoğraf: {n_total}", f"Mikroskop olasılığı >= %{AUTO * 100:.0f} (doğrudan elenecek): {auto}",
             f"Kararsız (%{LOW * 100:.0f}–%{AUTO * 100:.0f}): {len(rows) - auto}", f"Kaynaklara göre: {dict(per_src)}",
             f"Süre: {(time.time() - t0) / 60:.0f} dk", "", "En çok mikroskop görüntüsü olan türler:"]
    lines += [f"  {s}: {n}" for s, n in by_sp.most_common(30)]
    (OUT / "mikroskop_ozet.txt").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines), flush=True)

    mid = [r for r in rows if r[3] < AUTO][:HTML_N]
    cards = []
    for src, sid, fn, s in mid:
        b = thumbs.get((src, sid, fn))
        if not b:
            continue
        line = ",".join([src, sid, fn, "mikroskop", "mikroskop_goruntusu"])
        cards.append(f'<div class="c" data-l="{H.escape(line)}"><img src="data:image/jpeg;base64,{base64.b64encode(b).decode()}" '
                     f'loading="lazy" alt=""><div class="t"><b>{H.escape(sid)}</b><br>mikroskop %{s * 100:.0f}'
                     f'<br><span class="m">{H.escape(src)} · {H.escape(fn)}</span></div><button onclick="tg(this)">Mantar değil</button></div>')
    page = """<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>FungiLens mikroskop görüntüleri</title>
<meta name="claude:search" content="FungiLens eğitim verisinde mikroskop görüntüsü olabilecek, kararsız kalan fotoğrafların inceleme sayfası. Kullanıcı mantar fotoğrafı olmayanları işaretleyip listeyi kopyalar. Yeşil başlıklı fotoğraf ızgarası.">
<style>body{font-family:system-ui,sans-serif;margin:0;background:#f4f7f2;color:#222}
header{position:sticky;top:0;background:#17502a;color:#fff;padding:10px 12px;z-index:2}
header button{margin-top:6px;padding:8px 12px;border:0;border-radius:16px;background:#fff;color:#17502a;font-weight:600}
.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:8px;padding:8px}
.c{background:#fff;border-radius:10px;overflow:hidden;border:2px solid transparent}
.c img{width:100%;aspect-ratio:1;object-fit:cover;display:block}.t{font-size:12px;padding:6px;line-height:1.35}
.m{color:#777;font-size:11px}.c button{width:100%;border:0;padding:8px;background:#eef3ea;color:#17502a;font-weight:600}
.c.x{border-color:#c0392b}.c.x button{background:#c0392b;color:#fff}</style></head><body>
<header><b>Mikroskop görüntüleri (kararsız)</b> · """ + str(len(cards)) + """ fotoğraf · işaretli: <span id="n">0</span><br>
<small>Mikroskop, spor ya da mantar olmayan görüntülere "Mantar değil" diye dokunun.</small><br>
<button onclick="cp()">İşaretlileri kopyala</button><span id="ok" style="margin-left:8px;font-size:13px"></span>
<textarea id="out" readonly style="display:none;width:100%;height:90px;margin-top:6px;font-size:12px"></textarea></header>
<div class="g">""" + "".join(cards) + """</div>
<script>const K='fl_mikroskop';let s=new Set();try{s=new Set(JSON.parse(localStorage.getItem(K)||'[]'))}catch(e){}
document.querySelectorAll('.c').forEach(c=>{if(s.has(c.dataset.l))c.classList.add('x')});up();
function sv(){try{localStorage.setItem(K,JSON.stringify([...s]))}catch(e){}}
function up(){document.getElementById('n').textContent=s.size}
function tg(b){const c=b.parentElement,l=c.dataset.l;if(s.has(l)){s.delete(l);c.classList.remove('x')}else{s.add(l);c.classList.add('x')}sv();up()}
function cp(){const t=[...s].join('\\n'),o=document.getElementById('out'),k=document.getElementById('ok');o.value=t;const show=()=>{o.style.display='block';o.focus();o.select();k.textContent=s.size+' satır: kutudaki metni kopyalayın'};try{navigator.clipboard.writeText(t).then(()=>{k.textContent=s.size+' satır kopyalandı; sohbete yapıştırın'},show)}catch(e){show()}}
</script></body></html>"""
    (OUT / "mikroskop_inceleme.html").write_text(page, encoding="utf-8")


if __name__ == "__main__":
    main()
