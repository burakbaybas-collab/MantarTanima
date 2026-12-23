"""Bölge önceliğinin etkisini ölçer: uygulamadaki modeli örnek fotoğraflarla çalıştırır ve her ülke için,
o ülkede "görülür" (bolge.tsv değeri 2) türlerin fotoğraflarında doğruluğu bölge ağırlığı OLMADAN ve İLE karşılaştırır.
Uygulamadaki RegionPrior ile aynı ağırlıklar: 2 -> 1.0, 1 -> 0.4, 0 -> 0.08; zehirli/ölümcül türlerde alt sınır 0.7.
Kullanım: python training/regresyon_bolge.py TR DE US JP"""
import collections, json, os, sys
import numpy as np
from PIL import Image
try:
    from ai_edge_litert.interpreter import Interpreter
except ImportError:
    from tflite_runtime.interpreter import Interpreter

A = "app/src/main/assets"
LOW = 0.60


def tsv(p):
    L = [l.rstrip("\n").split("\t") for l in open(p, encoding="utf-8") if l.strip("\n")]
    return L[0], L[1:]


labels = [l.strip() for l in open(f"{A}/labels.txt") if l.strip()]
_PAT = {l.split("\t")[0] for l in open(f"{A}/patojen.tsv", encoding="utf-8")} if os.path.exists(f"{A}/patojen.tsv") else set()
MANTAR = np.array([0.0 if l in _PAT else 1.0 for l in labels])
idx = {l: i for i, l in enumerate(labels)}
h, rows = tsv(f"{A}/species.tsv")
edib = {r[0]: r[h.index("edibility")] for r in rows}
T = float(open(f"{A}/temperature.txt").read().strip() or 1)
photos = collections.defaultdict(list)
for r in tsv(f"{A}/examples.tsv")[1]:
    if r[0] in idx:
        photos[r[0]].append(f"ornekler_pack/src/main/assets/examples/{r[1]}")
bl = [l.rstrip("\n") for l in open(f"{A}/bolge.tsv", encoding="utf-8")]
bids = bl[0].split("\t")[1].split(" ")
bolge = {l.split("\t")[0]: dict(zip(bids, l.split("\t")[1])) for l in bl[1:]}
it = Interpreter(model_path=f"{A}/model.tflite", num_threads=os.cpu_count() or 2)
it.allocate_tensors()
inp, out = it.get_input_details()[0], it.get_output_details()[0]
H, W = inp["shape"][1], inp["shape"][2]


def probs(path):
    x = (np.asarray(Image.open(path).convert("RGB").resize((W, H), Image.BILINEAR), dtype=np.float32) / 255.0)[None]
    it.set_tensor(inp["index"], x)
    it.invoke()
    raw = it.get_tensor(out["index"])[0].astype(np.float64)
    if raw.min() >= 0 and raw.max() <= 1 and 0.98 <= raw.sum() <= 1.02:
        raw = np.log(np.clip(raw, 1e-12, None))
    z = raw / T
    e = np.exp(z - z.max())
    return (e / e.sum()) * MANTAR  # bitki patojenleri ana tanımlamada yok


P = {}
for k, (sp, files) in enumerate(sorted(photos.items())):
    P[sp] = [probs(f) for f in files]
    if k % 200 == 0:
        print(f"  {k}/{len(photos)} tür", flush=True)
edible = {"EDIBLE", "EDIBLE_WITH_CAUTION"}


TEHLIKELI = {"POISONOUS", "DEADLY"}
GRUP = {"maublancomyces": "gyromitra", "neogyromitra": "gyromitra", "discina": "gyromitra"}  # uygulamadaki RegionPrior.transferGroup
CINS = np.array([GRUP.get(l.split("_")[0], l.split("_")[0]) for l in labels])


def kardes(p, w):
    """Uygulamadaki kardeş aktarımı: bölgede kaydı olmayan türün bölge ayarıyla düşen payı, bölgede görülen
    aynı cins grubundan en olası türe aktarılır (zehirli/ölümcül türün payı yalnız zehirli/ölümcül türe; bu
    durumda tehlike payı korunduğu için zehirli tabanı uygulanmaz, türün ham bölge ağırlığı kullanılır)."""
    q = p * w
    for i in np.nonzero((w < 0.99) & (p > 1e-4))[0]:
        ay = np.nonzero((CINS == CINS[i]) & (w >= 0.99) & VAR)[0]
        teh = edib.get(labels[i]) in TEHLIKELI
        if teh:
            ay = [j for j in ay if edib.get(labels[j]) in TEHLIKELI]
        if len(ay):
            j = max(ay, key=lambda k: q[k])
            wi = HAM[i] if teh else w[i]
            q[i] = p[i] * wi
            q[j] += p[i] * (1 - wi)
    return q / q.sum()


