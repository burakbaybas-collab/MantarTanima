"""Mikolojik kartlar, 13. parti (70 tür): yenen ve dikkatle yenen türler (4. bölüm, L–R).
TASLAK; emin olunmayan spor ölçüleri yazılmamıştır."""
from mikoloji_parti10 import k, YOK, EKTO, SAP, PUF

LEP = "Yenir; iyi pişirilmelidir, çiğken mide rahatsızlığı yapabilir. Mor Cortinarius türleriyle (pas kahvesi spor izli, örümcek ağı örtülü) karıştırılmamalıdır."
MAC = "Yenir; yalnızca şapka kullanılır. Ölümcül küçük Lepiota türleri ve zehirli Chlorophyllum molybdites ile karıştırılmamalıdır."
MOR = "Kuzugöbeği. Değerli yenir türdür; çiğ ya da az pişmiş yenirse zehirlidir, iyi pişirilmelidir. İçi boylamasına kesilince tek boşluklu olmalıdır; zehirli Gyromitra (beyin gibi kıvrımlı, içi pamuksu odacıklı) ile karıştırılmamalıdır."
NEO = "Yenir; çiğken zehirlidir, iyi pişirilmelidir. Kırmızı gözenekli ve hızla maviye dönen zehirli Rubroboletus satanas ve Suillellus türleriyle karıştırılmamalıdır."
PLE = "Yenir; kültürü yapılır. Zehirli Omphalotus olearius (turuncu, kütükte) ile karıştırılmamalıdır."
RUS = "Yenir. Russula'larda tadılan küçük parça yakıcı değilse tür yenir olabilir; ancak bu kural yalnızca tür doğru tanınmışsa kullanılmalıdır. Yeşil şapkalılar ölümcül Amanita phalloides ile karıştırılmamalıdır."


