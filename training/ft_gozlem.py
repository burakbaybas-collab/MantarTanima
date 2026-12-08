"""FungiTastic fotoğraf -> gözlem eşlemesi ve sızıntı tahmini.

Eğitimde FungiTastic fotoğrafları gözleme göre gruplanmıyordu: aynı mantarın bir fotoğrafı eğitimde,
diğeri doğrulamada olabiliyordu. Bu betik metadata.zip'ten (görüntüsüz) bizim türlerimizin
dosya adı -> observationID eşlemesini çıkarır; train_fungi.py bölmede bunu kullanır.

Ayrıca fetch_fungitastic.py ile aynı seçimi (tohum 42, tür başına 1000) yeniden kurup tür başına
"birden çok fotoğraflı gözleme düşen fotoğraf oranı"nı hesaplar: eski bölmede sızıntı riskinin ölçüsü.

Çıktı: training/ft_gozlem.csv.gz (dosya,gozlem) ve ft_sizinti.csv (tur,ft_foto,ft_gozlem,coklu_oran)
"""
import csv, gzip, io, os, random, sys, zipfile
from collections import defaultdict
sys.path.insert(0, "training")
from fetch_fungitastic import ROOT, fetch, name_map

PER = 1000


def main():
    species = list(csv.DictReader(open("app/src/main/assets/species.tsv", encoding="utf-8"), delimiter="\t"))
    by_name = name_map(species)
    meta = fetch(f"{ROOT}/metadata.zip", "/tmp/ft_metadata.zip")
    z = zipfile.ZipFile(meta)
    pool = defaultdict(list)
    for name in z.namelist():
        if not name.endswith(".csv") or "FewShot" in name or "Mini" in name:
            continue
        for row in csv.DictReader(io.TextIOWrapper(z.open(name), encoding="utf-8")):
            sid = by_name.get((row.get("species") or "").strip().lower())
            if sid:
                pool[sid].append((row["filename"], row.get("observationID", "")))
    mapping, rows = {}, []
    rng = random.Random(42)
    for sid in pool:  # fetch_fungitastic ile aynı sıra (sözlük ekleme sırası)
        items = sorted(set(pool[sid]))
        rng.shuffle(items)
        first, rest, seen = [], [], set()
        for fn, obs in items:
            (rest if obs in seen else first).append((fn, obs))
            seen.add(obs)
        chosen = (first + rest)[:PER]
        per_obs = defaultdict(int)
        for fn, obs in chosen:
            mapping[fn] = obs
            per_obs[obs] += 1
        multi = sum(n for n in per_obs.values() if n > 1)
        rows.append([sid, len(chosen), len(per_obs), round(multi / max(1, len(chosen)), 3)])
    with gzip.open("training/ft_gozlem.csv.gz", "wt", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["dosya", "gozlem"])
        w.writerows(sorted(mapping.items()))
    rows.sort(key=lambda r: -r[3])
    with open("ft_sizinti.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["tur", "ft_foto", "ft_gozlem", "coklu_oran"])
        w.writerows(rows)
    tot = sum(r[1] for r in rows)
    print(f"{len(rows)} tür, {tot} fotoğraf, {len(mapping)} eşleme; birden çok fotoğraflı gözlemdeki pay "
          f"%{100 * sum(r[1] * r[3] for r in rows) / max(1, tot):.1f}")


if __name__ == "__main__":
    main()
