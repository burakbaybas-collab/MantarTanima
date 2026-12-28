"""İngilizce kalmış şablonlu tanımları (e11 kodlarından) 11 ek dilde kurallı olarak üretir."""
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, "training")
from e11_sozluk import BICIM, RENK, OZ
import sablon_ek as SE
A = "app/src/main/assets/i18n"
B = {v[1]: k for k, v in BICIM.items()}; R = {v[1]: k for k, v in RENK.items()}; O = {v[1]: k for k, v in OZ.items()}
def coz(t):
    m = re.match(r"^(?:(?!Colour)(.*?)\. )?(?:Colour: ([^.]*)\.)?\s*(?:Key features: (.*)\.)?$", t.strip())
    if not m or (m.group(1) is not None and m.group(1) not in B): return None
    rk = [R.get(x.strip()) for x in m.group(2).split(",")] if m.group(2) else []
    oz, rest = [], m.group(3) or ""
    for en, k in sorted(O.items(), key=lambda x: -len(x[0])):
        if en in rest: oz.append((rest.index(en), k)); rest = rest.replace(en, "")
    if None in rk or rest.replace(",", "").strip(): return None
    return (B[m.group(1)] if m.group(1) else None), rk, [k for _, k in sorted(oz)]
en = {l.split("\t")[0]: l.rstrip("\n").split("\t") for l in open(f"{A}/en/species.tsv", encoding="utf-8")}
for lang in SE.DILLER:
    p = f"{A}/{lang}/species.tsv"; rows = [l.rstrip("\n").split("\t") for l in open(p, encoding="utf-8")]
    n = bad = 0
    for r in rows[1:]:
        e = en.get(r[0])
        if e and r[1] == e[1] and "Colour:" in r[1]:
            c = coz(r[1])
            if c: r[1] = SE.tanim(lang, *c); n += 1
            else: bad += 1
    open(p, "w", encoding="utf-8").write("\n".join("\t".join(r) for r in rows) + "\n")
    print(lang, n, "şablon tanım", "(çözülemeyen", bad, ")")
