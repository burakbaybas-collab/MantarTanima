"""Çevirileri i18n/<dil>/species.tsv'ye yerleştirir.
Kullanım: python training/ceviri/uygula.py <ceviri_json_klasörü>
- 15 dil: ceviri_<dil>_<parça>.json (MADLAD-400-3B)'daki çeviri (denetimi geçenler); geçmeyen ya da kara listedeki birimler İngilizce kalır
- ky, tk: bu diller için iyi açık model yok; İngilizce yerine Rusça metin gösterilir"""
import json, os, sys
A = "app/src/main/assets/i18n"
D = sys.argv[1]
K = json.load(open("training/ceviri/kaynak.json", encoding="utf-8"))
ORJ = K["orj"]
KARA = set(json.load(open("training/ceviri/kara_liste.json"))) if os.path.exists("training/ceviri/kara_liste.json") else set()
def oku(lang):
    return [l.rstrip("\n").split("\t") for l in open(f"{A}/{lang}/species.tsv", encoding="utf-8")]
def yaz(lang, rows):
    open(f"{A}/{lang}/species.tsv", "w", encoding="utf-8").write("\n".join("\t".join(r) for r in rows) + "\n")
en = {r[0]: r for r in oku("en")}
ru = {r[0]: r for r in oku("ru")}
for lang in ["ja", "pt", "cs", "ko", "nl", "sv", "fi", "hu", "ro", "bg", "el", "az", "ka", "uz", "kk", "ky", "tk"]:
    rows = oku(lang)
    if lang in ("ky", "tk"):
        tmap = None
    else:
        import glob
        fs = sorted(glob.glob(f"{D}/ceviri_{lang}_*.json"))
        if not fs: print(lang, "çeviri yok, atlandı"); continue
        t = {}
        for f in fs: t.update(json.load(open(f, encoding="utf-8"))["t"])
        kara = {int(x.split(":")[1]) for x in KARA if x.split(":")[0] in (lang, "*")}
        tmap = {ORJ[int(i)]: v for i, v in t.items() if int(i) not in kara}
    n = 0
    for r in rows[1:]:
        e = en.get(r[0])
        if not e: continue
        for i in (1, 4, 6):
            if r[i].strip() and r[i] == e[i]:
                if tmap is None:
                    q = ru.get(r[0])
                    if q and q[i].strip() and q[i] != e[i]: r[i] = q[i]; n += 1
                elif r[i].strip() in tmap:
                    r[i] = tmap[r[i].strip()]; n += 1
    yaz(lang, rows)
    print(lang, n, "alan güncellendi")
