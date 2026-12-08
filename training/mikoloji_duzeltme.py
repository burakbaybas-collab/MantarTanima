"""Mikolojik kartların basılı kaynaklarla karşılaştırılmasından çıkan düzeltmeler (2026-12-08).

Karşılaştırılan kaynaklar (metin kopyalanmadı; bilgiler kendi cümlelerimizle aktarıldı):
  OGM 2023   Durmuş T., Çalışkan A.S., Gonçalves S.C., Gonçalves M.T., Doğan H.H. (ed.) Common Edible Mushrooms from
             Türkiye and the Mediterranean Basin. T.C. Tarım ve Orman Bakanlığı, Orman Genel Müdürlüğü, 2023.
  Hall 2003  Hall I.R., Stephenson S.L., Buchanan P.K., Wang Y., Cole A.L.J. Edible and Poisonous Mushrooms of the World. Timber Press.
  Peterson   McKnight K.H., McKnight V.B. A Field Guide to Mushrooms, North America (Peterson). Houghton Mifflin, 1987.
  Harris     Harris J.C. Bloomsbury Pocket Guide to Mushrooms. Bloomsbury, 2014.
  Jordan     Jordan P. Field Guide to Edible Mushrooms of Britain and Europe. Bloomsbury, 2015.

Bulgular: şapka ölçüleri ve spor ölçüleri kaynaklarla uyumlu (28 türde spor ölçüsü karşılaştırıldı, anlamlı fark yok;
Kuzey Amerika kaynaklı küçük farklarda Avrupa değerleri korundu). Düzeltmeler aşağıdadır.
"""

KAYNAK_ADI = {
    "OGM": "OGM 2023",
    "Hall": "Hall vd. 2003",
    "Peterson": "McKnight & McKnight 1987",
    "Harris": "Harris 2014",
    "Jordan": "Jordan 2015",
    "FTE": "Læssøe vd. 2024–2025 (Keys to the fungi of temperate Europe)",
    "Klofac": "Klofac & Krisai-Greilhuber 2018",
}

# Türkiye satırı: OGM 2023'teki "ticari kullanım" ve dağılım bilgisinden
TURKIYE = {
    "clitopilus_prunulus": "Yalnızca iyi tanıyanlarca toplanır; tüketimi uzmanlık ister (OGM 2023).",
    "coprinus_comatus": "Halk tarafından tanınır ve tüketilir; yerel pazarlarda satılır (OGM 2023).",
    "craterellus_cornucopioides": "Taze, turşu ve kurutulmuş olarak tüketilir; Türkiye'de toplananların neredeyse tamamı ihraç edilir (OGM 2023).",
    "fistulina_hepatica": "Halk tarafından tanınır ve tüketilir; yerel pazarlarda satılır. Kestane ve meşe gövdelerinde (OGM 2023).",
    "hydnum_repandum": "Taze ya da kurutulmuş olarak ihraç edilir (OGM 2023).",
    "lactarius_deliciosus": "Ege, Marmara, Karadeniz ve Akdeniz bölgelerinde en yoğun toplanan türlerdendir; taze ya da salamura tüketilir (OGM 2023).",
    "lactarius_sanguifluus": "Yöre halkınca bilinir ve tüketilir; konserve ve turşusu yapılır (OGM 2023).",
    "laetiporus_sulphureus": "Genellikle iç pazarda tüketilir (OGM 2023).",
    "lepista_nuda": "Türkiye genelinde bilinen yaygın bir türdür; taze tüketilir (OGM 2023).",
    "macrolepiota_procera": "Halk tarafından tanınır ve tüketilir; yerel pazarlarda satılır (OGM 2023).",
    "marasmius_oreades": "Yöre halkınca sık toplanır (OGM 2023).",
    "morchella_esculenta": "Yerelde \"beyaz, sarı kuzugöbeği\" olarak bilinir; taze ve kurutulmuş tüketilir, Avrupa ülkelerine ihraç edilir (OGM 2023).",
    "pleurotus_eryngii": "Doğu Anadolu'da yaygın olarak yetişir ve tüketilir; çakşır (Ferula) ile ilişkili var. ferulae'si bilinir (OGM 2023).",
    "pleurotus_ostreatus": "Genellikle yerelde toplanıp satılır (OGM 2023).",
    "rhizopogon_roseolus": "Karaçam ve kızılçam ormanlarında bol çıkar; genellikle iç pazarda tüketilir (OGM 2023).",
    "russula_cyanoxantha": "Ülkemizde pek tanınmaz ve toplanmaz; bazı yerel pazarlarda satılır (OGM 2023).",
    "sparassis_crispa": "Marmara ve Karadeniz bölgelerinde yaygındır; taze tüketilir (OGM 2023).",
    "suillus_luteus": "Yerel pazarlarda yaygın olarak satılır; taze tüketilir (OGM 2023).",
}

