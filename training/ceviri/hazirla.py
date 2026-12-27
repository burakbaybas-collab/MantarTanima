"""17 dilde İngilizce kalan tür metinlerini (tanım, habitat, not) benzersiz cümlelere ayırır.
Çıktı: training/ceviri/kaynak.json  {"s": [cümleler], "guvenlik": [not cümlelerinin sırası]}"""
import json, re, os
A = "app/src/main/assets/i18n"
L17 = ["ja", "pt", "cs", "ko", "nl", "sv", "fi", "hu", "ro", "bg", "el", "az", "ka", "uz", "kk", "ky", "tk"]
FIELDS = {1: "description", 4: "habitat", 6: "note"}
def rows(lang):
    return [l.rstrip("\n").split("\t") for l in open(f"{A}/{lang}/species.tsv", encoding="utf-8")]
def bol(t):
    return [s for s in re.split(r"(?<=[.!?;])\s+", t.strip()) if s]
en = {r[0]: r for r in rows("en")}
s, idx, guv = [], {}, set()
for lang in L17:
    for r in rows(lang)[1:]:
        e = en.get(r[0])
        if not e: continue
        for i in FIELDS:
            if r[i].strip() and r[i] == e[i]:
                for x in bol(r[i]):
                    if x not in idx: idx[x] = len(s); s.append(x)
                    if i == 6: guv.add(idx[x])
json.dump({"s": s, "guvenlik": sorted(guv)}, open("training/ceviri/kaynak.json", "w", encoding="utf-8"), ensure_ascii=False)
print(len(s), "cümle,", sum(map(len, s)), "karakter;", len(guv), "not cümlesi")
