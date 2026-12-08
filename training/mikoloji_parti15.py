"""Mikolojik kartlar, 15. parti (35 tür): toprak yıldızları, saplı puf mantarları ve dikenli Thelephorales.
Kaynak: Læssøe, Petersen, Frøslev & Heilmann-Clausen, Keys to the fungi of temperate Europe (2024): Geastrum, Tulostoma
ve saplı Thelephoraceae anahtarları. Spor ölçüleri süssüzdür (anahtarın verdiği gibi). TASLAK."""
from mikoloji_parti10 import k, YOK, EKTO, SAP

GE = "Yenmez; sert ve lezzetsizdir. Nadir türlerdir, toplanmamalıdır."
TH = "Yenmez; sert ve çoğu acıdır. Birçok ülkede nadir ve koruma altındadır; yaşlı, besince fakir ormanların göstergesidir."
TU = "Yenmez; küçük ve sert yapılıdır. Nadir türlerdir."


def ekle(kart):
    G = [
        ("geastrum_campestre", "Morgan", "Spor topu kısa saplı, yüzeyi pürüzlü; ağız bölgesi oluklu ve belirgin sınırlı. Kollar keçe tabakalı, gençken soluk kil pembesi – şarap kahvesi, sonra kızıl kahve; nemle açılıp kapanır.",
         "Sporlar 4,5–5,7 µm, küre.", "Kumlu, kireçli açık alanlar"),
        ("geastrum_corollinum", "(Batsch) Hollós", "Spor topu sapsız, düz yüzeyli; ağız bölgesi oluklu ve belirgin sınırlı. Kollar nemle açılıp kapanır.",
         "Sporlar 4–4,5 µm, küre.", "Sıcak çalılıklar; çok nadir"),
        ("geastrum_coronatum", "Pers.", "Spor topu 10–35 mm, kısa saplı; ağız bölgesi düz, sınırı belirsiz. Gri – kahve, pembe tonsuz.",
         "Sporlar 4–5 µm, küre, ince süslü.", "Sıcak çalılık, park ve bahçelerde zengin toprak"),
        ("geastrum_elegans", "Vittad.", "Toprak altında oluşur; spor topu sapsız, unlu yüzeyli, ağız bölgesi oluklu. Nemle kapanmaz.",
         "Sporlar 4,5–5,5 µm, küre, siğilli-dikenli.", "Kireçli kum, açık alanlar"),
        ("geastrum_fimbriatum", "Fr.", "Spor topu 10–30 mm, sapsız; ağız bölgesi düz ve sınırı belirsiz (saçaklı). Kollar 5–8, krem – açık kahve.",
         "Sporlar 3–4 µm, küre, seyrek dikenli.", "Çalılık ve ormanlarda zengin, kumlu humus üzerinde döküntü"),
        ("geastrum_fornicatum", "(Huds.) Hook.", "Çanak biçimli bir tabanın üzerinde dört kol üzerinde dik durur (kemerli toprak yıldızı). Spor topu 10–15 mm, koyu; ağız bölgesi düz, sınırı belirsiz.",
         "Sporlar 3,5–4,5 µm, küre, ince dikenli.", "Verimli orman ve çalılıklar, bazen yaşlı ağaç kovukları"),
        ("geastrum_lageniforme", "Vittad.", "Spor topu 10–15 mm, sapsız; ağız bölgesi belirgin sınırlı. 6–9 uzun, sivri ve dar kol.",
         "Sporlar 2,5–3,5 µm, küre.", "Açık ormanlarda kuru toprak"),
        ("geastrum_melanocephalum", "(Czern.) V.J. Staněk", "Spor topu dış duvarsız, tüylü-kahve; kollar iri ve etli. Uzaktan siyah başlı bir yıldız gibi görünür.",
         "Sporlar 4,5–6 µm, küre.", "Sıcak yapraklı orman ve çalılıklarda kireçli toprak"),
        ("geastrum_michelianum", "W.G. Sm.", "Spor topu 20–40 mm, sapsız; çoğu zaman altında kalın etli iç tabakanın çatlamasıyla oluşan yaka. Ağız bölgesi oldukça belirgin.",
         "Sporlar 3,5–4,5 µm, küre.", "Orman, park ve bahçelerde verimli toprak, döküntü ve kompost"),
        ("geastrum_minimum", "Schwein.", "Küçük; spor topu 3–10 mm, kısa saplı, ağız bölgesi belirgin sınırlı. Kollar kıvrık, toprak katılmış keçe tabakalı.",
         "Sporlar 4,5–5,5 µm, küre, seyrek siğilli.", "Kireçli kum, özellikle kumullar"),
        ("geastrum_nanum", "Pers.", "Küçük; spor topu düz yüzeyli, 1 mm'den uzun saplı; ağız bölgesi oluklu.",
         "Sporlar 4,5–5,5 µm, küre, alçak siğilli.", "Kireçli kum"),
        ("geastrum_pectinatum", "Pers.", "Spor topu saplı, tabanı oluklu (tarak gibi); ağız bölgesi oluklu, sivri.",
         "Sporlar 3,5–4,5 µm, küre, uzun düz uçlu dikenli.", "Kireçli toprak, çoğu zaman iğne yapraklılar (ardıç dahil) altında, eski karınca yuvaları"),
        ("geastrum_quadrifidum", "Pers.", "Çanak biçimli taban üzerinde çoğunlukla dört kol üzerinde dik durur. Spor topu 5–10 mm, soluk, ince unlu; ağız bölgesi belirgin sınırlı.",
         "Sporlar (4,5–) 5–6 µm, küre, 0,8 µm yüksek siğilli.", "Kireçli kil üzerinde iğne döküntüsü"),
        ("geastrum_rufescens", "Pers.", "Spor topu 10–30 mm, kısa saplı; ağız bölgesi düz, sınırı belirsiz. Özellikle gençken et pembesi tonlu.",
         "Sporlar 4,5–5,5 µm, küre, kaba siğilli.", "Orman ve çalılıklarda kireçli toprak"),
        ("geastrum_saccatum", "Fr.", "Spor topu 5–20 mm, sapsız, kese gibi derin bir yuvaya oturur; ağız bölgesi belirgin sınırlı. 5–8 kısa, çoğu kıvrık sivri kol.",
         "Sporlar 3,2–4 µm, küre.", "Çalılık, çit ve açık ormanlarda kireçli toprak"),
        ("geastrum_striatum", "DC.", "Spor topu beyaz, unlu, hafif yassı (mercimek biçimli), altında aşağı dönük yaka; ağız bölgesi oluklu.",
         "Sporlar 4–4,5 µm, küre, dikenli.", "Park ve bahçelerde, çoğu zaman egzotik iğne yapraklılar altında bozulmuş toprak"),
    ]
    for sid, a, cap, spores, hosts in G:
        k(kart, sid, a, cap, "Yok; sporlar spor topunun içinde, toz hâlinde.", "Spor topu sapı (varsa) kısa.", YOK, YOK,
          "Gençken içi beyaz; olgunlukta kahve toz ve kolumella.", "Spor kütlesi kahve. " + spores, SAP, hosts, "Yaz–sonbahar (kuru örnekler yıl boyu kalır)", GE)
    k(kart, "myriostoma_coliforme", "(Dicks.) Corda", "Spor topu çok ağızlı (tuzluk gibi) ve tabanında çok sayıda sapçık; kollar geniş, kahve. Avrupa'nın en iri toprak yıldızlarındandır.",
      "Yok; sporlar spor topunun içinde.", "Spor topunu taşıyan çok sayıda ince sapçık.", YOK, YOK, "Olgunlukta kahve toz.",
      "Spor kütlesi kahve. Sporlar 4–5 µm, küre, iri kıvrımlı sırtlı.", SAP, "Sıcak, kireçli topraklı orman ve çalılıklar (güney)",
      "Sonbahar (kuru örnekler yıl boyu kalır)", "Yenmez; çok nadirdir ve birçok ülkede koruma altındadır.")
    P = [
        ("phellodon_confluens", "(Pers.) Pouzar", "Şapka ortası soluk – koyu kahve, yer yer dik keçeli, eşmerkezli bölge belirsiz, kenarı soluk; komşu şapkalar kaynaşır.",
         "Sporlar 3–4,5 × 2,7–4 µm, 0,3 µm'ye kadar dikenli, renksiz.", "Yapraklı ağaçlar (meşe, kayın); besince fakir toprak"),
        ("phellodon_fuligineoalbus", "(J.C. Schmidt) Baird", "Şapka sarımsı – kızıl kahve, eti kırılgan ve kalın; çoğu zaman eninden geniş, ot ve döküntüyü içine alır.",
         "Sporlar 4,2–5,5 × 2,6–3,5 µm, dikenli-siğilli.", "Çam; kumlu toprak; çok nadir"),
        ("phellodon_niger", "(Fr.) P. Karst.", "Şapka ortası derin, süngerimsi, gri-kahve – mavimsi siyah keçeli; dikenler grimsi, mavimsi tonlu.",
         "Sporlar renksiz, dikenli.", "Yapraklı ve iğne yapraklı ormanlar"),
        ("phellodon_tomentosus", "(L.) Banker", "Şapka ortası soluk kahve, kabarık eşmerkezli bölgeli, kenarı soluk; ince etli, sert.",
         "Sporlar 3–4 × 2–3,5 µm, 0,2 µm dikenli.", "İğne yapraklılar; fakir, kumlu toprak"),
        ("phellodon_violascens", "(Alb. & Schwein.) A.M. Ainsw.", "Şapka kil pembesi – şarap grisi, çoğu zaman mor tonlu; eti kırılgan; boyu eninden uzun.",
         "Sporlar 4,5–5,5 × 4–4,5 µm, dikenli.", "Ladin ve köknar; kumlu, belki kireçli ve bozulmuş toprak"),
    ]
    for sid, a, cap, spores, hosts in P:
        k(kart, sid, a, cap, "Dikenli; beyaz – grimsi kahve.", "Kısa, şapka renginde, keçeli.", YOK, YOK,
          "Sert, lifli; kururken belirgin köri (çemen) kokusu.", "Spor izi beyaz. " + spores, EKTO, hosts, "Ağustos–Kasım", TH)
    H = [
        ("hydnellum_aurantiacum", "(Batsch) P. Karst.", "Şapka kahverengi, kenarı beyazımsı; sap eti turuncu.", "Beyazımsı – soluk turuncu.",
         "Sporlar 5,5–6,5 × 4,5–5 µm, çatallı siğilli.", "Hafif koku.", "İğne yapraklılar; fakir ya da kireçli toprak"),
        ("hydnellum_caeruleum", "(Hornem.) P. Karst.", "Şapka kenarı ve şapka eti mavi tonlu; sap eti turuncu.", "Gençken mavimsi beyaz, sonra kahve.",
         "Sporlar 5,5–6 × 3,5–4,5 µm, kahve.", "Un kokusu.", "Ladin ve çam, nadiren köknar ya da kayın; fakir toprak"),
        ("hydnellum_concrescens", "(Pers.) Banker", "Şapka gençken tüylü, sonra düz ve ışınsal lifli; kenara yakın belirgin eşmerkezli bölgeler; komşu şapkalar kaynaşır.",
         "Kahve, kenarı soluk.", "Sporlar 4,5–6 × 3–4,5 µm, düz ya da çatallı siğilli.", "Belirgin koku yok.", "Yapraklı ve iğne yapraklılar; kumlu toprak"),
        ("hydnellum_ferrugineum", "(Fr.) P. Karst.", "Şapka keçeli, ışınsal yapısız; gençken kırmızı damlalar akıtır.", "Kahve.",
         "Sporlar 5,5–6,5 × 3,5–4,5 µm, kaba siğilli.", "Tat yumuşak.", "İğne yapraklılar; fakir, kumlu toprak"),
        ("hydnellum_geogenium", "(Fr.) Banker", "Bütün mantar kükürt sarısı; küçük, kaynaşık şapkalar.", "Sarı.",
         "Sporlar 4,5–5 × 3–3,5 µm, siğilli.", "", "Zengin, belki kireçli ladin ormanları"),
        ("hydnellum_peckii", "Banker", "Şapka gençken beyazımsı, sonra kızıl kahve – gri-kahve, tüylü; gençken iri kırmızı damlalar akıtır (kanayan diş).",
         "Beyazımsı, sonra kahve.", "Sporlar 5–5,5 × 3,5–4 µm, kaba siğilli.", "Çok acı tat.", "İğne yapraklılar; fakir, kumlu toprak"),
        ("hydnellum_scabrosum", "(Fr.) E. Larss., K.H. Larss. & Kõljalg", "Şapka 120 mm'ye kadar, kil pembesi – kızıl kahve; sap tabanı yeşilimsi.", "Kahve.",
         "Sporlar 6–7,5 × 3,5–5 µm, çatallı siğilli.", "Un kokusu ve acı tat.", "Çam ve duglas; fakir toprak"),
        ("hydnellum_spongiosipes", "(Peck) Pouzar", "Şapka keçeli, ışınsal yapısız; sapta kalın, kahve keçe yastık.", "Kahve.",
         "Sporlar 5,5–7 × 4,5–5,5 µm, çatallı siğilli.", "Tat yumuşak.", "Yapraklı ağaçlar"),
        ("hydnellum_suaveolens", "(Scop.) P. Karst.", "Şapka beyazımsı, sap ve diğer kısımlar mavi.", "Beyaz, sonra kahve.",
         "Sporlar 4–5 × 3–3,5 µm, hafif yumrulu süslü.", "Güçlü anason kokusu.", "Zengin, belki kireçli ladin ormanları"),
    ]
    for sid, a, cap, gills, spores, flesh, hosts in H:
        k(kart, sid, a, cap, "Dikenli; " + gills.lower(), "Kısa, kahve, keçeli; içi sert.", YOK, YOK,
          "Sert, deri gibi, ince etli. " + flesh, "Spor izi kahve. " + spores, EKTO, hosts, "Ağustos–Kasım", TH)
    k(kart, "sarcodon_squamosus", "(Schaeff.) Quél.", "Şapka 100–350 mm'ye kadar, uzun süre kubbeli, sonra hafif çukur; ortası iri, dik, koyu kahve pullu.",
      "Dikenli; gri-kahve.", "Kısa, kalın, kahve.", YOK, YOK, "Kalın, gevrek; zayıf koku.", "Spor izi kahve. Sporlar 7–8,5 × 5–5,5 µm, siğilli.", EKTO,
      "Çam ve köknar; kumlu toprak", "Eylül–Kasım", "Ladin altındaki S. imbricatus'a çok benzer (o, çabuk huni biçimini alır). Acımsı ve sindirimi zordur; yenmez sayılır.")
    T = [
        ("tulostoma_brumale", "Pers.", "Spor topu 5–10 mm, deri gibi dış tabakalı; ağız baca gibi yükselmiş, çevresinde sarı – turuncu-kahve halka.",
         "Sap soluk kahve, boyuna lifli.", "Sporlar 3,5–4,5 (–5) µm.", "Kumul, endüstri alanları ve set üzerinde, özellikle Syntrichia yosunları arasında"),
        ("tulostoma_fimbriatum", "Fr.", "Spor topu 10–15 mm, çoğu zaman altında kumla karışık dış tabaka kalıntısından yaka; ağız düz, kabarık.",
         "Sap sarımsı – gri-kahve, sağlam, boyuna oluklu.", "Sporlar 4–6 × 4–5 µm, sık, birleşik siğilli.", "Kumlu, kireçli toprak; endüstri alanları, kıyı"),
        ("tulostoma_melanocyclum", "Bres.", "Spor topu 5–10 mm, önce turuncu-kahve, sonra soluk pembemsi; ağız çevresinde koyu kahve – siyahımsı halka.",
         "Sap yaşlıda çok koyu kahve.", "Sporlar 4,5–6 µm, belirgin siğilli-dikenli.", "Kireçli kumullar; çok nadir"),
    ]
    for sid, a, cap, stem, spores, hosts in T:
        k(kart, sid, a, cap, "Yok; sporlar spor topunun içinde.", stem, YOK, YOK, "Olgunlukta kahve toz.",
          "Spor kütlesi kahve. " + spores, SAP, hosts, "Sonbahar–kış (kuru örnekler yıl boyu kalır)", TU)
