"""Her tür için uygulamada gösterilecek 3 örnek fotoğraf seçer.

Bir türün iNaturalist fotoğraflarından (lisans bilgisi _kaynaklar.csv'de) rastgele adaylar alınır,
uygulamadaki model ile puanlanır; modelin o türe en yüksek olasılık verdiği, farklı gözlemlere ait
3 fotoğraf küçültülüp (WebP) kaydedilir.

Kullanım:
    python training/make_examples.py --data training/data --out out_ornek --kaynak inat-0
Çıktı: out_ornek/<id>_<n>.webp ve out_ornek/ornekler.tsv
"""
import argparse
import csv
import io
import os
import random

import numpy as np
from PIL import Image

LICENSE_TEXT = {"cc0": "CC0", "cc-by": "CC BY", "cc-by-nc": "CC BY-NC", "cc-by-sa": "CC BY-SA",
                "cc-by-nc-sa": "CC BY-NC-SA"}


def fetch_large(url):
    """Seçilen fotoğrafın iNaturalist'teki büyük (1024 px) sürümü; kırpınca net kalsın diye."""
    if "inaturalist" not in url and "static" not in url:
        return None
    big = url.replace("/medium.", "/large.")
    try:
        import requests
        r = requests.get(big, timeout=60, headers={"User-Agent": "FungiLens-ornek/1.0"})
        if r.status_code == 200:
            return Image.open(io.BytesIO(r.content)).convert("RGB")
    except Exception:  # noqa: BLE001
        pass
    return None


