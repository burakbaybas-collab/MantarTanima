"""GBIF ülke dağılımından (training/bolge/tur_ulke.tsv) uygulamanın bölge önceliği tablosunu üretir.

Çıktı: app/src/main/assets/bolge.tsv
  1. satır: "id" + sekme + boşlukla ayrılmış tür kimlikleri (species.tsv sırası)
  sonraki satırlar: ülke kodu + sekme + her tür için bir rakam (2 = bölgede görülür, 1 = az/komşu bölgede, 0 = kaydı yok denecek kadar az)

Yöntem (ülkeler arası örnekleme farkını gidermek için oransal):
  P_ülke(tür) = (n_ülke,tür + K * P_altbölge(tür)) / (N_ülke + K)      # az kayıtlı ülke alt bölgesine yaslanır
  P_altbölge(tür) = (n_alt,tür + K2 * P_dünya(tür)) / (N_alt + K2)
  LQ = P_ülke / P_dünya ;  LQ >= 0.25 -> 2,  LQ >= 0.04 -> 1,  aksi halde 0
"Kayıt yok" = "tür yok" değildir: uygulama 0 değerini gizlemek için değil, olasılığı azaltmak için kullanır; zehirli türlerde alt sınır vardır.
"""
import csv, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K, K2 = 500.0, 200.0
T2, T1 = 0.25, 0.04

# BM M49 alt bölgeleri (ISO 3166-1 alfa-2)
ALT = {
    "kuzey_avrupa": "AX DK EE FI FO GB GG IE IM IS JE LT LV NO SE SJ",
    "bati_avrupa": "AT BE CH DE FR LI LU MC NL",
    "dogu_avrupa": "BG BY CZ HU MD PL RO RU SK UA",
    "guney_avrupa": "AD AL BA ES GI GR HR IT ME MK MT PT RS SI SM VA XK",
    "bati_asya": "AE AM AZ BH CY GE IL IQ JO KW LB OM PS QA SA SY TR YE IR",
    "orta_asya": "KG KZ TJ TM UZ AF",
    "guney_asya": "BD BT IN LK MV NP PK",
    "dogu_asya": "CN HK JP KP KR MN MO TW",
    "guneydogu_asya": "BN ID KH LA MM MY PH SG TH TL VN",
    "kuzey_afrika": "DZ EG EH LY MA SD TN",
    "bati_afrika": "BF BJ CI CV GH GM GN GW LR ML MR NE NG SH SL SN TG",
    "orta_afrika": "AO CD CF CG CM GA GQ ST TD",
    "dogu_afrika": "BI DJ ER ET KE KM MG MU MW MZ RE RW SC SO SS TZ UG YT ZM ZW IO TF",
    "guney_afrika": "BW LS NA SZ ZA",
    "kuzey_amerika": "BM CA GL PM US",
    "orta_amerika": "BZ CR GT HN MX NI PA SV",
    "karayipler": "AG AI AW BB BL BQ BS CU CW DM DO GD GP HT JM KN KY LC MF MQ MS PR SX TC TT VC VG VI",
    "guney_amerika": "AR BO BR CL CO EC FK GF GY PE PY SR UY VE GS BV",
    "avustralasya": "AU NZ NF CC CX HM",
    "okyanusya_adalari": "AS CK FJ FM GU KI MH MP NC NR NU PF PG PN PW SB TK TO TV UM VU WF WS AQ",
}
ALT_OF = {c: a for a, cs in ALT.items() for c in cs.split()}


