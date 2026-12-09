"""Wikipedia (en) Mycomorphbox şablonundaki yapısal özellikleri uygulamadaki türler için alır.
Kaynak: https://en.wikipedia.org/wiki/Template:Mycomorphbox (içerik CC BY-SA 4.0; yalnızca yapısal değerler alınır, metin kopyalanmaz).
Çıktı: training/kaynak/mycomorphbox.tsv (id, sayfa, hymeniumType, capShape, whichGills, stipeCharacter, sporePrintColor, ecologicalType, howEdible; ikinci değerler '/' ile)"""
import csv, re, time, requests

S = requests.Session()
S.headers["User-Agent"] = "FungiLensBot/1.0 (mushroom identification app; github.com/burakbaybas-collab/MantarTanima)"
API = "https://en.wikipedia.org/w/api.php"
ALAN = ["hymeniumType", "capShape", "whichGills", "stipeCharacter", "sporePrintColor", "ecologicalType", "howEdible"]
rows = list(csv.DictReader(open("app/src/main/assets/species.tsv", encoding="utf-8"), delimiter="\t"))
ad = {r["taxon"]: r["id"] for r in rows}
out = {}
basliklar = list(ad)
for i in range(0, len(basliklar), 50):
    grup = basliklar[i:i + 50]
    for deneme in range(4):
        try:
            d = S.get(API, params={"action": "query", "format": "json", "formatversion": 2, "redirects": 1, "prop": "revisions",
                                   "rvprop": "content", "rvslots": "main", "titles": "|".join(grup)}, timeout=60).json()
            break
        except Exception as e:  # noqa: BLE001
            print("hata", e); time.sleep(5 * (deneme + 1)); d = None
    if not d:
        continue
    q = d.get("query", {})
    geri = {}
    for k in ("normalized", "redirects"):
        for x in q.get(k, []):
            geri[x["to"]] = geri.get(x["from"], x["from"])
    for p in q.get("pages", []):
        if p.get("missing") or not p.get("revisions"):
            continue
        t = p["revisions"][0]["slots"]["main"]["content"]
        m = re.search(r"\{\{\s*[Mm]ycomorphbox(.*?)\n\}\}", t, re.S)
        if not m:
            continue
        kaynak = geri.get(p["title"], p["title"])
        if kaynak not in ad:
            continue
        v = {}
        for a in ALAN:
            ds = [x.strip().lower() for x in re.findall(r"\|\s*" + a + r"\d?\s*=\s*([^|\n}]*)", m.group(1)) if x.strip()]
            v[a] = "/".join(dict.fromkeys(ds))
        # yönlendirme cinse gidiyorsa (tür sayfası yok) alma
        if " " not in p["title"]:
            continue
        out[ad[kaynak]] = [p["title"]] + [v[a] for a in ALAN]
    time.sleep(0.5)
    if i % 500 == 0:
        print(i, len(out), flush=True)
with open("training/kaynak/mycomorphbox.tsv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["id", "sayfa"] + ALAN)
    for k in sorted(out):
        w.writerow([k] + out[k])
print(len(out), "/", len(rows), "türde Mycomorphbox bulundu")
