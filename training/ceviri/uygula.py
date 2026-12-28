"""Çevirileri i18n/<dil>/species.tsv'ye yerleştirir (17 dilde İngilizce kalan tanım, habitat, not alanları).
Kullanım: python training/ceviri/uygula.py <ceviri_<dil>_<parça>.json klasörü>
- Makine çevirisi (MADLAD-400-3B, denetimden geçenler): pt cs nl sv fi hu ro bg el ja ko
  Şablonlu tanımlar ("Colour: … Key features: …") makine çevirisinde bozulduğu için İngilizce kalır.
  Latin dışı yazılı dillerde içinde İngilizce sözcük kalan çeviriler atılır; yaygın terim hataları düzeltilir.
- Azerbaycanca: Türkçe metin (makine çevirisi güvenilmez çıktı, Türkçe anlaşılır)
- Özbekçe, Kazakça, Kırgızca, Türkmence: Rusça metin (makine çevirisi güvenilmez çıktı)
- Gürcüce: İngilizce kalır"""
import glob, json, os, re, sys
A = "app/src/main/assets"
D = sys.argv[1]
K = json.load(open("training/ceviri/kaynak.json", encoding="utf-8"))
ORJ, CINS = K["orj"], set(K["latin"])
KARA = set(json.load(open("training/ceviri/kara_liste.json"))) if os.path.exists("training/ceviri/kara_liste.json") else set()
MT = ["pt", "cs", "nl", "sv", "fi", "hu", "ro", "bg", "el", "ja", "ko"]
YEDEK = {"az": "tr", "uz": "ru", "kk": "ru", "ky": "ru", "tk": "ru"}
DUZ = {  # makine çevirisinin sık terim hataları
    "ja": [("帽子", "傘"), ("ラメラ", "ひだ")],
    "ko": [("모자", "갓"), ("라멜라", "주름살")],
    "el": [("καπάκι", "καπέλο"), ("καπάκια", "καπέλα")],
}
def oku(p): return [l.rstrip("\n").split("\t") for l in open(p, encoding="utf-8")]
def yaz(p, rows): open(p, "w", encoding="utf-8").write("\n".join("\t".join(r) for r in rows) + "\n")
en = {r[0]: r for r in oku(f"{A}/i18n/en/species.tsv")}
ru = {r[0]: r for r in oku(f"{A}/i18n/ru/species.tsv")}
trr = {r[0]: [r[0], r[4], r[5], r[6], r[7], r[8], r[9]] for r in oku(f"{A}/species.tsv")}  # tr: ana dosya sütunları
KAYNAK = {"ru": ru, "tr": trr}
for lang in MT + list(YEDEK):
    p = f"{A}/i18n/{lang}/species.tsv"
    rows = oku(p)
    tmap = None
    if lang in MT:
        t = {}
        for f in sorted(glob.glob(f"{D}/ceviri_{lang}_*.json")): t.update(json.load(open(f, encoding="utf-8"))["t"])
        if not t: print(lang, "çeviri yok, atlandı"); continue
        tmap = {}
        for i, v in t.items():
            i = int(i)
            if f"{lang}:{i}" in KARA or f"*:{i}" in KARA or "Colour:" in ORJ[i]: continue
            if lang in ("ja", "ko", "bg", "el") and any(w not in CINS for w in re.findall(r"[A-Za-z]{4,}", v)): continue
            for a, b in DUZ.get(lang, []): v = v.replace(a, b)
            tmap[ORJ[i]] = v
    n = 0
    for r in rows[1:]:
        e = en.get(r[0])
        if not e: continue
        for i in (1, 4, 6):
            if not (r[i].strip() and r[i] == e[i]): continue
            if tmap is not None:
                if r[i].strip() in tmap: r[i] = tmap[r[i].strip()]; n += 1
            else:
                q = KAYNAK[YEDEK[lang]].get(r[0])
                if q and q[i].strip() and q[i] != e[i]: r[i] = q[i]; n += 1
    yaz(p, rows)
    print(lang, n, "alan güncellendi")
