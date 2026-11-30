"""Tür adlarını Catalogue of Life (ChecklistBank) ile karşılaştırır: güncel ad ve farklı cinsteki eş adlar."""
import csv, json, sys, time, urllib.parse, requests
DS = "3LR"  # COL son sürüm
API = "https://api.checklistbank.org"
S = requests.Session()

def get(url, **p):
    for _ in range(4):
        try:
            r = S.get(url, params=p, timeout=30)
            if r.status_code == 200:
                return r.json()
        except Exception:
            pass
        time.sleep(2)
    return None

def lookup(name):
    d = get(f"{API}/dataset/{DS}/nameusage/search", q=name, rank="species", limit=10, content="SCIENTIFIC_NAME")
    if not d or not d.get("result"):
        return None
    for r in d["result"]:
        u = r.get("usage", {})
        if u.get("name", {}).get("scientificName") == name:
            return u
    return None

def main(limit=None):
    rows = list(csv.DictReader(open("app/src/main/assets/species.tsv", encoding="utf-8"), delimiter="\t"))
    if limit:
        rows = [r for r in rows if r["taxon"] in limit]
    out = []
    for i, r in enumerate(rows):
        name = r["taxon"]; u = lookup(name)
        status, accepted, syns = "bulunamadı", "", []
        if u:
            status = u.get("status", "")
            acc = u.get("accepted") or (u if status == "accepted" else None)
            if acc:
                accepted = acc.get("name", {}).get("scientificName", "")
                tid = acc.get("id")
                sy = get(f"{API}/dataset/{DS}/taxon/{tid}/synonyms") or {}
                for grp in ("homotypic", "heterotypic"):
                    for s in sy.get(grp, []) or []:
                        n = (s.get("name") or {})
                        if n.get("rank") == "species":
                            syns.append(n.get("scientificName", ""))
        genus = name.split()[0]
        other = sorted({s for s in syns + ([accepted] if accepted and accepted != name else []) if s and s.split()[0] != genus and s != name})
        out.append([r["id"], name, status, accepted, "; ".join(other[:6])])
        if i % 100 == 0:
            print(i, name, status, accepted, other[:3], flush=True)
    with open("isim_kontrol.tsv", "w", encoding="utf-8") as f:
        f.write("id\ttaxon\tdurum\tguncel_ad\tdiger_cins_adlari\n")
        for o in out:
            f.write("\t".join(o) + "\n")
    print("Bitti:", len(out), "eşanlamlı/eski:", sum(1 for o in out if o[2] != "accepted"))

if __name__ == "__main__":
    main(set(sys.argv[1].split(",")) if len(sys.argv) > 1 else None)
