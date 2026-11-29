"""Yetiştirilen (kültür) mantarların fotoğraflarını iNaturalist'ten indirir.

iNaturalist kültür ortamındaki gözlemleri (çiftlik, market, ev kültürü) "araştırma düzeyi"ne almaz;
bu yüzden ana veri setinde kültür mantarı fotoğrafı yoktu (ör. yetiştirme yatağındaki A. bisporus
tanınamıyordu). Bu betik captive=true gözlemleri indirir.

Çıktı: out/data_gbif/<id>/kultur_<foto>.jpg ve _kaynaklar_kultur.csv
(GBIF havuzuyla aynı klasöre gider, eğitimde iNaturalist fotoğraflarıyla birlikte kullanılır.)
"""
import csv
import os
import sys
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(__file__))
from fetch_inat import LICENSES, api_get, download  # noqa: E402

# id -> iNaturalist'te aranacak adlar (kültürde farklı adla kaydedilenler dahil)
CULTIVATED = {
    "agaricus_bisporus": ["Agaricus bisporus"],
    "pleurotus_ostreatus": ["Pleurotus ostreatus"],
    "pleurotus_eryngii": ["Pleurotus eryngii"],
    "pleurotus_pulmonarius": ["Pleurotus pulmonarius"],
    "pleurotus_citrinopileatus": ["Pleurotus citrinopileatus"],
    "pleurotus_cornucopiae": ["Pleurotus cornucopiae"],
    "lentinula_edodes": ["Lentinula edodes"],
    "flammulina_velutipes": ["Flammulina velutipes", "Flammulina filiformis"],
    "hericium_erinaceus": ["Hericium erinaceus"],
    "hericium_coralloides": ["Hericium coralloides"],
    "cyclocybe_cylindracea": ["Cyclocybe cylindracea"],
    "ganoderma_lucidum": ["Ganoderma lucidum", "Ganoderma lingzhi"],
    "grifola_frondosa": ["Grifola frondosa"],
    "stropharia_rugosoannulata": ["Stropharia rugosoannulata"],
    "volvariella_volvacea": ["Volvariella volvacea"],
    "morchella_importuna": ["Morchella importuna"],
    "coprinus_comatus": ["Coprinus comatus"],
    "cordyceps_militaris": ["Cordyceps militaris"],
    "sparassis_crispa": ["Sparassis crispa"],
}
LIMIT = 400
OUT = "out/data_gbif"


def collect(names):
    photos, seen_obs = [], set()
    for name in names:
        for page in range(1, 6):
            data = api_get("/observations", {
                "taxon_name": name, "captive": "true", "photos": "true", "photo_license": LICENSES,
                "per_page": 200, "page": page, "order_by": "votes",
            })
            res = data.get("results", [])
            for o in res:
                tname = (o.get("taxon") or {}).get("name", "")
                if o["id"] in seen_obs or not tname.lower().startswith(name.lower()):
                    continue
                seen_obs.add(o["id"])
                for p in o.get("photos", [])[:3]:
                    if p.get("license_code") not in LICENSES.split(","):
                        continue
                    photos.append({
                        "photo_id": p["id"], "url": p["url"].replace("square", "medium"),
                        "license": p.get("license_code"), "attribution": p.get("attribution", ""),
                        "observation": f"https://www.inaturalist.org/observations/{o['id']}",
                    })
            if len(res) < 200 or len(photos) >= LIMIT:
                break
        if len(photos) >= LIMIT:
            break
    return photos[:LIMIT]


def main():
    labels = {l.strip() for l in open("app/src/main/assets/labels.txt") if l.strip()}
    total = 0
    for sid, names in CULTIVATED.items():
        if sid not in labels:
            continue
        items = collect(names)
        folder = os.path.join(OUT, sid)
        os.makedirs(folder, exist_ok=True)
        with ThreadPoolExecutor(8) as ex:
            ok = list(ex.map(lambda it: download(it, folder), items))
        kept = []
        for it, good in zip(items, ok):
            src = os.path.join(folder, f"{it['photo_id']}.jpg")
            if good and os.path.exists(src):
                os.replace(src, os.path.join(folder, f"kultur_{it['photo_id']}.jpg"))
                kept.append(it)
        with open(os.path.join(folder, "_kaynaklar_kultur.csv"), "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["photo_id", "url", "license", "attribution", "observation"])
            w.writeheader()
            w.writerows(kept)
        total += len(kept)
        print(f"{sid:<28} {len(kept)} kültür fotoğrafı", flush=True)
    print(f"Toplam {total}", flush=True)


if __name__ == "__main__":
    main()
