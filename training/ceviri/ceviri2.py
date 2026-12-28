"""MADLAD-400-3B (Apache-2.0, CTranslate2 int8) ile çeviri. Kullanım: ceviri2.py <dil> <parça> <parça_sayısı> [sınır]
Birimler cümlelere bölünür (her cümle ayrı çevrilir, sonra birleştirilir) ki model cümle atlamasın.
Denetim: Latince cins adları ve sayılar korunmalı, çıktı makul uzunlukta olmalı; olmazsa birim İngilizce kalır.
Not birimleri geri İngilizceye çevrilir (rapor). Çıktı: ceviri_<dil>_<parça>.json"""
import json, re, sys, time, os
import ctranslate2, sentencepiece as spm
from huggingface_hub import snapshot_download
lang, part, nparts = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
limit = int(sys.argv[4]) if len(sys.argv) > 4 else 0
K = json.load(open("training/ceviri/kaynak.json", encoding="utf-8"))
S, G, CINS = K["s"], set(K["guvenlik"]), set(K["latin"])
path = snapshot_download("Nextcloud-AI/madlad400-3b-mt-ct2-int8")
sp = spm.SentencePieceProcessor(); sp.load(os.path.join(path, "spiece.model"))
tr = ctranslate2.Translator(path, device="cpu", compute_type="int8", inter_threads=1, intra_threads=os.cpu_count())

def cevir(xs, tgt):
    toks = [sp.encode(f"<2{tgt}> " + x, out_type=str) for x in xs]
    out = tr.translate_batch(toks, beam_size=3, max_decoding_length=400, max_batch_size=16, repetition_penalty=1.15, no_repeat_ngram_size=6)
    return [sp.decode(o.hypotheses[0]) for o in out]

def bol(t):
    return [s for s in re.split(r"(?<=[.!?])\s+(?=[A-Z])", t.strip()) if s]

idx = [i for i in range(len(S)) if i % nparts == part]
if limit: idx = idx[:limit]
# tüm cümleleri topla, uzunluğa göre grupla
cum = []
for i in idx:
    for j, s in enumerate(bol(S[i])): cum.append((i, j, s))
cum.sort(key=lambda x: len(x[2]))
out, t0 = {}, time.time()
for k in range(0, len(cum), 32):
    grp = cum[k:k + 32]
    for (i, j, s), o in zip(grp, cevir([g[2] for g in grp], lang)):
        out[(i, j)] = o.strip()
    if k % 640 == 0: print(f"{k}/{len(cum)} cümle {time.time() - t0:.0f} sn", flush=True)
NUM = re.compile(r"\d+(?:[.,]\d+)?")
res = {}
for i in idx:
    parts = bol(S[i]); tt = [out.get((i, j), "") for j in range(len(parts))]
    if not all(tt): continue
    # art arda tekrarlanan cümleleri at
    tek = []
    for x in tt:
        for c in re.split(r"(?<=[.!?。])\s*", x):
            c = c.strip()
            if c and (not tek or c.lower().rstrip(".") != tek[-1].lower().rstrip(".")): tek.append(c)
    o = " ".join(tek); src = S[i]
    if any(not (0.3 <= len(x) / max(1, len(p)) <= 2.2) for x, p in zip(tt, parts)) and lang not in ("ja", "ko"): continue
    lats = [w for w in re.findall(r"\b[A-Z][a-z]+\b", src) if w in CINS]
    nums = NUM.findall(src)
    ratio = len(o) / max(1, len(src))
    lo = 0.25 if lang in ("ja", "ko", "zh") else 0.5
    if all(x in o for x in lats) and all(n in o or n.replace(".", ",") in o for n in nums) and lo <= ratio <= 3:
        res[i] = o
# Geri çeviri (tüm birimler): kaynakla içerik sözcüğü örtüşmesi düşükse (uydurma/çarpıtma) birim İngilizce kalır
DUR = set("a an the and or of on in at to with is are be it its as by for from that this when very not".split())
def soz(t): return {w[:5] for w in re.findall(r"[a-z]+", t.lower()) if w not in DUR and len(w) > 2}
gl = sorted(res)
bo = []
for k in range(0, len(gl), 32): bo += cevir([res[i] for i in gl[k:k + 32]], "en")
back, red = {}, 0
for i, b in zip(gl, bo):
    a = soz(S[i]); r = len(a & soz(b)) / max(1, len(a))
    if r < 0.45: del res[i]; red += 1; continue
    if i in G: back[i] = b
print("geri çeviri denetiminde elenen", red, flush=True)
json.dump({"t": res, "geri": back}, open(f"ceviri_{lang}_{part}.json", "w", encoding="utf-8"), ensure_ascii=False)
print(lang, part, "çevrilen", len(res), "/", len(idx), f"; {time.time() - t0:.0f} sn")
