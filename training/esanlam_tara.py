"""Modeldeki her etiketin GBIF'te kabul edilen adını bulur; aynı kabul edilen ada düşen etiketleri (eşanlamlı yinelenmeler) yazar.
Çıktı: training/esanlam_gbif.tsv (etiket, eşleşme, kabul_anahtarı, kabul_adı) ve ekrana yinelenen gruplar."""
import csv, json, time, urllib.parse, urllib.request, collections, concurrent.futures as cf
A = "app/src/main/assets"
labels = [l.strip() for l in open(f"{A}/labels.txt") if l.strip()]
sp = {r["id"]: r for r in csv.DictReader(open(f"{A}/species.tsv", encoding="utf-8"), delimiter="\t")}

def match(lab):
    name = sp[lab]["taxon"] if lab in sp else lab.replace("_", " ")
    q = urllib.parse.urlencode({"name": name, "kingdom": "Fungi", "strict": "true"})
    for i in range(4):
        try:
            with urllib.request.urlopen(f"https://api.gbif.org/v1/species/match?{q}", timeout=30) as r:
                d = json.load(r)
            key = d.get("acceptedUsageKey") or d.get("usageKey")
            acc = d.get("species") if d.get("rank") in ("SPECIES", "SUBSPECIES", "VARIETY", "FORM") else d.get("canonicalName")
            if d.get("acceptedUsageKey"):
                with urllib.request.urlopen(f"https://api.gbif.org/v1/species/{d['acceptedUsageKey']}", timeout=30) as r2:
                    acc = json.load(r2).get("canonicalName", acc)
            return lab, d.get("matchType", ""), d.get("status", ""), key, acc or ""
        except Exception:
            time.sleep(2 + i * 3)
    return lab, "HATA", "", None, ""

with cf.ThreadPoolExecutor(8) as ex:
    rows = list(ex.map(match, labels))
with open("training/esanlam_gbif.tsv", "w", encoding="utf-8") as f:
    f.write("etiket\teslesme\tdurum\tkabul_anahtari\tkabul_adi\n")
    for r in rows:
        f.write("\t".join("" if x is None else str(x) for x in r) + "\n")
g = collections.defaultdict(list)
for lab, mt, st, key, acc in rows:
    if key and mt in ("EXACT", "FUZZY"):
        g[key].append((lab, st, acc))
dup = {k: v for k, v in g.items() if len(v) > 1}
print("yinelenen grup:", len(dup))
for k, v in dup.items():
    print(k, v)
print("eşleşmeyen:", sum(1 for r in rows if r[1] in ("NONE", "HATA", "HIGHERRANK")))
