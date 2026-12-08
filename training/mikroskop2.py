"""Mikroskop taramasının ikinci turu (RunPod, GPU).

İlk turda (mikroskop_tara.py) iNaturalist ve FungiTastic'te %90 üstü işaretlenen fotoğrafların bir kısmı,
küçük mantarların (Lachnum, cıvık mantarlar, külleme) gerçek makro fotoğraflarıydı. Bu tur yalnızca o
adaylara, makro çekim örnekleri de eklenmiş daha zengin metinlerle yeniden bakar.

Girdi : FUNGILENS_KOK/temizlik/mikroskop_sonuc.csv.gz (ilk turun sonucu, iş akışı indirir)
Çıktı : mikroskop2_sonuc.csv.gz (kaynak, tür, dosya, ilk_puan, yeni_puan)
        mikroskop2_ozet.txt
        mikroskop2_ornek.html  -> yeni puana göre rastgele örnekler (doğrulamak için)
"""
import base64
import csv
import gzip
import io
import random
import time
from collections import Counter

import numpy as np
from PIL import Image

import mikroskop_tara as M
import temizlik as T

M.MICRO += [
    "a microscope image of cystidia and basidia",
    "brightfield microscopy of fungal tissue with a scale bar",
    "a round microscope field of view with cells",
]
M.PHOTO += [
    "a macro photo of tiny white hairy cup fungi on wood",
    "a macro photo of tiny cup fungi on a twig",
    "a macro photo of slime mold sporangia",
    "a macro photo of tiny black fruiting bodies on bark",
    "a close-up photo of powdery mildew on a leaf",
    "a photo of rust fungus spots on a leaf",
    "a macro photo of tiny mushrooms on moss",
    "a photo of mold growing on a plant stem",
]
OUT = T.OUT_DIR
SAMPLE = 120


def main():
    t0 = time.time()
    cand = {}
    with gzip.open(OUT / "mikroskop_sonuc.csv.gz", "rt", encoding="utf-8") as f:
        r = csv.reader(f)
        next(r)
        for src, sid, fn, s in r:
            if src in ("inat", "ft") and float(s) >= 0.90:
                cand[(src, sid, fn)] = float(s)
    print(f"Yeniden bakılacak aday: {len(cand)}", flush=True)

    assets = T.release_assets()
    inat = sorted([a for a in assets if a[0].startswith("veri-inat-")], key=lambda a: int(a[0].split("-")[2].split(".")[0]))
    ft = sorted([a for a in assets if a[0].startswith("veri-ft.tar.part-")])
    extra = sorted([a for a in assets if a[0].startswith("veri-yama") and a[2] > 0])
    for name, url, size in inat + ft + extra:
        p = T.DATA_DIR / name
        if not (p.exists() and p.stat().st_size == size):
            T.download(url, p)
    score = M.load_clip()
    sources = [(n, lambda n=n: open(T.DATA_DIR / n, "rb")) for n, _, _ in inat]
    if ft:
        sources.append(("FungiTastic", lambda: io.BufferedReader(T.ConcatReader([T.DATA_DIR / n for n, _, _ in ft]), 1 << 20)))
    sources += [(n, lambda n=n: open(T.DATA_DIR / n, "rb")) for n, _, _ in extra]

    rows, seen = [], set()
    random.seed(7)
    pools = {"hi": [], "mid": [], "lo": []}   # örnekleme havuzları (rezervuar)
    counts = Counter()

    def keep_sample(key, item):
        counts[key] += 1
        pool = pools[key]
        if len(pool) < SAMPLE:
            pool.append(item)
        else:
            j = random.randrange(counts[key])
            if j < SAMPLE:
                pool[j] = item

    for name, opener in sources:
        batch = []
        with opener() as fobj:
            for src, sid, fn, data in T.iter_tar(fobj):
                k = (src, sid, fn)
                if k not in cand or k in seen:
                    continue
                seen.add(k)
                batch.append((k, data))
                if len(batch) >= 256:
                    _flush(batch, score, cand, rows, keep_sample)
                    batch = []
        if batch:
            _flush(batch, score, cand, rows, keep_sample)
        print(f"  {name}: işlenen {len(rows)}/{len(cand)}", flush=True)

    with gzip.open(OUT / "mikroskop2_sonuc.csv.gz", "wt", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["kaynak", "tur", "dosya", "ilk_puan", "yeni_puan"])
        w.writerows(rows)
    s2 = np.array([float(r[4]) for r in rows]) if rows else np.zeros(0)
    lines = [f"Aday: {len(cand)}, bakılan: {len(rows)}",
             f"Yeni puan >= 0.90: {int((s2 >= 0.9).sum())}",
             f"0.50–0.90: {int(((s2 >= 0.5) & (s2 < 0.9)).sum())}",
             f"< 0.50 (artık mikroskop sayılmıyor): {int((s2 < 0.5).sum())}",
             f"Süre: {(time.time() - t0) / 60:.0f} dk"]
    (OUT / "mikroskop2_ozet.txt").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines), flush=True)

    def grid(title, items):
        cells = "".join(
            f'<figure><img src="data:image/jpeg;base64,{base64.b64encode(b).decode()}" alt=""><figcaption>{sid}<br>{s:.2f}</figcaption></figure>'
            for sid, s, b in items)
        return f"<h2>{title} ({len(items)} rastgele örnek)</h2><div class=g>{cells}</div>"
    page = ("<!DOCTYPE html><html lang=tr><head><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'>"
            "<title>Mikroskop taraması 2. tur örnekleri</title><style>body{font-family:system-ui;margin:8px;background:#f4f7f2}"
            ".g{display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:6px}figure{margin:0;background:#fff;border-radius:8px;overflow:hidden}"
            "img{width:100%;aspect-ratio:1;object-fit:cover;display:block}figcaption{font-size:11px;padding:4px}h2{font-size:16px;color:#17502a}</style></head><body>"
            + grid("Yeni puan ≥ 0.90 (elenecek)", pools["hi"]) + grid("0.50–0.90 (kararsız)", pools["mid"])
            + grid("< 0.50 (tutulacak)", pools["lo"]) + "</body></html>")
    (OUT / "mikroskop2_ornek.html").write_text(page, encoding="utf-8")


def _flush(batch, score, cand, rows, keep_sample):
    arrs = [T.prep(d, 224) for _, d in batch]
    keep = [(k, a) for (k, _), a in zip(batch, arrs) if a is not None]
    if not keep:
        return
    sc = score([a for _, a in keep])
    for (k, a), s in zip(keep, sc):
        s = float(s)
        rows.append([k[0], k[1], k[2], f"{cand[k]:.3f}", f"{s:.3f}"])
        buf = io.BytesIO()
        Image.fromarray(a).resize((150, 150)).save(buf, "JPEG", quality=65)
        keep_sample("hi" if s >= 0.9 else "mid" if s >= 0.5 else "lo", (k[1], s, buf.getvalue()))


if __name__ == "__main__":
    main()
