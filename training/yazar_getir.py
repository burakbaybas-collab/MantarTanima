"""Uygulamadaki türlerin bilimsel ad yazarlarını GBIF'ten alır (mikolojik kartlar için).
Çıktı: training/yazarlar.tsv (id, yazar, gbif_adi)"""
import csv, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, "training")
import fetch_gbif as fg

rows = list(csv.DictReader(open("app/src/main/assets/species.tsv", encoding="utf-8"), delimiter="\t"))


def one(r):
    for name in (r["taxon"], r["id"].replace("_", " ").capitalize()):
        try:
            m = fg.get("species/match", {"name": name, "kingdom": "Fungi", "strict": "true"})
        except Exception:  # noqa: BLE001
            continue
        if m.get("matchType") == "EXACT" and m.get("rank") in ("SPECIES", "VARIETY", "SUBSPECIES", "FORM"):
            sci, can = m.get("scientificName", ""), m.get("canonicalName", "")
            if sci.startswith(can):
                return r["id"], sci[len(can):].strip(), sci
    return r["id"], "", ""


with ThreadPoolExecutor(6) as ex:
    out = list(ex.map(one, rows))
with open("training/yazarlar.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t")
    w.writerow(["id", "yazar", "gbif_adi"])
    w.writerows(out)
print(sum(1 for o in out if o[1]), "/", len(out), "yazar bulundu")
