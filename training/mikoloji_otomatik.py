"""Ayrıntılı kartı henüz yazılmamış türler için tür tablosundan derlenen özet kart (durum: 'ozet').
Yalnızca güvenilir alanlar doldurulur: genel görünüm, yetişme yeri, dönem, spor izi, yaşam şekli (cins listesinden),
zehirlenme türü (details.tsv) ve not. Lamel, sap, halka gibi alanlar ayrıntılı kart yazılınca eklenir."""
import csv
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "app/src/main/assets")

EKTO = set("""amanita russula lactarius lactifluus cortinarius thaxterogaster phlegmacium calonarius aureonarius cystinarius inocybe
inosperma pseudosperma hebeloma tricholoma hygrophorus laccaria suillus leccinum leccinellum boletus butyriboletus caloboletus neoboletus
imleria xerocomus xerocomellus hortiboletus aureoboletus tylopilus retiboletus sutorius gyroporus gyrodon paxillus gomphidius chroogomphus
cantharellus craterellus hydnum hydnellum phellodon sarcodon boletopsis albatrellus thelephora sebacina clavulina gomphus turbinellus
rhizopogon scleroderma pisolithus astraeus tuber elaphomyces geopora humaria tarzetta hydnangium porphyrellus strobilomyces phylloporus
lanmaoa cyanoboletus pulveroboletus austroboletus hemileccinum rubroboletus suillellus xanthoconium coltricia leucocortinarius
hymenogaster melanogaster choiromyces genea hydnotrya balsamia sarcosphaera""".split())
MIKSO = set("fuligo trichia arcyria stemonitis stemonitopsis lycogala metatrichia hemitrichia physarum didymium badhamia brefeldia comatricha craterium ceratiomyxa leocarpus reticularia tubifera dictydiaethalium".split())


def yasam(sid, habitat):
    g = sid.split("_")[0]
    h = habitat.lower()
    if g in MIKSO:
        return "Cıvık mantar (miksomiset); gerçek mantar değildir"
    if g in EKTO:
        return "Ektomikorizal (ağaç kökleriyle ortak yaşar)"
    if any(k in h for k in ("mantar", "polipor")) and ("üzerinde" in h or "parazit" in h):
        return "Başka mantarlar üzerinde parazit"
    if any(k in h for k in ("böcek", "larva", "pupa")):
        return "Böcek paraziti"
    if any(k in h for k in ("gübre", "dışkı")):
        return "Saprotrof (gübre)"
    if "canlı" in h:
        return "Parazit ya da saprotrof (canlı ve ölü odun)"
    if any(k in h for k in ("odun", "kütük", "dal", "gövde", "kabuk", "ağaç")):
        return "Saprotrof (odun çürükçüsü)"
    if "liken" in h or "yosun" in h:
        return "Saprotrof ya da yosun/liken ile ilişkili"
    return "Saprotrof (toprak ve döküntü)"


def ekle(K):
    with open(f"{A}/species.tsv", encoding="utf-8") as f:
        sp = {r["id"]: r for r in csv.DictReader(f, delimiter="\t")}
    with open(f"{A}/labels.txt", encoding="utf-8") as f:
        labels = [l.strip() for l in f if l.strip()]
    ek = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kart_ek_turler.txt")
    if os.path.exists(ek):
        labels += [l.strip() for l in open(ek, encoding="utf-8") if l.strip() and l.strip() not in set(labels)]
    with open(f"{A}/gizli_turler.txt", encoding="utf-8") as f:
        gizli = {l.strip() for l in f if l.strip()}
    with open(f"{A}/details.tsv", encoding="utf-8") as f:
        sendrom = {r["id"]: r["syndrome"] for r in csv.DictReader(f, delimiter="\t")}
    with open(f"{A}/syndromes.tsv", encoding="utf-8") as f:
        sbaslik = {r["key"]: r["title"] for r in csv.DictReader(f, delimiter="\t")}
    n = 0
    for sid in labels:
        if sid in K or sid in gizli or sid not in sp:
            continue
        r = sp[sid]
        spor = r["spore_print"].strip()
        kw = {
            "genel": r["description"].strip(),
            "spores": ("Spor izi: " + spor[0].lower() + spor[1:] + ".") if spor and spor != "—" and not spor.startswith("Spor izi") else spor.replace("—", ""),
            "lifestyle": yasam(sid, r["habitat"]),
            "hosts": r["habitat"].strip(),
            "phenology": r["season"].strip(),
            "toxins": sbaslik.get(sendrom.get(sid, ""), ""),
            "tox_note": r["note"].strip(),
            "_durum": "ozet",
        }
        K[sid] = {k: v for k, v in kw.items() if v}
        n += 1
    return n
