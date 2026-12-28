"""17 dilde İngilizce kalan tür metinlerini (tanım, habitat, not) çeviri birimlerine ayırır.
Birim: alanın tamamı (bağlam korunur). Çeviriden önce makine çevirisinin yanlış anladığı terimler
açık İngilizceye çevrilir (stem -> stalk, gills -> lamellae, volva -> ...).
Çıktı: training/ceviri/kaynak.json {"s": [birimler], "orj": [özgün metin], "guvenlik": [not birimleri], "latin": [cins adları]}"""
import json, re
A = "app/src/main/assets"
L17 = ["ja", "pt", "cs", "ko", "nl", "sv", "fi", "hu", "ro", "bg", "el", "az", "ka", "uz", "kk", "ky", "tk"]
FIELDS = (1, 4, 6)
ON = [  # (desen, yerine) — sözcük sınırıyla, sıra önemli
    (r"\bvolvas?\b", "volva (sac-like cup at the stalk base)"),
    (r"\bstems\b", "stalks"), (r"\bstem\b", "stalk"),
    (r"\bgills\b", "lamellae"), (r"\bgill\b", "lamella"),
    (r"\bbroadleaf\b", "deciduous"), (r"\bconifer\b", "coniferous"),
    (r"\bclub\b", "club-shaped fruit body"), (r"\bclubs\b", "club-shaped fruit bodies"),
    (r"\bstriate\b", "striped"),
]
def duzenle(t):
    for a, b in ON:
        t = re.sub(a, lambda m: b[0].upper() + b[1:] if m.group(0)[0].isupper() else b, t)
    return t
def rows(lang):
    return [l.rstrip("\n").split("\t") for l in open(f"{A}/i18n/{lang}/species.tsv", encoding="utf-8")]
en = {r[0]: r for r in rows("en")}
s, orj, idx, guv = [], [], {}, set()
for lang in L17:
    for r in rows(lang)[1:]:
        e = en.get(r[0])
        if not e: continue
        for i in FIELDS:
            x = r[i].strip()
            if x and r[i] == e[i]:
                if x not in idx:
                    idx[x] = len(s); orj.append(x); s.append(duzenle(x))
                if i == 6: guv.add(idx[x])
cins = sorted({l.split("\t")[1].split()[0] for l in open(f"{A}/species.tsv", encoding="utf-8").readlines()[1:] if l.split("\t")[1].strip()})
json.dump({"s": s, "orj": orj, "guvenlik": sorted(guv), "latin": cins}, open("training/ceviri/kaynak.json", "w", encoding="utf-8"), ensure_ascii=False)
print(len(s), "birim,", sum(map(len, s)), "karakter;", len(guv), "not birimi;", len(cins), "cins")
