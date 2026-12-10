"""Akıllı kırpmanın etkisi: tam görüntü ile "algılayıcının en yüksek mantar puanını verdiği kırpma" karşılaştırılır.
İki durumda ölçülür: (a) örnek fotoğraflar olduğu gibi, (b) mantarın kadrajda küçük kaldığı yapay "uzak çekim"
(fotoğraf %45 boyutta, bulanık ve büyütülmüş kendi arka planının ortasına dışa kaydırılarak konur).
Kullanım: python training/kirpma_olc.py [tür sayısı]"""
import os, sys, random, collections, numpy as np
from PIL import Image, ImageFilter
from ai_edge_litert.interpreter import Interpreter
A = "app/src/main/assets"
N = int(sys.argv[1]) if len(sys.argv) > 1 else 700
labels = [l.strip() for l in open(f"{A}/labels.txt") if l.strip()]
idx = {l: i for i, l in enumerate(labels)}
T = float(open(f"{A}/temperature.txt").read().strip() or 1)
ex = collections.defaultdict(list)
for l in list(open(f"{A}/examples.tsv", encoding="utf-8"))[1:]:
    p = l.rstrip("\n").split("\t")
    if p[0] in idx: ex[p[0]].append(f"ornekler_pack/src/main/assets/examples/{p[1]}")
random.seed(7)
sps = random.sample(sorted(ex), min(N, len(ex)))
cl = Interpreter(model_path=f"{A}/model.tflite", num_threads=os.cpu_count() or 2); cl.allocate_tensors()
ci, co = cl.get_input_details()[0], cl.get_output_details()[0]; CH, CW = ci["shape"][1], ci["shape"][2]
de = Interpreter(model_path=f"{A}/detector.tflite", num_threads=os.cpu_count() or 2); de.allocate_tensors()
di, do = de.get_input_details()[0], de.get_output_details()[0]
FUNGI = [947, 991, 992, 993, 994, 995, 996, 997]

def cls(img):
    x = (np.asarray(img.resize((CW, CH), Image.BILINEAR), dtype=np.float32) / 255.0)[None]
    cl.set_tensor(ci["index"], x); cl.invoke()
    raw = cl.get_tensor(co["index"])[0].astype(np.float64)
    if raw.min() >= 0 and raw.max() <= 1 and 0.98 <= raw.sum() <= 1.02: raw = np.log(np.clip(raw, 1e-12, None))
    z = raw / T; e = np.exp(z - z.max()); return e / e.sum()

def fungi(img):
    x = (np.asarray(img.resize((224, 224), Image.BILINEAR), dtype=np.float32) / 255.0)[None]
    de.set_tensor(di["index"], x); de.invoke()
    p = de.get_tensor(do["index"])[0]
    return float(sum(p[i] for i in FUNGI))

def crops(img):
    w, h = img.size; out = [img]
    for f in (0.75, 0.55):
        cw, chh = int(w * f), int(h * f)
        for cx, cy in ((0.5, 0.5), (0.3, 0.3), (0.7, 0.3), (0.3, 0.7), (0.7, 0.7)) if f == 0.55 else ((0.5, 0.5),):
            x0 = int(min(max(cx * w - cw / 2, 0), w - cw)); y0 = int(min(max(cy * h - chh / 2, 0), h - chh))
            out.append(img.crop((x0, y0, x0 + cw, y0 + chh)))
    return out

MARGIN = float(os.environ.get("MARGIN", "1.5"))
def best_crop(img):
    cs = crops(img); sc = [fungi(c) for c in cs]
    b = int(np.argmax(sc))
    return cs[b], sc[b], sc[0]

def uzak(img, cx, cy):
    w, h = img.size
    bg = img.resize((w * 3, h * 3), Image.BILINEAR).filter(ImageFilter.GaussianBlur(12)).crop((w, h, 2 * w, 2 * h))
    s = img.resize((int(w * 0.45), int(h * 0.45)), Image.BILINEAR)
    bg.paste(s, (int(cx * (w - s.size[0])), int(cy * (h - s.size[1]))))
    return bg

V = ["tam", "kirp", "esik03", "esik015", "guven", "ortalama", "ortalama015"]
res = collections.Counter()
for k, sp in enumerate(sps):
    f = ex[sp][0]; t = idx[sp]
    img = Image.open(f).convert("RGB")
    for name, im in (("normal", img), ("uzak", uzak(img, random.random(), random.random()))):
        c, sc, sc0 = best_crop(im)
        a = cls(im); b = cls(c) if c is not im else a
        use = sc > MARGIN * sc0 and sc > 0.05
        out = {
            "tam": a,
            "kirp": b if use else a,
            "esik03": b if (use and sc0 < 0.3) else a,
            "esik015": b if (use and sc0 < 0.15) else a,
            "guven": b if (use and b.max() > a.max()) else a,
            "ortalama": (a + b) / 2 if use else a,
            "ortalama015": (a + b) / 2 if (use and sc0 < 0.15) else a,
        }
        res[name + "_n"] += 1
        for v in V: res[f"{name}_{v}"] += int(np.argmax(out[v]) == t)
    if k % 200 == 0: print(k, flush=True)
for name in ("normal", "uzak"):
    n = res[name + "_n"]
    print(name + ": " + "  ".join(f"{v} %{100*res[f'{name}_{v}']/n:.1f}" for v in V) + f"  (n={n}, eşik x{MARGIN})")
