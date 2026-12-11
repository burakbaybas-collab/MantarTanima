"""Agaricus crocodilinus eğitim fotoğraflarının denetimi.
fetch_inat.py / fetch_gbif.py ile aynı sorguları yapıp crocodilinus fotoğraflarını,
konum ve kimlik uyuşması bilgisiyle listeler; gözle incelemek için numaralı temas sayfaları yapar.
Çıktı: denetim/croco.csv, denetim/sayfa_*.jpg"""
import csv, io, os, sys, time
import requests
from PIL import Image, ImageDraw

H = {"User-Agent": "MantarTanima/0.1 (veri denetimi; github.com/burakbaybas-collab/MantarTanima)"}
OUT = "denetim"; os.makedirs(OUT, exist_ok=True)
TUR = sys.argv[1] if len(sys.argv) > 1 else "Agaricus crocodilinus"
LIC = "cc0,cc-by,cc-by-nc"

def get(url, **p):
    for i in range(6):
        try:
            r = requests.get(url, params=p, headers=H, timeout=60)
            if r.status_code == 200: return r.json()
        except Exception: pass
        time.sleep(3 * (i + 1))
    raise SystemExit(f"API hatası: {url}")

rows = []
tx = get("https://api.inaturalist.org/v1/taxa", q=TUR, rank="species")["results"][0]
print("iNat takson", tx["id"], tx["name"])
seen = set()
for region in ["97391,7183", None]:
    for page in range(1, 6):
        p = dict(taxon_id=tx["id"], quality_grade="research", photos="true", photo_license=LIC, per_page=200, page=page, order_by="votes")
        if region: p["place_id"] = region
        res = get("https://api.inaturalist.org/v1/observations", **p)["results"]; time.sleep(1.1)
        if not res: break
        for o in res:
            if o["id"] in seen: continue
            seen.add(o["id"])
            for ph in o.get("photos", [])[:3]:
                if ph.get("license_code") not in LIC.split(","): continue
                rows.append(dict(kaynak="inat", dosya=f"{ph['id']}.jpg", gozlem=o["id"], ulke=(o.get("place_guess") or "")[-40:],
                                 lat=(o.get("location") or ",").split(",")[0], uyusan=o.get("num_identification_agreements"),
                                 karsi=o.get("num_identification_disagreements"), url=ph["url"].replace("square", "small")))
print("iNat foto:", len(rows))
g = get("https://api.gbif.org/v1/species/match", name=TUR)
key = g.get("acceptedUsageKey") or g.get("usageKey"); print("GBIF", key, g.get("scientificName"))
off = 0
while off < 1500:
    pg = get("https://api.gbif.org/v1/occurrence/search", taxonKey=key, mediaType="StillImage", limit=300, offset=off)
    for occ in pg["results"]:
        if "inaturalist" in (occ.get("datasetName") or "").lower(): continue
        for i, m in enumerate(occ.get("media", [])[:2]):
            u = m.get("identifier") or ""
            if u.startswith("http"):
                rows.append(dict(kaynak="gbif", dosya=f"gbif_{occ['key']}_{i}.jpg", gozlem=occ["key"], ulke=occ.get("countryCode", ""),
                                 lat=occ.get("decimalLatitude", ""), uyusan="", karsi="", url=u, veri=(occ.get("datasetName") or "")[:40]))
    if pg.get("endOfRecords"): break
    off += 300
print("toplam foto:", len(rows))
with open(f"{OUT}/croco.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["no", "kaynak", "dosya", "gozlem", "ulke", "lat", "uyusan", "karsi", "veri", "url"]); w.writeheader()
    for n, r in enumerate(rows): r["no"] = n; w.writerow(r)
T, C, R = 200, 8, 6
for s in range(0, len(rows), C * R):
    sheet = Image.new("RGB", (C * T, R * (T + 18)), "white"); d = ImageDraw.Draw(sheet)
    for j, r in enumerate(rows[s:s + C * R]):
        x, y = (j % C) * T, (j // C) * (T + 18)
        try:
            im = Image.open(io.BytesIO(requests.get(r["url"], headers=H, timeout=40).content)).convert("RGB"); im.thumbnail((T, T)); sheet.paste(im, (x, y))
        except Exception: d.text((x + 5, y + 90), "indirilemedi", fill="red")
        d.text((x + 3, y + T + 2), f"{r['no']} {r['kaynak']} {str(r['ulke'])[-14:]}", fill="black")
    sheet.save(f"{OUT}/sayfa_{s // (C * R):02d}.jpg", quality=80)
print("sayfa:", (len(rows) + C * R - 1) // (C * R))
