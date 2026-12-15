"""iNaturalist'ten her türün İngilizce, Almanca, Fransızca, İtalyanca ve İspanyolca yaygın adını çeker.
Çıktı: app/src/main/assets/i18n/names.tsv (id, en, de, fr, it, es); ad yoksa boş (uygulama Latince adı gösterir)."""
import csv, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from fetch_inat import api_get  # noqa: E402

A = "app/src/main/assets"
LANGS = ["en", "de", "fr", "it", "es", "zh", "ru", "pl", "uk", "ja", "pt", "cs", "ko", "nl", "sv", "fi", "hu", "ro", "bg", "el", "az", "ka", "uz", "kk", "ky", "tk"]
LOCALE = {"zh": "zh-CN"}
# Var olan names.tsv korunur; yalnızca içinde sütunu olmayan diller çekilir
OLD = {}
if os.path.exists(f"{A}/i18n/names.tsv"):
    OLD = {r["id"]: r for r in csv.DictReader(open(f"{A}/i18n/names.tsv", encoding="utf-8"), delimiter="\t")}
HAVE = set(next(iter(OLD.values())).keys()) - {"id"} if OLD else set()
FETCH = [l for l in LANGS if l not in HAVE]
print("çekilecek diller:", FETCH, flush=True)
rows = list(csv.DictReader(open(f"{A}/species.tsv", encoding="utf-8"), delimiter="\t"))
ids = {}
for k, r in enumerate(rows):
    try:
        res = api_get("/taxa", {"q": r["taxon"], "rank": "species,variety,subspecies", "per_page": 5}).get("results", [])
    except Exception as e:  # noqa: BLE001
        print("hata", r["taxon"], e); continue
    hit = next((t for t in res if t["name"].lower() == r["taxon"].lower()), None)
    if hit:
        ids[r["id"]] = hit["id"]
    if k % 100 == 0:
        print(f"{k}/{len(rows)} tür, {len(ids)} iNat kimliği", flush=True)
names = {sid: {} for sid in ids}
inv = {v: k for k, v in ids.items()}
tids = list(inv)
for lang in FETCH:
    for i in range(0, len(tids), 30):
        chunk = tids[i:i + 30]
        try:
            res = api_get("/taxa/" + ",".join(map(str, chunk)), {"locale": LOCALE.get(lang, lang), "per_page": 30}).get("results", [])
        except Exception as e:  # noqa: BLE001
            print("hata", lang, e); continue
        for t in res:
            n = t.get("preferred_common_name") or ""
            if n and n.lower() != t["name"].lower():
                names[inv[t["id"]]][lang] = n[0].upper() + n[1:]
    print(lang, sum(1 for v in names.values() if lang in v), "ad", flush=True)
os.makedirs(f"{A}/i18n", exist_ok=True)
with open(f"{A}/i18n/names.tsv", "w", encoding="utf-8") as f:
    f.write("id\t" + "\t".join(LANGS) + "\n")
    for r in rows:
        v = {**{k: x for k, x in OLD.get(r["id"], {}).items() if k in HAVE}, **names.get(r["id"], {})}
        f.write(r["id"] + "\t" + "\t".join(v.get(l, "") for l in LANGS) + "\n")
print("bitti")
