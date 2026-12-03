"""Üç fotoğrafın birleştirme yöntemlerini, eğitimde hiç kullanılmamış iNaturalist gözlemleriyle karşılaştırır.

Her test gözlemi aynı mantarın 3 fotoğrafıdır (uygulamadaki üstten/yandan/alttan gibi).
Eğitim verisinde bulunan gözlemler (--exclude) dışarıda bırakılır.

Aşamalar:
  --collect  : her tür için en yeni araştırma düzeyi gözlemlerden en çok N tanesini seçer -> obs.json
  --infer    : (parça parça) fotoğrafları indirir, modeli çalıştırır -> probs_<i>.npz
  --report   : yöntemleri karşılaştırır -> fusion_rapor.md
"""
import argparse
import csv
import glob
import io
import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import requests
from PIL import Image

sys.path.insert(0, os.path.dirname(__file__))
from fetch_inat import HEADERS, api_get  # noqa: E402

ASSETS = "app/src/main/assets"


def species_rows():
    with open(f"{ASSETS}/species.tsv", encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def collect(args):
    excl = set()
    for p in glob.glob(args.exclude):
        excl |= {l.strip() for l in open(p) if l.strip()}
    print(f"Eğitimde kullanılmış gözlem: {len(excl)}", flush=True)
    labels = [l.strip() for l in open(f"{ASSETS}/labels.txt") if l.strip()]
    lab = set(labels)
    out = []
    rows = [r for r in species_rows() if r["id"] in lab]
    for k, r in enumerate(rows):
        try:
            data = api_get("/observations", {
                "taxon_name": r["taxon"], "quality_grade": "research", "photos": "true",
                "per_page": 60, "order_by": "created_at", "order": "desc",
            })
        except Exception as e:  # noqa: BLE001
            print("hata", r["taxon"], e, flush=True)
            continue
        n = 0
        for o in data.get("results", []):
            name = (o.get("taxon") or {}).get("name", "")
            if not name.lower().startswith(r["taxon"].lower()):
                continue
            if str(o["id"]) in excl or len(o.get("photos", [])) < 3:
                continue
            urls = [p["url"].replace("square", "medium") for p in o["photos"][:3]]
            out.append({"id": r["id"], "obs": o["id"], "urls": urls})
            n += 1
            if n >= args.per_species:
                break
        if k % 50 == 0:
            print(f"{k}/{len(rows)} tür, {len(out)} gözlem", flush=True)
    json.dump(out, open(args.obs, "w"))
    print(f"Toplam {len(out)} gözlem, {len({o['id'] for o in out})} tür", flush=True)


def infer(args):
    from ai_edge_litert.interpreter import Interpreter
    obs = json.load(open(args.obs))[args.shard::args.shards]
    labels = [l.strip() for l in open(f"{ASSETS}/labels.txt") if l.strip()]
    idx = {l: i for i, l in enumerate(labels)}
    T = float(open(f"{ASSETS}/temperature.txt").read().strip()) if os.path.exists(f"{ASSETS}/temperature.txt") else 1.0
    interp = Interpreter(model_path=f"{ASSETS}/model.tflite", num_threads=os.cpu_count() or 4)
    interp.allocate_tensors()
    inp, outd = interp.get_input_details()[0], interp.get_output_details()[0]
    _, h, w, _ = inp["shape"]

    def fetch(url):
        for _ in range(3):
            try:
                r = requests.get(url, headers=HEADERS, timeout=60)
                if r.status_code == 200:
                    im = Image.open(io.BytesIO(r.content)).convert("RGB")
                    if os.environ.get("STIL_TEST"):  # GBIF tarzı: uzun kenar 448, yeniden JPEG
                        im.thumbnail((448, 448), Image.BILINEAR)
                        b = io.BytesIO(); im.save(b, "JPEG", quality=80); b.seek(0)
                        im = Image.open(b).convert("RGB")
                    return im
            except Exception:  # noqa: BLE001
                time.sleep(2)
        return None

    def probs(img):
        x = np.asarray(img.resize((w, h), Image.BILINEAR), dtype=np.float32)[None] / 255.0
        interp.set_tensor(inp["index"], x)
        interp.invoke()
        v = interp.get_tensor(outd["index"])[0].astype(np.float64)
        logit = np.log(np.clip(v, 1e-12, None)) if (v.min() >= 0 and abs(v.sum() - 1) < 0.02) else v
        z = logit / T
        z = np.exp(z - z.max())
        return z / z.sum()

    P, Y, O = [], [], []
    with ThreadPoolExecutor(8) as ex:
        for k, o in enumerate(obs):
            imgs = list(ex.map(fetch, o["urls"]))
            if any(i is None for i in imgs) or (o["id"] not in idx and o["id"] != "_ood"):
                continue
            P.append(np.stack([probs(i) for i in imgs]).astype(np.float32))
            Y.append(idx.get(o["id"], -1))  # -1 = listede olmayan tür (ood_test.py)
            O.append(o["obs"])
            if k % 100 == 0:
                print(f"{k}/{len(obs)}", flush=True)
    np.savez_compressed(args.out, P=np.array(P), Y=np.array(Y), O=np.array(O))
    print(f"{len(P)} gözlem işlendi", flush=True)


def fuse(P, method):
    if method == "ortalama":
        f = P.mean(1)
    elif method.startswith("agirlikli"):
        cap = float(method.split("_")[1])
        c = P.max(2)  # her fotoğrafın en yüksek olasılığı = ne kadar emin
        wts = np.minimum(c / c.min(1, keepdims=True), cap)
        f = (P * wts[:, :, None]).sum(1) / wts.sum(1, keepdims=True)
    elif method == "geometrik":
        f = np.exp(np.log(np.clip(P, 1e-9, None)).mean(1))
        f /= f.sum(1, keepdims=True)
    elif method == "tek_foto":
        return P[:, 0, :]
    return f


def ece(conf, correct, bins=10):
    e = 0.0
    for b in range(bins):
        m = (conf >= b / bins) & (conf < (b + 1) / bins)
        if m.any():
            e += m.mean() * abs(conf[m].mean() - correct[m].mean())
    return e


def report(args):
    parts = [np.load(p) for p in sorted(glob.glob(args.parts))]
    P = np.concatenate([p["P"] for p in parts])
    Y = np.concatenate([p["Y"] for p in parts])
    labels = [l.strip() for l in open(f"{ASSETS}/labels.txt") if l.strip()]
    ed = {r["id"]: r["edibility"] for r in species_rows()}
    deadly = np.array([ed.get(l) == "DEADLY" for l in labels])
    toxic = np.array([ed.get(l) in ("DEADLY", "POISONOUS") for l in labels])
    edible = np.array([ed.get(l) in ("EDIBLE", "EDIBLE_WITH_CAUTION") for l in labels])
    lines = ["# Üç fotoğraf birleştirme testi", "",
             f"Eğitimde kullanılmamış {len(Y)} iNaturalist gözlemi ({len(set(Y.tolist()))} tür), her biri aynı mantarın 3 fotoğrafı.", "",
             "| Yöntem | Doğru (1.) | İlk 3'te | Ort. güven | Kalibrasyon hatası | Emin (≥%60) olduklarında doğru | Zehirli/ölümcül → yenir sanılan |",
             "|---|---|---|---|---|---|---|"]
    for m in ["tek_foto", "ortalama", "agirlikli_1.5", "agirlikli_2", "agirlikli_3", "geometrik"]:
        F = fuse(P, m)
        top = F.argmax(1)
        conf = F.max(1)
        ok = top == Y
        top3 = (np.argsort(-F, 1)[:, :3] == Y[:, None]).any(1)
        sure = conf >= 0.6
        danger = toxic[Y] & edible[top]
        lines.append(f"| {m} | %{ok.mean() * 100:.1f} | %{top3.mean() * 100:.1f} | %{conf.mean() * 100:.1f} | "
                     f"{ece(conf, ok.astype(float)) * 100:.1f} | %{ok[sure].mean() * 100 if sure.any() else 0:.1f} "
                     f"({sure.mean() * 100:.0f}% gözlem) | {danger.sum()} / {toxic[Y].sum()} |")
    lines += ["", f"Ölümcül tür gözlemi: {deadly[Y].sum()}"]
    text = "\n".join(lines) + "\n"
    open(args.rapor, "w").write(text)
    print(text)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--collect", action="store_true")
    ap.add_argument("--infer", action="store_true")
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--obs", default="obs.json")
    ap.add_argument("--exclude", default="egitim_gozlem/*.txt")
    ap.add_argument("--per-species", type=int, default=3)
    ap.add_argument("--shard", type=int, default=0)
    ap.add_argument("--shards", type=int, default=1)
    ap.add_argument("--out", default="probs.npz")
    ap.add_argument("--parts", default="parcalar/*.npz")
    ap.add_argument("--rapor", default="fusion_rapor.md")
    a = ap.parse_args()
    if a.collect:
        collect(a)
    elif a.infer:
        infer(a)
    else:
        report(a)
