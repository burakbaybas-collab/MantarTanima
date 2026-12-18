"""yeni_kayit_*.py partilerindeki tür kayıtlarını uygulama dosyalarına yazar (species.tsv, i18n/*/species.tsv,
details.tsv (zehirliler için), taxonomy.tsv). Tekrar çalıştırılabilir: aynı kimlikli eski satırlar önce silinir."""
import glob, importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from yeni_kayit_sozluk import LANGS, YENEBILIRLIK, MEVSIM, YER, SPOR

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "app/src/main/assets")
SINIF = {"Agaricales": ("Basidiomycota", "Agaricomycetes"), "Boletales": ("Basidiomycota", "Agaricomycetes"),
         "Russulales": ("Basidiomycota", "Agaricomycetes"), "Polyporales": ("Basidiomycota", "Agaricomycetes"),
         "Cantharellales": ("Basidiomycota", "Agaricomycetes"), "Hymenochaetales": ("Basidiomycota", "Agaricomycetes"),
         "Auriculariales": ("Basidiomycota", "Agaricomycetes"), "Gomphales": ("Basidiomycota", "Agaricomycetes"),
         "Phallales": ("Basidiomycota", "Agaricomycetes"), "Geastrales": ("Basidiomycota", "Agaricomycetes"),
         "Thelephorales": ("Basidiomycota", "Agaricomycetes"), "Sebacinales": ("Basidiomycota", "Agaricomycetes"),
         "Atheliales": ("Basidiomycota", "Agaricomycetes"), "Trechisporales": ("Basidiomycota", "Agaricomycetes"),
         "Corticiales": ("Basidiomycota", "Agaricomycetes"), "Gloeophyllales": ("Basidiomycota", "Agaricomycetes"),
         "Hysterangiales": ("Basidiomycota", "Agaricomycetes"), "Amylocorticiales": ("Basidiomycota", "Agaricomycetes"),
         "Dacrymycetales": ("Basidiomycota", "Dacrymycetes"), "Tremellales": ("Basidiomycota", "Tremellomycetes"),
         "Pezizales": ("Ascomycota", "Pezizomycetes"), "Helotiales": ("Ascomycota", "Leotiomycetes"),
         "Rhytismatales": ("Ascomycota", "Leotiomycetes"), "Leotiales": ("Ascomycota", "Leotiomycetes"), "Cyttariales": ("Ascomycota", "Leotiomycetes"),
         "Chaetomellales": ("Ascomycota", "Leotiomycetes"), "Filobasidiales": ("Basidiomycota", "Tremellomycetes"), "Xylariales": ("Ascomycota", "Sordariomycetes"),
         "Hypocreales": ("Ascomycota", "Sordariomycetes"), "Diaporthales": ("Ascomycota", "Sordariomycetes"),
         "Calosphaeriales": ("Ascomycota", "Sordariomycetes"), "Coronophorales": ("Ascomycota", "Sordariomycetes"),
         "Boliniales": ("Ascomycota", "Sordariomycetes"), "Geoglossales": ("Ascomycota", "Geoglossomycetes"),
         "Pleosporales": ("Ascomycota", "Dothideomycetes"), "Lecanorales": ("Ascomycota", "Lecanoromycetes")}


EOL = {}


def tsv(path):
    with open(path, encoding="utf-8", newline="") as f:
        txt = f.read()
    EOL[path] = "\r\n" if "\r\n" in txt else "\n"
    return [l.split("\t") for l in txt.replace("\r\n", "\n").split("\n") if l.strip()]


def yaz(path, rows):
    eol = EOL.get(path, "\n")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(eol.join("\t".join(r) for r in rows) + eol)


def topla():
    out = []
    desen = sys.argv[1] if len(sys.argv) > 1 else "[0-9]*"  # ör. "13": yalnız o partiyi yaz (eski satırlara dokunma)
    for p in sorted(glob.glob(os.path.join(ROOT, f"training/yeni_kayit_{desen}.py"))):
        m = importlib.import_module(os.path.basename(p)[:-3])
        m.T.clear()
        m.ekle_hepsi()
        out += m.T
    ids = [k["id"] for k in out]
    assert len(ids) == len(set(ids)), "yinelenen kimlik"
    return out


def main():
    K = topla()
    ids = {k["id"] for k in K}
    for k in K:
        assert len(k["d"]) == 10 and (k["n"] is None or len(k["n"]) == 10), k["id"]
        assert k["y"] in YENEBILIRLIK and k["m"] in MEVSIM and k["s"] in SPOR and all(y in YER for y in k["yer"]), k["id"]
        if k["y"] in "PD":
            assert k["sendrom"], k["id"] + " sendrom yok"
    sp = tsv(f"{A}/species.tsv")
    head, body = sp[0], [r for r in sp[1:] if r[0] not in ids]
    taxon = {r[0]: r[1] for r in tsv(f"{A}/species.tsv")[1:]}
    for k in K:
        tax = k["id"].replace("_", " ").capitalize()
        yer = ", ".join(YER[y][0] for y in k["yer"])
        body.append([k["id"], tax, k["ad"], YENEBILIRLIK[k["y"]], k["d"][0], k["b"], MEVSIM[k["m"]][0], yer, SPOR[k["s"]][0],
                     k["n"][0] if k["n"] else "", ""])
    yaz(f"{A}/species.tsv", [head] + body)
    order = [r[0] for r in body]
    for i, lang in enumerate(LANGS, start=1):
        rows = tsv(f"{A}/i18n/{lang}/species.tsv")
        h, old = rows[0], {r[0]: r for r in rows[1:] if r[0] not in ids}
        for k in K:
            yer = ", ".join(YER[y][i] for y in k["yer"])
            old[k["id"]] = [k["id"], k["d"][i], k["b"], MEVSIM[k["m"]][i], yer, SPOR[k["s"]][i], k["n"][i] if k["n"] else ""]
        missing = [o for o in order if o not in old]
        assert not missing, (lang, missing[:5])
        yaz(f"{A}/i18n/{lang}/species.tsv", [h] + [old[o] for o in order])
    det = tsv(f"{A}/details.tsv")
    dh, dbody = det[0], [r for r in det[1:] if r[0] not in ids]
    for k in K:
        if k["y"] in "PD":
            dbody.append([k["id"], k["d"][0], "", "", "Asla tadına bakmayın" if k["y"] == "D" else "", "", k["sendrom"]])
    yaz(f"{A}/details.tsv", [dh] + dbody)
    tx = tsv(f"{A}/taxonomy.tsv")
    th, tbody = tx[0], [r for r in tx[1:] if r[0] not in ids]
    for k in K:
        if k["takim"] in SINIF and k["familya"]:
            ph, cl = SINIF[k["takim"]]
            tbody.append([k["id"], "Fungi", ph, cl, k["takim"], k["familya"]])
    yaz(f"{A}/taxonomy.tsv", [th] + tbody)
    print(f"{len(K)} yeni tür kaydı yazıldı")


if __name__ == "__main__":
    main()
