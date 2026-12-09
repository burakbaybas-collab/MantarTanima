"""FungalTraits (Põlme vd. 2020, Fungal Diversity, doi:10.1007/s13225-020-00466-2) cins düzeyi özellik tablosundan
uygulamadaki cinslerin satırlarını alır. Kaynak: makalede verilen çevrim içi tablo (sürüm 1.2).
Çıktı: training/kaynak/fungaltraits_cins.tsv"""
import csv, io, sys, requests

URL = "https://docs.google.com/spreadsheets/d/1cxImJWMYVTr6uIQXcTLwK1YNNzQvKJJifzzNpKCM6O0/export?format=csv"
r = requests.get(URL, timeout=120, headers={"User-Agent": "FungiLensBot/1.0"})
print(r.status_code, len(r.content))
r.raise_for_status()
rows = list(csv.reader(io.StringIO(r.content.decode("utf-8", "replace"))))
h = next(i for i, x in enumerate(rows[:10]) if any(c.strip().upper() == "GENUS" for c in x))
head = [c.strip() for c in rows[h]]
print(head)
gi = next(i for i, c in enumerate(head) if c.upper() == "GENUS")
ALAN = ["primary_lifestyle", "secondary_lifestyle", "decay_substrate", "decay_type", "growth_form", "fruitbody_type", "hymenium_type",
        "ectomycorrhiza_exploration_type", "specific_hosts"]
ix = {a: next((i for i, c in enumerate(head) if a.lower() in c.lower()), None) for a in ALAN}
print(ix)
cins = {l.split("\t")[1].split()[0] for l in list(open("app/src/main/assets/species.tsv", encoding="utf-8"))[1:]}
n = 0
with open("training/kaynak/fungaltraits_cins.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["cins"] + ALAN)
    for x in sorted(rows[h + 1:], key=lambda x: x[gi] if len(x) > gi else ""):
        if len(x) > gi and x[gi].strip() in cins:
            w.writerow([x[gi].strip()] + [(x[ix[a]].strip().replace("\t", " ").replace("\n", " ") if ix[a] is not None and len(x) > ix[a] else "") for a in ALAN])
            n += 1
print(n, "/", len(cins), "cins bulundu")
