"""Tür metinlerini (species.tsv, details.tsv) makine çevirisiyle diğer dillere çevirir.

--parcala HEDEF --shard i --shards n : benzersiz metin parçalarını çevirir -> ceviri_HEDEF_i.json
--birlestir HEDEF                    : parçaları birleştirip assets/i18n/HEDEF/species.tsv, details.tsv yazar
Türkçe -> İngilizce: NLLB-200 (opus-mt-tr-en mantar terimlerinde zayıf kaldı: "lamel" -> "mascara").
İngilizce -> de/fr/it/es: opus-mt-en-xx; zh: m2m100; ru/pl/uk: NLLB-200. Latince adlar maskelenir. Zehirlenme metinleri elle çevrilir (burada değil).
"""
import argparse, csv, glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from i18n_sozluk import D, FIX, SPECIES, LANGS
SP_RE = re.compile(r"^([A-Z][a-z]+) species$")

A = "app/src/main/assets"
SP_COLS = ["description", "lookalikes", "season", "habitat", "spore_print", "note"]
LIST_COLS = {"lookalikes"}  # ; ile ayrılmış listeler
NLLB = {"tr": "tur_Latn", "en": "eng_Latn", "zh": "zho_Hans", "ru": "rus_Cyrl", "pl": "pol_Latn", "uk": "ukr_Cyrl",
        # 2026-12 eklenen diller (hepsi NLLB-200 1.3B; sözlük D bu dillerde yok, kısa ifadeler de makineyle çevrilir)
        "ja": "jpn_Jpan", "pt": "por_Latn", "cs": "ces_Latn", "ko": "kor_Hang", "nl": "nld_Latn", "sv": "swe_Latn",
        "fi": "fin_Latn", "hu": "hun_Latn", "ro": "ron_Latn", "bg": "bul_Cyrl", "el": "ell_Grek", "az": "azj_Latn",
        "ka": "kat_Geor", "uz": "uzn_Latn", "kk": "kaz_Cyrl", "ky": "kir_Cyrl", "tk": "tuk_Latn"}
YENI_DILLER = ("ja", "pt", "cs", "ko", "nl", "sv", "fi", "hu", "ro", "bg", "el", "az", "ka", "uz", "kk", "ky", "tk")

# Türkçe kaynakta terimleri sabitle (çeviri öncesi), İngilizce çıktıda düzelt
EN_FIX = [(r"\b[Mm]ascaras?\b", "gills"), (r"\b[Ll]amell(a|ae|as)\b", "gills"), (r"\b[Bb]lades\b", "gills"),
          (r"\b[Hh]ats?\b", "cap"), (r"\b[Ss]talks?\b", "stem"), (r"\b[Hh]andles?\b", "stem"), (r"\b[Ss]tems\b", "stem"),
          (r"\b[Ss]pore powder\b", "spore print"), (r"\b[Ss]pore trace\b", "spore print"), (r"\b[Bb]ag\b", "volva"),
          (r"\b[Ss]ac\b", "volva"), (r"\b[Bb]ulb\b", "bulb")]


def read(path):
    with open(path, encoding="utf-8") as f:
        rows = [l.rstrip("\n").split("\t") for l in f if l.strip()]
    return rows[0], rows[1:]


