"""Yeni türlerin fotoğraflarında mantar olmayanları (mikroskop, spor, etiket, ekran) işaretler -> haric.csv satırları."""
import os, sys, csv
import numpy as np
from PIL import Image
try:
    from tflite_runtime.interpreter import Interpreter
except ImportError:
    from ai_edge_litert.interpreter import Interpreter
root, ids_file, out = sys.argv[1], sys.argv[2], sys.argv[3]
ids = {l.strip() for l in open(ids_file) if l.strip()}
det = Interpreter(model_path="app/src/main/assets/detector.tflite", num_threads=os.cpu_count() or 4)
det.allocate_tensors()
di, do = det.get_input_details()[0], det.get_output_details()[0]
FUNGI = [947, 991, 992, 993, 994, 995, 996, 997]
def is_mushroom(img):
    x = np.asarray(img.resize((224, 224), Image.BILINEAR), dtype=np.float32)[None] / 255.0
    det.set_tensor(di["index"], x); det.invoke()
    v = det.get_tensor(do["index"])[0]
    s = float(v[FUNGI].sum()); top10 = set(np.argsort(-v)[:10].tolist())
    return s >= 0.25 or (s >= 0.10 and bool(top10 & set(FUNGI)))
rows, tot = [], 0
for base, src in (("data", "inat"), ("data_gbif", "gbif")):
    d0 = os.path.join(root, base)
    if not os.path.isdir(d0): continue
    for sp in sorted(os.listdir(d0)):
        if sp not in ids: continue
        n = 0
        for f in sorted(os.listdir(os.path.join(d0, sp))):
            if not f.lower().endswith(".jpg") or f.startswith("kultur_"): continue
            tot += 1
            try:
                ok = is_mushroom(Image.open(os.path.join(d0, sp, f)).convert("RGB"))
            except Exception:
                ok = False
            if not ok:
                rows.append([src, sp, f, "", "mantar_degil"]); n += 1
        print(src, sp, "çıkarılan", n, flush=True)
with open(out, "w", newline="", encoding="utf-8") as fh:
    csv.writer(fh).writerows(rows)
print("toplam", tot, "çıkarılan", len(rows))
