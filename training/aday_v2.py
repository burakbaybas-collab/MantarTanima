"""Tür genişletme adayları (v2): GBIF facet sorgularıyla, birkaç düzine istekte.

Her makromantar sınıfı için tür bazında sayılır:
  avrupa_foto     Avrupa'da fotoğraflı kayıt
  ticari_uygun    bunlardan CC0 / CC BY lisanslı olanlar (gelir getiren uygulamada gösterilebilir)
  nc              CC BY-NC lisanslı olanlar (yalnızca ticari olmayan kullanım)
  inat / mo / dk  kaynak: iNaturalist, Mushroom Observer, Danimarka Mantar Atlası (FungiTastic'in kaynağı)
  tr              Türkiye'deki tüm kayıtlar (fotoğraflı olsun olmasın)
Uygulamada olan türler, likenler ve bitki hastalığı mikrofungusları (külleme vb.) çıkarılır.
Çıktı: training/aday_v2.csv
"""
import csv, sys, time
import requests

API = "https://api.gbif.org/v1"
S = requests.Session()
S.headers["User-Agent"] = "FungiLens/1.0 (github.com/burakbaybas-collab/MantarTanima)"
CLASSES = ["Agaricomycetes", "Pezizomycetes", "Dacrymycetes", "Tremellomycetes", "Leotiomycetes", "Sordariomycetes"]
# Makromantar olmayan takımlar: külleme, yaprak lekesi, küf, maya vb.
SKIP_ORDERS = {"Erysiphales", "Rhytismatales", "Phacidiales", "Taphrinales", "Microascales", "Ophiostomatales",
               "Diaporthales", "Glomerellales", "Magnaporthales", "Coniochaetales", "Chaetosphaeriales",
               "Myrmecridiales", "Togniniales", "Saccharomycetales", "Exobasidiales", "Microbotryales"}
SKIP_FAMILIES = {"Erysiphaceae", "Sclerotiniaceae", "Drepanopezizaceae", "Dermateaceae", "Ploettnerulaceae", "Mollisiaceae",
                 "Nectriaceae", "Bionectriaceae"}
INAT = "50c9509d-22c7-4a22-a47d-8c48425ef4a7"


def get(path, params=None):
    for i in range(8):
        try:
            r = S.get(f"{API}/{path}", params=params, timeout=120)
            if r.status_code == 200:
                return r.json()
        except requests.RequestException:
            pass
        time.sleep(3 * (i + 1))
    raise RuntimeError(f"{path} {params}")


def dataset_key(q, must):
    for d in get("dataset/search", {"q": q, "limit": 20})["results"]:
        if must.lower() in d["title"].lower():
            print("veri seti:", d["title"], d["key"], flush=True)
            return d["key"]
    return None


def facet(**flt):
    """speciesKey sayıları; GBIF facetleri sayfa sayfa (1000'er) döner."""
    out, off, step = {}, 0, 1000
    while True:
        p = {"limit": 0, "facet": "speciesKey", "facetLimit": step, "facetOffset": off, **flt}
        f = get("occurrence/search", p).get("facets") or []
        counts = f[0]["counts"] if f else []
        for c in counts:
            out[int(c["name"])] = c["count"]
        if len(counts) < step or off > 50000:
            return out
        off += step


def main():
    mo = dataset_key("Mushroom Observer", "mushroom observer")
    dk = dataset_key("Danish Mycological Society fungal records", "danish") or dataset_key("Svampeatlas", "svamp")
    labels = {l.strip() for l in open("app/src/main/assets/labels.txt") if l.strip()}
    rows = [r for r in csv.DictReader(open("app/src/main/assets/species.tsv", encoding="utf-8"), delimiter="\t") if r["id"] in labels]
    app = {r["taxon"].strip().lower() for r in rows} | {r["id"].replace("_", " ") for r in rows}
    # Eş adlar: uygulamadaki türlerin GBIF kabul edilen tür anahtarları (ör. Lepista nuda = Collybia nuda)
    from concurrent.futures import ThreadPoolExecutor

    def key_of(name):
        m = get("species/match", {"name": name, "kingdom": "Fungi"})
        return m.get("speciesKey") or m.get("acceptedUsageKey") or m.get("usageKey")
    with ThreadPoolExecutor(8) as ex:
        app_keys = set(ex.map(key_of, [r["taxon"] for r in rows] + [r["id"].replace("_", " ") for r in rows])) - {None}
    print("uygulamadaki türlerin GBIF anahtarı:", len(app_keys), flush=True)
    out = []
    for cname in CLASSES:
        ck = get("species/match", {"name": cname, "rank": "CLASS", "kingdom": "Fungi"})["usageKey"]
        base = dict(classKey=ck, mediaType="StillImage", continent="EUROPE")
        eu = facet(**base)
        lic = {L: facet(**base, license=L) for L in ("CC0_1_0", "CC_BY_4_0", "CC_BY_NC_4_0")}
        src = {"inat": facet(**base, datasetKey=INAT), "mo": facet(**base, datasetKey=mo) if mo else {},
               "dk": facet(**base, datasetKey=dk) if dk else {}}
        tr = facet(classKey=ck, country="TR")
        keys = [k for k, n in eu.items() if n >= 100]
        print(cname, "Avrupa'da 100+ fotoğraflı tür:", len(keys), "| TR kayıtlı tür:", len(tr), flush=True)
        for k in keys:
            s = get(f"species/{k}")
            name = s.get("canonicalName") or s.get("species") or ""
            if s.get("rank") != "SPECIES" or name.lower() in app or k in app_keys:
                continue
            if s.get("order") in SKIP_ORDERS or s.get("family") in SKIP_FAMILIES:
                continue
            out.append({
                "taxon": name, "gbif_key": k, "class": cname, "order": s.get("order", ""), "family": s.get("family", ""),
                "genus": s.get("genus", ""), "avrupa_foto": eu[k],
                "ticari_uygun": lic["CC0_1_0"].get(k, 0) + lic["CC_BY_4_0"].get(k, 0), "nc": lic["CC_BY_NC_4_0"].get(k, 0),
                "inat": src["inat"].get(k, 0), "mo": src["mo"].get(k, 0), "dk": src["dk"].get(k, 0), "tr": tr.get(k, 0),
            })
    out.sort(key=lambda r: (-(r["tr"] > 0), -r["avrupa_foto"]))
    with open("training/aday_v2.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
        w.writeheader()
        w.writerows(out)
    print("aday:", len(out), "| TR kaydı olan:", sum(r["tr"] > 0 for r in out))


if __name__ == "__main__":
    sys.exit(main())
