"""Sahadan gelen üç fotoğrafı bir veya birkaç dalın modeliyle çalıştırır; ham ve bölge ağırlıklı ilk 6 sonucu yazar.
Kullanım: python training/saha_olc.py <klasör> <model klasörü> [ülke ...]"""
import os, sys, glob
import numpy as np
from PIL import Image
from ai_edge_litert.interpreter import Interpreter

kl, M, ulkeler = sys.argv[1], sys.argv[2], sys.argv[3:]
A = "app/src/main/assets"
labels = [l.strip() for l in open(f"{M}/labels.txt") if l.strip()]
T = float(open(f"{M}/temperature.txt").read().strip() or 1)
rows = [l.rstrip("\n").split("\t") for l in open(f"{A}/species.tsv", encoding="utf-8")]
edib = {r[0]: r[rows[0].index("edibility")] for r in rows[1:]}
bl = [l.rstrip("\n") for l in open(f"{A}/bolge.tsv", encoding="utf-8")]
bids = bl[0].split("\t")[1].split(" ")
bolge = {l.split("\t")[0]: dict(zip(bids, l.split("\t")[1])) for l in bl[1:]}
it = Interpreter(model_path=f"{M}/model.tflite", num_threads=os.cpu_count() or 2)
it.allocate_tensors()
inp, out = it.get_input_details()[0], it.get_output_details()[0]
H, W = inp["shape"][1], inp["shape"][2]


def probs(path):
    x = (np.asarray(Image.open(path).convert("RGB").resize((W, H), Image.BILINEAR), dtype=np.float32) / 255.0)[None]
    it.set_tensor(inp["index"], x)
    it.invoke()
    raw = it.get_tensor(out["index"])[0].astype(np.float64)
    if raw.min() >= 0 and raw.max() <= 1 and 0.98 <= raw.sum() <= 1.02:
        raw = np.log(raw + 1e-12)
    z = raw / T
    e = np.exp(z - z.max())
    return e / e.sum()


def yaz(ad, p):
    print(f"  {ad}: " + ", ".join(f"{labels[i]} {p[i]*100:.0f}" for i in np.argsort(-p)[:6]))


print(f"MODEL {M}: {len(labels)} tür, T={T}")
ps = []
for f in sorted(glob.glob(f"{kl}/*.jpg")):
    p = probs(f)
    ps.append(p)
    yaz(os.path.basename(f), p)
g = np.exp(np.mean([np.log(p + 1e-9) for p in ps], axis=0))
g /= g.sum()
yaz("üç foto (geometrik ort.)", g)
a = np.mean(ps, axis=0)
yaz("üç foto (aritmetik ort.)", a)
for c in ulkeler:
    b = bolge[c]
    w = np.array([max({"2": 1.0, "1": 0.4, "0": 0.08}.get(b.get(l, "2"), 1.0), 0.7 if edib.get(l) in ("POISONOUS", "DEADLY") else 0.0) for l in labels])
    q = a * w
    yaz(f"{c} ağırlıklı", q / q.sum())
    print("   bölge değeri:", {l: b.get(l) for l in labels if l.startswith("hericium")})