def smart_crop(img, k_idx, probs):
    """Mantarın bulunduğu kare kesiti modelle bulur: farklı ölçek ve konumlardaki kesitlerden
    türün olasılığı en yüksek olanı seçer (küçük kesitler yalnızca belirgin kazanç sağlarsa)."""
    w, h = img.size
    side0 = min(w, h)
    best = (probs(img.crop(((w - side0) // 2, (h - side0) // 2, (w + side0) // 2, (h + side0) // 2)))[k_idx],
            1.0, ((w - side0) // 2, (h - side0) // 2, side0))
    for scale in (0.8, 0.62, 0.48):
        side = int(side0 * scale)
        for fx in (0.0, 0.5, 1.0):
            for fy in (0.0, 0.5, 1.0):
                x = int((w - side) * fx)
                y = int((h - side) * fy)
                pr = probs(img.crop((x, y, x + side, y + side)))[k_idx]
                # Küçük kesit ancak olasılığı belirgin artırıyorsa seçilir (mantarı kesmemek için)
                if pr > best[0] + 0.04 * (best[1] - scale) / 0.2:
                    best = (pr, scale, (x, y, side))
    _, scale, (x, y, side) = best
    if scale < 1.0:  # kenarlara pay bırak
        pad = int(side * 0.12)
        cx, cy = x + side // 2, y + side // 2
        side = min(side0, side + 2 * pad)
        x = max(0, min(w - side, cx - side // 2))
        y = max(0, min(h - side, cy - side // 2))
    return img.crop((x, y, x + side, y + side))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--model", default="app/src/main/assets/model.tflite")
    ap.add_argument("--labels", default="app/src/main/assets/labels.txt")
    ap.add_argument("--out", required=True)
    ap.add_argument("--kaynak", default="", help="Birleştirmede öncelik için paket adı")
    ap.add_argument("--per", type=int, default=3)
    ap.add_argument("--cand", type=int, default=40)
    ap.add_argument("--detector", default="app/src/main/assets/detector.tflite")
    ap.add_argument("--size", type=int, default=400)
    ap.add_argument("--quality", type=int, default=50)
    args = ap.parse_args()

    from ai_edge_litert.interpreter import Interpreter
    interp = Interpreter(model_path=args.model, num_threads=os.cpu_count() or 4)
    interp.allocate_tensors()
    inp = interp.get_input_details()[0]
    out = interp.get_output_details()[0]
    _, h, w, _ = inp["shape"]
    # "Fotoğrafta mantar var mı?" (uygulamadaki MushroomDetector ile aynı kural): mikroskop, spor izi,
    # ekran görüntüsü, el yazısı not gibi fotoğrafları eler.
    det = Interpreter(model_path=args.detector, num_threads=os.cpu_count() or 4)
    det.allocate_tensors()
    d_in, d_out = det.get_input_details()[0], det.get_output_details()[0]
    FUNGI = [947, 991, 992, 993, 994, 995, 996, 997]

    def is_mushroom(img):
        x = np.asarray(img.resize((224, 224), Image.BILINEAR), dtype=np.float32)[None] / 255.0
        det.set_tensor(d_in["index"], x)
        det.invoke()
        v = det.get_tensor(d_out["index"])[0]
        s = float(v[FUNGI].sum())
        top10 = set(np.argsort(-v)[:10].tolist())
        return s >= 0.25 or (s >= 0.10 and bool(top10 & set(FUNGI)))

    labels = [l.strip() for l in open(args.labels, encoding="utf-8") if l.strip()]
    index = {l: i for i, l in enumerate(labels)}

    def probs(img):
        x = np.asarray(img.resize((w, h), Image.BILINEAR), dtype=np.float32)[None] / 255.0
        interp.set_tensor(inp["index"], x)
        interp.invoke()
        v = interp.get_tensor(out["index"])[0].astype(np.float64)
        if not (v.min() >= 0 and abs(v.sum() - 1) < 0.02):
            v = np.exp(v - v.max())
            v /= v.sum()
        return v

    os.makedirs(args.out, exist_ok=True)
    rows = []
    for sp in sorted(os.listdir(args.data)):
        folder = os.path.join(args.data, sp)
        src = os.path.join(folder, "_kaynaklar.csv")
        if sp not in index or not os.path.exists(src):
            continue
        meta = []
        with open(src, encoding="utf-8") as f:
            for r in csv.DictReader(f):
                p = os.path.join(folder, f"{r['photo_id']}.jpg")
                if r.get("license") in LICENSE_TEXT and os.path.exists(p):
                    meta.append((p, r))
        if not meta:
            continue
        rnd = random.Random(sp)
        rnd.shuffle(meta)
        # Önce farklı gözlemlerden adaylar
        cands, seen_obs = [], set()
        for p, r in meta:
            if r["observation"] not in seen_obs:
                cands.append((p, r)); seen_obs.add(r["observation"])
            if len(cands) >= args.cand:
                break
        scored = []
        for p, r in cands:
            try:
                img = Image.open(p).convert("RGB")
            except Exception:
                continue
            if min(img.size) < 200 or not is_mushroom(img):
                continue
            v = probs(img)
            k = index[sp]
            scored.append((float(v[k]), int(v.argmax()) == k, p, r))
        scored.sort(key=lambda t: (t[1], t[0]), reverse=True)
        n = 0
        for score, top1, p, r in scored:
            if n >= args.per:
                break
            n += 1
            img = fetch_large(r.get("url", "")) or Image.open(p).convert("RGB")
            img = smart_crop(img, k_idx=index[sp], probs=probs)
            img = img.resize((args.size, args.size), Image.LANCZOS) if img.width > args.size else img
            name = f"{sp}_{n}.webp"
            img.save(os.path.join(args.out, name), "WEBP", quality=args.quality, method=6)
            rows.append({"id": sp, "n": n, "file": name, "score": f"{score:.3f}", "top1": int(top1),
                         "license": LICENSE_TEXT[r["license"]], "attribution": r.get("attribution", ""),
                         "observation": r.get("observation", ""), "kaynak": args.kaynak})
        print(f"{sp:<30} {n} örnek (en iyi %{scored[0][0] * 100:.0f})" if scored else f"{sp:<30} aday yok", flush=True)

    with open(os.path.join(args.out, "ornekler.tsv"), "w", newline="", encoding="utf-8") as f:
        wr = csv.DictWriter(f, fieldnames=["id", "n", "file", "score", "top1", "license", "attribution",
                                           "observation", "kaynak"], delimiter="\t")
        wr.writeheader()
        wr.writerows(rows)
    print(f"Toplam {len(rows)} fotoğraf, {len({r['id'] for r in rows})} tür", flush=True)


if __name__ == "__main__":
    main()
