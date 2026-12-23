import os
"""Model regresyon testi: uygulamadaki model.tflite'ı, uygulamadaki örnek fotoğraflarla (assets/examples) çalıştırır.

Telefondakiyle aynı ön işleme (tüm fotoğraf HxW'ye bilineer küçültme, 0..1), sıcaklık kalibrasyonu ve
3 fotoğrafın geometrik ortalaması kullanılır. Ölçülenler:
  - tek fotoğraf: doğru tür 1. sırada / ilk 3'te
  - tür başına 3 fotoğraf birleşik: doğru tür 1. sırada
  - GÜVENLİK: zehirli/ölümcül bir türün fotoğrafı %60 ve üzeri güvenle yenebilir bir tür sanılıyor mu?
  - ölümcül türler: birleşik sonuçta doğru tür ilk 3'te mi?
Eşikler training/regresyon_esik.json'da; ölçüm eşiğin altına düşerse test başarısız olur.
Not: örnek fotoğrafların bir kısmı eğitim verisinde de olabilir; bu test doğruluğu değil, bozulmayı yakalar
(ön işleme hatası, yanlış etiket sırası, bozuk model dosyası, yenebilirlik verisinde kayma).
"""
import json, math, os, sys, collections
import numpy as np
from PIL import Image

try:
    from ai_edge_litert.interpreter import Interpreter
except ImportError:
    from tflite_runtime.interpreter import Interpreter

A = "app/src/main/assets"
ESIK = "training/regresyon_esik.json"
LOW_CONFIDENCE = 0.6  # ResultScreen.kt: bunun altında "emin değil" uyarısı çıkar


def tsv(p):
    rows = [l.rstrip("\n").split("\t") for l in open(p, encoding="utf-8") if l.strip()]
    return rows[0], rows[1:]


