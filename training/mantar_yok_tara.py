"""Eğitim verisinde içinde mantar olmayan fotoğrafları bulur (RunPod, GPU).

CLIP (ViT-B-32) her fotoğrafı "mantar olmayan" kategorilerle (orman/habitat, etiket ve yazı, spor baskısı,
petri kabı, çizim, ekran görüntüsü, insan, böcek, bitki...) ve geniş bir mantar fotoğrafı kümesiyle karşılaştırır.
Fotoğraf ortadan kırpılmaz, kenarları doldurularak bütünüyle verilir (kenardaki küçük mantar kaçmasın).
Daha önce elenenler (haric.csv) atlanır. Hiçbir fotoğraf otomatik çıkarılmaz; karar örneklere bakılarak verilir.

Çıktılar (FUNGILENS_KOK/temizlik):
  mantardegil_sonuc.csv.gz  -> puanı >= 0.5 olanlar (kaynak, tür, dosya, puan, kategori)
  mantardegil_ozet.txt      -> sayılar, kategori ve puan dağılımı
  mantardegil_inceleme.html -> puan aralıklarından örnekler; "Mantar VAR" / "Mantar yok" işaretleme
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

ImageFile.LOAD_TRUNCATED_IMAGES = True
OUT = T.OUT_DIR
BATCH = 256
THREADS = max(4, min(int(os.environ.get("TEMIZLIK_IS", "12")), (os.cpu_count() or 8) - 2))
LOW = 0.50
BANDS = [(0.97, 1.01), (0.93, 0.97), (0.85, 0.93), (0.70, 0.85), (0.50, 0.70)]
PER_BAND = 120

NOT_MUSHROOM = {
    "habitat": ["a photo of a forest floor with leaves and no mushroom", "a photo of tree bark", "a landscape photo of a forest",
                "a photo of grass and moss without any fungus"],
    "yazi": ["a photo of a handwritten label or note", "a photo of a printed paper label with text", "a photo of a notebook page",
             "a document with text"],
    "spor_baskisi": ["a spore print on white and black paper", "a powder deposit on a sheet of paper"],
    "petri": ["a petri dish with mold culture", "a laboratory culture plate"],
    "cizim": ["a botanical drawing or illustration", "a painting of mushrooms", "a cartoon"],
    "ekran": ["a screenshot of a phone or computer screen", "a map", "a chart or diagram"],
    "insan": ["a photo of a person", "a selfie", "a group of people outdoors"],
    "hayvan": ["a photo of an insect", "a photo of a snail or slug", "a photo of a bird", "a photo of a dog"],
    "bitki": ["a photo of a flower", "a photo of a green plant leaf", "a photo of a lichen on a rock"],
    "nesne": ["a photo of a ruler or measuring tape alone", "a photo of a cardboard box with dried material",
              "a photo of a plastic bag", "a blurry dark photo"],
}
MUSHROOM = [
    "a photo of a mushroom in the forest", "a photo of a small mushroom in moss", "a photo of tiny mushrooms on a twig",
    "a photo of a mushroom held in a hand", "a photo of a bracket fungus on a tree", "a photo of a crust fungus on dead wood",
    "a photo of a cup fungus on the ground", "a photo of a slime mold on wood", "a photo of a jelly fungus on a branch",
    "a close-up photo of mushroom gills", "a close-up of mushroom pores", "a photo of mushrooms on a table",
    "a photo of a mushroom cut in half", "a photo of mushrooms in a basket", "a photo of a puffball", "a photo of a morel",
    "a photo of a truffle", "a photo of rust or mildew fungus on a leaf", "a photo of a mushroom next to a ruler",
    "a photo of a dried mushroom specimen", "a photo of a mushroom on a white background",
]


def letterbox(data, img=224):
    try:
        im = Image.open(io.BytesIO(data))
        im.draft("RGB", (img * 2, img * 2))
        im = im.convert("RGB")
        im.thumbnail((img, img), Image.BILINEAR)
        bg = Image.new("RGB", (img, img), (124, 116, 104))
        bg.paste(im, ((img - im.width) // 2, (img - im.height) // 2))
        return np.asarray(bg, dtype=np.uint8)
    except Exception:
        return None


def load_clip():
    import open_clip
    import torch
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    model, _, _ = open_clip.create_model_and_transforms("ViT-B-32", pretrained="laion2b_s34b_b79k", device=dev)
    tok = open_clip.get_tokenizer("ViT-B-32")
    model.eval()
    cats, texts = [], []
    for c, ps in NOT_MUSHROOM.items():
        cats += [c] * len(ps)
        texts += ps
    nn = len(texts)
    texts += MUSHROOM
    with torch.no_grad():
        t = model.encode_text(tok(texts).to(dev))
        t = t / t.norm(dim=-1, keepdim=True)
    mean = torch.tensor([0.48145466, 0.4578275, 0.40821073], device=dev).view(1, 3, 1, 1)
    std = torch.tensor([0.26862954, 0.26130258, 0.27577711], device=dev).view(1, 3, 1, 1)
    scale = model.logit_scale.exp()

    @torch.inference_mode()
    def score(arrays):
        x = torch.from_numpy(np.stack(arrays)).to(dev).permute(0, 3, 1, 2).float() / 255.0
        x = (x - mean) / std
        with torch.autocast(dev, enabled=dev == "cuda"):
            f = model.encode_image(x)
        f = f.float()
        f = f / f.norm(dim=-1, keepdim=True)
        p = (scale * f @ t.T).softmax(dim=-1)
        s = p[:, :nn].sum(dim=1).cpu().numpy()
        top = p[:, :nn].argmax(dim=1).cpu().numpy()
        return s, [cats[i] for i in top]
    print(f"CLIP hazır ({dev}), {nn} mantar-değil + {len(MUSHROOM)} mantar metni", flush=True)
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
    haric = set()
    hp = Path(__file__).with_name("haric.csv")
    if hp.exists():
        with open(hp, encoding="utf-8") as f:
            for r in csv.reader(f):
                if len(r) >= 3 and r[0] != "kaynak":
                    haric.add((r[0], r[1], r[2]))
    print(f"Daha önce elenmiş: {len(haric)}", flush=True)
    score = load_clip()
    sources = [(n, lambda n=n: open(T.DATA_DIR / n, "rb")) for n, _, _ in inat]
    if ft:
        sources.append(("FungiTastic", lambda: io.BufferedReader(T.ConcatReader([T.DATA_DIR / n for n, _, _ in ft]), 1 << 20)))
    sources += [(n, lambda n=n: open(T.DATA_DIR / n, "rb")) for n, _, _ in extra]

    pool = ThreadPoolExecutor(THREADS)
    rows, seen = [], set()
    band_res = defaultdict(list)          # bant -> [(rastgele anahtar, satır, küçük resim)] (rezervuar örnekleme)
    band_n = Counter()
    rng = random.Random(7)
    n_total = 0

    def band_of(s):
        for i, (lo, hi) in enumerate(BANDS):
            if lo <= s < hi:
                return i
        return None

    def flush(batch):
        nonlocal n_total
        arrs = list(pool.map(lambda b: letterbox(b[3]), batch))
        keep = [(b, a) for b, a in zip(batch, arrs) if a is not None]
        if not keep:
            return
        sc, cat = score([a for _, a in keep])
        for ((src, sid, fn, _), a), s, c in zip(keep, sc, cat):
            n_total += 1
            if s < LOW:
                continue
            row = (src, sid, fn, float(s), c)
            rows.append(row)
            bi = band_of(s)
            band_n[bi] += 1
            res = band_res[bi]
            if len(res) < PER_BAND or rng.random() < PER_BAND / band_n[bi]:
                buf = io.BytesIO()
                Image.fromarray(a).resize((200, 200)).save(buf, "JPEG", quality=70)
                item = (row, buf.getvalue())
                if len(res) < PER_BAND:
                    res.append(item)
                else:
                    res[rng.randrange(PER_BAND)] = item

    for name, opener in sources:
        batch, before = [], n_total
        with opener() as fobj:
            for src, sid, fn, data in T.iter_tar(fobj):
                k = (src, sid, fn)
                if k in seen or k in haric:
                    continue
                seen.add(k)
                batch.append((src, sid, fn, data))
                if len(batch) >= BATCH:
                    flush(batch)
                    batch = []
        if batch:
            flush(batch)
        print(f"  {name}: {n_total - before} fotoğraf, aday toplam {len(rows)}", flush=True)

    rows.sort(key=lambda r: -r[3])
    with gzip.open(OUT / "mantardegil_sonuc.csv.gz", "wt", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["kaynak", "tur", "dosya", "puan", "kategori"])
        w.writerows([[a, b, c, f"{d:.3f}", e] for a, b, c, d, e in rows])
    lines = [f"Taranan fotoğraf: {n_total}", f"Mantar-değil puanı >= %{LOW * 100:.0f}: {len(rows)}", "", "Puan aralıkları:"]
    lines += [f"  %{lo * 100:.0f}–%{min(hi, 1) * 100:.0f}: {band_n[i]}" for i, (lo, hi) in enumerate(BANDS)]
    lines += ["", "Kategoriler (puan >= %93):"]
    lines += [f"  {c}: {n}" for c, n in Counter(r[4] for r in rows if r[3] >= 0.93).most_common()]
    lines += ["", "Kaynaklar (puan >= %93):"]
    lines += [f"  {c}: {n}" for c, n in Counter(r[0] for r in rows if r[3] >= 0.93).most_common()]
    lines += ["", "En çok aday olan türler (puan >= %93):"]
    lines += [f"  {c}: {n}" for c, n in Counter(r[1] for r in rows if r[3] >= 0.93).most_common(30)]
    lines += ["", f"Süre: {(time.time() - t0) / 60:.0f} dk"]
    (OUT / "mantardegil_ozet.txt").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines), flush=True)

    sections = []
    for i, (lo, hi) in enumerate(BANDS):
        items = sorted(band_res.get(i, []), key=lambda it: -it[0][3])
        cards = []
        for (src, sid, fn, s, c), b in items:
            line = ",".join([src, sid, fn, "mantar_yok", "mantar_olmayan_goruntu"])
            cards.append(f'<div class="c" data-l="{H.escape(line)}"><img src="data:image/jpeg;base64,{base64.b64encode(b).decode()}" '
                         f'loading="lazy" alt=""><div class="t"><b>{H.escape(sid)}</b><br>{H.escape(c)} %{s * 100:.0f}'
                         f'<br><span class="m">{H.escape(src)} · {H.escape(fn)}</span></div>'
                         f'<button onclick="tg(this)">Mantar yok</button></div>')
        sections.append(f'<h2>Puan %{lo * 100:.0f}–%{min(hi, 1) * 100:.0f} · toplam {band_n[i]} fotoğraf, '
                        f'{len(cards)} rastgele örnek</h2><div class="g">{"".join(cards)}</div>')
    page = """<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>FungiLens mantar olmayan görüntüler</title>
