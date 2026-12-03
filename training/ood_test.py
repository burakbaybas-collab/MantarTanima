"""Bilinmeyen tür testi: model listesinde OLMAYAN türlerin gerçek gözlemlerinde model ne kadar emin oluyor?

--collect : Avrupa'dan listede olmayan türlerin 3 fotoğraflı gözlemlerini toplar (ood.json)
--genus   : listedeki her cinste, Avrupa gözlemlerinin ne kadarının listede olmayan türlere ait olduğunu çıkarır
            (app/src/main/assets/genus_coverage.tsv)
--report  : listedeki türlerin (fusion-test parçaları) ve listede olmayanların olasılıklarını karşılaştırır,
            uyarı eşiği önerir.
"""
import argparse, csv, glob, json, os, re, sys
from collections import Counter, defaultdict
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from fetch_inat import api_get  # noqa: E402

ASSETS = "app/src/main/assets"
EUROPE = "97391,7183"  # Avrupa + Türkiye
GROUPS = ["Agaricomycetes", "Pezizomycetes", "Leotiomycetes", "Sordariomycetes", "Dacrymycetes", "Tremellomycetes"]


def known_names():
    rows = list(csv.DictReader(open(f"{ASSETS}/species.tsv", encoding="utf-8"), delimiter="\t"))
    labels = {l.strip() for l in open(f"{ASSETS}/labels.txt") if l.strip()}
    names = set()
    for r in rows:
        if r["id"] in labels:
            names.add(r["taxon"].lower())
            names.add(r["id"].replace("_", " "))
    syn = open("app/src/main/java/com/burakbaybas/mantartanima/data/Synonyms.kt", encoding="utf-8").read()
    names |= {m.lower() for m in re.findall(r'"([A-Z][a-z]+ [a-z-]+)', syn)}
    return names, rows, labels


def collect(a):
    names, _, _ = known_names()
    out, per = [], Counter()
    for g in GROUPS:
        t = [x for x in api_get("/taxa", {"q": g, "rank": "class"}).get("results", []) if x["name"] == g]
        if not t:
            print("sınıf bulunamadı", g); continue
        print(g, "taxon_id", t[0]["id"], flush=True)
        for page in range(1, a.pages + 1):
            try:
                d = api_get("/observations", {"taxon_id": t[0]["id"], "place_id": EUROPE, "quality_grade": "research",
                                              "photos": "true", "rank": "species", "per_page": 200, "page": page,
                                              "order_by": "created_at", "order": "desc"})
            except Exception as e:  # noqa: BLE001
                print("hata", g, page, e); break
            res = d.get("results", [])
            if not res:
                break
            why = Counter()
            for o in res:
                n = (o.get("taxon") or {}).get("name", "")
                if n.count(" ") != 1:
                    why["tür değil"] += 1; continue
                if n.lower() in names:
                    why["listede"] += 1; continue
                if len(o.get("photos") or o.get("observation_photos") or []) < 3:
                    why["<3 foto"] += 1; continue
                if per[n] >= 2:
                    why["tür dolu"] += 1; continue
                per[n] += 1
                ph = o.get("photos") or [x["photo"] for x in o.get("observation_photos", [])]
                out.append({"id": "_ood", "name": n, "obs": o["id"],
                            "urls": [p["url"].replace("square", "medium") for p in ph[:3]]})
            print(f"{g} sayfa {page}: {len(res)} sonuç {dict(why)} -> {len(out)} gözlem, {len(per)} tür", flush=True)
            if len(out) >= a.max:
                break
        if len(out) >= a.max:
            break
    json.dump(out[:a.max], open(a.obs, "w"))
    print(f"Toplam {min(len(out), a.max)} gözlem, {len(per)} listede olmayan tür")