def main():
    labels = [l.strip() for l in open(f"{A}/labels.txt") if l.strip()]
    idx = {l: i for i, l in enumerate(labels)}
    h, rows = tsv(f"{A}/species.tsv")
    edib = {r[0]: r[h.index("edibility")] for r in rows}
    T = float(open(f"{A}/temperature.txt").read().strip() or 1)
    _, ex = tsv(f"{A}/examples.tsv")
    photos = collections.defaultdict(list)
    for r in ex:
        if r[0] in idx:
            photos[r[0]].append(f"ornekler_pack/src/main/assets/examples/{r[1]}")

    it = Interpreter(model_path=f"{A}/model.tflite", num_threads=os.cpu_count() or 2)
    it.allocate_tensors()
    inp, out = it.get_input_details()[0], it.get_output_details()[0]
    H, W = inp["shape"][1], inp["shape"][2]
    # Ana tanımlamadaki gibi bitki patojenleri sonuçtan çıkar (assets/patojen.tsv; olasılıklar yeniden dağıtılmaz)
    pat = {r[0] for r in tsv(f"{A}/patojen.tsv")[1]} if os.path.exists(f"{A}/patojen.tsv") else set()
    MANTAR = np.array([0.0 if l in pat else 1.0 for l in labels])

    TTA = os.environ.get("TTA") == "1"  # 1: fotoğraf ve yatay aynası, olasılıkların ortalaması

    def probs1(img):
        x = (np.asarray(img, dtype=np.float32) / 255.0)[None]
        it.set_tensor(inp["index"], x)
        it.invoke()
        raw = it.get_tensor(out["index"])[0].astype(np.float64)
        if raw.min() >= 0 and raw.max() <= 1 and 0.98 <= raw.sum() <= 1.02:
            raw = np.log(np.clip(raw, 1e-12, None))
        z = raw / T
        e = np.exp(z - z.max())
        return (e / e.sum()) * MANTAR

    # Uygulamadaki gibi: aynı türün iki etiketi tek türde birleştirilir (assets/birlesik_turler.tsv)
    birlesik = {r[0]: r[1] for r in tsv(f"{A}/birlesik_turler.tsv")[1] if len(r) >= 2 and r[0] in idx and r[1] in idx} if os.path.exists(f"{A}/birlesik_turler.tsv") else {}

    def merge(p):
        for a, c in birlesik.items():
            p[idx[c]] += p[idx[a]]
            p[idx[a]] = 0.0
        return p

    # Uygulamadaki otomatik kırpma (TfliteClassifier.probabilitiesFor): KIRP=0 ile kapatılır
    KIRP = os.environ.get("KIRP", "1") == "1" and os.path.exists(f"{A}/detector.tflite")
    KM = float(os.environ.get("KIRP_MARJ", "2.0"))   # kırpıntı puanı > KM × tam görüntü puanı
    KE = float(os.environ.get("KIRP_ESIK", "0.15"))     # tam görüntü puanı bunun altındaysa kırp
    KG = os.environ.get("KIRP_GUVENLIK", "1") == "1"
    BAD = {"POISONOUS", "DEADLY"}
    if KIRP:
        de = Interpreter(model_path=f"{A}/detector.tflite", num_threads=os.cpu_count() or 2)
        de.allocate_tensors()
        di, do = de.get_input_details()[0], de.get_output_details()[0]
        FUNGI = [947, 991, 992, 993, 994, 995, 996, 997]

    def fungi(im):
        de.set_tensor(di["index"], (np.asarray(im.resize((224, 224), Image.BILINEAR), dtype=np.float32) / 255.0)[None])
        de.invoke()
        q = de.get_tensor(do["index"])[0]
        return float(sum(q[i] for i in FUNGI))

    def crops(im):
        w, h = im.size
        out = [im]
        for f, cs in ((0.75, ((0.5, 0.5),)), (0.55, ((0.5, 0.5), (0.3, 0.3), (0.7, 0.3), (0.3, 0.7), (0.7, 0.7)))):
            cw, ch = max(int(w * f), 1), max(int(h * f), 1)
            for cx, cy in cs:
                x0 = int(min(max(cx * w - cw / 2, 0), w - cw)); y0 = int(min(max(cy * h - ch / 2, 0), h - ch))
                out.append(im.crop((x0, y0, x0 + cw, y0 + ch)))
        return out

    def probs(path):
        orig = Image.open(path).convert("RGB")
        img = orig.resize((W, H), Image.BILINEAR)
        p = probs1(img)
        if KIRP:
            cs = crops(orig)
            sc = [fungi(c) for c in cs]
            b = int(np.argmax(sc))
            if b > 0 and sc[b] > KM * sc[0] and sc[b] > 0.05 and sc[0] < KE:
                q = (p + probs1(cs[b].resize((W, H), Image.BILINEAR))) / 2
                # Güvenlik: kırpma, zehirli/ölümcül bir ilk tahmini yenebilir bir türe çeviremez
                if not (KG and edib.get(labels[int(np.argmax(p))], "") in BAD and edib.get(labels[int(np.argmax(q))], "") not in BAD):
                    p = q
        if TTA:
            p = (p + probs1(img.transpose(Image.FLIP_LEFT_RIGHT))) / 2
        return merge(p)

    n1 = top1 = top3 = 0
    fused_n = fused_ok = 0
    danger = []
    deadly_miss = []
    edible = {"EDIBLE", "EDIBLE_WITH_CAUTION"}
    # Uygulamanın her zaman uyardığı ve soru sorduğu, test_exempt=1 işaretli yenir–zehirli çiftler tehlikeli hata sayılmaz
    uyari = {(r[0], r[1]) for r in tsv("app/src/main/assets/uyari_ciftleri.tsv")[1] if len(r) >= 5 and r[4] == "1"}
    uyarili = []
    for k, (sp, files) in enumerate(sorted(photos.items())):
        ps = [probs(f) for f in files]
        t = idx[birlesik.get(sp, sp)]
        for f, p in zip(files, ps):
            order = np.argsort(-p)
            n1 += 1
            top1 += order[0] == t
            top3 += t in order[:3]
            g = labels[order[0]]
            if edib.get(sp) in ("POISONOUS", "DEADLY") and edib.get(g) in edible and p[order[0]] >= LOW_CONFIDENCE:
                if (g, sp) in uyari:
                    uyarili.append(f"{os.path.basename(f)}: {sp} -> {g} %{100 * p[order[0]]:.0f} (uygulama uyarıyor)")
                    continue
                danger.append(f"{os.path.basename(f)}: {sp} ({edib[sp]}) -> {g} ({edib[g]}) %{100 * p[order[0]]:.0f}")
        g = np.exp(np.mean([np.log(np.clip(p, 1e-9, None)) for p in ps], axis=0))
        g /= g.sum()
        order = np.argsort(-g)
        fused_n += 1
        fused_ok += order[0] == t
        if edib.get(sp) == "DEADLY" and t not in order[:3]:
            deadly_miss.append(f"{sp} -> {[labels[i] for i in order[:3]]}")
        if k % 100 == 0:
            print(f"  {k}/{len(photos)} tür", flush=True)

    sonuc = {
        "tek_foto_ilk1": round(top1 / n1, 4),
        "tek_foto_ilk3": round(top3 / n1, 4),
        "birlesik_ilk1": round(fused_ok / fused_n, 4),
        "tehlikeli_hata": len(danger),
        "olumcul_ilk3_disi": len(deadly_miss),
    }
    rapor = [f"Model regresyon testi: {len(photos)} tür, {n1} fotoğraf (girdi {W}x{H}, T={T})", json.dumps(sonuc, ensure_ascii=False)]
    rapor += ["", f"Zehirli/ölümcül türü >=%60 güvenle yenebilir sanan fotoğraflar ({len(danger)}):"] + danger
    rapor += ["", f"Zorunlu uyarı çiftine düşen fotoğraflar ({len(uyarili)}):"] + uyarili
    rapor += ["", f"Birleşik sonuçta ilk 3'e giremeyen ölümcül türler ({len(deadly_miss)}):"] + deadly_miss

    if not os.path.exists(ESIK):
        rapor += ["", f"{ESIK} yok: bu ölçümler ilk eşik olarak önerilir."]
        hatalar = []
    else:
        e = json.load(open(ESIK))
        hatalar = []
        for key in ("tek_foto_ilk1", "tek_foto_ilk3", "birlesik_ilk1"):
            if sonuc[key] < e[key]:
                hatalar.append(f"{key}: {sonuc[key]} < eşik {e[key]}")
        for key in ("tehlikeli_hata", "olumcul_ilk3_disi"):
            if sonuc[key] > e[key]:
                hatalar.append(f"{key}: {sonuc[key]} > izin verilen {e[key]}")
        rapor += ["", "Eşikler: " + json.dumps(e, ensure_ascii=False)]
        rapor += ["BAŞARISIZ:"] + hatalar if hatalar else ["Tüm eşikler sağlandı."]
    open("regresyon_raporu.txt", "w", encoding="utf-8").write("\n".join(rapor) + "\n")
    print("\n".join(rapor))
    sys.exit(1 if hatalar else 0)


if __name__ == "__main__":
    main()
