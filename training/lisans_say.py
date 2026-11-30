"""Bir paketteki _kaynaklar*.csv dosyalarından tür başına lisans sayımı (json)."""
import csv, glob, json, os, sys, collections
root, out = sys.argv[1], sys.argv[2]
res = {}
for f in glob.glob(os.path.join(root, "**", "_kaynaklar*.csv"), recursive=True):
    parts = f.split(os.sep)
    sp = parts[-2]; kind = "gbif" if "data_gbif" in parts else "inat"
    c = collections.Counter()
    try:
        with open(f, encoding="utf-8") as fh:
            rd = csv.reader(fh); hdr = next(rd, [])
            li = next((i for i, h in enumerate(hdr) if "lic" in h.lower()), None)
            for r in rd:
                if li is not None and len(r) > li:
                    c[r[li].strip()] += 1
    except Exception as e:  # noqa
        print("hata", f, e)
    res.setdefault(kind, {}).setdefault(sp, collections.Counter()).update(c)
json.dump(res, open(out, "w"))
print(out, {k: len(v) for k, v in res.items()})