<style>body{font-family:system-ui,sans-serif;margin:0;background:#f4f7f2;color:#222}
header{position:sticky;top:0;background:#17502a;color:#fff;padding:10px 12px;z-index:2}
header button{margin-top:6px;padding:8px 12px;border:0;border-radius:16px;background:#fff;color:#17502a;font-weight:600}
h2{font-size:15px;margin:14px 10px 4px}
.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:8px;padding:8px}
.c{background:#fff;border-radius:10px;overflow:hidden;border:2px solid transparent}
.c img{width:100%;aspect-ratio:1;object-fit:contain;background:#7c7468;display:block}.t{font-size:12px;padding:6px;line-height:1.35}
.m{color:#777;font-size:11px}.c button{width:100%;border:0;padding:8px;background:#eef3ea;color:#17502a;font-weight:600}
.c.x{border-color:#c0392b}.c.x button{background:#c0392b;color:#fff}</style></head><body>
<header><b>İçinde mantar olmayan fotoğraflar</b> · işaretli: <span id="n">0</span><br>
<small>Her bölüm o puan aralığından rastgele örnek. İçinde gerçekten mantar OLMAYANLARA "Mantar yok" diye dokunun.
Bölümlerdeki işaret oranı, hangi puandan sonrasını toptan çıkaracağımızı belirleyecek.</small><br>
<button onclick="cp()">İşaretlileri kopyala</button><span id="ok" style="margin-left:8px;font-size:13px"></span>
<textarea id="out" readonly style="display:none;width:100%;height:90px;margin-top:6px;font-size:12px"></textarea></header>
""" + "".join(sections) + """
<script>const K='fl_mantardegil';let s=new Set();try{s=new Set(JSON.parse(localStorage.getItem(K)||'[]'))}catch(e){}
document.querySelectorAll('.c').forEach(c=>{if(s.has(c.dataset.l))c.classList.add('x')});up();
function sv(){try{localStorage.setItem(K,JSON.stringify([...s]))}catch(e){}}
function up(){document.getElementById('n').textContent=s.size}
function tg(b){const c=b.parentElement,l=c.dataset.l;if(s.has(l)){s.delete(l);c.classList.remove('x')}else{s.add(l);c.classList.add('x')}sv();up()}
function cp(){const t=[...s].join('\\n'),o=document.getElementById('out'),k=document.getElementById('ok');o.value=t;const show=()=>{o.style.display='block';o.focus();o.select();k.textContent=s.size+' satır: kutudaki metni kopyalayın'};try{navigator.clipboard.writeText(t).then(()=>{k.textContent=s.size+' satır kopyalandı; sohbete yapıştırın'},show)}catch(e){show()}}
</script></body></html>"""
    (OUT / "mantardegil_inceleme.html").write_text(page, encoding="utf-8")


if __name__ == "__main__":
    main()
