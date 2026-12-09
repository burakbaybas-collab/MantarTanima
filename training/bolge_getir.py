"""Uygulamadaki her türün GBIF kayıtlarından ülke ve ay dağılımını çıkarır (bölge ve mevsim önceliği için).
Eş anlamlılar GBIF'in kabul edilen tür anahtarıyla (taxonKey) otomatik dahil olur.
Çıktı: training/bolge/tur_ulke.tsv (id, gbif_key, toplam, ulkeler "TR:12;DE:4567")
       training/bolge/tur_ay.tsv   (id, kuzey "1:5;2:9…", guney "…")  # güney yarımkürede mevsim ters"""
import csv, os, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, "training")
import fetch_gbif as fg

rows = list(csv.DictReader(open("app/src/main/assets/species.tsv", encoding="utf-8"), delimiter="\t"))
os.makedirs("training/bolge", exist_ok=True)


def anahtar(r):
    for name in (r["taxon"], r["id"].replace("_", " ").capitalize()):
        try:
            m = fg.get("species/match", {"name": name, "kingdom": "Fungi"})
        except Exception:  # noqa: BLE001
            continue
        if m.get("matchType") in ("EXACT", "FUZZY") and m.get("rank") in ("SPECIES", "VARIETY", "SUBSPECIES", "FORM"):
            return m.get("acceptedUsageKey") or m.get("usageKey")
    return None


def facet(key, alan, **ek):
    p = {"taxonKey": key, "occurrenceStatus": "PRESENT", "limit": 0, "facet": alan, "facetLimit": 300, **ek}
    for _ in range(3):
        try:
            d = fg.get("occurrence/search", p)
            return d.get("count", 0), {c["name"]: c["count"] for f in d.get("facets", []) for c in f["counts"]}
        except Exception:  # noqa: BLE001
            continue
    return 0, {}


def one(r):
    key = anahtar(r)
    if not key:
        return r["id"], "", 0, {}, {}, {}
    n, ulke = facet(key, "country")
    _, kuzey = facet(key, "month", decimalLatitude="0,90")
    _, guney = facet(key, "month", decimalLatitude="-90,0")
    return r["id"], key, n, ulke, kuzey, guney


with ThreadPoolExecutor(8) as ex:
    out = list(ex.map(one, rows))

s = lambda d: ";".join(f"{k}:{v}" for k, v in sorted(d.items(), key=lambda x: -x[1]))
with open("training/bolge/tur_ulke.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["id", "gbif_key", "toplam", "ulkeler"])
    for i, key, n, u, _, _ in out:
        w.writerow([i, key, n, s(u)])
with open("training/bolge/tur_ay.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["id", "kuzey", "guney"])
    for i, _, _, _, k, g in out:
        w.writerow([i, s(k), s(g)])
ulkeler = {c for o in out for c in o[3]}
print(f"{sum(1 for o in out if o[1])}/{len(out)} tür eşleşti, {len(ulkeler)} ülke/bölge kodu")
