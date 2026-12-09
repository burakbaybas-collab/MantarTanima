"""Kaynak kapsam matrisi: kullanıcının verdiği kaynakların (metne çevrilmiş PDF'ler) hangi türleri kapsadığını çıkarır.
Kullanım: python training/kaynak_kapsam.py <metin_klasoru>
Çıktı: training/kaynak/kapsam.tsv (id, durum, yenebilirlik, kaynaklar), training/kaynak/kapsamsiz.txt
Ad eşleştirme: tam ikili ad, kısaltılmış cins (ör. "B. edulis" önceki cinse göre), eş anlamlılar (name_map)."""
import csv, glob, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from fetch_fungitastic import name_map

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "app/src/main/assets")
# dosya adındaki parça -> kısa kaynak adı (training/kaynak/KAYNAKLAR.md ile aynı)
KAYNAK = [
    ("FTE-", "FTE"), ("FunDive", "FTE"), ("Wheels", "FTE-çark"), ("OestZPilz", "Klofac2018"), ("giftpilze", "DGfM-zehirli"),
    ("positivliste", "DGfM-yenir"), ("uneinheitl", "DGfM-tartışmalı"), ("risiko_pilze", "BfR2005"), ("jestivosti", "Liu2021"),
    ("graeme", "Graeme2014"), ("KELIMELER", "Terzi2021"), ("Edible_and_Poisonous", "Hall2003"), ("Harris", "Harris2014"),
    ("Jordan", "Jordan2015"), ("Peterson", "McKnight1987"), ("T_rkiye", "OGM2023"), ("Ohio", "Ohio"), ("MushroomGuide", "Missouri"),
    ("Field-Manual", "Mekong2014"), ("Book1", "Book1"), ("CREAM", "CREAM"), ("Healing", "HealingMushrooms"),
    ("identification-starting", "Leacock"), ("cu31924000588156", "Cornell-eski"), ("Deter-Genre", "Cins-tablosu"), ("Sesli_Denchev", "Sesli2005"), ("web_pnw", "PNW-Key"), ("web_mykoweb", "MykoWeb"), ("web_mycokey", "MycoKey"),
]


def kisa(fn):
    for k, v in KAYNAK:
        if k in fn:
            return v
    return os.path.basename(fn)


def main(klasor):
    sp = list(csv.DictReader(open(f"{A}/species.tsv", encoding="utf-8"), delimiter="\t"))
    ids = {r["id"] for r in sp}
    nm = name_map(sp)
    for r in sp:
        nm.setdefault(r["id"].replace("_", " "), r["id"])
    for r in csv.DictReader(open(os.path.join(ROOT, "training/esanlam.tsv"), encoding="utf-8"), delimiter="\t") if os.path.exists(
            os.path.join(ROOT, "training/esanlam.tsv")) else []:
        pass
    kap = {i: set() for i in ids}
    for fn in sorted(glob.glob(os.path.join(klasor, "*.txt"))):
        src = kisa(fn)
        t = re.sub(r"\s+", " ", open(fn, encoding="utf-8", errors="ignore").read())
        cins = None
        for m in re.finditer(r"\b([A-Z][a-z]{2,})\.? ([a-z][a-z\-]{2,})\b|\b([A-Z])\. ?([a-z][a-z\-]{2,})\b", t):
            if m[1]:
                cins = m[1]
                ad = f"{m[1]} {m[2]}"
            else:
                if not cins or cins[0] != m[3]:
                    continue
                ad = f"{cins} {m[4]}"
            s = nm.get(ad.lower())
            if not s:
                i = ad.lower().replace(" ", "_")
                s = i if i in ids else None
            if s:
                kap[s].add(src)
    lab = {l.strip() for l in open(f"{A}/labels.txt") if l.strip()}
    gizli = {l.strip() for l in open(f"{A}/gizli_turler.txt") if l.strip()}
    e11 = {l.strip() for l in open(os.path.join(ROOT, "training/e11_ids.txt")) if l.strip()}
    os.makedirs(os.path.join(ROOT, "training/kaynak"), exist_ok=True)
    ed = {r["id"]: r["edibility"] for r in sp}
    with open(os.path.join(ROOT, "training/kaynak/kapsam.tsv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["id", "durum", "yenebilirlik", "kaynak_sayisi", "kaynaklar"])
        for s in sorted(ids):
            durum = "gizli" if s in gizli else ("model" if s in lab else ("E-11" if s in e11 else "kayit"))
            w.writerow([s, durum, ed[s], len(kap[s]), ",".join(sorted(kap[s]))])
    return kap, lab, gizli, e11, ed


if __name__ == "__main__":
    kap, lab, gizli, e11, ed = main(sys.argv[1])
    from collections import Counter
    for grup, ss in (("model", lab - gizli), ("E-11", e11)):
        yok = [s for s in ss if not kap[s]]
        print(grup, len(ss), "| kaynaksız:", len(yok), "| zehirli/yenir kaynaksız:",
              sum(ed[s] in ("POISONOUS", "DEADLY", "EDIBLE", "EDIBLE_WITH_CAUTION") for s in yok))
    c = Counter(x for s in lab for x in kap[s])
    print(c.most_common())
