"""Ayırt edici soru tablosu (assets/ozellikler.tsv): her tür için halka, volva, lamel, odun üzerinde (1/0/boş).
Kaynak: mikoloji.tsv (halka, volva, lamel metni), mikoloji_parti20 biçim sınıfı, species.tsv habitat metni,
Mycomorphbox (stipeCharacter, hymeniumType). Bilinmeyen boş kalır; uygulama boş değerli türü sorudan etkilemez."""
import csv, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mikoloji_parti20 as p20
A = "app/src/main/assets"
labels = [l.strip() for l in open(f"{A}/labels.txt") if l.strip()]
sp = {r["id"]: r for r in csv.DictReader(open(f"{A}/species.tsv", encoding="utf-8"), delimiter="\t")}
mk = {r["id"]: r for r in csv.DictReader(open(f"{A}/mikoloji.tsv", encoding="utf-8"), delimiter="\t")}
mb = {r["id"]: r for r in csv.DictReader(open("training/kaynak/mycomorphbox.tsv", encoding="utf-8"), delimiter="\t")}
LAMEL_BICIM = {"lamel", "yanlamel"}
LAMELSIZ = {"bolet", "raf", "saplipolipor", "dikenli", "saplidiken", "sarkit", "kadeh", "kucukkadeh", "puf", "jel",
            "mercan", "kuzugobegi", "beyin", "karnabahar", "kabuk", "yuva", "yumru", "kokarca", "kafes", "kantarel"}

def var_yok(t):
    t = (t or "").strip().lower()
    if not t or t == "—": return ""
    if t.startswith("yok") or t.startswith("halka yok") or t.startswith("bulunmaz"): return "0"
    return "1"

# Agaricus: kesilince hemen krom sarısına dönen, fenol/mürekkep kokulu Xanthodermatei seksiyonu (zehirli) = 1,
# diğer Agaricus türleri = 0; Agaricus dışı türler boş (soru yalnızca Agaricus adayları arasında anlamlı)
SARI_ZEHIRLI = {"agaricus_xanthodermus", "agaricus_hondensis", "agaricus_californicus", "agaricus_moelleri",
                "agaricus_placomyces", "agaricus_iodosmus", "agaricus_deardorffensis"}
def sari(l):
    if not l.startswith("agaricus_"): return ""
    return "1" if l in SARI_ZEHIRLI else "0"

def odun(r):
    h = (r.get("habitat", "") + " " + mk.get(r["id"], {}).get("hosts", "")).lower()
    w = re.search(r"odun|kütük|gövde|dal(lar)?[ıi]? |dal üzerinde|kabuk|ölü ağaç|ağaç üzerinde|talaş|çürük ağaç", h)
    s = re.search(r"toprak|çimen|çayır|otlak|kum|yosun arası|orman zemini|ibre", h)
    if "ektomikor" in mk.get(r["id"], {}).get("lifestyle", "").lower() and not w: return "0"
    if w and not s: return "1"
    if s and not w: return "0"
    return ""

rows = []
for l in labels:
    r = sp[l]; m = mk.get(l, {}); b = mb.get(l, {})
    halka = var_yok(m.get("ring"))
    volva = var_yok(m.get("volva"))
    sc = b.get("stipeCharacter", "")
    if not halka and sc: halka = "1" if "ring" in sc else ("0" if sc in ("bare", "bare/na", "volva") else "")
    if not volva and sc: volva = "1" if "volva" in sc else ("0" if sc in ("bare", "ring", "bare/na") else "")
    bc = p20.bicim(l)
    lamel = "1" if bc in LAMEL_BICIM else ("0" if bc in LAMELSIZ else "")
    ht = b.get("hymeniumType", "")
    if ht: lamel = "1" if ht in ("gills", "ridges") and ht == "gills" else ("0" if ht in ("pores", "teeth", "smooth", "gleba", "ridges") else lamel)
    if lamel == "0": halka = halka if bc in ("bolet",) else (halka or ""); volva = volva if bc in ("bolet", "kokarca") else (volva or "0")
    rows.append((l, halka, volva, lamel, odun(r), sari(l)))
with open(f"{A}/ozellikler.tsv", "w", encoding="utf-8") as f:
    f.write("id\thalka\tvolva\tlamel\todun\tsari\n")
    for x in rows: f.write("\t".join(x) + "\n")
import collections
for i, k in enumerate(("halka", "volva", "lamel", "odun", "sari"), 1):
    print(k, collections.Counter(x[i] or "?" for x in rows))
