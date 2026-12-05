"""Aday türlerin üç kaynaktaki fotoğraf sayıları: iNaturalist (araştırma düzeyi), FungiTastic (Danimarka)
ve GBIF'teki diğer veri setleri (iNat ve Danimarka hariç; Mushroom Observer, Artportalen vb.).
Kullanım: python training/uc_kaynak_say.py liste.txt cikti.csv
Liste satırı: "Ad" ya da "Ad|Diğer ad" (eş anlamlılar)."""
import csv, sys
sys.path.insert(0, "training")
import fetch_inat as fi
import fetch_gbif as fg

ft = {}
for r in csv.DictReader(open("training/fungitastic_turler.csv")):
    ft[r["species"].lower()] = int(r["photos"] or 0)

w = csv.writer(open(sys.argv[2], "w", newline=""))
w.writerow(["aday", "kabul_edilen_ad", "inat", "fungitastic", "gbif_diger", "toplam", "turkiye_inat"])
for line in open(sys.argv[1]):
    names = [x.strip() for x in line.split("|") if x.strip()]
    if not names: continue
    acc, inat, tr = "", 0, 0
    for n in names:
        try:
            tid, nm, _ = fi.resolve_taxon(n)
        except SystemExit:
            continue
        acc = nm
        c = lambda extra: fi.api_get("/observations", {"taxon_id": tid, "quality_grade": "research", "photos": "true", "per_page": 0, **extra})["total_results"]
        inat, tr = c({}), c({"place_id": 7183})
        break
    f = max([ft.get(n.lower(), 0) for n in names + [acc] if n])
    g = 0
    for n in names + ([acc] if acc else []):
        try:
            key, gname = fg.resolve(n)
        except Exception:
            key = None
        if not key: continue
        res = fg.get("occurrence/search", dict(taxonKey=key, mediaType="StillImage", limit=0, facet="datasetKey", **{"datasetKey.facetLimit": 60}))
        g = sum(c["count"] for c in (res.get("facets") or [{}])[0].get("counts", []) if c["name"] not in fg.SKIP_DATASETS)
        acc = acc or gname
        break
    row = [names[0], acc, inat, f, g, inat + f + g, tr]
    print(*row, flush=True); w.writerow(row)
