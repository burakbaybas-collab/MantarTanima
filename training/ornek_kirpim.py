"""Örnek fotoğraflarda mantar kenarda mı? 3x3 ızgarada kesitlerin tür olasılığına bakar.
Mantar kenardaki bir kesitte belirgin şekilde daha iyi görünüyor ve merkez kesitte zayıfsa işaretler."""
import csv, os, sys
import numpy as np
from PIL import Image
from ai_edge_litert.interpreter import Interpreter

A = "app/src/main/assets"
labels = [l.strip() for l in open(f"{A}/labels.txt") if l.strip()]
index = {l: i for i, l in enumerate(labels)}
it = Interpreter(model_path=f"{A}/model.tflite", num_threads=os.cpu_count() or 4)
it.allocate_tensors()
inp, out = it.get_input_details()[0], it.get_output_details()[0]
_, H, W, _ = inp["shape"]


def probs(img):
    x = np.asarray(img.resize((W, H), Image.BILINEAR), dtype=np.float32)[None] / 255.0
    it.set_tensor(inp["index"], x); it.invoke()
    v = it.get_tensor(out["index"])[0].astype(np.float64)
    if not (v.min() >= 0 and abs(v.sum() - 1) < 0.02):
        v = np.exp(v - v.max()); v /= v.sum()
    return v


rows = list(csv.reader(open(f"{A}/examples.tsv"), delimiter="\t"))[1:]
res = []
for k, (sid, fn, *_r) in enumerate(rows):
    if sid not in index:
        continue
    img = Image.open(f"ornekler_pack/src/main/assets/examples/{fn}").convert("RGB")
    w, h = img.size; s = int(w * 0.5)
    grid = {}
    for gy, fy in enumerate((0, 0.5, 1)):
        for gx, fx in enumerate((0, 0.5, 1)):
            x, y = int((w - s) * fx), int((h - s) * fy)
            grid[(gx, gy)] = probs(img.crop((x, y, x + s, y + s)))[index[sid]]
    full = probs(img)[index[sid]]
    c = grid[(1, 1)]
    best = max(grid, key=grid.get)
    edge = best != (1, 1)
    score = grid[best] - c
    res.append((fn, sid, round(full, 3), round(c, 3), best, round(grid[best], 3), round(score, 3), edge))
    if k % 300 == 0:
        print(k, len(rows), flush=True)
flag = [r for r in res if r[7] and r[6] > 0.25 and r[3] < 0.35]
flag.sort(key=lambda r: -r[6])
with open("kirpim.tsv", "w") as f:
    f.write("file\tid\tfull\tcenter\tbest_cell\tbest\tgain\n")
    for r in flag:
        f.write("\t".join(map(str, r[:7])) + "\n")
print(f"İşaretlenen: {len(flag)} / {len(res)}")
for r in flag:
    print("KIRPIM", *r[:7])
