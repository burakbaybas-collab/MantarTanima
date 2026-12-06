"""training/dene/*.jpg fotoğraflarını verilen modelle (assets klasörü) tanır; ilk 5 tahmini ve 3 foto birleşimini yazar."""
import glob, sys
import numpy as np
from PIL import Image
from ai_edge_litert.interpreter import Interpreter

assets, ad = sys.argv[1], sys.argv[2]
labels = [l.strip() for l in open(f"{assets}/labels.txt") if l.strip()]
T = float(open(f"{assets}/temperature.txt").read())
it = Interpreter(model_path=f"{assets}/model.tflite"); it.allocate_tensors()
i, o = it.get_input_details()[0], it.get_output_details()[0]
_, h, w, _ = i["shape"]
P = []
print(f"===== {ad} ({len(labels)} tür, T={T})")
for f in sorted(glob.glob((sys.argv[3] if len(sys.argv) > 3 else "training/dene") + "/*.jpg")):
    x = np.asarray(Image.open(f).convert("RGB").resize((w, h), Image.BILINEAR), np.float32)[None] / 255
    it.set_tensor(i["index"], x); it.invoke()
    v = it.get_tensor(o["index"])[0].astype(np.float64)
    z = (np.log(np.clip(v, 1e-12, None)) if v.min() >= 0 and abs(v.sum() - 1) < .02 else v) / T
    p = np.exp(z - z.max()); p /= p.sum(); P.append(p)
    print(f.split("/")[-1], ", ".join(f"{labels[k]} %{p[k]*100:.0f}" for k in p.argsort()[::-1][:5]))
g = np.exp(np.mean(np.log(np.clip(P, 1e-12, None)), 0)); g /= g.sum()
print("BİRLEŞİK", ", ".join(f"{labels[k]} %{g[k]*100:.0f}" for k in g.argsort()[::-1][:5]))
