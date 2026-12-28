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
    out = tr.translate_batch(toks, beam_size=2, max_decoding_length=400, max_batch_size=16)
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
    o = " ".join(tt); src = S[i]
    lats = [w for w in re.findall(r"\b[A-Z][a-z]+\b", src) if w in CINS]
    nums = NUM.findall(src)
    ratio = len(o) / max(1, len(src))
    lo = 0.25 if lang in ("ja", "ko", "zh") else 0.5
    if all(x in o for x in lats) and all(n in o or n.replace(".", ",") in o for n in nums) and lo <= ratio <= 3:
        res[i] = o
back = {}
gl = [i for i in idx if i in G and i in res]
if gl:
    bo = cevir([res[i] for i in gl], "en")
    back = {i: b for i, b in zip(gl, bo)}
json.dump({"t": res, "geri": back}, open(f"ceviri_{lang}_{part}.json", "w", encoding="utf-8"), ensure_ascii=False)
print(lang, part, "çevrilen", len(res), "/", len(idx), f"; {time.time() - t0:.0f} sn")