def olc(turler, w, aktar=False):
    n = t1 = t3 = fn = f1 = teh = olum = 0
    guven = []
    for sp in turler:
        t = idx[sp]
        ps = [kardes(p, w) if aktar else p * w / (p * w).sum() for p in P[sp]]
        for p in ps:
            o = np.argsort(-p)
            n += 1; t1 += o[0] == t; t3 += t in o[:3]
            if o[0] == t:
                guven.append(p[t])
            if edib.get(sp) in ("POISONOUS", "DEADLY") and edib.get(labels[o[0]]) in edible and p[o[0]] >= LOW:
                teh += 1
        g = np.exp(np.mean([np.log(np.clip(p, 1e-9, None)) for p in ps], axis=0))
        o = np.argsort(-g)
        fn += 1; f1 += o[0] == t
        olum += edib.get(sp) == "DEADLY" and t not in o[:3]
    return {"tür": fn, "foto": n, "tek_ilk1": round(100 * t1 / n, 1), "tek_ilk3": round(100 * t3 / n, 1), "üç_foto_ilk1": round(100 * f1 / fn, 1),
            "zehirliyi_yenir_sanan": int(teh), "ölümcül_ilk3_dışı": int(olum), "doğruda_ort_güven": round(100 * float(np.mean(guven)) if guven else 0, 1)}


bir = np.ones(len(labels))
print(f"Model: {len(labels)} etiket, örnek fotoğrafı olan {len(P)} tür")
print("TÜMÜ (bölgesiz):", json.dumps(olc(list(P), bir), ensure_ascii=False))
# Ağırlık kümeleri (görülür, az, yok): uygulamadaki değer ilk sıradadır; diğerleri karşılaştırma içindir
KUME = [(1.0, 0.4, 0.08), (1.0, 0.6, 0.3), (1.0, 0.5, 0.15), (1.0, 0.3, 0.03)]
for c in sys.argv[1:]:
    b = bolge[c]
    yerel = [sp for sp in P if b.get(sp) == "2"]
    print(f"{c} yerel türler, bölgesiz:", json.dumps(olc(yerel, bir), ensure_ascii=False))
    for g, az, yok in KUME:
        for taban in (0.7, 0.5):
            w = np.array([max({"2": g, "1": az, "0": yok}.get(b.get(l, "2"), 1.0), taban if edib.get(l) in ("POISONOUS", "DEADLY") else 0.0) for l in labels])
            print(f"{c} ağırlık {g}/{az}/{yok} zehirli tabanı {taban}:", json.dumps(olc(yerel, w), ensure_ascii=False))
    w = np.array([max({"2": 1.0, "1": 0.4, "0": 0.08}.get(b.get(l, "2"), 1.0), 0.7 if edib.get(l) in TEHLIKELI else 0.0) for l in labels])
    HAM = np.array([{"2": 1.0, "1": 0.4, "0": 0.08}.get(b.get(l, "2"), 1.0) for l in labels])
    VAR = np.array([l in b for l in labels])
    print(f"{c} UYGULAMA + kardeş aktarımı:", json.dumps(olc(yerel, w, aktar=True), ensure_ascii=False))
    if "laetiporus_sulphureus" in P:
        print(f"  {c} Laetiporus sulphureus, aktarımsız / aktarımlı:", json.dumps(olc(["laetiporus_sulphureus"], w), ensure_ascii=False), json.dumps(olc(["laetiporus_sulphureus"], w, aktar=True), ensure_ascii=False))
    if "hericium_coralloides" in P:
        for g, az, yok in KUME:
            w = np.array([max({"2": g, "1": az, "0": yok}.get(b.get(l, "2"), 1.0), 0.7 if edib.get(l) in ("POISONOUS", "DEADLY") else 0.0) for l in labels])
            print(f"  {c} Hericium coralloides {g}/{az}/{yok}:", json.dumps(olc(["hericium_coralloides"], w), ensure_ascii=False))
