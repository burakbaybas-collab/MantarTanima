"""Tür metinlerini (species.tsv, details.tsv) makine çevirisiyle diğer dillere çevirir.

Adım 1 (--hedef en): Türkçe -> İngilizce (Helsinki-NLP/opus-mt-tr-en)
Adım 2 (--hedef de|fr|it|es): İngilizce -> hedef dil (opus-mt-en-xx), adım 1'in çıktısından
Çıktı: app/src/main/assets/i18n/<dil>/species.tsv ve details.tsv (aynı sütunlar; ad sütunu ayrı doldurulur)
Latince tür/cins adları çeviriden önce maskelenir, sonra geri konur. Zehirlenme tabloları (syndromes) burada
çevrilmez; elle çevrilir.
"""
import argparse, csv, os, re, sys

A = "app/src/main/assets"
SP_COLS = ["description", "lookalikes", "season", "habitat", "spore_print", "note"]
GENERA = set()
LATIN = re.compile(r"\b([A-Z][a-z]+(?: [a-z-]{3,})?)\b")

# İngilizce çıktıda mantar terimlerini düzelt (opus-mt genel metin için eğitilmiş)
EN_FIX = [(r"\bhats?\b", lambda m: "caps" if m.group(0).endswith("s") else "cap"),
          (r"\b(stalk|handle|stick)s?\b", "stem"), (r"\blamellas?\b", "gills"), (r"\blamellae\b", "gills"),
          (r"\bblades\b", "gills"), (r"\bbags?\b", "volva"), (r"\bsacs?\b", "volva"),
          (r"\bspore print\b", "spore print"), (r"\bspore powder\b", "spore print"),
          (r"\bpoisoning\b", "poisoning"), (r"\bpoisonous\b", "poisonous")]


def read(path):
    with open(path, encoding="utf-8") as f:
        rows = list(csv.reader(f, delimiter="\t", quoting=csv.QUOTE_NONE))
    return rows[0], rows[1:]


def write(path, head, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for r in [head] + rows:
            f.write("\t".join(x.replace("\t", " ").replace("\n", " ") for x in r) + "\n")


def pieces(text):
    """Metni çevrilecek parçalara böler (§ ve | ayraçları ile ; korunur)."""
    return [p for p in re.split(r"(§|\||; )", text)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hedef", required=True)
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    src_lang = "tr" if a.hedef == "en" else "en"
    base = A if src_lang == "tr" else f"{A}/i18n/en"
    sh, sp = read(f"{A}/species.tsv")
    dh, dt = read(f"{A}/details.tsv")
    if src_lang == "en":  # İngilizce çeviriden başla; id sırası aynı
        _, sp_en = read(f"{base}/species.tsv"); _, dt_en = read(f"{base}/details.tsv")
    idx = {c: i for i, c in enumerate(sh)}
    global GENERA
    GENERA = {r[idx["taxon"]].split()[0] for r in sp} | {"Amanita", "Agaricus", "Boletus", "Russula", "Lactarius"}
    if a.limit:
        sp, dt = sp[:a.limit], dt[:a.limit]

    # Kaynak metinler
    if src_lang == "tr":
        sp_src = [[r[0]] + [r[idx[c]] if idx[c] < len(r) else "" for c in SP_COLS] for r in sp]
        dt_src = [r + [""] * (len(dh) - len(r)) for r in dt]
    else:
        sp_src, dt_src = sp_en, dt_en

    segs = set()
    for r in sp_src:
        for x in r[1:]:
            segs |= {p.strip() for p in pieces(x)}
    for r in dt_src:
        for x in r[1:6]:
            segs |= {p.strip() for p in pieces(x)}
    segs = sorted(s for s in segs if s and s not in ("§", "|", ";") and re.search(r"[A-Za-zÇĞİÖŞÜçğıöşü]", s))
    print(f"{len(segs)} benzersiz parça çevrilecek ({src_lang}->{a.hedef})", flush=True)

    from transformers import MarianMTModel, MarianTokenizer
    import torch
    name = f"Helsinki-NLP/opus-mt-{src_lang}-{a.hedef}"
    tok = MarianTokenizer.from_pretrained(name)
    model = MarianMTModel.from_pretrained(name).eval()
    torch.set_num_threads(os.cpu_count() or 4)

    def mask(s):
        keep = []
        def rep(m):
            w = m.group(1)
            # Yalnızca Latince görünen adlar (cins + tür ya da büyük harfle başlayan tek cins adı, sözlükte olmayan)
            if w.split()[0] in GENERA:
                keep.append(w); return f"X{len(keep) - 1}X"
            return w
        s2 = LATIN.sub(rep, s) if src_lang == "tr" else s
        return s2, keep

    out = {}
    B = 24
    for i in range(0, len(segs), B):
        batch = segs[i:i + B]
        masked = [mask(s) for s in batch]
        enc = tok([m[0] for m in masked], return_tensors="pt", padding=True, truncation=True, max_length=400)
        with torch.no_grad():
            gen = model.generate(**enc, num_beams=3, max_new_tokens=400)
        for s, (m, keep), g in zip(batch, masked, tok.batch_decode(gen, skip_special_tokens=True)):
            for k, w in enumerate(keep):
                g = re.sub(rf"X\s*{k}\s*X", w, g)
            if a.hedef == "en":
                for pat, r in EN_FIX:
                    g = re.sub(pat, r, g, flags=re.I) if not callable(r) else re.sub(pat, r, g, flags=re.I)
            out[s] = g
        if (i // B) % 20 == 0:
            print(f"  {i + len(batch)}/{len(segs)}", flush=True)

    def tr_text(x):
        return "".join(out.get(p.strip(), p) if p not in ("§", "|", "; ") else p for p in pieces(x))

    sp_out = [[r[0]] + [tr_text(x) for x in r[1:]] for r in sp_src]
    dt_out = [[r[0]] + [tr_text(x) for x in r[1:6]] + r[6:] for r in dt_src]
    write(f"{A}/i18n/{a.hedef}/species.tsv", ["id"] + SP_COLS, sp_out)
    write(f"{A}/i18n/{a.hedef}/details.tsv", dh, dt_out)
    print("örnekler:")
    for r in sp_out[:5]:
        print(" ", r[0], "|", r[1])


if __name__ == "__main__":
    main()
