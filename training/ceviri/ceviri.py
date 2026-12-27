"""Bir dil için kaynak.json cümlelerini çevirir (GitHub Actions'ta CPU).
Modeller: M2M100-1.2B (MIT) çoğu dil için; Kırgızca ve Türkmence için OPUS-MT en-trk (Apache-2.0).
Denetim: Latince adlar ve sayılar çeviride korunmalı; korunmadıysa cümle İngilizce kalır.
Not (güvenlik) cümleleri geri İngilizceye çevrilir; olumsuzluk kaybı gibi sapmalar için rapora yazılır.
Çıktı: ceviri_<dil>.json {"t": {sıra: çeviri}, "geri": {sıra: geri çeviri}}"""
import json, re, sys, time, torch
lang = sys.argv[1]
torch.set_num_threads(4)
K = json.load(open("training/ceviri/kaynak.json", encoding="utf-8"))
S, G = K["s"], set(K["guvenlik"])
TRK = {"ky": ">>kir_Cyrl<< ", "tk": ">>tuk_Latn<< "}

def batches(xs, n):
    for i in range(0, len(xs), n): yield i, xs[i:i + n]

def marian(name):
    # Eski (zip olmayan) ağırlık dosyası: transformers weights_only=True ile açamıyor; elle yükle
    from transformers import MarianMTModel, MarianConfig
    from huggingface_hub import hf_hub_download
    m = MarianMTModel(MarianConfig.from_pretrained(name))
    sd = torch.load(hf_hub_download(name, "pytorch_model.bin"), map_location="cpu", weights_only=False)
    miss, _ = m.load_state_dict(sd, strict=False)
    m.tie_weights()
    print(name, "eksik anahtar", [k for k in miss if "lm_head" not in k][:5], flush=True)
    return m.eval()

if lang in TRK:
    from transformers import MarianTokenizer
    tok = MarianTokenizer.from_pretrained("Helsinki-NLP/opus-mt-en-trk")
    mod = marian("Helsinki-NLP/opus-mt-en-trk")
    def tr(xs):
        enc = tok([TRK[lang] + x for x in xs], return_tensors="pt", padding=True, truncation=True, max_length=256)
        with torch.no_grad(): out = mod.generate(**enc, num_beams=3, max_new_tokens=300)
        return tok.batch_decode(out, skip_special_tokens=True)
    rtok = MarianTokenizer.from_pretrained("Helsinki-NLP/opus-mt-trk-en")
    rmod = marian("Helsinki-NLP/opus-mt-trk-en")
    def geri(xs):
        enc = rtok(xs, return_tensors="pt", padding=True, truncation=True, max_length=256)
        with torch.no_grad(): out = rmod.generate(**enc, num_beams=2, max_new_tokens=300)
        return rtok.batch_decode(out, skip_special_tokens=True)
else:
    from transformers import M2M100ForConditionalGeneration, M2M100Tokenizer
    M = "facebook/m2m100_1.2B"
    tok = M2M100Tokenizer.from_pretrained(M)
    mod = M2M100ForConditionalGeneration.from_pretrained(M).eval()
    def _run(xs, src, tgt):
        tok.src_lang = src
        enc = tok(xs, return_tensors="pt", padding=True, truncation=True, max_length=256)
        with torch.no_grad():
            out = mod.generate(**enc, forced_bos_token_id=tok.get_lang_id(tgt), num_beams=3, max_new_tokens=300)
        return tok.batch_decode(out, skip_special_tokens=True)
    tr = lambda xs: _run(xs, "en", lang)
    geri = lambda xs: _run(xs, lang, "en")

LAT = re.compile(r"\b[A-Z][a-z]+ [a-z][a-z-]{2,}\b")
NUM = re.compile(r"\d+(?:[.,]\d+)?")
order = sorted(range(len(S)), key=lambda i: len(S[i]))  # benzer uzunluklar aynı grupta: hızlı
res, t0 = {}, time.time()
for k, grp in batches(order, 16):
    outs = tr([S[i] for i in grp])
    for i, o in zip(grp, outs):
        src = S[i]
        lats = [m for m in LAT.findall(src) if m.split()[0] not in ("If", "In", "On", "At", "The", "It", "Do", "Not", "Can", "May", "Do")]
        nums = NUM.findall(src)
        ok = o.strip() and all(x in o for x in lats) and all(n in o or n.replace(".", ",") in o for n in nums)
        if ok: res[i] = o.strip()
    if k % 320 == 0: print(f"{k}/{len(S)} {time.time() - t0:.0f} sn", flush=True)
back = {}
gl = [i for i in sorted(G) if i in res]
for k, grp in batches(gl, 16):
    for i, o in zip(grp, geri([res[i] for i in grp])): back[i] = o
json.dump({"t": res, "geri": back}, open(f"ceviri_{lang}.json", "w", encoding="utf-8"), ensure_ascii=False)
print(lang, "çevrilen", len(res), "/", len(S), "; geri çeviri", len(back), f"; {time.time() - t0:.0f} sn")
