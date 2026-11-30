import json, glob, os, collections, re
labels = [l.strip() for l in open("app/src/main/assets/labels.txt") if l.strip()]
new = [l.strip() for l in open("training/yeni_ids_5.txt") if l.strip()]
want = set(labels) | set(new)
order = [l.strip() for l in open("sira.txt") if l.strip()]  # paket adları yükleme sırasına göre
inat = {}; gbif = collections.defaultdict(collections.Counter)
for name in order:
    f = f"parcalar/{name}.json"
    if not os.path.exists(f):
        continue
    d = json.load(open(f))
    for sp, c in d.get("inat", {}).items():
        inat[sp] = collections.Counter(c)  # sonraki yama türün klasörünü değiştirir
    for sp, c in d.get("gbif", {}).items():
        gbif[sp].update(c)

def ticari(lic):
    l = lic.lower().replace("_", "-")
    if "nc" in re.split(r"[-/ ]", l) or "-nc" in l or "by-nc" in l:
        return False
    return any(k in l for k in ("cc0", "zero", "cc-by", "licenses/by", "cc by", "pd"))

tot = collections.Counter(); per = {}
lic_all = collections.Counter()
for sp in sorted(want):
    ok = no = 0
    for src in (inat.get(sp, {}), gbif.get(sp, {})):
        for lic, n in src.items():
            lic_all[lic] += n
            if ticari(lic): ok += n
            else: no += n
    per[sp] = (ok, no)
    tot["ok"] += ok; tot["no"] += no
lines = ["# Eğitim verisi lisans sayımı (iNaturalist + GBIF; FungiTastic hariç)", "",
         f"Türler: {len(want)}  ·  ticari kullanıma uygun foto: {tot['ok']}  ·  ticari olmayan (NC): {tot['no']}", "",
         "## Lisans dağılımı", ""]
lines += [f"- {k or '(boş)'}: {v}" for k, v in lic_all.most_common()]
for th in (50, 100, 200, 300):
    lines.append(f"\nEn az {th} ticari foto olan tür: {sum(1 for v in per.values() if v[0] >= th)}")
lines += ["", "## Tür bazında (ticari, NC)", ""] + [f"{s}\t{v[0]}\t{v[1]}" for s, v in sorted(per.items(), key=lambda kv: kv[1][0])]
open("training/lisans_sayim.md", "w").write("\n".join(lines) + "\n")
print("\n".join(lines[:30]))