def genus(a):
    names, rows, labels = known_names()
    gens = sorted({r["taxon"].split()[0] for r in rows if r["id"] in labels})
    lines = ["genus\tuncovered_share\ttotal_obs\tmissing_top"]
    for k, g in enumerate(gens):
        try:
            d = api_get("/observations/species_counts", {"taxon_name": g, "place_id": EUROPE,
                                                         "quality_grade": "research", "per_page": 100})
        except Exception as e:  # noqa: BLE001
            print("hata", g, e); continue
        tot = miss = 0
        missing = []
        for r in d.get("results", []):
            n, c = r["taxon"]["name"], r["count"]
            if r["taxon"].get("rank") != "species" or not n.startswith(g + " ") or \
                    r["taxon"].get("iconic_taxon_name") not in ("Fungi", "Protozoa"):  # ör. Gomphus yusufçuk cinsi de
                continue
            tot += c
            if n.lower() not in names:
                miss += c
                missing.append((c, n))
        if tot:
            top = ", ".join(n for c, n in sorted(missing, reverse=True)[:3] if c >= max(20, tot * 0.03))
            lines.append(f"{g}\t{miss / tot:.2f}\t{tot}\t{top}")
        if k % 50 == 0:
            print(f"{k}/{len(gens)} cins", flush=True)
    open(f"{ASSETS}/genus_coverage.tsv", "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print(f"{len(lines) - 1} cins yazıldı")


def report(a):
    def load(pat):
        ps = [np.load(p) for p in sorted(glob.glob(pat))]
        return np.concatenate([p["P"] for p in ps]), np.concatenate([p["Y"] for p in ps])
    Pk, Yk = load(a.known)
    Po, _ = load(a.ood)

    def feats(P):
        F = np.exp(np.log(np.clip(P, 1e-9, None)).mean(1)); F /= F.sum(1, keepdims=True)
        top = F.argmax(1)
        each_top = P.argmax(2)
        agree = (each_top == top[:, None]).all(1)
        pmin = np.take_along_axis(P, top[:, None, None].repeat(3, 1), 2)[:, :, 0].min(1)
        return F.max(1), agree, pmin, top
    mk, ak, nk, tk = feats(Pk)
    mo, ao, no, to = feats(Po)
    ok = tk == Yk
    L = ["# Bilinmeyen tür testi", "",
         f"Listedeki türler: {len(Yk)} gözlem (doğru tanınan {ok.sum()}); listede olmayan türler: {len(Po)} gözlem.", "",
         "Listede olmayan bir tür için model ne kadar emin oluyor (3 foto birleşik en yüksek olasılık):", "",
         "| Eşik | Listede olmayan: uyarı alan | Listede olan, doğru: gereksiz uyarı | Listede olan, yanlış: uyarı alan |",
         "|---|---|---|---|"]
    for t in [0.4, 0.5, 0.6, 0.7, 0.8, 0.9]:
        L.append(f"| güven < %{t * 100:.0f} | %{(mo < t).mean() * 100:.0f} | %{(mk[ok] < t).mean() * 100:.0f} | %{(mk[~ok] < t).mean() * 100:.0f} |")
    L += ["", "Ek işaret: üç fotoğrafın en zayıfının o türe verdiği olasılık (fotoğraflar arası tutarlılık)", "",
          "| Kural | Listede olmayan: uyarı | Doğru tanınan: gereksiz uyarı | Yanlış tanınan: uyarı |", "|---|---|---|---|"]
    for t in [0.6, 0.7, 0.8]:
        for u in [0.2, 0.3, 0.4]:
            fo, fk = (mo < t) | (no < u), (mk < t) | (nk < u)
            L.append(f"| güven<%{t*100:.0f} veya en zayıf foto<%{u*100:.0f} | %{fo.mean()*100:.0f} | %{fk[ok].mean()*100:.0f} | %{fk[~ok].mean()*100:.0f} |")
    L += ["", f"Listede olmayanlarda güven ≥%90 olan: %{(mo >= .9).mean()*100:.0f}; ortanca güven %{np.median(mo)*100:.0f} (listedekilerde %{np.median(mk)*100:.0f})"]
    labels = [l.strip() for l in open(f"{ASSETS}/labels.txt") if l.strip()]
    L += ["", "Listede olmayan türlerin en sık çekildiği türler: " +
          ", ".join(f"{labels[i]} {c}" for i, c in Counter(to[mo >= .6].tolist()).most_common(15))]
    t = "\n".join(L) + "\n"
    open(a.rapor, "w").write(t); print(t)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--collect", action="store_true"); ap.add_argument("--genus", action="store_true")
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--obs", default="ood.json"); ap.add_argument("--pages", type=int, default=15)
    ap.add_argument("--max", type=int, default=1500)
    ap.add_argument("--known", default="bilinen/*.npz"); ap.add_argument("--ood", default="ood_parca/*.npz")
    ap.add_argument("--rapor", default="ood_rapor.md")
    a = ap.parse_args()
    collect(a) if a.collect else genus(a) if a.genus else report(a)
