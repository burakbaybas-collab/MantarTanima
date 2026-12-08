"""Mikolojik kartlar, 17. parti (30 tür): Tricholoma ve benzerleri (Melanoleuca, Tricholomopsis, Dermoloma, Calocybe, Rhodotus).
Kaynak: Læssøe vd. 2025, Keys to the fungi of temperate Europe – tricholomatoids anahtarı (ölçüler oradan). TASLAK."""
from mikoloji_parti10 import k, YOK, EKTO, SAP

TNOT = "Yenmez sayılır. Tricholoma cinsinde zehirli türler de vardır (T. pardinum, T. equestre); toplanmamalıdır."


def ekle(kart):
    T = [
        # id, yazar, şapka, sap, et (koku/tat), sporlar, ortak ağaç, not ek
        ("tricholoma_batschii", "Gulden", "50–150 mm; kızıl kahve, yağlı.", "5–25 mm kalın; uçucu ama belirgin halka, altı kahve.", "Un kokusu ve tadı.",
         "4–6,5 × 3–5,5 µm.", "Çam; orman ve park", ""),
        ("tricholoma_colossus", "(Fr.) Quél.", "100–250 mm; iri, kızıl kahve.", "30–60 mm kalın; çok uçucu halka.", "Koku belirsiz.", "7–9,5 × 5–6,5 µm.", "Çam", ""),
        ("tricholoma_focale", "(Fr.) Ricken", "50–150 mm; düz – kenarda hafif pullu, kahve-turuncu – köri sarısı, çizgili.", "8–30 mm kalın; halkalı.", "Un kokusu.",
         "4–6 × 3–4,5 µm.", "Çam; kumlu toprak", ""),
        ("tricholoma_saponaceum", "(Fr.) P. Kumm.", "30–110 mm; zeytin-bej – gri-kahve, yaşlıda soluk şarap kahvesi.", "7–25 mm kalın.", "Sabun kokusu.",
         "4–7 × 3–4,5 µm.", "Yapraklı ve iğne yapraklılar; humuslu asidik toprak", " Mide-bağırsak rahatsızlığı yaptığı bildirilir."),
        ("tricholoma_aestuans", "(Fr.) Gillet", "30–70 (–100) mm; konik, sarı-kahve.", "7–20 mm kalın.", "Acı – yakıcı tat.", "6–8,5 × 4–6 µm.",
         "Yaşlı iğne yapraklı ormanlar", ""),
        ("tricholoma_viridilutescens", "M.M. Moser", "40–80 mm; yeşilimsi sarı lifli.", "10–15 (–20) mm kalın; beyazımsı – yeşil-sarı boyuna lifli.", "Un kokusu.",
         "5,5–9 × 4,5–7,5 µm.", "Ladin; biraz verimli toprak", ""),
        ("tricholoma_arvernense", "Bon", "50–120 (–170) mm; ışınsal lifli, yer yer belirgin zeytin tonlu.", "8–30 mm kalın; hardal sarısı pulsuz.", "Un kokusu ve tadı.",
         "4,5–6 × 3,5–5 µm.", "Çam", ""),
        ("tricholoma_inamoenum", "(Fr.) Gillet", "15–60 (–80) mm; beyaz-krem.", "3–13 (–18) mm kalın.", "Hoş olmayan gaz (havagazı) kokusu; lameller seyrek.",
         "8–13 × 5,5–8 µm.", "Ladin; kireçli toprak", ""),
        ("tricholoma_lascivum", "(Fr.) Gillet", "30–75 mm; beyazımsı, belirgin gri-sarı tonlu.", "6–15 mm kalın.", "Tatlımsı-keskin koku.", "5–10 × 3–6 µm.",
         "Kayın; humuslu toprak", ""),
        ("tricholoma_album", "(Schaeff.) P. Kumm.", "20–80 (–120) mm; beyaz, kenarı oluksuz.", "5–15 mm kalın; beyaz.", "Aromatik tatlı, bal kokusu karışık; acı tat.",
         "4,5–7,5 × 3,5–5 µm.", "Meşe", ""),
        ("tricholoma_stiparophyllum", "(N. Lund) P. Karst.", "40–140 mm; beyaz – krem, kenarı çoğu zaman oluklu.", "10–25 mm kalın.", "Karmaşık turp-tatlımsı koku (bal değil).",
         "4,5–8 × 3–5,5 µm.", "Huş", ""),
        ("tricholoma_inocybeoides", "A. Pearson", "20–60 mm; gri lifli.", "5–10 (–15) mm kalın; örtü yalnızca gençte görünür.", "Un kokusu.", "4–7 × 2–4 µm.",
         "Yapraklı ağaçlar, özellikle huş; mezarlık ve park", ""),
        ("tricholoma_triste", "(Scop.) Quél.", "20–50 mm; koyu gri pullu, kenarında belirgin yünlü beyaz bölge.", "5–10 mm kalın.", "Un kokusu.",
         "5,5–10 × 3,5–5,5 µm.", "İğne yapraklılar, bazen yapraklılar", ""),
        ("tricholoma_orirubens", "Quél.", "30–100 mm; gri-siyah ince pullu.", "10–25 mm kalın; beyaz, bazen siyah nokta pullu; tabanda miselyum yeşil-sarı.",
         "Sap tabanında et çabuk mavi-yeşil ya da kırmızı lekelenir; un kokusu.", "4–6,5 × 3–5 µm.", "Kayın; killi ya da kireçli toprak",
         " DGfM (2026) yenir saymaktadır; uygulamada temkinli olarak yenmez gösterilir."),
        ("tricholoma_basirubens", "(Bon) A. Riva & Bon", "40–90 (–120) mm; gri pullu.", "8–20 (–25) mm kalın; gri, ince pullu kuşaklı; taban güçlü kızarır, miselyum beyaz.",
         "Un kokusu.", "4,5–7,5 × 3–6 µm.", "Kayın ve meşe; sıcak, killi toprak", ""),
        ("tricholoma_aurantium", "(Schaeff.) Ricken", "70–120 mm; canlı turuncu, yapışkan.", "10–20 (–40) mm kalın; turuncu pullu kuşaklara çatlar.", "Un kokusu, acı tat.",
         "4,5–7 × 3–4,5 µm.", "Yapraklı ve iğne yapraklılar; kireçli toprak", ""),
        ("tricholoma_fulvum", "(DC.) Bigeard & H. Guill.", "30–120 (–150) mm; kızıl kahve, yapışkan.", "4–20 mm kalın; sap eti sarı.", "Un kokusu.",
         "5–7,5 × 3,5–6 µm.", "Huş ve ladin; çoğunlukla turbalı toprak", ""),
        ("tricholoma_albobrunneum", "(Pers.) P. Kumm.", "30–90 mm; kızıl kahve, belirgin ışınsal lifli.", "7–20 mm kalın; üst kısmı beyaz.", "Un kokusu.",
         "4,5–6,5 × 3–4,5 µm.", "Çam; fakir ya da kireçli toprak", ""),
        ("tricholoma_stans", "(Fr.) Sacc.", "50–120 (–150) mm; kahve, damla lekesiz, kenarı oluklu.", "10–35 mm kalın.", "Hafif – güçlü un kokusu.",
         "3,5–6,5 × 3–5 µm.", "Çeşitli iğne yapraklılar", ""),
        ("tricholoma_acerbum", "(Bull.) Quél.", "70–150 (–200) mm; krem-sarı, kenarı oluklu ve içe kıvrık.", "15–40 mm kalın.", "Koku belirsiz; tat acı – yakıcı.",
         "4–6 × 3–5 µm.", "Çoğunlukla meşe; sıcak, kireçli ya da killi toprak", ""),
        ("tricholoma_psammopus", "(Kalchbr.) Quél.", "15–50 (–80) mm; sarı-kahve.", "8–15 mm kalın; pürüzlü.", "Koku belirsiz.", "5–7,5 × 4–6 µm.",
         "Melez (Larix), nadiren diğer iğne yapraklılar; kireçli toprak", ""),
        ("tricholoma_vaccinum", "(Schaeff.) P. Kumm.", "40–80 mm; turuncu-kahve, ortası kaba yünlü pullu.", "10–22 mm kalın; düz – ince pullu.",
         "Koku belirsiz, kesilince un kokusu.", "5–7 × 3,5–5,5 µm.", "İğne yapraklılar, çoğunlukla ladin", ""),
        ("tricholoma_apium", "Jul. Schäff.", "Soluk hardal sarısı – kahve-sarı, keçeli, yaşlıda düzensiz çatlar.", "Kalın.", "Maggi çorbası ya da kereviz kokusu.",
         "3,5–5 × 3–4 µm.", "İğne yapraklılar", " DGfM (2026) yenir saymaktadır; uygulamada temkinli olarak yenmez gösterilir."),
    ]
    for sid, a, cap, stem, flesh, spores, hosts, ek in T:
        k(kart, sid, a, cap, "Sapa girintili (çentikli) bağlı; beyaz-krem ya da sarımsı.", stem, YOK, YOK, flesh, "Spor izi beyaz. Sporlar " + spores,
          EKTO, hosts, "Eylül–Kasım", TNOT + ek)
    k(kart, "tricholomopsis_rutilans", "(Schaeff.) Singer", "(13–) 20–140 mm; sarı zemin üzerinde mor – şarap kırmızısı pulcuklar.", "Sapa bağlı; altın sarısı.",
      "6–25 mm kalın; mor-şarap kırmızısı pullu (yağmurla silinebilir).", YOK, YOK, "Sarı; tat acımsı.", "Spor izi beyaz. Sporlar 5–7,5 × 4,5–6 µm.",
      "Saprotrof (odun)", "İğne yapraklı odun, çoğu zaman toprakla temaslı", "Temmuz–Kasım", "Yenmez sayılır; acımsı ve mide-bağırsak rahatsızlığı yapabilir.")
    k(kart, "rhodotus_palmatus", "(Bull.) Maire", "35–150 mm; somon – mercan pembesi, kaba damar ağıyla kaplı.", "Sapa bağlı; pembemsi.",
      "4–15 mm kalın; eğri, çoğu zaman yan; pembe damlalar akıtabilir.", YOK, YOK, "Lastiksi; acı tat.",
      "Spor izi pembemsi. Sporlar siğilli, 5,5–7 × 5–7 µm.", "Saprotrof (odun)", "Büyük yapraklı ağaç gövdeleri, çoğunlukla karaağaç", "Eylül–Kasım",
      "Yenmez; acıdır. Karaağaç ölümleriyle azalmış, birçok ülkede nadirdir.")
    M = [
        ("melanoleuca_verrucipes", "(Fr.) Singer", "30–100 mm; beyazımsı.", "4–18 mm kalın; beyaz zemin üzerinde siyah nokta pullar.", "Ekşimsi, parfümlü meyve kokusu.",
         "7–10,5 × 4–6 µm, amiloid, siğilli.", "Odun yongası, kompost, döküntü; bozulmuş orman alanları"),
        ("melanoleuca_exscissa", "(Fr.) Singer", "20–70 mm; gri-kahve – beyazımsı, keçeli görünümlü.", "20–60 × 3–7 mm.", "Koku belirsiz (var. iris'te güçlü, tatlı).",
         "8–11 × 5,5–6,5 µm, amiloid, siğilli.", "Orman, bahçe ve çayırlarda bozulmuş toprak"),
        ("melanoleuca_grammopodia", "(Bull.) Murrill", "50–170 mm; pembemsi bej – gri-kahve, etli.", "17–110 × 5–17 mm; boyuna çizgili.", "Hoş olmayan küf kokusu.",
         "7–10 × 4,5–6 µm, amiloid, siğilli.", "Yapraklı orman ve çalılık"),
    ]
    for sid, a, cap, stem, flesh, spores, hosts in M:
        k(kart, sid, a, cap, "Sapa girintili bağlı; beyaz-krem, sık.", stem, YOK, YOK, flesh, "Spor izi beyaz. Sporlar " + spores, SAP, hosts,
          "İlkbahar–sonbahar", "Yenmez sayılır; türleri birbirinden zor ayrılır.")
    k(kart, "dermoloma_cuneifolium", "(Fr.) Singer ex Bon", "10–40 mm; fare grisi, en fazla hafif çizgili.", "Sapa bağlı; gri-beyaz, 23–38 tam lamel.",
      "2–6 mm kalın; beyazımsı.", YOK, YOK, "Un kokusu.", "Spor izi beyaz. Sporlar 4,5–5,5 × 3,5–4 µm.", "Çayır mantarı", "Gübrelenmemiş çayır ve çalılık",
      "Ağustos–Kasım", "Yenmez sayılır; eski çayırların göstergesidir.")
    k(kart, "calocybe_carnea", "(Bull.) Donk", "12–50 mm; gül pembesi.", "Sapa bağlı; beyaz, sık.", "2–5 mm kalın; pembe, tek ya da öbek.", YOK, YOK,
      "Koku belirsiz.", "Spor izi beyaz. Sporlar 3–7 (–8) × 2–3 µm.", SAP, "Çimenlik ve gübrelenmemiş çayırlar", "Ağustos–Kasım",
      "Yenmez sayılır; küçük ve az etlidir.")
