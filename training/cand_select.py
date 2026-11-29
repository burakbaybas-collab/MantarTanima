"""Genişleme adaylarını değerlendirir: GBIF fotoğraflı kayıt sayısı + eş ad / mevcut türle çakışma kontrolü.

Girdi: sayilar.csv (count_inat.py çıktısı: taxon, inat_adi, takson, tr, avrupa_tr, dunya)
Çıktı: aday_secim.csv
"""
import csv
import os
import sys
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(__file__))
from fetch_gbif import SKIP_DATASETS, get, resolve  # noqa: E402


def gbif_images(key):
    if not key:
        return 0
    f = get("occurrence/search", dict(taxonKey=key, mediaType="StillImage", limit=0,
                                      facet="datasetKey", **{"datasetKey.facetLimit": 200}))
    counts = (f.get("facets") or [{}])[0].get("counts", [])
    return sum(c["count"] for c in counts if c["name"] not in SKIP_DATASETS)


def main(src, dst):
    existing = list(csv.DictReader(open("app/src/main/assets/species.tsv", encoding="utf-8"), delimiter="\t"))
    names = {}
    for r in existing:
        names[r["taxon"].lower()] = r["id"]
        for o in (r.get("other_names") or "").split(","):
            o = o.strip()
            if len(o.split()) == 2 and o[0].isupper():
                names[o.lower()] = r["id"]
    with ThreadPoolExecutor(16) as ex:
        ex_keys = list(ex.map(lambda r: resolve(r["taxon"])[0], existing))
    key_owner = {k: r["id"] for k, r in zip(ex_keys, existing) if k}

    rows = list(csv.DictReader(open(src)))
    with ThreadPoolExecutor(16) as ex:
        res = list(ex.map(lambda r: resolve(r["taxon"]), rows))
    with ThreadPoolExecutor(16) as ex:
        imgs = list(ex.map(lambda kr: gbif_images(kr[0]), res))

    seen_inat, out = {}, []
    for r, (key, acc), g in zip(rows, res, imgs):
        reason = ""
        inat_name = (r.get("inat_adi") or "").lower()
        if not r.get("takson"):
            reason = "iNaturalist'te bulunamadı"
        elif inat_name in names:
            reason = f"mevcut tür ({names[inat_name]}) ile aynı"
        elif key and key in key_owner:
            reason = f"mevcut tür ({key_owner[key]}) ile aynı (GBIF)"
        elif r["takson"] in seen_inat:
            reason = f"aday {seen_inat[r['takson']]} ile aynı"
        else:
            seen_inat[r["takson"]] = r["taxon"]
        dunya = int(r.get("dunya") or 0)
        out.append({"taxon": r["taxon"], "inat_adi": r.get("inat_adi", ""), "gbif_adi": acc or "",
                    "inat_tr": r.get("tr", 0), "inat_avrupa": r.get("avrupa_tr", 0), "inat_dunya": dunya,
                    "gbif_foto_kayit": g, "toplam": dunya + g, "eleme": reason})
    out.sort(key=lambda x: -x["toplam"])
    with open(dst, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
        w.writeheader()
        w.writerows(out)
    ok = [x for x in out if not x["eleme"]]
    for th in (200, 300, 500):
        print(f">= {th}: {sum(x['toplam'] >= th for x in ok)} tür", flush=True)
    print("Elenen:", sum(1 for x in out if x["eleme"]), flush=True)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