def ekle(kart):
    for sid, a, cap, hosts, phen in [
        ("lepista_glaucocana", "(Bres.) Singer", "5–12 cm; dışbükey. Soluk leylak-gri.", "İğne yapraklı ve yapraklı orman", "Ekim–Aralık"),
        ("lepista_irina", "(Fr.) H.E. Bigelow", "5–12 cm; dışbükey. Krem-deri rengi; lameller krem.", "Çayır ve orman kenarı; menekşe kökü kokusu", "Eylül–Kasım"),
        ("lepista_luscina", "(Fr.) Singer", "4–10 cm; dışbükey. Gri-kahve, halkalı desenli.", "Çayır ve otlak", "Eylül–Kasım"),
        ("lepista_saeva", "(Fr.) P.D. Orton", "5–15 cm; dışbükey, etli. Deri rengi; sapı mor lifli.", "Çayır ve otlak; peri halkası oluşturur", "Ekim–Aralık"),
        ("lepista_sordida", "(Schumach.) Singer", "3–8 cm; dışbükey. Soluk mor-leylak, ince.", "Kompost, bahçe, gübreli alanlar", "Temmuz–Kasım"),
        ("lepista_tarda", "(Peck) Murrill", "3–7 cm; dışbükey. Leylak-kahve.", "Gübreli yerler, bahçe", "Eylül–Kasım"),
    ]:
        k(kart, sid, a, cap, "Sapa bağlı-girintili; leylak ya da krem, kolay ayrılır.", "4–8 × 1–2,5 cm; şapka renginde ya da mor lifli.", YOK, YOK,
          "Leylak-beyaz; parfümsü-meyvemsi koku.", "Spor izi soluk pembe.", SAP, hosts, phen, LEP)
    k(kart, "leucoagaricus_leucothites", "(Vittad.) Wasser", "5–10 cm; dışbükey. Beyaz-krem, ipeksi.", "Serbest; beyaz, sonra pembemsi.",
      "6–10 × 0,8–1,5 cm; beyaz, tabanı şişkin.", "Beyaz, hareket edebilen halka.", YOK, "Beyaz.", "Spor izi beyaz-krem.", SAP,
      "Çayır, park, yol kenarı", "Eylül–Kasım",
      "Dikkatle yenir; bazı kişilerde mide rahatsızlığı yapar. Ölümcül beyaz Amanita türleriyle çok kolay karışır (volva kontrol edilmelidir); toplanması önerilmez.")
    k(kart, "leucoagaricus_nympharum", "(Kalchbr.) Bon", "6–12 cm; dışbükey. Beyaz, beyaz pamuksu pullu.", "Serbest; beyaz.",
      "8–15 × 1–1,5 cm; beyaz, tabanı soğanlı.", "Beyaz, hareket edebilen halka.", YOK, "Beyaz, kesilince hafif kızarır.", "Spor izi beyaz.", SAP,
      "Çam ormanları", "Eylül–Kasım", "Dikkatle yenir; ölümcül Amanita ve Lepiota türleriyle karıştırılmamalıdır.")
    k(kart, "leucopaxillus_giganteus", "(Sowerby) Singer", "15–40 cm; huni, iri. Beyaz-krem.", "Sapa inen; krem, sık.",
      "4–8 × 2–5 cm; beyaz, kısa, kalın.", YOK, YOK, "Beyaz, sıkı; un kokusu.", "Spor izi beyaz.", SAP,
      "Çayır, orman kenarı; peri halkası oluşturur", "Ağustos–Kasım", "Eşanlam: Aspropaxillus giganteus. Dikkatle yenir; bazı kişilerde mide rahatsızlığı yapar.")
    for sid, a, cap, hosts in [
        ("lycoperdon_curtisii", "Berk.", "1–3 cm; küre. Beyaz, ince dikencikli.", "Çayır, kumlu toprak"),
        ("lycoperdon_excipuliforme", "(Scop.) Pers.", "8–20 cm yüksekliğinde; topuz-armut, uzun kısır saplı. Beyaz-krem, granüllü.", "Orman kenarı, otlak"),
        ("lycoperdon_lividum", "Pers.", "1–4 cm; küre. Kirli krem-kahve, granüllü.", "Kumlu çayır"),
        ("lycoperdon_marginatum", "Vittad. ex Moris & De Not.", "1–4 cm; küre. Beyaz, dış kabuk parça parça dökülür.", "Çayır, kumlu toprak"),
        ("lycoperdon_molle", "Pers.", "2–5 cm; armut. Kahve, yumuşak dikencikli.", "Yapraklı ve iğne yapraklı orman"),
        ("lycoperdon_nigrescens", "Pers.", "2–5 cm; armut. Kahve-siyah, koyu dikenli.", "İğne yapraklı orman ve fundalık"),
        ("lycoperdon_pratense", "Pers.", "2–5 cm; yassı küre. Beyaz; iç kısmı zarla ayrılır.", "Çayır, otlak, çimenlik"),
        ("lycoperdon_umbrinum", "Pers.", "2–5 cm; armut. Kahve, kahve dikencikli.", "İğne yapraklı orman"),
    ]:
        k(kart, sid, a, cap, "Yok; içte spor kütlesi.", "Kısa kısır taban (bazı türlerde uzun).", YOK, YOK,
          "Gençken beyaz ve sıkı; olgunlukta zeytin-kahve toz.", "Spor kütlesi zeytin-kahve.", "Saprotrof (toprak)", hosts, "Temmuz–Kasım", PUF)
    k(kart, "lyophyllum_decastes", "(Fr.) Singer", "4–12 cm; dışbükey. Gri-kahve, düzgün.", "Sapa bağlı; beyaz-krem, sık.",
      "5–10 × 1–2 cm; beyaz; çok sayıda sap tabanda birleşik.", YOK, YOK, "Beyaz, sıkı.", "Spor izi beyaz.", SAP,
      "Park, yol kenarı, gömülü odun çevresi; öbek hâlinde", "Ağustos–Kasım",
      "Yenir; zehirli Entoloma sinuatum ve Clitocybe türleriyle karıştırılmamalıdır.")
    k(kart, "lyophyllum_shimeji", "(Kawam.) Hongo", "2–6 cm; dışbükey. Gri-kahve.", "Sapa bağlı; beyaz.",
      "3–7 × 1–2 cm; beyaz, tabanı şişkin.", YOK, YOK, "Beyaz, sıkı.", "Spor izi beyaz.", EKTO, "Çam altında kumlu toprak", "Eylül–Kasım",
      "Hon-shimeji. Japonya'da en değerli yabani mantarlardandır.")
    for sid, a, cap, hosts in [
        ("macrolepiota_clelandii", "Grgur.", "5–12 cm; dışbükey. Krem zemin üzerinde kahve pullar.", "Okaliptüs; Avustralya ve Yeni Zelanda"),
        ("macrolepiota_dolichaula", "(Berk. & Broome) Pegler & R.W. Rayner", "8–20 cm; dışbükey. Beyaz-krem, ortası kahve, ince pullu.", "Çayır; Doğu ve Güney Asya"),
        ("macrolepiota_excoriata", "(Schaeff.) Wasser", "6–12 cm; dışbükey. Krem, kabuğu iri pullara ayrılır; kenarı şapkadan taşar.", "Çayır ve tarla"),
        ("macrolepiota_rhodosperma", "Bon", "8–15 cm; dışbükey. Kahve pullu; lameller pembemsi.", "Çayır ve orman kenarı"),
    ]:
        k(kart, sid, a, cap, "Serbest, sapa yakalı; beyaz-krem.", "8–20 × 0,8–1,5 cm; beyaz, tabanı soğanlı.", "Kalın, hareket edebilen halka.", YOK,
          "Beyaz, renk değiştirmez.", "Spor izi beyaz-krem.", SAP, hosts, "Haziran–Ekim", MAC)
    for sid, a, cap, hosts, phen in [
        ("melanoleuca_cognata", "(Fr.) Konrad & Maubl.", "5–12 cm; dışbükey. Okr-kahve, parlak.", "İğne yapraklı orman, kumlu yer", "Mart–Haziran"),
        ("melanoleuca_melaleuca", "(Pers.) Murrill", "4–10 cm; düz, tümsekli. Koyu gri-kahve.", "Çayır, orman kenarı", "Nisan–Kasım"),
        ("melanoleuca_strictipes", "(P. Karst.) Jul. Schäff.", "5–10 cm; düz. Beyaz-krem.", "Dağ çayırları", "Mayıs–Temmuz"),
    ]:
        k(kart, sid, a, cap, "Sapa girintili; beyaz-krem, sık.", "5–10 × 0,8–1,5 cm; beyazımsı, lifli, sert.", YOK, YOK, "Beyazımsı.",
          "Spor izi beyaz-krem.", SAP, hosts, phen, "Dikkatle yenir; türleri birbirinden zor ayrılır, zehirli Entoloma türleriyle karışabilir.")
    for sid, a, hosts in [
        ("meripilus_giganteus", "(Pers.) P. Karst.", "Kayın ve meşe kök boğazı"),
        ("meripilus_sumstinei", "(Murrill) M.J. Larsen & Lombard", "Meşe; Kuzey Amerika'nın doğusu"),
    ]:
        k(kart, sid, a, "30–80 cm; çok sayıda yelpaze biçimli şapkadan oluşan öbek. Kahve, bantlı.", "Gözenekli; beyaz, ellenince siyahlaşır.",
          "Ortak taban.", YOK, YOK, "Beyaz, lifli; ellenince kararır.", "Spor izi beyaz.", "Parazit (kök)", hosts, "Temmuz–Ekim",
          "Yalnızca genç, yumuşak kenarlar yenir; yaşlıda sertleşir.")
    for sid, a, cap, hosts, phen in [
        ("morchella_deliciosa", "Fr.", "3–8 cm; konik başlık. Sarı-gri, petekli; çukurlar boylamasına.", "Yaprak döken ve karışık orman", "Mart–Mayıs"),
        ("morchella_importuna", "M. Kuo, O'Donnell & T.J. Volk", "4–10 cm; konik. Gri-siyah, merdiven gibi düzenli çukurlar.", "Bahçe, odun yongası, malç", "Mart–Mayıs"),
        ("morchella_rufobrunnea", "Guzmán & F. Tapia", "4–12 cm; konik. Gri-sarı, ellenince pembe-turuncu lekelenir.", "Bahçe, malç, odun talaşı", "Ocak–Nisan"),
        ("morchella_semilibera", "DC.", "1–4 cm; küçük başlık, alt yarısı saptan serbest (etek gibi). Kahve.", "Dişbudak, kavak, dere kenarı", "Mart–Mayıs"),
        ("morchella_steppicola", "Zerova", "3–8 cm; yuvarlak, düzensiz petekli. Krem-gri.", "Bozkır, açık otlak", "Nisan–Mayıs"),
        ("morchella_tridentina", "Bres.", "3–8 cm; konik. Soluk sarı-krem, sırtları açık renk.", "Dağlık iğne yapraklı orman", "Nisan–Haziran"),
        ("morchella_vulgaris", "(Pers.) Boud.", "4–10 cm; yuvarlak-oval. Gri-kahve, düzensiz petekli.", "Yaprak döken ağaçlar, bahçe ve park", "Mart–Mayıs"),
    ]:
        k(kart, sid, a, cap, "Yok; spor tabakası petek çukurlarında.", "Beyaz-krem, içi tek boşluk, başlıkla kesintisiz.", YOK, YOK,
          "İnce, mumsu; başlık ve sap tek boşluklu.", "Spor izi krem.", "Saprotrof ve mikorizal geçişli", hosts, phen, MOR)
    k(kart, "mucidula_mucida", "(Schrad.) Pat.", "3–8 cm; dışbükey. Porselen beyazı, çok yapışkan, yarı saydam.", "Sapa bağlı; beyaz, seyrek.",
      "3–7 × 0,3–0,8 cm; beyaz.", "Beyaz, zarsı halka.", YOK, "İnce, beyaz.", "Spor izi beyaz.", "Saprotrof ve zayıf parazit (odun)",
      "Kayın gövdeleri", "Ağustos–Kasım", "Porselen mantarı. Dikkatle yenir; yapışkan tabakası yıkanmalıdır.")
    for sid, a, cap, hosts in [
        ("mycetinis_alliaceus", "(Jacq.) Earle ex A.W. Wilson & Desjardin", "1–4 cm; dışbükey. Krem-kahve; sapı uzun, siyah-kadifemsi.", "Kayın ormanında dal ve yaprak"),
        ("mycetinis_scorodonius", "(Fr.) A.W. Wilson & Desjardin", "1–2 cm; dışbükey. Kızıl-kahve, kuruyunca açılır; sapı kızıl, parlak.", "Çam iğneleri ve ot sapları"),
    ]:
        k(kart, sid, a, cap, "Sapa bağlı; beyaz-krem, seyrek.", "İnce, sert.", YOK, YOK, "İnce; güçlü sarımsak kokusu.", "Spor izi beyaz.", SAP,
          hosts, "Haziran–Ekim", "Sarımsak mantarı. Baharat olarak yenir.")
    for sid, a, cap, stem in [
        ("neoboletus_erythropus", "(Pers.) C. Hahn", "6–15 cm; dışbükey. Koyu kahve, kadifemsi.", "Sarı zemin üzerinde kırmızı noktacıklı; ağ yok."),
        ("neoboletus_praestigiator", "(R. Schulz) Svetash., Gelardi, Simonini & Vizzini", "6–15 cm; dışbükey. Kahve-zeytin.", "Sarı-turuncu, kırmızı noktacıklı."),
        ("neoboletus_xanthopus", "(Klofac & A. Urb.) Klofac & A. Urb.", "6–15 cm; dışbükey. Zeytin-kahve.", "Sarı, sarı noktacıklı."),
    ]:
        k(kart, sid, a, cap, "Gözenekli; kırmızı-turuncu ya da sarı, basınca anında lacivert.", stem, YOK, YOK, "Sarı, kesilince anında koyu maviye döner.",
          "Spor izi zeytin-kahve.", EKTO, "Asidik topraklı yapraklı ve iğne yapraklı orman", "Mayıs–Ekim", NEO)
    k(kart, "pholiota_squarrosoides", "(Peck) Sacc.", "3–10 cm; dışbükey. Krem-sarı, kalkık kahve pullu, yapışkan zeminli.", "Sapa bağlı; beyaz, sonra kahve.",
      "5–10 × 0,8–1,5 cm; pullu.", "Lifli halka izi.", YOK, "Beyaz.", "Spor izi kahve.", "Saprotrof (odun)", "Yaprak döken ağaç gövdeleri", "Eylül–Kasım",
      "Yenir diye bilinse de tüketim kayıtlarının bir kısmında zehirlenme bildirilmiştir (Liu vd. 2021); tüketilmesi önerilmez. Ölümcül Galerina ile karışabilir.")
    for sid, a, cap, hosts, phen, extra in [
        ("pleurotus_calyptratus", "(Lindblad ex Fr.) Sacc.", "4–10 cm; yelpaze. Gri-kahve; gençken lamelleri zarla örtülü.", "Kavak gövdeleri", "Mart–Mayıs", ""),
        ("pleurotus_citrinopileatus", "Singer", "2–6 cm; huni, öbek. Limon sarısı.", "Yapraklı ağaç odunu; Doğu Asya kökenli kültür türü", "Yaz", " Bazı bölgelerde yabana kaçarak yerleşmiştir."),
        ("pleurotus_cornucopiae", "(Paulet) Rolland", "4–12 cm; huni. Krem-okr; lameller sapa ağ gibi iner.", "Karaağaç, meşe gibi yapraklı ağaç kütükleri", "Mayıs–Eylül", ""),
        ("pleurotus_dryinus", "(Pers.) P. Kumm.", "5–15 cm; yelpaze. Beyaz-gri, keçeli.", "Meşe ve diğer yapraklı ağaç gövdeleri", "Eylül–Kasım", " Gençken örtü kalıntısı vardır."),
        ("pleurotus_pulmonarius", "(Fr.) Quél.", "3–10 cm; yelpaze-dil biçimli. Krem-beyaz.", "Yapraklı ağaç odunu", "Haziran–Eylül", ""),
    ]:
        k(kart, sid, a, cap, "Sapa inen; beyaz-krem.", "Kısa, yanal ya da yok.", "Bazı türlerde örtü kalıntısı.", YOK, "Beyaz, yumuşak; hoş koku.",
          "Spor izi beyaz – soluk leylak.", "Saprotrof (odun)", hosts, phen, PLE + extra)
    k(kart, "pluteus_cervinus", "(Schaeff.) P. Kumm.", "4–12 cm; dışbükey-düz. Kahverengi, ince radyal lifli.", "Serbest; beyaz, sonra pembe.",
      "6–12 × 0,8–1,5 cm; beyaz, kahve lifli.", YOK, YOK, "Beyaz, yumuşak; turp kokusu.", "Spor izi pembe.", "Saprotrof (odun)",
      "Çürüyen yapraklı ağaç odunu", "Nisan–Kasım",
      "Geyik mantarı. Zehirsiz olduğu söylense de NAMA kayıtlarında rahatsızlık bildirimleri vardır ve lezzetsizdir; tüketilmesi önerilmez.")
    k(kart, "polyporus_tuberaster", "(Jacq. ex Pers.) Fr.", "5–15 cm; huni. Okr-kahve pullu.", "Gözenekli; beyaz, iri köşeli, sapa iner.",
      "Merkezi, toprak altındaki sklerot (mantar taşı) ya da odundan çıkar.", YOK, YOK, "Beyaz, sert.", "Spor izi beyaz.", "Saprotrof (odun)",
      "Yapraklı orman", "Mayıs–Ekim", "Yalnızca genç örnekler yenir.")
    k(kart, "polyporus_umbellatus", "(Pers.) Fr.", "20–50 cm; çok sayıda yuvarlak şapkadan oluşan dallı öbek. Gri-kahve.", "Gözenekli; beyaz.",
      "Ortak, dallanan beyaz taban; yer altı sklerotundan çıkar.", YOK, YOK, "Beyaz; hoş koku.", "Spor izi beyaz.", "Saprotrof (kök)",
      "Meşe ve kayın dipleri", "Haziran–Eylül", "Yenir; birçok ülkede nadir ve korunur.")
    k(kart, "pseudohydnum_gelatinosum", "(Scop.) P. Karst.", "2–6 cm; dil biçimli, jelatinimsi. Gri-beyaz, saydam.", "Altta yumuşak dikencikler.",
      "Kısa, yanal.", YOK, YOK, "Jelatinimsi.", "Spor izi beyaz.", "Saprotrof (odun)", "İğne yapraklıların çürük odunu", "Eylül–Kasım",
      "Jöle diş mantarı. Çiğ yenebilir; tatsızdır.")
    k(kart, "ramaria_botrytis", "(Pers.) Ricken", "7–15 cm; karnabahar gibi kalın dallı. Beyaz-krem; dal uçları pembe-şarap kırmızısı.",
      "Yok; spor tabakası dal yüzeyinde.", "Kalın, beyaz ortak taban.", YOK, YOK, "Beyaz, sıkı; meyve kokusu.", "Spor izi okr.", EKTO,
      "Kayın ve meşe", "Ağustos–Ekim", "Dikkatle yenir; diğer Ramaria türleri müshil etkili olabileceğinden yalnızca kesin tanınırsa toplanmalıdır.")
    k(kart, "rhodocollybia_asema", "(Fr.) Antonín & Noordel.", "4–8 cm; dışbükey. Gri-kahve, ortası koyu, yağlı görünümlü.", "Sapa bağlı; krem, sık.",
      "5–10 × 0,5–1 cm; gri-kahve, lifli, şişkin taban.", YOK, YOK, "Beyaz.", "Spor izi krem-pembemsi.", SAP, "İğne ve yapraklı orman", "Eylül–Kasım",
      "Dikkatle yenir; bazı kişilerde mide rahatsızlığı yapar.")
    R = [
        ("russula_aeruginea", "Lindblad ex Fr.", "4–9 cm; dışbükey-çukur. Çimen yeşili-gri yeşil.", "Huş"),
        ("russula_aurea", "Pers.", "5–10 cm; dışbükey. Turuncu-kırmızı ve altın sarısı; lamel kenarları sarı.", "Yapraklı orman"),
        ("russula_aurora", "Krombh.", "4–8 cm; dışbükey. Pembe-kırmızı, ortası soluk.", "Yapraklı orman; kireçli toprak"),
        ("russula_caerulea", "Fr.", "4–8 cm; tümsekli. Mor-lacivert; kabuğu acı.", "Çam"),
        ("russula_cessans", "A. Pearson", "4–8 cm; dışbükey. Mor-kırmızı; lameller okr-sarı.", "Çam; kumlu toprak"),
        ("russula_claroflava", "Grove", "5–10 cm; dışbükey. Parlak limon sarısı; et ellenince griye döner.", "Huş; nemli yer"),
        ("russula_decolorans", "(Fr.) Fr.", "5–12 cm; dışbükey. Turuncu-kızıl; et grileşir.", "Çam ve ladin; yosunlu nemli yer"),
        ("russula_delica", "Fr.", "8–15 cm; huni. Beyaz, kirli; lameller beyaz-yeşilimsi.", "Yapraklı ve iğne yapraklı orman"),
        ("russula_graveolens", "Romell", "4–9 cm; dışbükey. Şarap kırmızısı-kahve; yengeç kokusu.", "Meşe"),
        ("russula_grisea", "(Batsch) Fr.", "5–10 cm; dışbükey. Gri-leylak-yeşil tonlu.", "Kayın ve meşe"),
        ("russula_heterophylla", "(Fr.) Fr.", "5–10 cm; dışbükey. Yeşil-zeytin-kahve.", "Yapraklı orman"),
        ("russula_integra", "(L.) Fr.", "5–12 cm; dışbükey. Kızıl-kahve; lameller okr-sarı.", "İğne yapraklılar"),
        ("russula_ionochlora", "Romagn.", "4–8 cm; dışbükey. Leylak-yeşil karışık.", "Kayın"),
        ("russula_mustelina", "Fr.", "6–12 cm; dışbükey, sert. Sarı-kahve (gelincik rengi).", "İğne yapraklı dağ ormanları"),
        ("russula_nitida", "(Pers.) Fr.", "3–6 cm; dışbükey. Mor-kırmızı, kenar çizgili.", "Huş; nemli yer"),
        ("russula_paludosa", "Britzelm.", "6–15 cm; dışbükey. Parlak kırmızı.", "Çam ve ladin; nemli yer"),
        ("russula_parazurea", "Jul. Schäff.", "4–8 cm; dışbükey. Mavi-gri-yeşil, pudralı.", "Meşe ve ıhlamur; park"),
    ]
    for sid, a, cap, hosts in R:
        k(kart, sid, a, cap, "Sapa bağlı; beyaz-krem ya da sarı, kırılgan.", "4–8 × 1–2,5 cm; beyaz, kırılgan (tebeşir gibi).", YOK, YOK,
          "Beyaz, kırılgan; tat yumuşak.", "Spor izi beyaz – sarı.", EKTO, hosts, "Haziran–Ekim", RUS)
