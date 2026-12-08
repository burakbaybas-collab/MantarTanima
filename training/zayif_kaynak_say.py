"""Zayıf türler için ek fotoğraf potansiyeli: Mushroom Observer API'si, GBIF (veri seti kırılımı) ve iNaturalist.

Zayıf tür: modelde 300'den az fotoğrafı olan, doğruluğu %70'in altında kalan (600 fotoğrafa kadar)
ya da az fotoğraf yüzünden modele hiç alınmamış tür (training/rapor.md).

Mushroom Observer anonim kullanımda dakikada 20 istek ister: her istekten sonra en az 5 sn (ya da run_time) beklenir.
Çıktı: zayif_kaynak.csv
"""
import csv, json, re, sys, time
import requests
sys.path.insert(0, "training")
import fetch_gbif as fg
import fetch_inat as fi

MO = "https://mushroomobserver.org/api2"
S = requests.Session()
S.headers["User-Agent"] = "FungiLens/1.0 (github.com/burakbaybas-collab/MantarTanima)"
_last = [0.0]


def mo(path, params):
    """MO isteği; hata varsa (yanıt, hata metni) döner."""
    for i in range(4):
        wait = 5.5 - (time.time() - _last[0])
        if wait > 0:
            time.sleep(wait)
        try:
            r = S.get(f"{MO}/{path}", params={**params, "format": "json"}, timeout=120)
            _last[0] = time.time()
            j = r.json()
            rt = float(j.get("run_time") or 0)
            if rt > 5:
                time.sleep(rt - 5)
            if j.get("errors"):
                return None, json.dumps(j["errors"], ensure_ascii=False)[:300]
            return j, ""
        except (requests.RequestException, ValueError) as e:
            _last[0] = time.time()
            time.sleep(10 * (i + 1))
            err = str(e)
    return None, err


def weak_species():
    rows, skipped = {}, {}
    for line in open("training/rapor.md", encoding="utf-8"):
        m = re.match(r"\|\s*([a-z_\-]+)\s*\|\s*(\d+)\s*\|\s*%?([\d.]+)", line)
        if m:
            rows[m[1]] = (int(m[2]), float(m[3]))
        if line.startswith("Az fotoğraf nedeniyle"):
            for sid, n in re.findall(r"([a-z_\-]+) \((\d+)\)", line):
                skipped[sid] = int(n)
    hidden = set(open("app/src/main/assets/gizli_turler.txt").read().split())
    out = {s: (n, a, "model") for s, (n, a) in rows.items()
           if s not in hidden and (n < 300 or (a < 70 and n < 600))}
    out.update({s: (n, "", "modelde_yok") for s, n in skipped.items()})
    return out


def main():
    weak = weak_species()
    sp = {r["id"]: r for r in csv.DictReader(open("app/src/main/assets/species.tsv", encoding="utf-8"), delimiter="\t")}
    print("zayıf tür:", len(weak), flush=True)
    # MO parametre adlarını yazdır (günlükte kontrol için)
    h, e = mo("observations", {"help": 1})
    print("MO observations yardım:", json.dumps(h or e, ensure_ascii=False)[:3000], flush=True)
    # Kullanılacak parametreler: önce dene, hata verirse çıkar
    obs_p = {"include_synonyms": "true", "has_images": "true"}
    probe, e = mo("observations", {"name": "Amanita muscaria", **obs_p})
    if probe is None:
        print("has_images/include_synonyms kabul edilmedi:", e, flush=True)
        obs_p = {"include_synonyms": "true"}
    conf_p = {"confidence": "2-3"}
    probe, e = mo("observations", {"name": "Amanita muscaria", **obs_p, **conf_p})
    if probe is None:
        print("confidence=2-3 kabul edilmedi:", e, flush=True)
        conf_p = None
    img_p = {"include_synonyms": "true"}
    inat_key = "50c9509d-22c7-4a22-a47d-8c48425ef4a7"
    mo_key = None
    for d in fg.get("dataset/search", {"q": "Mushroom Observer", "limit": 20})["results"]:
        if "mushroom observer" in d["title"].lower():
            mo_key = d["key"]
            break
    print("GBIF MO veri seti:", mo_key, flush=True)

    f = open("zayif_kaynak.csv", "w", newline="", encoding="utf-8")
    w = csv.writer(f)
    w.writerow(["tur", "taksonu", "durum", "yenebilirlik", "model_foto", "dogruluk",
                "inat_arastirma_gozlem", "gbif_foto_toplam", "gbif_inat", "gbif_mo", "gbif_diger",
                "mo_gozlem_fotolu", "mo_gozlem_guvenli", "mo_foto", "mo_hata"])
    for i, (sid, (n, acc, durum)) in enumerate(sorted(weak.items(), key=lambda x: x[1][0])):
        taxon = (sp.get(sid) or {}).get("taxon") or sid.replace("_", " ").capitalize()
        inat = g_tot = g_inat = g_mo = g_other = ""
        try:
            tid, _, _ = fi.resolve_taxon(taxon)
            inat = fi.api_get("/observations", {"taxon_id": tid, "quality_grade": "research", "photos": "true", "per_page": 0})["total_results"]
        except (SystemExit, Exception) as ex:  # noqa: BLE001
            print(sid, "iNat:", ex, flush=True)
        try:
            key, _ = fg.resolve(taxon)
            if key:
                res = fg.get("occurrence/search", dict(taxonKey=key, mediaType="StillImage", limit=0, facet="datasetKey",
                                                        **{"datasetKey.facetLimit": 100}))
                counts = {c["name"]: c["count"] for c in (res.get("facets") or [{}])[0].get("counts", [])}
                g_tot = res.get("count", sum(counts.values()))
                g_inat, g_mo = counts.get(inat_key, 0), counts.get(mo_key, 0)
                g_other = sum(v for k, v in counts.items() if k not in fg.SKIP_DATASETS and k not in (inat_key, mo_key))
        except Exception as ex:  # noqa: BLE001
            print(sid, "GBIF:", ex, flush=True)
        errs = []
        j, e = mo("observations", {"name": taxon, **obs_p})
        mo_obs = (j or {}).get("number_of_records", "")
        errs += [e] if e else []
        mo_conf = ""
        if conf_p:
            j, e = mo("observations", {"name": taxon, **obs_p, **conf_p})
            mo_conf = (j or {}).get("number_of_records", "")
            errs += [e] if e else []
        j, e = mo("images", {"name": taxon, **img_p})
        mo_img = (j or {}).get("number_of_records", "")
        errs += [e] if e else []
        row = [sid, taxon, durum, (sp.get(sid) or {}).get("edibility", ""), n, acc, inat, g_tot, g_inat, g_mo, g_other,
               mo_obs, mo_conf, mo_img, " | ".join(errs)[:300]]
        w.writerow(row)
        f.flush()
        print(i + 1, *row, flush=True)
    f.close()


if __name__ == "__main__":
    main()
