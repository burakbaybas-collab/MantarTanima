"""Uygulamada olmayan, en çok fotoğrafı bulunan mantar türlerini üç kaynaktan sıralar.
1) iNaturalist: Fungi (47170), araştırma düzeyi, fotoğraflı tür sayımları (dünya + Avrupa/Türkiye)
2) FungiTastic: training/fungitastic_turler.csv
3) GBIF: iNat ve Danimarka dışındaki veri setlerindeki fotoğraflı kayıtlar + sınıflandırma
Çıktı: kuresel_aday.csv"""
import csv, sys, time
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, "training")
import fetch_inat as fi
import fetch_gbif as fg

MIN_WORLD = int(sys.argv[1]) if len(sys.argv) > 1 else 100
# İsteğe bağlı: yalnızca belirli takson grupları (ör. "Pucciniales,Erysiphales,Claviceps"); boşsa tüm Fungi
GRUPLAR = [g.strip() for g in (sys.argv[2] if len(sys.argv) > 2 else "").split(",") if g.strip()]

def taxon_id(name):
    r = fi.api_get("/taxa", {"q": name, "per_page": 30})
    for t in r.get("results", []):
        if t["name"].lower() == name.lower() and t.get("is_active", True):
            return t["id"]
    print("UYARI: takson bulunamadı", name, flush=True)
    return None

ROOT = ",".join(str(i) for i in (taxon_id(g) for g in GRUPLAR) if i) if GRUPLAR else 47170
print("kök taksonlar", ROOT, flush=True)

def species_counts(extra, stop):
    out, page = {}, 1
    while True:
        r = fi.api_get("/observations/species_counts", {"taxon_id": ROOT, "quality_grade": "research",
                       "photos": "true", "per_page": 500, "page": page, **extra})
        res = r.get("results", [])
        for x in res:
            t = x["taxon"]
            if t.get("rank") != "species": continue
            out[t["name"]] = (x["count"], t["id"], t.get("preferred_common_name") or "")
        print("sayfa", page, len(out), res[-1]["count"] if res else 0, flush=True)
        if not res or res[-1]["count"] < stop or page >= 40: break
        page += 1
    return out

world = species_counts({}, MIN_WORLD)
eu = species_counts({"place_id": "97391,7183"}, 20)
tr = species_counts({"place_id": 7183}, 1)

app = set()
for r in csv.DictReader(open("app/src/main/assets/species.tsv", encoding="utf-8"), delimiter="\t"):
    app.add(r["taxon"].lower())
labels = {l.strip() for l in open("app/src/main/assets/labels.txt") if l.strip()}
info_only = set()
for r in csv.DictReader(open("app/src/main/assets/species.tsv", encoding="utf-8"), delimiter="\t"):
    if r["id"] not in labels: info_only.add(r["taxon"].lower())
for r in csv.DictReader(open("training/isim_inat.tsv", encoding="utf-8"), delimiter="\t"):
    if r["inat_guncel"]: app.add(r["inat_guncel"].lower())
app -= info_only  # bilgi kartı olup modelde olmayanlar aday sayılır

ft = {r["species"]: int(r["photos"] or 0) for r in csv.DictReader(open("training/fungitastic_turler.csv"))}

names = {n for n, v in world.items() if v[0] >= MIN_WORLD} | (set() if GRUPLAR else {n for n, c in ft.items() if c >= 80})
names = sorted(n for n in names if n.lower() not in app)
print("aday", len(names), flush=True)

def gbif(n):
    try:
        m = fg.get("species/match", {"name": n, "kingdom": "Fungi", "strict": "true"})
        key = m.get("acceptedUsageKey") or m.get("usageKey")
        cls = (m.get("class") or "", m.get("order") or "", m.get("family") or "")
        if not key or m.get("matchType") == "NONE": return n, 0, cls, ""
        acc = m.get("species") or ""
        f = fg.get("occurrence/search", dict(taxonKey=key, mediaType="StillImage", limit=0, facet="datasetKey",
                                             **{"datasetKey.facetLimit": 60}))
        g = sum(c["count"] for c in (f.get("facets") or [{}])[0].get("counts", []) if c["name"] not in fg.SKIP_DATASETS)
        return n, g, cls, acc
    except Exception as e:
        return n, -1, ("", "", ""), ""

with ThreadPoolExecutor(6) as ex:
    G = {n: (g, cls, acc) for n, g, cls, acc in ex.map(gbif, names)}

w = csv.writer(open("kuresel_aday.csv", "w", newline=""))
w.writerow(["tur", "ingilizce_ad", "sinif", "takim", "familya", "gbif_kabul", "inat_dunya", "inat_avrupa_tr", "inat_tr", "fungitastic", "gbif_diger", "toplam", "bilgi_karti_var"])
for n in names:
    iw = world.get(n, (0, 0, ""))
    g, cls, acc = G[n]
    tot = iw[0] + ft.get(n, 0) + max(g, 0)
    w.writerow([n, iw[2], *cls, acc, iw[0], eu.get(n, (0,))[0], tr.get(n, (0,))[0], ft.get(n, 0), g, tot, int(n.lower() in info_only)])
print("bitti", flush=True)