def write(path, head, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for r in [head] + rows:
            f.write("\t".join(x.replace("\t", " ").replace("\n", " ") for x in r) + "\n")


def split(text, col):
    sep = r"(§|\||;\s*)" if col in LIST_COLS or col.startswith("d") else r"(§|\|)"
    return re.split(sep, text)


def source(hedef):
    """Kaynak tablolar: Türkçe (hedef en) ya da İngilizce çeviri (diğerleri)."""
    sh, sp = read(f"{A}/species.tsv")
    dh, dt = read(f"{A}/details.tsv")
    idx = {c: i for i, c in enumerate(sh)}
    genera = {r[idx["taxon"]].split()[0] for r in sp if len(r) > idx["taxon"]}
    if hedef == "en":
        sp_src = [[r[0]] + [r[idx[c]] if idx[c] < len(r) else "" for c in SP_COLS] for r in sp]
        dt_src = [r + [""] * (len(dh) - len(r)) for r in dt]
    else:
        _, sp_src = read(f"{A}/i18n/en/species.tsv")
        _, dt_src = read(f"{A}/i18n/en/details.tsv")
    return sp_src, dt_src, dh, genera


def segments(sp_src, dt_src):
    segs = set()
    for r in sp_src:
        for c, x in zip(SP_COLS, r[1:]):
            segs |= {p.strip() for p in split(x, c)}
    for r in dt_src:
        for k, x in enumerate(r[1:6]):
            segs |= {p.strip() for p in split(x, "d%d" % k)}
    return sorted(s for s in segs if s and not re.fullmatch(r"[§|;\s]*", s) and re.search(r"[A-Za-zÇĞİÖŞÜçğıöşü]", s))


def translate(a):
    sp_src, dt_src, _, genera = source(a.hedef)
    segs = segments(sp_src, dt_src)
    if a.hedef != "en":
        segs = [x for x in segs if not SP_RE.match(x) and (x not in D or a.hedef not in LANGS)]
    segs = segs[a.shard::a.shards]
    print(f"{len(segs)} parça çevrilecek (-> {a.hedef}, parça {a.shard}/{a.shards})", flush=True)
    import torch
    from transformers import AutoModelForSeq2SeqLM, AutoTokenizer
    torch.set_num_threads(os.cpu_count() or 4)
    if a.hedef == "zh":  # opus-mt-en-zh zayıf, NLLB'nin sözlüğünde bazı Çince karakterler yok (橄榄, 肾 düşüyor)
        name = "facebook/m2m100_1.2B"
        tok = AutoTokenizer.from_pretrained(name, src_lang="en")
        gen_kw = {"forced_bos_token_id": tok.get_lang_id("zh")}
    elif a.hedef in ("en", "ru", "pl", "uk") + YENI_DILLER:  # opus-mt'de en-pl yok; Slav dillerinde NLLB daha iyi
        name = "facebook/nllb-200-distilled-1.3B"
        tok = AutoTokenizer.from_pretrained(name, src_lang=NLLB["tr" if a.hedef == "en" else "en"])
        gen_kw = {"forced_bos_token_id": tok.convert_tokens_to_ids(NLLB[a.hedef])}
    else:
        name = f"Helsinki-NLP/opus-mt-en-{a.hedef}"
        tok = AutoTokenizer.from_pretrained(name)
        gen_kw = {}
    model = AutoModelForSeq2SeqLM.from_pretrained(name).eval()
    latin = re.compile(r"\b([A-Z][a-z]+(?: [a-z-]{3,})?)\b")

    def mask(s):
        keep = []
        def rep(m):
            w = m.group(1)
            if w.split()[0] in genera:
                if w.endswith(" species"):
                    keep.append(w.split()[0]); return f"[{len(keep)}] species"
                keep.append(w); return f"[{len(keep)}]"
            return w
        t = latin.sub(rep, s)
        # Sayı ve aralıklar (6–24, 10 cm, 1,5) korunur: NLLB "6–24" -> "624" yapabiliyordu
        def num(m):
            keep.append(m.group(0)); return f"[{len(keep)}]"
        t = re.sub(r"(?<![\[\w])\d+(?:[.,]\d+)?(?:\s?[–-]\s?\d+(?:[.,]\d+)?)?(?![\]\w])", num, t)
        return t, keep

    out, B = {}, 16
    for s in segs:  # yalnızca Latince ad (ve noktalama) olan parçalar çevrilmez
        if not re.sub(r"\[\d+\]|[\s/,.()-]", "", mask(s)[0]):
            out[s] = s
    segs = [s for s in segs if s not in out]
    for i in range(0, len(segs), B):
        batch = segs[i:i + B]
        mk = [mask(s) for s in batch]
        pre = ""
        # Çincede nadir karakterler bayt parçalarından oluşur; tekrar cezası bu parçaları engelleyip karakter düşürüyor
        rep_kw = {} if a.hedef == "zh" else {"no_repeat_ngram_size": 3, "repetition_penalty": 1.15}
        enc = tok([pre + m for m, _ in mk], return_tensors="pt", padding=True, truncation=True, max_length=256)
        with torch.no_grad():
            g = model.generate(**enc, num_beams=4, max_new_tokens=min(256, int(enc["input_ids"].shape[1] * 2.2) + 8),
                               **rep_kw, **gen_kw)
        for s, (m, keep), y in zip(batch, mk, tok.batch_decode(g, skip_special_tokens=True)):
            ok = True
            for k, w in enumerate(keep, 1):
                if f"[{k}]" in y:
                    y = y.replace(f"[{k}]", w)
                else:
                    ok = False
            if a.hedef == "en":
                for pat, r in EN_FIX:
                    y = re.sub(pat, r, y)
            if len(y) > 2.5 * len(s) + 25 or "need a translation" in y or "probably" in y and "probab" not in s:
                print("  ! bozuk çeviri, kaynak bırakıldı:", s[:60], "->", y[:80], flush=True)
                y, ok, keep = s, True, []
            out[s] = y if ok else y  # eksik maske: yine de çeviri tutulur, Latince ad kaybolmuş olabilir
            if not ok:
                out[s] = y + "  [" + ", ".join(keep) + "]"
        if (i // B) % 25 == 0:
            print(f"  {i + len(batch)}/{len(segs)}  örnek: {batch[0][:60]!r} -> {out[batch[0]][:80]!r}", flush=True)
    json.dump(out, open(f"ceviri_{a.hedef}_{a.shard}.json", "w"), ensure_ascii=False)


def assemble(a):
    sp_src, dt_src, dh, _ = source(a.hedef)
    out = {}
    if not a.ingilizce:  # --ingilizce: makine çevirisi kullanılmaz, metinler İngilizce kalır (yalnız sözlük ve "X species" kalıbı çevrilir)
        for p in glob.glob(f"ceviri_{a.hedef}_*.json") + glob.glob(f"**/ceviri_{a.hedef}_*.json", recursive=True):
            out.update(json.load(open(p)))
    print(len(out), "çeviri")

    li = LANGS.index(a.hedef) if a.hedef in LANGS else -1

    def one(p, col):
        q = p.strip()
        if li >= 0 and q in D:
            y = D[q][li]
        elif a.hedef in SPECIES and SP_RE.match(q):
            y = SPECIES[a.hedef].format(g=SP_RE.match(q).group(1))
        else:
            y = out.get(q, p)
            if a.hedef in FIX and (col != "habitat" or a.hedef in ("ru", "pl", "uk") + YENI_DILLER):
                for pat, r in FIX[a.hedef]:
                    y = re.sub(pat, r, y)
        return y

    def tr(x, col):
        return "".join(one(p, col) if p.strip() and not re.fullmatch(r"[§|;\s]*", p) else p for p in split(x, col))
    sp_out = [[r[0]] + [tr(x, c) for c, x in zip(SP_COLS, r[1:])] for r in sp_src]
    dt_out = [[r[0]] + [tr(x, "d%d" % k) for k, x in enumerate(r[1:6])] + r[6:] for r in dt_src]
    write(f"{A}/i18n/{a.hedef}/species.tsv", ["id"] + SP_COLS, sp_out)
    write(f"{A}/i18n/{a.hedef}/details.tsv", dh, dt_out)
    for r in sp_out[:6]:
        print(" ", r[0], "|", r[1], "|", r[6][:120])


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--hedef", required=True)
    ap.add_argument("--birlestir", action="store_true")
    ap.add_argument("--shard", type=int, default=0)
    ap.add_argument("--shards", type=int, default=1)
    ap.add_argument("--ingilizce", action="store_true")
    a = ap.parse_args()
    assemble(a) if a.birlestir else translate(a)
