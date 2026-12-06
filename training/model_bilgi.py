"""Uygulamanın Hakkında sayfası için tür ve fotoğraf sayısını yazar (assets/model_bilgi.tsv).

pc-model.yml her yeni modelden sonra çalıştırır: tür sayısı labels.txt'den, fotoğraf sayısı
eğitim raporundaki "Toplam fotoğraf" satırından alınır. Raporda satır yoksa eski değer korunur.
"""
import re
import sys

A = "app/src/main/assets"
rapor = sys.argv[1] if len(sys.argv) > 1 else "training/rapor_fungi.md"
tur = sum(1 for l in open(f"{A}/labels.txt", encoding="utf-8") if l.strip())
foto = None
try:
    m = re.search(r"Toplam fotoğraf \(eğitim \+ doğrulama\): (\d+)", open(rapor, encoding="utf-8").read())
    foto = int(m.group(1)) if m else None
except FileNotFoundError:
    pass
if foto is None:
    try:
        eski = dict(l.rstrip("\n").split("\t") for l in open(f"{A}/model_bilgi.tsv", encoding="utf-8") if "\t" in l)
        foto = int(eski.get("foto", 0))
    except FileNotFoundError:
        foto = 0
with open(f"{A}/model_bilgi.tsv", "w", encoding="utf-8") as f:
    f.write(f"tur\t{tur}\nfoto\t{foto}\n")
print(f"model_bilgi.tsv: {tur} tür, {foto} fotoğraf")
