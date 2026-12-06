"""Aday türleri eş anlamlı / çakışma ve fotoğraf sayısı açısından denetler.

Her aday için iNaturalist ve GBIF'te güncel kabul edilen adı bulur, uygulamadaki türlerin (labels.txt)
güncel adlarıyla karşılaştırır. Aynı takson iki farklı adla eklenirse model iki sınıf arasında bölünür
(E-08'de A. junquillea = A. gemmata gibi). Ayrıca iNat'te Avrupa'daki araştırma düzeyi fotoğraflı
gözlem sayısını yeniden sayar.
Kullanım: python training/e09_kontrol.py training/e09_aday.txt e09_kontrol.csv
"""
import csv
import sys
import time

import requests

S = requests.Session()
S.headers["User-Agent"] = "FungiLens-candidate-check/1.0"
EUROPE = 97391


def get(url, **p):
    for i in range(5):
        try:
            r = S.get(url, params=p, timeout=30)
            if r.status_code == 429:
                time.sleep(10 * (i + 1))
                continue
            r.raise_for_status()
            return r.json()
        except Exception:
            time.sleep(3 * (i + 1))
    return {}


def inat(name):
    time.sleep(1.0)
    d = get("https://api.inaturalist.org/v1/taxa", q=name, per_page=10, is_active="any")
    for t in d.get("results", []):
        if t.get("rank") in ("species", "variety", "subspecies", "form") and (
                t.get("name", "").lower() == name.lower() or (t.get("matched_term") or "").lower() == name.lower()):
            return t
    return None


def gbif(name):
    d = get("https://api.gbif.org/v1/species/match", name=name, kingdom="Fungi", strict="true")
    if d.get("matchType") in (None, "NONE", "HIGHERRANK"):
        return None, ""
    key = d.get("acceptedUsageKey") or d.get("usageKey")
    acc = d.get("species") or d.get("canonicalName") or ""
    return key, acc


def main():
    aday = [l.strip() for l in open(sys.argv[1], encoding="utf-8") if l.strip()]
    out = sys.argv[2]
    sp = {r["id"]: r["taxon"] for r in csv.DictReader(open("app/src/main/assets/species.tsv", encoding="utf-8"), delimiter="\t")}
    labels = [l.strip() for l in open("app/src/main/assets/labels.txt", encoding="utf-8") if l.strip()]
    mevcut_inat, mevcut_ad, mevcut_gbif = {}, {}, {}
    for k, lab in enumerate(labels):
        tax = sp.get(lab, lab.replace("_", " ").capitalize())
        t = inat(tax)
        if t:
            mevcut_inat[t["id"]] = lab
            mevcut_ad[t["name"].lower()] = lab
        mevcut_ad[tax.lower()] = lab
        g, acc = gbif(tax)
        if g:
            mevcut_gbif[g] = lab
        if acc:
            mevcut_ad.setdefault(acc.lower(), lab)
        if k % 100 == 0:
            print(f"mevcut {k}/{len(labels)}", flush=True)
    rows = []
    for k, name in enumerate(aday):
        t = inat(name)
        g, acc = gbif(name)
        cur = t["name"] if t else ""
        cakisma = set()
        if t and t["id"] in mevcut_inat:
            cakisma.add(mevcut_inat[t["id"]])
        if g and g in mevcut_gbif:
            cakisma.add(mevcut_gbif[g])
        for n in (name, cur, acc):
            if n and n.lower() in mevcut_ad:
                cakisma.add(mevcut_ad[n.lower()])
        eu = ""
        if t:
            time.sleep(1.0)
            d = get("https://api.inaturalist.org/v1/observations", taxon_id=t["id"], place_id=EUROPE,
                    quality_grade="research", photos="true", per_page=0)
            eu = d.get("total_results", "")
        rows.append({
            "aday": name, "inat_guncel_ad": cur, "inat_id": t["id"] if t else "",
            "inat_es_anlamli": "evet" if t and cur.lower() != name.lower() else "",
            "inat_aktif": t.get("is_active") if t else "", "gbif_kabul_edilen": acc,
            "gbif_es_anlamli": "evet" if acc and acc.lower() != name.lower() else "",
            "uygulamadaki_tur_ile_cakisma": ";".join(sorted(cakisma)),
            "inat_avrupa_arastirma_gozlem": eu,
            "inat_dunya_gozlem": t.get("observations_count", "") if t else "",
        })
        if k % 20 == 0:
            print(f"aday {k}/{len(aday)}", flush=True)
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print("çakışan:", sum(1 for r in rows if r["uygulamadaki_tur_ile_cakisma"]),
          "eş anlamlı:", sum(1 for r in rows if r["inat_es_anlamli"] or r["gbif_es_anlamli"]))


if __name__ == "__main__":
    main()
