"""Mantarlı Yaşam listesindeki Latince adları iNaturalist güncel adıyla eşler, gözlem sayılarını ekler."""
import csv, time, requests
S = requests.Session(); S.headers["User-Agent"] = "FungiLens/1.0"
rows = list(csv.DictReader(open("training/mly_turkiye.tsv", encoding="utf-8"), delimiter="\t"))
seen, out = set(), []
for r in rows:
    lat = r["latince"].strip()
    if not lat or lat in seen: continue
    seen.add(lat)
    cur, obs, eu, tid = "", "", "", ""
    for _ in range(3):
        try:
            j = S.get("https://api.inaturalist.org/v1/taxa", params={"q": lat, "rank": "species,subspecies,variety,complex", "per_page": 5}, timeout=30).json()
            res = j.get("results", [])
            t = next((x for x in res if x.get("name", "").lower() == lat.lower() or (x.get("matched_term") or "").lower() == lat.lower()), None)
            if t:
                cur, obs, tid = t["name"], t.get("observations_count", 0), t["id"]
                e = S.get("https://api.inaturalist.org/v1/observations", params={"taxon_id": tid, "place_id": 97391, "quality_grade": "research", "per_page": 0}, timeout=30).json()
                eu = e.get("total_results", "")
            break
        except Exception:
            time.sleep(3)
    out.append([lat, r["turkce"], cur, str(obs), str(eu), r["url"]])
    time.sleep(1.2)
with open("training/mly_eslesme.tsv", "w", encoding="utf-8") as f:
    f.write("latince\tturkce\tinat_guncel\tgozlem_dunya\tgozlem_avrupa_rg\turl\n")
    for o in out: f.write("\t".join(o) + "\n")
print("bitti", len(out))
