"""Mikolojik kartlar, 3. parti (50 tür): kalan zehirli türler (1. bölüm).
mikoloji_data.py tarafından içe aktarılır. TASLAK veri; emin olunmayan ölçüler yazılmamıştır.
"""
YOK = "Yok"
MUSKARIN = "Muskarin"
IBOTENIK = "İbotenik asit ve muskimol"
MIDE = "Mide-bağırsak zehirlenmesi yapar."


def ekle(kart):
    kart("amanita_regalis", author="(Fr.) Michael",
         cap="10–20 cm; dışbükey-düz. Ciğer kahvesi, üzerinde sarımsı-beyaz siğiller; kenar çizgili.",
         gills="Serbest, sık, beyaz – krem.", stem="10–20 × 2–3 cm; beyazımsı-sarı; tabanı soğanlı.",
         ring="Zarsı, sarımsı beyaz.", volva="Soğan üzerinde sarımsı pul kuşakları.",
         flesh="Beyaz, şapka derisi altında sarı-kahve.",
         spores="Spor izi beyaz. Sporlar 9–12 × 6,5–8 µm; geniş elipsoit, düz.", reactions="Sporlar amiloit değil.",
         lifestyle="Ektomikorizal", hosts="Ladin, huş; kuzey ve dağ ormanları", phenology="Ağustos–Ekim",
         toxins=IBOTENIK, tox_note="Kahverengi sinek mantarı olarak da anılır; panterin sendromu yapar.")

    kart("amanita_porphyria", author="Alb. & Schwein.",
         cap="4–10 cm; dışbükey-düz. Gri-kahve, mor tonlu; üzerinde gri yamalar.",
         gills="Serbest, beyaz.", stem="6–12 × 1–1,5 cm; beyazımsı-gri.",
         ring="İnce, grimsi halka.", volva="Keskin kenarlı soğan üzerinde dar, grimsi yaka.",
         flesh="Beyaz; çiğ patates kokusu.",
         spores="Spor izi beyaz. Sporlar 8–10 µm; küremsi, düz.", reactions="Sporlar amiloit.",
         lifestyle="Ektomikorizal", hosts="İğne yapraklı ormanlar (çam, ladin); asidik toprak", phenology="Ağustos–Ekim",
         toxins="Bufotenin benzeri bileşikler (az miktarda)", tox_note="Zehirli sayılır; ölümcül A. phalloides ile aynı bölümde (amiloit sporlu) yer alır.")

    kart("amanita_echinocephala", author="(Vittad.) Quél.",
         cap="8–20 cm; dışbükey. Beyaz – kirli beyaz, üzerinde sivri piramit biçimli siğiller.",
         gills="Serbest; beyaz, yeşilimsi-sarımsı yansımalı.", stem="8–15 × 1,5–3 cm; beyaz, pullu.",
         ring="Zarsı, beyaz, kolay yırtılan halka.", volva="Toprağa gömülü, köklü soğan üzerinde siğilli kuşaklar.",
         flesh="Beyaz; hoş olmayan, keskin koku.",
         spores="Spor izi beyaz-krem. Sporlar 9–12 × 6–8 µm; elipsoit, düz.", reactions="Sporlar amiloit.",
         lifestyle="Ektomikorizal", hosts="Meşe, kayın; kireçli, ılık topraklar", phenology="Temmuz–Ekim",
         toxins="Kesin bilinmiyor", tox_note="Beyaz Amanita'lar hiçbir koşulda yenmemelidir.")

    kart("agaricus_moelleri", author="Wasser",
         cap="5–12 cm; dışbükey, sonra düz. Beyazımsı zemin üzerinde gri-kara pulcuklar; ortası koyu.",
         gills="Serbest, sık; gri-pembe, sonra kara kahve.", stem="6–12 × 1–1,5 cm; beyaz, tabanı soğanlı.",
         ring="Büyük, sarkık halka.", volva=YOK,
         flesh="Beyaz; sap tabanı kesilince sararır. Fenol (mürekkep) kokusu.",
         spores="Spor izi kara kahve. Sporlar 4,5–6 × 3–4 µm; elipsoit, düz.",
         lifestyle="Saprotrof", hosts="Yapraklı orman, park", phenology="Temmuz–Kasım",
         toxins="Fenollü bileşikler", tox_note=MIDE + " Eşanlam: Agaricus placomyces (Avrupa'daki anlamıyla).")

    kart("echinoderma_asperum", author="(Pers.) Bon",
         cap="5–12 cm; dışbükey. Kahverengi zemin üzerinde dik, sivri, kolay dökülen pullar.",
         gills="Serbest, çok sık, çatallı; beyaz.", stem="6–12 × 1–1,5 cm; beyazımsı, alt kısmı kahve pullu.",
         ring="Zarsı, beyaz halka; alt yüzü pullu.", volva=YOK,
         flesh="Beyaz; keskin, lastiğimsi koku.",
         spores="Spor izi beyaz. Sporlar 6–8 × 2,5–3,5 µm; silindirik, düz.", reactions="Sporlar dekstrinoit.",
         lifestyle="Saprotrof", hosts="Park, bahçe, besince zengin orman toprağı", phenology="Ağustos–Kasım",
         toxins="Kesin bilinmiyor", tox_note="Alkolle birlikte yenince koprin benzeri tepki (kızarma, çarpıntı) bildirilmiştir. Eşanlam: Lepiota aspera.")

    kart("lactarius_zonarius", author="(Bull.) Fr.",
         cap="5–12 cm; ortası çukur. Okr-turuncu, koyu halka kuşaklı; kenar içe kıvrık, tüysüz.",
         gills="Sapa bağlı, sık; krem-okr.", stem="3–5 × 1,5–2,5 cm; kısa, açık renkli.",
         ring=YOK, volva=YOK, flesh="Beyaz. Süt beyaz, değişmez; çok acı-yakıcı.",
         spores="Spor izi krem. Sporlar 7–9 × 6–7 µm; amiloit süslü.",
         lifestyle="Ektomikorizal", hosts="Meşe; ılık, kireçli topraklar", phenology="Ağustos–Kasım",
         toxins="Acı reçinemsi bileşikler", tox_note=MIDE)

    kart("lactarius_chrysorrheus", author="Fr.",
         cap="4–9 cm; ortası çukur. Soluk somon – turuncu-krem, belirsiz koyu lekeli halkalar.",
         gills="Sapa bağlı, sık; krem.", stem="4–7 × 1–1,5 cm; açık renkli.",
         ring=YOK, volva=YOK, flesh="Beyaz. Süt beyaz, birkaç saniyede kükürt sarısına döner; acı.",
         spores="Spor izi krem. Sporlar 6,5–8 × 5,5–6,5 µm; amiloit süslü.",
         lifestyle="Ektomikorizal", hosts="Meşe, kestane", phenology="Ağustos–Kasım",
         toxins="Acı reçinemsi bileşikler", tox_note=MIDE)

    kart("lactarius_turpis", author="(Weinm.) Fr.",
         cap="6–20 cm; ortası çukur. Koyu zeytin kahvesi – kara yeşil, yapışkan; kenar keçemsi.",
         gills="Sapa bağlı, sık; krem, ezilince kahve lekelenir.", stem="4–7 × 1,5–2,5 cm; zeytin kahvesi, yapışkan.",
         ring=YOK, volva=YOK, flesh="Beyazımsı. Süt beyaz; çok acı.",
         spores="Spor izi krem. Sporlar 6–8 × 5–6,5 µm; amiloit süslü.",
         reactions="Şapka derisi amonyak ya da KOH ile mor olur.",
         lifestyle="Ektomikorizal", hosts="Huş", phenology="Ağustos–Kasım",
         toxins="Nekatorin (mutajenik bileşik)", tox_note="Bazı ülkelerde haşlanarak yenmesine rağmen mutajenik bileşik içerdiği için önerilmez.")

    kart("lactarius_scrobiculatus", author="(Scop.) Fr.",
         cap="8–20 cm; ortası çukur. Altın sarısı, yapışkan; kenar tüylü-saçaklı.",
         gills="Sapa bağlı, sık; krem.", stem="3–6 × 2–3 cm; kısa, kalın, üzerinde parlak sarı çukurcuklar.",
         ring=YOK, volva=YOK, flesh="Beyaz. Süt beyaz, hızla kükürt sarısına döner; acı.",
         spores="Spor izi krem. Sporlar 7–9 × 5,5–7 µm; amiloit süslü.",
         lifestyle="Ektomikorizal", hosts="Ladin, göknar; dağ ormanları", phenology="Ağustos–Ekim",
         toxins="Acı reçinemsi bileşikler", tox_note=MIDE)

    kart("lactarius_helvus", author="(Fr.) Fr.",
         cap="5–12 cm; düz, ortası hafif çukur. Gri-tarçın, kuru, ince keçemsi.",
         gills="Sapa bağlı-hafif inen; krem-okr.", stem="5–9 × 1–2 cm; şapka renginde.",
         ring=YOK, volva=YOK, flesh="Süt su gibi berrak. Kuruyunca güçlü çemen otu – kâri kokusu.",
         spores="Spor izi krem. Sporlar 6–8,5 × 5,5–7 µm; amiloit süslü.",
         lifestyle="Ektomikorizal", hosts="Çam, ladin, huş; nemli, yosunlu, turbalık yerler", phenology="Ağustos–Ekim",
         toxins="Kesin bilinmiyor", tox_note=MIDE)

    kart("lactarius_pubescens", author="Fr.",
         cap="3–8 cm; ortası çukur. Soluk pembemsi-krem, belirsiz kuşaklı; kenar içe kıvrık, yoğun tüylü.",
         gills="Sapa bağlı, sık; soluk pembe-krem.", stem="2–4 × 1–1,5 cm; kısa, açık renkli.",
         ring=YOK, volva=YOK, flesh="Beyaz. Süt beyaz, değişmez; çok acı.",
         spores="Spor izi krem. Sporlar 6–8 × 5–6,5 µm; amiloit süslü.",
         lifestyle="Ektomikorizal", hosts="Huş; kumlu, açık alanlar", phenology="Ağustos–Ekim",
         toxins="Acı reçinemsi bileşikler", tox_note=MIDE + " L. torminosus'un daha soluk renkli yakınıdır.")

    kart("tricholoma_sulphureum", author="(Bull.) P. Kumm.",
         cap="3–8 cm; dışbükey-düz. Kükürt sarısı, ortası kahvemsi tonlu.",
         gills="Sapa girintili bağlı, kalın, seyrek; kükürt sarısı.", stem="5–10 × 0,6–1,2 cm; sarı, lifli.",
         ring=YOK, volva=YOK, flesh="Kükürt sarısı; çok güçlü havagazı – katran kokusu.",
         spores="Spor izi beyaz. Sporlar 8–11 × 5–6,5 µm; badem-elipsoit, düz.",
         lifestyle="Ektomikorizal", hosts="Meşe, kayın; bazen iğne yapraklılar", phenology="Ağustos–Kasım",
         toxins="Kesin bilinmiyor", tox_note=MIDE + " Havagazı kokusu tanımada en önemli özelliktir.")

    kart("tricholoma_ustale", author="(Fr.) P. Kumm.",
         cap="4–9 cm; dışbükey-düz. Kestane – kızıl kahve, nemliyken yapışkan.",
         gills="Sapa girintili bağlı; beyaz, yaşlıda kızıl kahve lekeli.", stem="4–8 × 1–1,5 cm; beyaz, aşağısı kahve lifli.",
         ring=YOK, volva=YOK, flesh="Beyaz; acımsı tat.",
         spores="Spor izi beyaz. Sporlar 6–7,5 × 4–5,5 µm; elipsoit, düz.",
         lifestyle="Ektomikorizal", hosts="Kayın", phenology="Eylül–Kasım",
         toxins="Kesin bilinmiyor", tox_note=MIDE)

    kart("tricholoma_sejunctum", author="(Sowerby) Quél.",
         cap="4–10 cm; konik-tümsekli, sonra düz. Sarı-yeşilimsi zemin üzerinde koyu ışınsal lifler.",
         gills="Sapa girintili bağlı; beyaz, kenarlarda sarımsı.", stem="5–9 × 1–2 cm; beyaz, sarımsı tonlu.",
         ring=YOK, volva=YOK, flesh="Beyaz; un kokusu, acımsı tat.",
         spores="Spor izi beyaz. Sporlar 5–7 × 4–5,5 µm; elipsoit, düz.",
         lifestyle="Ektomikorizal", hosts="Meşe, kayın; bazen iğne yapraklılar", phenology="Eylül–Kasım",
         toxins="Kesin bilinmiyor", tox_note=MIDE + " Sarıkarakız (T. equestre) ile karıştırılır.")

    kart("tricholoma_virgatum", author="(Fr.) P. Kumm.",
         cap="4–8 cm; belirgin sivri konik. Gümüşi gri, koyu ışınsal çizgili.",
         gills="Sapa girintili bağlı; beyaz-gri.", stem="5–10 × 1–1,5 cm; beyaz-gri.",
         ring=YOK, volva=YOK, flesh="Beyaz-gri; topraksı koku, acı-yakıcı tat.",
         spores="Spor izi beyaz. Sporlar 6–7,5 × 5–6 µm; elipsoit, düz.",
         lifestyle="Ektomikorizal", hosts="Ladin, çam; asidik toprak", phenology="Eylül–Kasım",
         toxins="Kesin bilinmiyor", tox_note=MIDE + " Yenir Tricholoma terreum ile karıştırılır; acı tadı ve sivri tepesi ayırt edicidir.")

    kart("hygrocybe_conica", author="(Schaeff.) P. Kumm.",
         cap="2–5 cm; sivri konik. Turuncu-kırmızı – sarı; ezilince ve yaşlandıkça tamamen kararır.",
         gills="Sapa yakın serbest; açık sarı-gri, kararır.", stem="4–8 × 0,4–1 cm; sarı-turuncu, lifli, kararır.",
         ring=YOK, volva=YOK, flesh="İnce, mumsu; kararır.",
         spores="Spor izi beyaz. Sporlar 8–12 × 5–7 µm; elipsoit, düz.",
         lifestyle="Saprotrof (çayır)", hosts="Gübresiz çayır, mera, çimenlik", phenology="Haziran–Kasım",
         toxins="Kesin bilinmiyor", tox_note="Zayıf zehirli olduğu düşünülür; kararma özelliğiyle kolay tanınır.")

    kart("pseudosperma_rimosum", author="(Bull.) Matheny & Esteve-Rav.",
         cap="3–8 cm; konik-tümsekli. Saman sarısı – açık kahve, ışınsal lifli, kenardan yarılır.",
         gills="Sapa yakın serbest; açık gri, sonra zeytin kahvesi.", stem="4–8 × 0,5–1 cm; beyazımsı, soğansız.",
         ring=YOK, volva=YOK, flesh="Beyaz; meni kokusu.",
         spores="Spor izi kahve. Sporlar 10–14 × 6–7,5 µm; fasulye biçimli, düz.",
         lifestyle="Ektomikorizal", hosts="Yapraklı ve iğne yapraklı ormanlar, park", phenology="Haziran–Kasım",
         toxins=MUSKARIN, tox_note="Eşanlam: Inocybe rimosa, I. fastigiata. Muskarin zehirlenmesi yapar.")

    kart("stropharia_aeruginosa", author="(Curtis) Quél.",
         cap="3–8 cm; dışbükey-düz. Mavi-yeşil, çok yapışkan, üzerinde beyaz pulcuklar; yaşlıda sararır.",
         gills="Sapa bağlı; gri-mor, sonra kara kahve, kenarı beyaz.", stem="4–8 × 0,5–1 cm; mavi-yeşil, halkanın altı pulcuklu.",
         ring="Belirgin, kenarı koyu halka.", volva=YOK, flesh="Beyazımsı-mavi.",
         spores="Spor izi mor-kahve. Sporlar 7–9 × 4–5 µm; elipsoit, çimlenme gözenekli.",
         lifestyle="Saprotrof", hosts="Orman çöpü, çürüyen dal, çimenlik", phenology="Ağustos–Kasım",
         toxins="Kesin bilinmiyor", tox_note="Şüpheli sayılır; yenmemelidir.")

    kart("megacollybia_platyphylla", author="(Pers.) Kotl. & Pouzar",
         cap="5–15 cm; dışbükey-düz. Gri-kahve, koyu ışınsal çizgili.",
         gills="Sapa girintili bağlı, çok geniş ve seyrek; beyaz.", stem="6–12 × 1–2 cm; beyaz-gri, lifli.",
         ring=YOK, volva=YOK, flesh="Beyaz, ince; tabanda kalın beyaz kök kordonları.",
         spores="Spor izi beyaz. Sporlar 7–9 × 5,5–7 µm; geniş elipsoit, düz.",
         lifestyle="Saprotrof, odun çürükçülü", hosts="Çürüyen yapraklı ağaç kütükleri ve gömülü odun", phenology="Mayıs–Kasım",
         toxins="Kesin bilinmiyor", tox_note=MIDE)

    kart("coprinopsis_picacea", author="(Bull.) Redhead, Vilgalys & Moncalvo",
         cap="5–8 cm yüksek; yumurta, sonra çan. Kara-kahve zemin üzerinde beyaz yamalar (saksağan deseni).",
         gills="Serbest, sık; beyaz, sonra siyah, eriyerek akar.", stem="10–25 × 0,8–1,5 cm; beyaz, içi boş, tabanı şişkin.",
         ring=YOK, volva=YOK, flesh="İnce; hoş olmayan koku.",
         spores="Spor izi siyah. Sporlar 13–17 × 10–12 µm; elipsoit, çimlenme gözenekli.",
         lifestyle="Saprotrof", hosts="Kayın ormanları; kireçli toprak", phenology="Eylül–Kasım",
         toxins="Kesin bilinmiyor", tox_note=MIDE)

    kart("hapalopilus_rutilans", author="(Pers.) Murrill",
         cap="3–10 cm; yarım daire raf. Tarçın-turuncu, kadifemsi.",
         gills="Lamel yerine küçük gözenekler; tarçın rengi.", stem="Sapsız, odun üzerine yan bağlı.",
         ring=YOK, volva=YOK, flesh="Tarçın rengi, yumuşak-süngerimsi.",
         spores="Spor izi beyaz. Sporlar 3,5–5 × 2–2,5 µm; elipsoit, düz.",
         reactions="Bütün mantar KOH ile parlak mor-leylak olur (ayırt edici).",
         lifestyle="Saprotrof, odun çürükçülü", hosts="Ölü yapraklı ağaç dalları (meşe, huş)", phenology="Yıl boyu",
         toxins="Poliporik asit", tox_note="Böbrek hasarı ve sinir sistemi belirtileri yapan zehirlenmeler bildirilmiştir.")

    kart("helvella_lacunosa", author="Afzel.",
         cap="2–6 cm; düzensiz, loblu eyer biçimli. Gri – kara.",
         gills="Lamel yok; sporlar şapka yüzeyindeki askuslarda.", stem="3–8 × 1–2 cm; gri, derin oluklu, odacıklı.",
         ring=YOK, volva=YOK, flesh="İnce, mumsu, kırılgan.",
         spores="Sporlar 15–20 × 9–12 µm; elipsoit, tek iri yağ damlalı.",
         lifestyle="Saprotrof / mikorizal", hosts="Yapraklı ve iğne yapraklı ormanlar, yanık alanlar", phenology="Ağustos–Kasım",
         toxins="Kesin bilinmiyor (çiğken zehirli)", tox_note="Çiğ ya da az pişmiş yenince mide-bağırsak zehirlenmesi yapar.")

    kart("mycena_rosea", author="Gramberg",
         cap="2–6 cm; çan, sonra düz-tümsekli. Pembe – gül rengi, nemliyken çizgili.",
         gills="Sapa bağlı; beyazımsı-pembe.", stem="4–9 × 0,4–1 cm; beyaz-pembe, içi boş.",
         ring=YOK, volva=YOK, flesh="İnce, beyaz; güçlü turp kokusu.",
         spores="Spor izi beyaz. Sporlar 6–9 × 3–4,5 µm; elipsoit, düz.", reactions="Sporlar amiloit.",
         lifestyle="Saprotrof", hosts="Kayın ve meşe ormanlarında yaprak çöpü", phenology="Temmuz–Kasım",
         toxins=MUSKARIN, tox_note="M. pura'nın pembe yakınıdır; muskarin içerir.")

    kart("sarcosphaera_coronaria", author="(Jacq.) J. Schröt.",
         cap="5–15 cm; önce toprak altında içi boş top, sonra yüzeyde yıldız gibi yarılan kadeh. İç yüz leylak-mor, dış yüz beyaz.",
         gills="Lamel yok; sporlar iç yüzdeki askuslarda.", stem="Sapsız.",
         ring=YOK, volva=YOK, flesh="Beyaz, kırılgan.",
         spores="Sporlar 15–18 × 8–9 µm; elipsoit, iki yağ damlalı.",
         lifestyle="Mikorizal / saprotrof", hosts="İğne yapraklı ormanlar; kireçli toprak", phenology="Nisan–Haziran",
         toxins="Topraktan biriktirilen arsenik bileşikleri", tox_note="Çiğ yenince ölümle sonuçlanan zehirlenme bildirilmiştir; yenmemelidir.")

    kart("tapinella_panuoides", author="(Fr.) E.-J. Gilbert",
         cap="2–10 cm; yelpaze – istiridye biçimli. Okr-kahve, kadifemsi.",
         gills="Tabana doğru inen, sık, çatallı ve kıvrımlı; turuncu-sarı.", stem="Sapsız ya da çok kısa.",
         ring=YOK, volva=YOK, flesh="Açık sarı, yumuşak.",
         spores="Spor izi sarı-kahve. Sporlar 4–6 × 3–4 µm; elipsoit, düz.",
         lifestyle="Saprotrof, odun çürükçülü (kahverengi çürüklük)", hosts="İğne yapraklı kütük, kereste, ahşap yapılar", phenology="Temmuz–Kasım",
         toxins="Kesin bilinmiyor", tox_note="Zehirli sayılır. Eşanlam: Paxillus panuoides.")

    kart("scleroderma_areolatum", author="Ehrenb.",
         cap="2–4 cm; yuvarlak-yumru. Sarı-kahve, ince kabuk; üzerinde koyu halkalı küçük pullar.",
         gills="Lamel yok; içi (gleba) kısa sürede mor-siyah toz.", stem="Kısa, kök gibi miselyum tabanı.",
         ring=YOK, volva=YOK, spores="Sporlar 9–14 µm; küresel, uzun dikenli.",
         lifestyle="Ektomikorizal", hosts="Meşe ve diğer yapraklılar; nemli yerler", phenology="Temmuz–Kasım",
         toxins="Kesin bilinmiyor", tox_note=MIDE + " Puf mantarlarından içinin erken kararmasıyla ayrılır.")

    kart("scleroderma_verrucosum", author="(Bull.) Pers.",
         cap="3–7 cm; armut-yumru. Sarı-kahve, ince kabuk, ince kahve siğilli.",
         gills="Lamel yok; içi mor-siyah, beyaz damarlı.", stem="Belirgin, kıvrımlı, sap gibi uzun taban.",
         ring=YOK, volva=YOK, spores="Sporlar 9–13 µm; küresel, dikenli.",
         lifestyle="Ektomikorizal", hosts="Yapraklı orman, kumlu yol kenarları", phenology="Temmuz–Kasım",
         toxins="Kesin bilinmiyor", tox_note=MIDE)

    kart("scleroderma_bovista", author="Fr.",
         cap="2–6 cm; düzensiz yumru. Sarımsı-kahve, düz ya da çatlak, ince-orta kabuklu.",
         gills="Lamel yok; içi zeytin-siyah toz.", stem="Kısa, kökümsü taban.",
         ring=YOK, volva=YOK, spores="Sporlar 10–16 µm; küresel, ağ biçimli süslü.",
         lifestyle="Ektomikorizal", hosts="Kumlu toprak, yol kenarı, açık orman", phenology="Temmuz–Kasım",
         toxins="Kesin bilinmiyor",
         tox_note=MIDE + " Yenir Bovista türleriyle karıştırılır: Bovista'nın içi gençken baştan sona beyazdır; ikiye kesip kontrol edin.")

    kart("panaeolus_papilionaceus", author="(Bull.) Quél.",
         cap="1,5–4 cm; yarımküre-çan. Gri – açık kahve; kenarında beyaz, diş gibi velum parçaları.",
         gills="Sapa bağlı; gri, siyah benekli (alaca).", stem="6–12 × 0,2–0,4 cm; ince, gri-kahve.",
         ring=YOK, volva=YOK, flesh="İnce.",
         spores="Spor izi siyah. Sporlar 13–18 × 9–12 µm; limon biçimli, düz.",
         lifestyle="Saprotrof", hosts="At ve inek gübresi, gübreli çayır", phenology="Mayıs–Kasım",
         toxins="Kesin bilinmiyor (bazı örneklerde psikoaktif madde bildirilmiştir)", tox_note="Yenmemelidir.")

    kart("lepiota_clypeolaria", author="(Bull.) P. Kumm.",
         cap="3–7 cm; çan, sonra düz. Ortası kahve, geri kalanı krem zemin üzerinde pamuksu-yünlü pulcuklar.",
         gills="Serbest, beyaz-krem.", stem="5–10 × 0,4–0,8 cm; halka bölgesinin altı yoğun pamuksu-yünlü.",
         ring="Pamuksu, belirsiz halka bölgesi.", volva=YOK, flesh="Beyaz; hafif meyvemsi koku.",
         spores="Spor izi beyaz. Sporlar 12–18 × 4,5–6 µm; iğ biçimli, düz.", reactions="Sporlar dekstrinoit.",
         lifestyle="Saprotrof", hosts="Yapraklı ve iğne yapraklı orman çöpü", phenology="Ağustos–Kasım",
         toxins="Kesin bilinmiyor", tox_note="Zehirli sayılır; küçük Lepiota'ların hiçbiri yenmemelidir.")

    kart("rubroboletus_rhodoxanthus", author="(Krombh.) Kuan Zhao & Zhu L. Yang",
         cap="8–20 cm; dışbükey. Beyazımsı-pembe, kenarlara doğru pembe-kırmızı tonlu.",
         gills="Lamel yerine gözenek: kırmızı, dokununca maviye döner.", stem="6–12 × 3–5 cm; sarı zemin üzerinde kırmızı ağ deseni.",
         ring=YOK, volva=YOK, flesh="Limon sarısı; şapkada kesilince mavileşir, sapta pek değişmez.",
         spores="Spor izi zeytin kahvesi. Sporlar 11–15 × 4–5,5 µm; iğ biçimli.",
         lifestyle="Ektomikorizal", hosts="Meşe, kayın; kireçli, ılık topraklar", phenology="Temmuz–Eylül",
         toxins="Kesin bilinmiyor", tox_note=MIDE + " Kırmızı gözenekli boletlerin hiçbiri yenmemelidir.")

    kart("rubroboletus_legaliae", author="(Pilát & Dermek) Della Magg. & Trassin.",
         cap="8–20 cm; dışbükey. Gri-pembe – somon, kadifemsi.",
         gills="Lamel yerine gözenek: turuncu-kırmızı, ezilince maviye döner.", stem="6–15 × 3–5 cm; sarı-pembe, kırmızı ağ desenli.",
         ring=YOK, volva=YOK, flesh="Açık sarı, kesilince maviler; hindiba (kuru ot) kokusu.",
         spores="Spor izi zeytin kahvesi. Sporlar 11–15 × 4,5–6 µm; iğ biçimli.",
         lifestyle="Ektomikorizal", hosts="Meşe, kayın, kestane; asidik toprak", phenology="Temmuz–Eylül",
         toxins="Kesin bilinmiyor", tox_note=MIDE + " R. satanas ile karıştırılır.")

    kart("cortinarius_semisanguineus", author="(Fr.) Gillet",
         cap="2–6 cm; dışbükey-tümsekli. Okr – sarı-kahve, ince lifli.",
         gills="Sapa bağlı, sık; kan kırmızısı (ayırt edici).", stem="4–8 × 0,4–0,8 cm; sarımsı-okr.",
         ring="Yok; sarımsı kortina izi.", volva=YOK, flesh="Sarımsı; turp kokusu.",
         spores="Spor izi pas kahvesi. Sporlar 6–8 × 4–5 µm; elipsoit, ince siğilli.",
         lifestyle="Ektomikorizal", hosts="Çam, ladin, huş; asidik toprak", phenology="Ağustos–Ekim",
         toxins="Antrakinon pigmentleri; orellanin içermediği düşünülse de kesin değil",
         tox_note="Cortinarius cinsinde ölümcül türler bulunduğundan hiçbiri yenmemelidir. Eşanlam: Dermocybe semisanguinea.")

    kart("cortinarius_sanguineus", author="(Wulfen) Gray",
         cap="2–5 cm; dışbükey. Baştan sona kan kırmızısı, ipeksi lifli.",
         gills="Sapa bağlı; koyu kan kırmızısı.", stem="3–6 × 0,3–0,6 cm; kan kırmızısı.",
         ring="Yok; kırmızı kortina izi.", volva=YOK, flesh="Kırmızı; turp kokusu.",
         spores="Spor izi pas kahvesi. Sporlar 6–9 × 4–5,5 µm; elipsoit, ince siğilli.",
         lifestyle="Ektomikorizal", hosts="Ladin, çam; nemli, yosunlu topraklar", phenology="Ağustos–Ekim",
         toxins="Antrakinon pigmentleri", tox_note="Zehirli sayılır; Cortinarius türleri yenmemelidir. Eşanlam: Dermocybe sanguinea.")

    kart("cortinarius_bolaris", author="(Pers.) Fr.",
         cap="3–7 cm; dışbükey. Beyazımsı zemin üzerinde bakır-kırmızı pulcuklar.",
         gills="Sapa bağlı; açık kahve, sonra pas.", stem="4–8 × 0,6–1,2 cm; beyazımsı, kırmızı pulcuklu kuşaklı.",
         ring="Yok; kortina izi.", volva=YOK, flesh="Beyazımsı, kesilince sap tabanında sararır.",
         spores="Spor izi pas kahvesi. Sporlar 6–7,5 × 4,5–5,5 µm; geniş elipsoit, siğilli.",
         lifestyle="Ektomikorizal", hosts="Kayın, meşe; asidik toprak", phenology="Ağustos–Ekim",
         toxins="Kesin bilinmiyor", tox_note="Zehirli sayılır.")

    kart("cortinarius_armillatus", author="(Fr.) Fr.",
         cap="5–12 cm; çan, sonra dışbükey. Kızıl-tarçın kahvesi, ince lifli.",
         gills="Sapa bağlı, seyrek; açık kahve, sonra pas.", stem="8–15 × 1–2 cm; açık kahve, tabanı şişkin; üzerinde 2–4 kırmızı kuşak.",
         ring="Yok; kırmızı kuşaklar ve kortina izi.", volva=YOK, flesh="Açık kahve; turp kokusu.",
         spores="Spor izi pas kahvesi. Sporlar 9–12 × 5,5–7 µm; badem biçimli, siğilli.",
         lifestyle="Ektomikorizal", hosts="Huş; nemli, asidik topraklar", phenology="Ağustos–Ekim",
         toxins="Kesin bilinmiyor", tox_note="Zehirli sayılır; Cortinarius'lar yenmemelidir.")

    kart("paxillus_cuprinus", author="Jargeat, Gryta, Chaumeton & Vizzini",
         cap="5–15 cm; huni biçimli, kenarı içe kıvrık. Bakır – kızıl kahve.",
         gills="Sapa doğru inen, sık; sarımsı, dokununca kahverengileşir; kolay sıyrılır.", stem="3–6 × 1–2 cm; kısa, şapka renginde.",
         ring=YOK, volva=YOK, flesh="Sarımsı, kesilince kahverengileşir.",
         spores="Spor izi kahve. Sporlar 7–10 × 4,5–6 µm; elipsoit, düz.",
         lifestyle="Ektomikorizal", hosts="Huş ve kavak; park ve orman kenarları", phenology="Temmuz–Ekim",
         toxins="Bağışıklık kaynaklı kan yıkımı (Paxillus sendromu, P. involutus gibi)",
         tox_note="2016'da P. involutus'tan ayrılmış türdür; aynı şekilde ölümcül olabilir. Model bu türü Suillus viscidus ile karıştırabilir: Suillus'ta lamel değil gözenek vardır.")

    kart("gyromitra_gigas", author="(Krombh.) Cooke",
         cap="5–15 cm; iri, düzensiz beyin biçimli kıvrımlı. Okr – sarı-kahve.",
         gills="Lamel yok; sporlar yüzeydeki askuslarda.", stem="Kısa, kalın, beyaz, odacıklı.",
         ring=YOK, volva=YOK, flesh="Beyazımsı, mumsu, içi odacıklı.",
         spores="Sporlar 24–35 × 10–14 µm; elipsoit, iki ucu küçük çıkıntılı.",
         lifestyle="Saprotrof", hosts="Dağ iğne yapraklı ormanları; kar erimesinden hemen sonra", phenology="Mart–Mayıs",
         toxins="Giromitrin (G. esculenta'dan daha az olabilir)", tox_note="Zehirli sayılır; kuzu göbeği ile karıştırılmamalı.")

    kart("leucocybe_connata", author="(Schumach.) Vizzini, P. Alvarado, G. Moreno & Consiglio",
         cap="3–8 cm; dışbükey-düz. Saf beyaz, ipeksi; tabanda kaynaşık yoğun öbekler.",
         gills="Sapa bağlı-hafif inen, sık; beyaz.", stem="4–8 × 0,5–1 cm; beyaz.",
         ring=YOK, volva=YOK, flesh="Beyaz; hafif koku.",
         spores="Spor izi beyaz. Sporlar 5–7 × 3–4 µm; elipsoit, düz.",
         reactions="Lameller FeSO₄ ile mor olur.",
         lifestyle="Saprotrof", hosts="Yol kenarı, orman kenarı, çimenlik", phenology="Eylül–Kasım",
         toxins="Kesin bilinmiyor", tox_note="Zehirli sayılır. Eşanlam: Lyophyllum connatum, Clitocybe connata.")

    kart("inocybe_asterospora", author="Quél.",
         cap="3–7 cm; konik-tümsekli. Kızıl-kestane kahvesi, ışınsal lifli, kenardan yarılır.",
         gills="Sapa bağlı; açık gri, sonra kahve.", stem="4–8 × 0,4–0,8 cm; açık kahve, tabanında keskin kenarlı beyaz soğan.",
         ring=YOK, volva=YOK, flesh="Beyazımsı; hafif meni kokusu.",
         spores="Spor izi kahve. Sporlar 9–12 × 7–10 µm; yıldız biçimli, uzun yumrulu (ayırt edici).",
         lifestyle="Ektomikorizal", hosts="Gürgen, kayın, fındık", phenology="Ağustos–Kasım",
         toxins=MUSKARIN, tox_note="Muskarin zehirlenmesi yapar.")

    kart("claviceps_purpurea", author="(Fr.) Tul.",
         cap="Mantar gövdesi değil: çavdar ve buğday gibi otların başaklarında 1–3 cm, mor-siyah, boynuz biçimli sert yumrular (sklerot).",
         gills="Lamel yok; ilkbaharda yere düşen sklerotlardan topuz başlı, saplı küçük meyve gövdeleri çıkar.",
         stem="Meyve gövdesi 1–2 cm, ince, mor-pembe saplı.", ring=YOK, volva=YOK,
         flesh="Sklerot içi beyaz-pembemsi.",
         spores="Askosporlar iplik gibi ince ve uzun.",
         lifestyle="Bitki paraziti", hosts="Çavdar, buğday, arpa ve yabani buğdaygiller", phenology="Haziran–Ağustos (sklerot)",
         toxins="Ergot alkaloitleri (ergotamin vb.)", tox_note="Tahılla karışıp ununa geçince 'çavdarmahmuzu zehirlenmesi' (damar daralması, kangren, sanrı) yapar.")

    kart("psilocybe_cyanescens", author="Wakef.",
         cap="2–5 cm; dışbükey, sonra düz; kenar dalgalı. Karamel kahvesi, kuruyunca açık; nem çekici.",
         gills="Sapa bağlı; kahve, sonra mor-kahve.", stem="3–8 × 0,3–0,6 cm; beyaz, ezilince maviye döner.",
         ring=YOK, volva=YOK, flesh="İnce; dokununca belirgin maviye döner.",
         spores="Spor izi mor-kahve. Sporlar 9–12 × 5–7 µm; elipsoit, çimlenme gözenekli.",
         lifestyle="Saprotrof", hosts="Odun yongası, malç, park ve bahçe düzenlemeleri", phenology="Ekim–Aralık",
         toxins="Psilosibin ve psilosin", tox_note="Sanrı, kaygı ve algı bozukluğu yapar; kahverengi küçük mantarlar arasında ölümcül Galerina'larla karıştırılabilir.")

    kart("panaeolus_cinctulus", author="(Bolton) Sacc.",
         cap="2–5 cm; çan, sonra düz. Kızıl-kahve, nem çekici: kururken kenarda koyu bir kuşak kalır.",
         gills="Sapa bağlı; alaca gri-siyah.", stem="5–10 × 0,2–0,5 cm; kahverengimsi, ince.",
         ring=YOK, volva=YOK, flesh="İnce.",
         spores="Spor izi siyah. Sporlar 11–14 × 7–9 µm; limon biçimli, düz.",
         lifestyle="Saprotrof", hosts="Kompost, gübreli toprak, at gübresi; ayrıca kültür mantarı yataklarında yabancı mantar", phenology="Mayıs–Kasım",
         toxins="Psilosibin", tox_note="Sanrı yapar. Eşanlam: Panaeolus subbalteatus.")

    kart("conocybe_tenera", author="(Schaeff.) Fayod",
         cap="1–3 cm; konik-çan. Pas – okr kahve, nem çekici, kenar çizgili.",
         gills="Sapa bağlı; pas kahvesi.", stem="4–9 × 0,2–0,3 cm; ince, kırılgan, açık kahve.",
         ring=YOK, volva=YOK, flesh="Çok ince.",
         spores="Spor izi pas kahvesi. Sporlar 10–14 × 6–7,5 µm; elipsoit, çimlenme gözenekli.",
         lifestyle="Saprotrof", hosts="Çimenlik, çayır", phenology="Mayıs–Ekim",
         toxins="Kesin bilinmiyor", tox_note="Zehirli sayılır; aynı cinste amatoksin içeren türler vardır.")

    kart("phaeolepiota_aurea", author="(Matt.) Maire",
         cap="8–20 cm; dışbükey. Altın-turuncu, granüllü-unlu.",
         gills="Sapa bağlı; sarı-krem, sonra okr.", stem="8–15 × 2–4 cm; granüllü, şapka renginde; çizme gibi kılıf.",
         ring="Büyük, sarkık, granüllü halka.", volva=YOK, flesh="Beyazımsı-sarı; acıbadem kokusu.",
         spores="Spor izi okr-kahve. Sporlar 10–14 × 5–6 µm; iğ biçimli.",
         lifestyle="Saprotrof", hosts="Isırgan otu ve yüksek otlu, besince zengin yerler, orman kenarı", phenology="Ağustos–Ekim",
         toxins="Siyanür salan bileşikler bildirilmiştir", tox_note="Zehirli sayılır.")

    kart("ampulloclitocybe_clavipes", author="(Pers.) Redhead, Lutzoni, Moncalvo & Vilgalys",
         cap="3–8 cm; düz, sonra huni. Gri-kahve, ortası koyu.",
         gills="Sapa doğru inen, seyrek; krem-sarımsı.", stem="4–8 × 1–2 cm; tabanı belirgin topuz gibi şişkin, süngerimsi.",
         ring=YOK, volva=YOK, flesh="Beyaz, sünger gibi; meyvemsi koku.",
         spores="Spor izi beyaz. Sporlar 6–9 × 3,5–5 µm; elipsoit, düz.",
         lifestyle="Saprotrof / mikorizal", hosts="İğne yapraklı ve karışık orman", phenology="Ağustos–Kasım",
         toxins="Koprin benzeri bileşik", tox_note="Alkolle birlikte yenince yüz kızarması ve çarpıntı yapar (Coprinopsis atramentaria gibi). Eşanlam: Clitocybe clavipes.")

    kart("entoloma_vernum", author="S. Lundell",
         cap="2–5 cm; konik, tümsekli. Koyu kahve – kara kahve, nem çekici, ipeksi.",
         gills="Sapa bağlı; gri-kahve, sonra pembemsi.", stem="3–8 × 0,3–0,7 cm; gri-kahve, lifli.",
         ring=YOK, volva=YOK, flesh="İnce; hafif un kokusu.",
         spores="Spor izi pembe. Sporlar 8–11 × 7–9 µm; köşeli.",
         lifestyle="Saprotrof / mikorizal", hosts="Çayır, açık orman, yol kenarı", phenology="Mart–Mayıs",
         toxins="Kesin bilinmiyor", tox_note=MIDE + " İlkbaharda kuzu göbeği ile aynı dönemde çıkar.")

    kart("inocybe_lacera", author="(Fr.) P. Kumm.",
         cap="1,5–4 cm; dışbükey, sonra düz. Kahverengi, yünlü – kalkık pulcuklu.",
         gills="Sapa bağlı; açık kahve, kenarı beyazımsı.", stem="2–5 × 0,2–0,5 cm; kahve, lifli.",
         ring=YOK, volva=YOK, flesh="Açık kahve; hafif meni kokusu.",
         spores="Spor izi kahve. Sporlar 10–15 × 4,5–6 µm; silindirik, düz.",
         lifestyle="Ektomikorizal", hosts="Çam, söğüt, huş; kumlu, açık topraklar", phenology="Haziran–Kasım",
         toxins=MUSKARIN, tox_note="Muskarin zehirlenmesi yapar.")

    kart("russula_queletii", author="Fr.",
         cap="4–8 cm; dışbükey, sonra hafif çukur. Şarap – mor kırmızı, ortası koyu.",
         gills="Sapa bağlı; krem, sonra soluk sarımsı.", stem="4–7 × 1–2 cm; mor-pembe.",
         ring=YOK, volva=YOK, flesh="Beyaz, kırılgan; bektaşi üzümü (meyve) kokusu, çok acı tat.",
         spores="Spor izi krem. Sporlar 7–10 × 6–8 µm; amiloit siğilli.",
         lifestyle="Ektomikorizal", hosts="Ladin, göknar", phenology="Ağustos–Ekim",
         toxins="Acı reçinemsi bileşikler", tox_note=MIDE)

    kart("russula_fragilis", author="Fr.",
         cap="2–5 cm; dışbükey, sonra çukur. Mor-pembe, ortası çok koyu (kara-mor), kolay soyulan deri.",
         gills="Sapa bağlı; beyaz-krem, kenarı ince dişli (büyüteçle).", stem="3–6 × 0,5–1 cm; beyaz, kırılgan.",
         ring=YOK, volva=YOK, flesh="Beyaz, çok kırılgan; meyvemsi koku, çok acı tat.",
         spores="Spor izi beyaz. Sporlar 7–9 × 6–8 µm; amiloit siğilli, kısmen ağlı.",
         lifestyle="Ektomikorizal", hosts="Yapraklı ve iğne yapraklı ağaçlar; nemli yerler", phenology="Temmuz–Kasım",
         toxins="Acı reçinemsi bileşikler", tox_note=MIDE)