def main():
    A = os.path.join(ROOT, "app/src/main/assets")
    sp = list(csv.DictReader(open(f"{A}/species.tsv", encoding="utf-8"), delimiter="\t"))
    ids = [r["id"] for r in sp]
    # Türkiye: ulusal liste (Sesli vd. 2020) ve Mantarlı Yaşam kayıtları GBIF'ten daha eksiksiz; bu türler "görülür" sayılır
    tr_var = {r["id"] for r in csv.DictReader(open(os.path.join(ROOT, "training/tr_adlari_kitap.tsv"), encoding="utf-8"), delimiter="\t")}
    mly = {r["latince"].strip().lower() for r in csv.DictReader(open(os.path.join(ROOT, "training/mly_turkiye.tsv"), encoding="utf-8"), delimiter="\t")}
    tr_var |= {r["id"] for r in sp if r["taxon"].lower() in mly}
    # Sesli & Denchev 2005 kontrol listesi (1915-2005 arası 294 yayındaki Türkiye kayıtları)
    tr_var |= {r["id"] for r in csv.DictReader(open(os.path.join(ROOT, "training/kaynak/sesli2005_turkiye.tsv"), encoding="utf-8"), delimiter="\t")}
    n = {}  # ülke -> tür -> kayıt
    for r in csv.DictReader(open(os.path.join(ROOT, "training/bolge/tur_ulke.tsv"), encoding="utf-8"), delimiter="\t"):
        for p in r["ulkeler"].split(";"):
            if ":" in p:
                c, k = p.split(":")
                n.setdefault(c, {})[r["id"]] = int(k)
    dunya = {i: 0 for i in ids}
    alt = {a: {} for a in ALT}
    for c, d in n.items():
        for i, k in d.items():
            if i in dunya:
                dunya[i] += k
                a = ALT_OF.get(c)
                if a:
                    alt[a][i] = alt[a].get(i, 0) + k
    N = float(sum(dunya.values()))
    pd = {i: (dunya[i] + 0.5) / (N + 0.5 * len(ids)) for i in ids}
    palt = {}
    for a, d in alt.items():
        Na = float(sum(d.values()))
        palt[a] = {i: (d.get(i, 0) + K2 * pd[i]) / (Na + K2) for i in ids}
    # GBIF'te kaydı olmayan (yeni adlı) türler için elle bölge: alt bölge listesi ya da "!avrupa" (Avrupa ve Batı Asya dışı)
    elle = {}
    ep = os.path.join(ROOT, "training/bolge/elle_bolge.tsv")
    if os.path.exists(ep):
        for r in csv.DictReader(open(ep, encoding="utf-8"), delimiter="\t"):
            elle[r["id"]] = r["alt_bolgeler"].split()
    AVRUPA = {"kuzey_avrupa", "bati_avrupa", "dogu_avrupa", "guney_avrupa", "bati_asya", "orta_asya"}
    ulkeler = sorted(set(ALT_OF) | {c for c in n if len(c) == 2 and c != "ZZ"})
    satirlar, ozet = [], []
    for c in ulkeler:
        d = n.get(c, {})
        Nc = float(sum(k for i, k in d.items() if i in dunya))
        on = palt.get(ALT_OF.get(c, ""), pd)
        kod = []
        for i in ids:
            if dunya[i] == 0:      # GBIF'te hiç kaydı olmayan tür
                e = elle.get(i)
                if not e:          # bölge bilgisi yok: dokunma
                    kod.append("2")
                elif e == ["!avrupa"]:
                    kod.append("0" if ALT_OF.get(c) in AVRUPA else "2")
                else:
                    kod.append("2" if ALT_OF.get(c) in e else "0")
                continue
            lq = ((d.get(i, 0) + K * on[i]) / (Nc + K)) / pd[i]
            kod.append("2" if lq >= T2 or (c == "TR" and i in tr_var) else "1" if lq >= T1 else "0")
        s = "".join(kod)
        satirlar.append(f"{c}\t{s}")
        ozet.append((c, int(Nc), s.count("2"), s.count("1"), s.count("0")))
    with open(f"{A}/bolge.tsv", "w", encoding="utf-8", newline="") as f:
        f.write("id\t" + " ".join(ids) + "\n")
        f.write("\n".join(satirlar) + "\n")
    print(len(ulkeler), "ülke,", len(ids), "tür,", os.path.getsize(f"{A}/bolge.tsv") // 1024, "KB")
    ix = {i: k for k, i in enumerate(ids)}
    tablo = dict(l.split("\t") for l in satirlar)
    for c in sys.argv[1:] or ["TR", "DE", "US", "JP", "AU", "BR", "EG", "NG"]:
        o = next(x for x in ozet if x[0] == c)
        print(f"{c}: kayıt {o[1]}, görülür {o[2]}, az {o[3]}, yok {o[4]}")
    for t in ["amanita_phalloides", "neogyromitra_caroliniana", "amanita_ocreata", "boletus_edulis", "amanita_caesarea", "tricholoma_matsutake", "amanita_muscaria"]:
        if t in ix:
            print(t, {c: tablo[c][ix[t]] for c in ["TR", "DE", "US", "JP", "AU", "BR", "ZA"]})


if __name__ == "__main__":
    main()
