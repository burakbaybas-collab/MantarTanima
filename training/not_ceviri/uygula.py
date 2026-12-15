"""training/not_ceviri/<dil>_*.tsv (k<TAB>çeviri) dosyalarındaki not çevirilerini
app/src/main/assets/i18n/<dil>/species.tsv 'note' sütununa yazar. Kaynak: kaynak.tsv (k, en).
Çevirisi olmayan notlar İngilizce kalır."""
import csv, glob, os
D = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(D, "../../app/src/main/assets/i18n")
src = {r[0]: r[1] for r in csv.reader(open(f"{D}/kaynak.tsv", encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)}
for lang in ["ja", "pt", "cs", "ko", "nl", "sv", "fi", "hu", "ro", "bg", "el", "az", "ka", "uz", "kk", "ky", "tk"]:
    tr = {}
    for f in sorted(glob.glob(f"{D}/{lang}_*.tsv")):
        for line in open(f, encoding="utf-8"):
            k, _, t = line.rstrip("\n").partition("\t")
            if k in src and t.strip(): tr[src[k]] = t.strip()
    if not tr: continue
    p = f"{A}/{lang}/species.tsv"
    rows = [l.rstrip("\n").split("\t") for l in open(p, encoding="utf-8")]
    ni = rows[0].index("note"); n = 0
    en_rows = {r[0]: r for r in ([l.rstrip("\n").split("\t") for l in open(f"{A}/en/species.tsv", encoding="utf-8")][1:])}
    for r in rows[1:]:
        e = en_rows.get(r[0]); src_note = e[ni] if e and len(e) > ni else ""
        if src_note in tr and len(r) > ni: r[ni] = tr[src_note]; n += 1
    open(p, "w", encoding="utf-8").write("".join("\t".join(r) + "\n" for r in rows))
    print(lang, "çeviri", len(tr), "kart", n)
