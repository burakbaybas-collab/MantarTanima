"""Her tür adının iNaturalist'teki güncel karşılığını bulur (eşanlamlı eşleşme: matched_term)."""
import csv, sys, time, requests
S = requests.Session(); S.headers["User-Agent"] = "FungiLens/1.0 (burakbaybas)"
def q(name):
    for _ in range(4):
        try:
            r = S.get("https://api.inaturalist.org/v1/taxa", params={"q": name, "rank": "species,subspecies,variety", "per_page": 10}, timeout=30)
            if r.status_code == 200:
                return r.json().get("results", [])
            time.sleep(3)
        except Exception:
            time.sleep(3)
    return []
rows = list(csv.DictReader(open("app/src/main/assets/species.tsv", encoding="utf-8"), delimiter="\t"))
if len(sys.argv) > 1:
    keep = set(sys.argv[1].split(",")); rows = [r for r in rows if r["taxon"] in keep]
out = []
for i, r in enumerate(rows):
    name = r["taxon"]; cur, note = "", ""
    res = q(name)
    exact = [t for t in res if t.get("name") == name]
    if exact and exact[0].get("is_active", True):
        cur = name
    else:
        syn = [t for t in res if (t.get("matched_term") or "").lower() == name.lower() and t.get("name") != name]
        if syn:
            cur, note = syn[0]["name"], "eşanlamlı"
        elif exact:
            cur, note = "", "iNat'ta pasif"
        else:
            note = "bulunamadı"
    out.append([r["id"], name, cur, note])
    if cur != name:
        print(name, "->", cur, note, flush=True)
    time.sleep(1.1)
with open("training/isim_inat.tsv", "w", encoding="utf-8") as f:
    f.write("id\ttaxon\tinat_guncel\tnot\n")
    for o in out: f.write("\t".join(o) + "\n")
print("Bitti", len(out), "farklı:", sum(1 for o in out if o[2] != o[1]))