# Alan düzeltmeleri: (alan, yeni metin) ya da (alan, "+", eklenecek metin)
DUZELT = {
    "agaricus_campestris": [("tox_note", "+", "Aynı çayırlarda çıkan, sap tabanı kesilince krom sarısına dönen ve mürekkep kokan zehirli A. xanthodermus ile de karışır (Jordan 2015, Harris 2014).")],
    "amanita_caesarea": [("tox_note", "+", "Aynı yerde ve dönemde çıkan genç sinek mantarı (A. muscaria) da benzer renktedir; sezar mantarının lamelleri ve sapı sarıdır (Jordan 2015).")],
    "cantharellus_cibarius": [("tox_note", "+", "Turuncu-kahve, pas kahvesi lamelli ölümcül Cortinarius rubellus'un da sarıkızla karıştırıldığı bildirilmiştir (Harris 2014).")],
    "clitopilus_prunulus": [("tox_note", "+", "Benzer un kokulu zehirli Entoloma sinuatum ile de karışır (OGM 2023).")],
    "lepista_nuda": [("phenology", "Eylül–Aralık; ılık bölgelerde ilkbaharda da (OGM 2023)")],
    "pleurotus_eryngii": [("hosts", "Şeytan tersi (Eryngium) ve çakşır (Ferula) gibi maydanozgillerin kökleri; çayır, mera ve bozkır")],
    "sparassis_crispa": [("hosts", "Çam kökleri ve kütük dipleri; Türkiye'de kayın, gürgen ve kestane kütüklerinde de bildirilmiştir (OGM 2023)"),
                         ("tox_note", "Zehirli benzeri yoktur; iyi pişirilmezse sindirim sorunlarına yol açar (OGM 2023). İçi toprak ve iğne yaprak tutar, iyice temizlenmelidir.")],
    "hygrophoropsis_aurantiaca": [("tox_note", "+", "Bazı kaynaklar zehirli sayar (Hall vd. 2003); yenmemelidir.")],
    "coprinopsis_atramentaria": [("tox_note", "+", "Bazı rehberler \"yenir\" der (Harris 2014); alkol tepkisi nedeniyle burada zehirli sayılmıştır.")],
    "helvella_crispa": [("tox_note", "+", "Eski kaynaklarda yenir diye geçer (Hall vd. 2003); güncel bilgiye göre yenmemelidir.")],
}


def uygula(K, kaynaklar):
    """K: kart sözlüğü (sid -> alanlar). kaynaklar: sid -> kaynak kısa adları listesi. Türkiye satırı sözlüğünü döndürür."""
    for sid, islemler in DUZELT.items():
        if sid not in K:
            continue
        for op in islemler:
            alan = op[0]
            if len(op) == 3:
                K[sid][alan] = (K[sid].get(alan, "") + " " + op[2]).strip()
            else:
                K[sid][alan] = op[1]
    kaynak = {sid: ", ".join(KAYNAK_ADI[k] for k in ks) for sid, ks in kaynaklar.items() if sid in K}
    return dict(TURKIYE), kaynak
