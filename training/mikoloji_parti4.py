"""Mikolojik kartlar, 4. parti (50 tür): kalan zehirli türler (2. bölüm).
mikoloji_data.py tarafından içe aktarılır. TASLAK veri; emin olunmayan ölçüler yazılmamıştır.
"""
YOK = "Yok"
MUSKARIN = "Muskarin"
MIDE = "Mide-bağırsak zehirlenmesi yapar."
ACI = "Acı reçinemsi bileşikler"
BILINMIYOR = "Kesin bilinmiyor"
CORT = "Cortinarius cinsinde ölümcül türler bulunduğundan hiçbiri yenmemelidir."


def ekle(kart):
    kart("phaeolus_schweinitzii", author="(Fr.) Pat.",
         cap="10–30 cm; yassı raf ya da sapçıklı rozet. Gençken sünger gibi sarı-turuncu, yaşlıda pas – kara kahve, keçemsi.",
         gills="Lamel yerine düzensiz gözenekler; sarı-yeşilimsi, ezilince kahverengileşir.", stem="Kısa, kalın, kökten çıkar ya da yok.",
         ring=YOK, volva=YOK, flesh="Sarı-kahve, süngerimsi; kuruyunca hafif.",
         spores="Spor izi beyaz-sarımsı. Sporlar 5,5–8 × 3,5–4,5 µm; elipsoit, düz.",
         reactions="Et KOH ile kara-kahve olur.",
         lifestyle="Parazit (kök ve gövde dibi kahverengi çürüklüğü)", hosts="Çam, ladin, göknar gibi iğne yapraklıların kök ve dipleri", phenology="Temmuz–Kasım",
         toxins=BILINMIYOR, tox_note="Yenmez, zehirli sayılır. Boyacılıkta kullanılır.")

    kart("helvella_acetabulum", author="(L.) Quél.",
         cap="2–6 cm; kadeh biçimli. İç yüz kahverengi, dış yüz açık, tabana doğru beyaz kaburgalı.",
         gills="Lamel yok; sporlar iç yüzdeki askuslarda.", stem="Kısa, kalın kaburgaları kadehin dış yüzüne kadar uzanan sap.",
         ring=YOK, volva=YOK, flesh="İnce, kırılgan.",
         spores="Sporlar 18–22 × 12–14 µm; elipsoit, tek iri yağ damlalı.",
         lifestyle="Saprotrof / mikorizal", hosts="Yapraklı orman, kireçli toprak", phenology="Nisan–Haziran",
         toxins="Kesin bilinmiyor (çiğken zehirli)", tox_note="Çiğ ya da az pişmiş yenince zehirler; Helvella'lar yenmemelidir.")

    kart("russula_nobilis", author="Velen.",
         cap="3–7 cm; dışbükey, sonra hafif çukur. Parlak kırmızı – pembe-kırmızı.",
         gills="Sapa bağlı; beyaz – krem, yeşilimsi yansımalı.", stem="3–6 × 1–1,5 cm; beyaz.",
         ring=YOK, volva=YOK, flesh="Beyaz; hindistancevizi – meyvemsi koku, çok acı tat.",
         spores="Spor izi beyaz. Sporlar 6–8 × 5–6,5 µm; amiloit siğilli.",
         lifestyle="Ektomikorizal", hosts="Kayın", phenology="Temmuz–Kasım",
         toxins=ACI, tox_note=MIDE + " Kırmızı acı Russula'lar (R. emetica grubu) birbirine çok benzer.")

    kart("hebeloma_sinapizans", author="(Paulet) Gillet",
         cap="6–15 cm; iri, dışbükey-düz. Açık kil kahvesi, ortası koyu; nemliyken hafif yapışkan.",
         gills="Sapa girintili bağlı; açık kil kahvesi.", stem="6–12 × 1,5–3 cm; beyazımsı, pulcuklu; içinde sapın içine sarkan bir 'fitil' bulunur.",
         ring=YOK, volva=YOK, flesh="Beyaz, kalın; güçlü turp kokusu, acı tat.",
         spores="Spor izi kil kahvesi. Sporlar 10–14 × 6–8 µm; badem biçimli, siğilli.",
         lifestyle="Ektomikorizal", hosts="Yapraklı ağaçlar (meşe, kayın, gürgen)", phenology="Eylül–Kasım",
         toxins=BILINMIYOR, tox_note=MIDE)

    kart("pluteus_salicinus", author="(Pers.) P. Kumm.",
         cap="2–6 cm; dışbükey-düz. Gri – mavimsi gri, ortası koyu, ince lifli.",
         gills="Serbest; beyaz, sonra pembe.", stem="3–8 × 0,3–0,8 cm; beyaz, tabana doğru mavimsi-yeşilimsi lekeli.",
         ring=YOK, volva=YOK, flesh="Beyaz, ezilince sapta mavileşir.",
         spores="Spor izi pembe. Sporlar 7–9 × 5–6 µm; elipsoit, düz.",
         lifestyle="Saprotrof, odun çürükçülü", hosts="Söğüt, kızılağaç, kavak gibi yapraklı ağaçların ölü odunu", phenology="Mayıs–Ekim",
         toxins="Psilosibin", tox_note="Sanrı yapar; Pluteus cinsinin çoğu zararsızdır, mavileşme bu türü ayırır.")

    kart("scleroderma_polyrhizum", author="(J.F. Gmel.) Pers.",
         cap="5–15 cm; başta toprak altında yuvarlak yumru, sonra yüzeye çıkıp yıldız gibi loblara yarılır. Kabuk kalın, krem-okr.",
         gills="Lamel yok; içi (gleba) mor-kara kahve toz.", stem="Sapsız; kökümsü miselyum.",
         ring=YOK, volva=YOK, spores="Sporlar 6–10 µm; küresel, siğilli-ağlı, kahve.",
         lifestyle="Ektomikorizal", hosts="Meşe, kavak; kumlu, kuru topraklar, park ve yol kenarları", phenology="Temmuz–Kasım",
         toxins=BILINMIYOR, tox_note=MIDE + " Yer yıldızı (Geastrum) ile karıştırılır; Geastrum'da iç kese sapçıklı ve ağızlıdır.")

    kart("discina_ancilis", author="(Pers.) Sacc.",
         cap="5–15 cm; tabak – disk biçimli, kenarı dalgalı. İç yüz kahverengi, ortası damarlı-kırışık.",
         gills="Lamel yok; sporlar üst yüzdeki askuslarda.", stem="Kısa, kalın, beyazımsı sap ya da sapsız.",
         ring=YOK, volva=YOK, flesh="İnce, kırılgan, mumsu.",
         spores="Sporlar 25–35 × 12–15 µm; uçlarında küçük çıkıntılar olan elipsoit, yağ damlalı.",
         lifestyle="Saprotrof", hosts="Çürük iğne yapraklı odun; kar erimesi sonrası dağ ormanları", phenology="Nisan–Haziran",
         toxins="Giromitrin benzeri bileşikler olabilir", tox_note="Zehirli sayılır; Gyromitra'ya yakın akrabadır. Eşanlam: Discina perlata.")

    kart("paxillus_ammoniavirescens", author="Contu & Dessì",
         cap="5–15 cm; huni biçimli, kenarı içe kıvrık. Okr – kızıl kahve.",
         gills="Sapa doğru inen, sık; sarımsı, dokununca kahverengileşir; kolay sıyrılır.", stem="3–6 × 1–2 cm; kısa.",
         ring=YOK, volva=YOK, flesh="Sarımsı, kahverengileşir.",
         spores="Spor izi kahve. Sporlar 7–10 × 4,5–6 µm; elipsoit, düz.",
         reactions="Et ve lameller amonyakla yeşile döner (ayırt edici).",
         lifestyle="Ektomikorizal", hosts="Park ve bahçe ağaçları, kavak, ıhlamur", phenology="Temmuz–Kasım",
         toxins="Paxillus sendromu (bağışıklık kaynaklı kan yıkımı) yapabilir", tox_note="P. involutus'un yakın türüdür; aynı şekilde yenmemelidir.")

    kart("lactarius_uvidus", author="(Fr.) Fr.",
         cap="3–8 cm; dışbükey, sonra çukur. Grimsi leylak – soluk mor-kahve, çok yapışkan.",
         gills="Sapa bağlı-hafif inen; krem, ezilince leylak lekelenir.", stem="4–7 × 1–1,5 cm; beyazımsı, yapışkan.",
         ring=YOK, volva=YOK, flesh="Beyaz. Süt beyaz; dokununca etin rengi leylak olur; acımsı.",
         spores="Spor izi krem. Sporlar 9–11 × 7–8 µm; amiloit süslü.",
         lifestyle="Ektomikorizal", hosts="Huş, söğüt; nemli, bataklık kenarları", phenology="Ağustos–Ekim",
         toxins=ACI, tox_note=MIDE)

    kart("cortinarius_cinnamomeus", author="(L.) Gray",
         cap="2–5 cm; dışbükey-tümsekli. Tarçın kahvesi – zeytin kahvesi, ince lifli.",
         gills="Sapa bağlı; parlak sarı-turuncu (safran).", stem="3–7 × 0,3–0,6 cm; sarı-zeytin, lifli.",
         ring="Yok; sarı kortina izi.", volva=YOK, flesh="Sarımsı; turp kokusu.",
         spores="Spor izi pas kahvesi. Sporlar 6–8 × 4–5 µm; elipsoit, ince siğilli.",
         lifestyle="Ektomikorizal", hosts="Çam, ladin, huş; asidik toprak", phenology="Ağustos–Ekim",
         toxins="Antrakinon pigmentleri", tox_note=CORT + " Eşanlam: Dermocybe cinnamomea.")

    kart("cortinarius_croceus", author="(Schaeff.) Gray",
         cap="2–5 cm; dışbükey-tümsekli. Zeytin-kahve, kenarı sarımsı.",
         gills="Sapa bağlı; safran sarısı – turuncu-kahve.", stem="3–7 × 0,3–0,6 cm; sarı, aşağısı kahve lifli.",
         ring="Yok; sarı kortina izi.", volva=YOK, flesh="Sarı; turp kokusu.",
         spores="Spor izi pas kahvesi. Sporlar 6,5–8,5 × 4,5–5,5 µm; elipsoit, siğilli.",
         lifestyle="Ektomikorizal", hosts="İğne yapraklılar ve huş; yosunlu, asidik toprak", phenology="Ağustos–Ekim",
         toxins="Antrakinon pigmentleri", tox_note=CORT + " Eşanlam: Dermocybe crocea.")

    kart("cortinarius_cinnabarinus", author="Fr.",
         cap="2–5 cm; dışbükey-tümsekli. Parlak zincifre – kırmızı-turuncu, ipeksi.",
         gills="Sapa bağlı, seyrek; zincifre kırmızısı.", stem="3–6 × 0,3–0,7 cm; kırmızı-turuncu.",
         ring="Yok; kırmızı kortina izi.", volva=YOK, flesh="Kırmızımsı; turp kokusu.",
         spores="Spor izi pas kahvesi. Sporlar 7–9 × 4,5–5,5 µm; elipsoit, siğilli.",
         lifestyle="Ektomikorizal", hosts="Kayın, meşe", phenology="Ağustos–Ekim",
         toxins="Antrakinon pigmentleri", tox_note=CORT)

    kart("inocybe_corydalina", author="Quél.",
         cap="3–7 cm; konik-tümsekli. Beyazımsı-krem, tepesi yeşilimsi-mavi tonlu, ışınsal lifli.",
         gills="Sapa bağlı; açık gri-kahve.", stem="4–8 × 0,5–1 cm; beyazımsı, tabanı hafif şişkin.",
         ring=YOK, volva=YOK, flesh="Beyaz; güçlü, tatlımsı çiçek – armut kokusu.",
         spores="Spor izi kahve. Sporlar 8–11 × 5–6 µm; elipsoit, düz.",
         lifestyle="Ektomikorizal", hosts="Yapraklı orman (kayın, meşe)", phenology="Ağustos–Ekim",
         toxins=MUSKARIN, tox_note="Muskarin zehirlenmesi yapar.")

    kart("inosperma_bongardii", author="(Weinm.) Matheny & Esteve-Rav.",
         cap="3–7 cm; konik, sonra tümsekli. Kırmızımsı kahve, ince pulcuklu-lifli.",
         gills="Sapa bağlı; açık kahve, kızıl lekeli.", stem="5–9 × 0,5–1 cm; beyazımsı-kızıl, lifli.",
         ring=YOK, volva=YOK, flesh="Beyaz, kesilince kızarır; meyvemsi armut kokusu.",
         spores="Spor izi kahve. Sporlar 10–14 × 6–7 µm; elipsoit, düz.",
         lifestyle="Ektomikorizal", hosts="Yapraklı ağaçlar, kireçli toprak", phenology="Temmuz–Ekim",
         toxins=MUSKARIN, tox_note="Muskarin zehirlenmesi yapar. Eşanlam: Inocybe bongardii.")

    kart("hebeloma_radicosum", author="(Bull.) Ricken",
         cap="6–15 cm; dışbükey-düz. Açık kahve, yapışkan, kahve pullu.",
         gills="Sapa girintili bağlı; krem, sonra kil kahvesi.", stem="8–15 × 1,5–3 cm; beyaz, aşağısı pulcuklu; toprakta uzun bir kökle devam eder.",
         ring="Zarsı, kalıcı halka (Hebeloma'da nadir).", volva=YOK, flesh="Beyaz; güçlü acıbadem – marzipan kokusu.",
         spores="Spor izi kil kahvesi. Sporlar 8–10 × 5–6 µm; badem biçimli.",
         lifestyle="Saprotrof (köstebek ve fare yuvası kalıntılarında)", hosts="Yapraklı orman; kayın, meşe", phenology="Ağustos–Kasım",
         toxins=BILINMIYOR, tox_note=MIDE)

    kart("hebeloma_mesophaeum", author="(Pers.) Quél.",
         cap="2–5 cm; dışbükey-düz. Ortası koyu kahve, kenara doğru açık; yapışkan.",
         gills="Sapa bağlı; kil kahvesi.", stem="3–7 × 0,3–0,7 cm; açık kahve, lifli; gençken kortina izi.",
         ring="Yok; lifli kortina izi.", volva=YOK, flesh="Kahverengimsi; turp kokusu, acı tat.",
         spores="Spor izi kil kahvesi. Sporlar 8–10 × 5–6 µm; badem biçimli, ince siğilli.",
         lifestyle="Ektomikorizal", hosts="Çam, huş, söğüt; park ve yol kenarları", phenology="Eylül–Aralık",
         toxins=BILINMIYOR, tox_note=MIDE)

    kart("lepiota_erminea", author="(Fr.) P. Kumm.",
         cap="2–5 cm; çan, sonra düz. Saf beyaz, ipeksi lifli; ortası bazen soluk krem.",
         gills="Serbest, beyaz.", stem="3–6 × 0,3–0,6 cm; beyaz, aşağısı pamuksu.",
         ring="Belirsiz, pamuksu halka bölgesi.", volva=YOK, flesh="Beyaz; hafif koku.",
         spores="Spor izi beyaz. Sporlar 10–15 × 4–5 µm; iğ biçimli.", reactions="Sporlar dekstrinoit.",
         lifestyle="Saprotrof", hosts="Çayır, kumul, çimenlik", phenology="Ağustos–Kasım",
         toxins=BILINMIYOR, tox_note="Zehirli sayılır; beyaz küçük Lepiota'lar ölümcül türlerle karışabilir.")

    kart("leucocoprinus_cepistipes", author="(Sowerby) Pat.",
         cap="2–6 cm; yumurta, sonra çan. Beyaz – krem, unlu-pulcuklu; kenar çizgili.",
         gills="Serbest; beyaz, sonra krem.", stem="5–10 × 0,3–0,6 cm; beyaz, tabanı soğan gibi şişkin.",
         ring="Küçük, beyaz halka.", volva=YOK, flesh="İnce, beyaz.",
         spores="Spor izi beyaz. Sporlar 7–10 × 6–7 µm; elipsoit, çimlenme gözenekli.", reactions="Sporlar dekstrinoit.",
         lifestyle="Saprotrof", hosts="Saksı toprağı, sera, kompost, talaş yığını", phenology="Yaz–sonbahar; kapalı ortamda yıl boyu",
         toxins=BILINMIYOR, tox_note="Zehirli sayılır; saksılarda çıkan sarı akrabası L. birnbaumii gibi.")

    kart("mycena_pelianthina", author="(Fr.) Quél.",
         cap="3–6 cm; dışbükey, sonra düz. Leylak-gri – mor-kahve, nem çekici, çizgili.",
         gills="Sapa bağlı; leylak-gri, kenarı koyu mor (ayırt edici).", stem="4–8 × 0,4–0,8 cm; şapka renginde.",
         ring=YOK, volva=YOK, flesh="İnce; güçlü turp kokusu.",
         spores="Spor izi beyaz. Sporlar 5–7 × 3–3,5 µm; elipsoit.", reactions="Sporlar amiloit.",
         lifestyle="Saprotrof", hosts="Kayın ormanlarında yaprak çöpü; kireçli toprak", phenology="Ağustos–Kasım",
         toxins=MUSKARIN, tox_note="Muskarin içerir.")

    kart("clitocybe_phyllophila", author="(Pers.) P. Kumm.",
         cap="4–10 cm; düz, sonra hafif çukur. Beyaz – krem, kırağı gibi mat örtülü.",
         gills="Sapa bağlı-hafif inen; krem-pembemsi.", stem="4–8 × 0,8–1,5 cm; beyaz.",
         ring=YOK, volva=YOK, flesh="Beyaz; tatlımsı, çiçeksi koku.",
         spores="Spor izi pembemsi-krem. Sporlar 4,5–6 × 3–4 µm; elipsoit.",
         lifestyle="Saprotrof", hosts="Yapraklı orman çöpü", phenology="Eylül–Kasım",
         toxins=MUSKARIN, tox_note="Muskarin zehirlenmesi yapar; beyaz Clitocybe'ler yenmemelidir.")

    kart("leucocybe_candicans", author="(Pers.) Vizzini, P. Alvarado, G. Moreno & Consiglio",
         cap="2–4 cm; düz, sonra çukur. Saf beyaz, ipeksi parlak.",
         gills="Sapa doğru inen, sık; beyaz.", stem="2–5 × 0,2–0,4 cm; beyaz, tabanı tüylü.",
         ring=YOK, volva=YOK, flesh="İnce, beyaz; hafif koku.",
         spores="Spor izi beyaz. Sporlar 4–5 × 3–3,5 µm; elipsoit.",
         lifestyle="Saprotrof", hosts="Yaprak çöpü, yapraklı orman", phenology="Eylül–Kasım",
         toxins="Muskarin içerdiği düşünülüyor", tox_note="Zehirli sayılır. Eşanlam: Clitocybe candicans.")

    kart("tricholoma_pessundatum", author="(Fr.) Quél.",
         cap="6–12 cm; dışbükey-düz. Kızıl kahve, yapışkan, kenarda damla gibi lekeler.",
         gills="Sapa girintili bağlı; beyaz, kızıl lekeli.", stem="5–8 × 1,5–2,5 cm; beyaz, aşağısı kızıl kahve lifli.",
         ring=YOK, volva=YOK, flesh="Beyaz; güçlü un kokusu.",
         spores="Spor izi beyaz. Sporlar 4–6 × 3–4 µm; elipsoit.",
         lifestyle="Ektomikorizal", hosts="Çam, ladin; kumlu toprak", phenology="Eylül–Kasım",
         toxins=BILINMIYOR, tox_note=MIDE)

    kart("panaeolus_acuminatus", author="(P. Kumm.) Quél.",
         cap="1–3 cm; sivri konik-çan. Koyu kahve – siyahımsı, nem çekici, kururken açılır.",
         gills="Sapa bağlı; alaca gri-siyah.", stem="6–12 × 0,1–0,3 cm; çok ince, kırmızımsı kahve, üstü unlu.",
         ring=YOK, volva=YOK, flesh="Çok ince.",
         spores="Spor izi siyah. Sporlar 12–15 × 8–10 µm; limon biçimli.",
         lifestyle="Saprotrof", hosts="Gübreli çayır, mera", phenology="Haziran–Kasım",
         toxins=BILINMIYOR, tox_note="Zehirli sayılır; Panaeolus'lar yenmemelidir.")

    kart("hypholoma_radicosum", author="J.E. Lange",
         cap="3–7 cm; dışbükey. Sarımsı-kahve, ince lifli.",
         gills="Sapa bağlı; gri-zeytin, sonra mor-kahve.", stem="5–10 × 0,5–1 cm; sarımsı, toprağa ya da oduna derin kökle girer.",
         ring="Belirsiz lifli halka bölgesi.", volva=YOK, flesh="Sarımsı; acı tat, kimyasal koku.",
         spores="Spor izi mor-kahve. Sporlar 6–8 × 3,5–4,5 µm; elipsoit, çimlenme gözenekli.",
         lifestyle="Saprotrof, odun çürükçülü", hosts="İğne yapraklı kütükler ve kökler", phenology="Eylül–Kasım",
         toxins=BILINMIYOR, tox_note=MIDE)

    kart("inosperma_maculatum", author="(Boud.) Matheny & Esteve-Rav.",
         cap="3–7 cm; konik-tümsekli. Kahverengi, ışınsal lifli; tepede beyaz velum lekeleri.",
         gills="Sapa yakın serbest; gri-zeytin, sonra kahve.", stem="5–9 × 0,5–1 cm; kahverengimsi, üstü beyaz unlu.",
         ring=YOK, volva=YOK, flesh="Beyazımsı; meni kokusu.",
         spores="Spor izi kahve. Sporlar 9–12 × 5–6,5 µm; fasulye biçimli.",
         lifestyle="Ektomikorizal", hosts="Yapraklı ve iğne yapraklılar; kireçli toprak", phenology="Ağustos–Ekim",
         toxins=MUSKARIN, tox_note="Muskarin zehirlenmesi yapar. Eşanlam: Inocybe maculata.")

    kart("scleroderma_cepa", author="Pers.",
         cap="3–8 cm; soğan biçimli yumru. Sarı-kahve, düz ya da ince çatlaklı, kalın kabuklu.",
         gills="Lamel yok; içi mor-siyah, beyaz damarlı, sonra toz.", stem="Sapsız; kökümsü taban.",
         ring=YOK, volva=YOK, spores="Sporlar 7–11 µm; küresel, dikenli.",
         lifestyle="Ektomikorizal", hosts="Yapraklı ve iğne yapraklılar; kumlu toprak, park, yol kenarı", phenology="Temmuz–Kasım",
         toxins=BILINMIYOR, tox_note=MIDE + " Yenir puf mantarlarından içinin erken kararmasıyla ayrılır.")

    kart("entoloma_incanum", author="(Fr.) Hesler",
         cap="1–4 cm; düz, ortası çukur. Zeytin yeşili – sarı-kahve, ipeksi.",
         gills="Sapa bağlı; açık yeşilimsi, sonra pembe.", stem="3–6 × 0,2–0,4 cm; parlak yeşil-sarı, ezilince mavi-yeşil olur.",
         ring=YOK, volva=YOK, flesh="İnce; güçlü fare idrarı kokusu.",
         spores="Spor izi pembe. Sporlar 10–13 × 8–10 µm; köşeli.",
         lifestyle="Saprotrof", hosts="Kireçli çayır ve otlaklar", phenology="Temmuz–Ekim",
         toxins=BILINMIYOR, tox_note="Zehirli sayılır.")

    kart("leucocoprinus_brebissonii", author="(Godey) Locq.",
         cap="2–4 cm; çan, sonra düz. Beyaz zemin, tepede kara-kahve küçük disk; kenar çizgili.",
         gills="Serbest, beyaz.", stem="4–8 × 0,2–0,4 cm; beyaz, ince.",
         ring="Küçük, beyaz halka.", volva=YOK, flesh="Çok ince, beyaz.",
         spores="Spor izi beyaz. Sporlar 8–11 × 6–7,5 µm; elipsoit, çimlenme gözenekli.",
         lifestyle="Saprotrof", hosts="Orman çöpü, sera, saksı toprağı", phenology="Temmuz–Kasım",
         toxins=BILINMIYOR, tox_note="Zehirli sayılır.")

    kart("russula_sardonia", author="Fr.",
         cap="4–10 cm; dışbükey, sonra hafif çukur. Mor-şarap kırmızısı – menekşe, bazen yeşilimsi tonlu.",
         gills="Sapa bağlı; limon sarısı (ayırt edici).", stem="4–8 × 1–2 cm; mor-leylak.",
         ring=YOK, volva=YOK, flesh="Sarımsı-beyaz; meyvemsi koku, çok acı tat.",
         spores="Spor izi krem. Sporlar 7–9 × 6–8 µm; amiloit siğilli.",
         reactions="Lameller amonyakla pembe-kırmızı olur.",
         lifestyle="Ektomikorizal", hosts="Çam", phenology="Ağustos–Kasım",
         toxins=ACI, tox_note=MIDE)

    kart("entoloma_bloxamii", author="(Berk. & Broome) Sacc.",
         cap="3–8 cm; konik-tümsekli. Mürekkep mavisi – çivit mavisi, ipeksi.",
         gills="Sapa girintili bağlı; beyaz, sonra pembe.", stem="4–8 × 1–2 cm; mavimsi, aşağısı beyaz.",
         ring=YOK, volva=YOK, flesh="Beyaz; un kokusu.",
         spores="Spor izi pembe. Sporlar 7–9 × 6–8 µm; köşeli.",
         lifestyle="Saprotrof (çayır)", hosts="Gübresiz, kireçli, eski çayırlar", phenology="Eylül–Kasım",
         toxins=BILINMIYOR, tox_note="Zehirli sayılır; Entoloma'lar yenmemelidir.")

    kart("inosperma_calamistratum", author="(Fr.) Matheny & Esteve-Rav.",
         cap="2–4 cm; dışbükey. Koyu kahve, kalkık pullu-tüylü.",
         gills="Sapa bağlı; kahve.", stem="4–8 × 0,3–0,5 cm; kahverengi, pullu; tabanı mavi-yeşil (ayırt edici).",
         ring=YOK, volva=YOK, flesh="Kahverengimsi, tabanda mavi-yeşil; güçlü toprak-balık kokusu.",
         spores="Spor izi kahve. Sporlar 9–12 × 5–6 µm; fasulye biçimli.",
         lifestyle="Ektomikorizal", hosts="İğne yapraklı ve yapraklı orman; nemli yerler", phenology="Ağustos–Ekim",
         toxins=MUSKARIN, tox_note="Muskarin zehirlenmesi yapar. Eşanlam: Inocybe calamistrata.")

    kart("choiromyces_meandriformis", author="Vittad.",
         cap="5–12 cm; topraktan yarı çıkan yumru. Kirli beyaz – sarı-kahve, düz, kıvrımlı.",
         gills="Lamel yok; iç kısım beyaz-krem, ince kahve damarlı (mermer).", stem="Sapsız.",
         ring=YOK, volva=YOK, flesh="Sıkı, beyaz-krem; güçlü, keskin koku.",
         spores="Sporlar 17–22 µm; küresel, çubuksu çıkıntılı.",
         lifestyle="Ektomikorizal", hosts="Ladin, huş, meşe; kireçli toprak", phenology="Temmuz–Ekim",
         toxins=BILINMIYOR, tox_note="Beyaz trüf olarak toplanıp zehirlenmelere yol açmıştır; gerçek trüflerle karıştırılmamalı.")

    kart("imperator_rhodopurpureus", author="(Smotl.) Assyov et al.",
         cap="8–20 cm; dışbükey. Pembe-gri, kırmızı-mor lekeli, ezilince mavileşir.",
         gills="Lamel yerine gözenek: kırmızı, dokununca mavi.", stem="6–12 × 3–5 cm; sarı zemin üzerinde kırmızı ağ.",
         ring=YOK, volva=YOK, flesh="Limon sarısı, kesilince hızla koyu maviye döner.",
         spores="Spor izi zeytin kahvesi. Sporlar 11–15 × 4–6 µm; iğ biçimli.",
         lifestyle="Ektomikorizal", hosts="Meşe, kayın; kireçli, ılık topraklar", phenology="Temmuz–Eylül",
         toxins=BILINMIYOR, tox_note=MIDE + " Kırmızı gözenekli boletler yenmemelidir.")

    kart("cudonia_circinans", author="(Pers.) Fr.",
         cap="1–2 cm; dışbükey-düz, kenarı aşağı kıvrık, kıvrımlı. Krem – açık okr.",
         gills="Lamel yok; sporlar şapka yüzeyindeki askuslarda.", stem="2–5 × 0,2–0,4 cm; açık kahve-mor, içi boş.",
         ring=YOK, volva=YOK, flesh="Mumsu, ince.",
         spores="Sporlar iğne gibi ince ve uzun (30–40 µm), bölmeli.",
         lifestyle="Saprotrof", hosts="İğne yapraklı orman çöpü, yosun arası", phenology="Ağustos–Ekim",
         toxins="Giromitrin benzeri bileşik bildirilmiştir", tox_note="Zehirli sayılır.")

    kart("russula_betularum", author="Hora",
         cap="2–5 cm; dışbükey, sonra çukur. Soluk pembe – pembemsi krem, ortası sarımsı.",
         gills="Sapa bağlı; beyaz.", stem="3–6 × 0,5–1 cm; beyaz, kırılgan.",
         ring=YOK, volva=YOK, flesh="Beyaz, çok kırılgan; çok acı.",
         spores="Spor izi beyaz. Sporlar 8–10 × 7–8 µm; amiloit siğilli.",
         lifestyle="Ektomikorizal", hosts="Huş; nemli, yosunlu yerler", phenology="Temmuz–Ekim",
         toxins=ACI, tox_note=MIDE)

    kart("lactarius_repraesentaneus", author="Britzelm.",
         cap="8–15 cm; çukur. Altın sarısı, kenar tüylü-saçaklı.",
         gills="Sapa bağlı-inen; krem, ezilince mor lekelenir.", stem="5–10 × 2–3 cm; sarı, çukurcuklu.",
         ring=YOK, volva=YOK, flesh="Beyaz. Süt beyaz, havayla temasta leylak-mor olur; acı.",
         spores="Spor izi krem. Sporlar 8–11 × 7–8 µm; amiloit süslü.",
         lifestyle="Ektomikorizal", hosts="Ladin, huş; kuzey ve dağ ormanları", phenology="Ağustos–Ekim",
         toxins=ACI, tox_note=MIDE)

    kart("lactarius_trivialis", author="(Fr.) Fr.",
         cap="6–15 cm; dışbükey, sonra çukur. Gri-leylak – kurşuni kahve, çok yapışkan.",
         gills="Sapa bağlı; krem, yeşilimsi lekelenir.", stem="6–12 × 1,5–2,5 cm; açık renkli, uzun.",
         ring=YOK, volva=YOK, flesh="Beyaz. Süt beyaz, kuruyunca yeşilimsi-gri; çok acı.",
         spores="Spor izi krem. Sporlar 8–10 × 6,5–8 µm; amiloit süslü.",
         lifestyle="Ektomikorizal", hosts="Ladin, huş; nemli, asidik topraklar", phenology="Ağustos–Ekim",
         toxins=ACI, tox_note=MIDE)

    kart("panaeolus_fimicola", author="(Pers.) Gillet",
         cap="1–3 cm; dışbükey-çan. Koyu gri-kahve, nem çekici, kenarda koyu kuşak.",
         gills="Sapa bağlı; alaca gri-siyah.", stem="5–10 × 0,2–0,3 cm; açık gri-kahve, ince.",
         ring=YOK, volva=YOK, flesh="Çok ince.",
         spores="Spor izi siyah. Sporlar 11–14 × 7–9 µm; limon biçimli.",
         lifestyle="Saprotrof", hosts="Gübreli çimenlik, mera", phenology="Mayıs–Kasım",
         toxins=BILINMIYOR, tox_note="Zehirli sayılır.")

    kart("psilocybe_fimetaria", author="(P.D. Orton) Watling",
         cap="1–3 cm; konik-çan. Turuncu-kahve, yapışkan; kenarı beyaz velum kalıntılı.",
         gills="Sapa bağlı; gri-kahve, sonra mor-kahve.", stem="4–8 × 0,2–0,4 cm; açık renkli, halka izli.",
         ring="Belirsiz, beyaz halka izi.", volva=YOK, flesh="İnce; ezilince hafif mavileşebilir.",
         spores="Spor izi mor-kahve. Sporlar 11–14 × 6,5–8 µm; elipsoit.",
         lifestyle="Saprotrof", hosts="At gübresi, gübreli çayır", phenology="Eylül–Kasım",
         toxins="Psilosibin", tox_note="Sanrı yapar.")

    kart("ramaria_pallida", author="(Schaeff.) Ricken",
         cap="8–15 cm; mercan gibi çok dallı. Soluk krem – leylak-bej, uçları aynı renkte.",
         gills="Lamel yok; sporlar dal yüzeyinde.", stem="Kalın, beyazımsı ortak taban.",
         ring=YOK, volva=YOK, flesh="Beyaz; acımsı tat.",
         spores="Spor izi okr. Sporlar 9–12 × 4,5–6 µm; kaba siğilli.",
         lifestyle="Ektomikorizal", hosts="Kayın, ladin; kireçli toprak", phenology="Ağustos–Ekim",
         toxins=BILINMIYOR, tox_note="İshal yapar. Eşanlam: Ramaria mairei.")

    kart("russula_badia", author="Quél.",
         cap="5–10 cm; dışbükey-düz. Kızıl kahve – şarap kahvesi.",
         gills="Sapa bağlı; krem – soluk sarı.", stem="5–9 × 1,5–2,5 cm; beyaz, pembe tonlu.",
         ring=YOK, volva=YOK, flesh="Beyaz; sedir ağacı kokusu, gecikmeli çok yakıcı tat.",
         spores="Spor izi soluk sarı. Sporlar 8–10 × 7–8 µm; amiloit siğilli.",
         lifestyle="Ektomikorizal", hosts="Çam; kumlu, asidik toprak", phenology="Ağustos–Kasım",
         toxins=ACI, tox_note=MIDE)

    kart("russula_olivacea", author="(Schaeff.) Fr.",
         cap="8–20 cm; iri, dışbükey-düz. Zeytin yeşili, şarap-kahve ya da mor tonlu, mat.",
         gills="Sapa bağlı; krem – okr-sarı.", stem="6–12 × 2–4 cm; beyaz, üst kısmı pembe kuşaklı.",
         ring=YOK, volva=YOK, flesh="Beyaz, sıkı; tat hafif.",
         spores="Spor izi okr-sarı. Sporlar 8–11 × 7–9 µm; amiloit siğilli.",
         reactions="Fenolle sap üstü mor olur.",
         lifestyle="Ektomikorizal", hosts="Kayın", phenology="Temmuz–Ekim",
         toxins=BILINMIYOR, tox_note="Bazı ülkelerde yenmesine rağmen çiğ ya da az pişmişken ciddi mide-bağırsak zehirlenmeleri bildirilmiştir.")

    kart("amanita_brunnescens", author="G.F. Atk.",
         cap="4–12 cm; dışbükey-düz. Kahverengi – zeytin kahvesi, ışınsal koyu lifli, beyaz yamalı.",
         gills="Serbest, beyaz.", stem="6–12 × 1–1,5 cm; beyaz, dokununca kahverengileşir.",
         ring="Beyaz, zarsı halka.", volva="Dikey yarıklı (bölünmüş) soğan; kesik soğan görünümü ayırt edici.",
         flesh="Beyaz, kesilince yavaşça kahverengileşir.",
         spores="Spor izi beyaz. Sporlar 7–10 µm; küremsi.", reactions="Sporlar amiloit.",
         lifestyle="Ektomikorizal", hosts="Meşe, kayın, çam", phenology="Temmuz–Ekim",
         toxins=BILINMIYOR, tox_note="Kuzey Amerika türüdür; ölümcül A. phalloides'e yakın bölümde yer alır, yenmemelidir.")

    kart("amanita_flavoconia", author="G.F. Atk.",
         cap="3–8 cm; dışbükey-düz. Parlak sarı-turuncu, sarı siğilli.",
         gills="Serbest, beyaz.", stem="5–10 × 0,7–1,2 cm; açık sarı.",
         ring="Sarı halka.", volva="Soğan üzerinde kolay dağılan sarı pul kalıntıları.", flesh="Beyaz.",
         spores="Spor izi beyaz. Sporlar 7–9 × 4,5–5,5 µm; elipsoit.", reactions="Sporlar amiloit.",
         lifestyle="Ektomikorizal", hosts="Yapraklı ve iğne yapraklılar", phenology="Haziran–Eylül",
         toxins=BILINMIYOR, tox_note="Kuzey Amerika türüdür; zehirli sayılır.")

    kart("omphalotus_illudens", author="(Schwein.) Bresinsky & Besl",
         cap="5–15 cm; huni biçimli. Parlak turuncu, düz.",
         gills="Sapa doğru inen, sık; turuncu, karanlıkta hafif ışıldar.", stem="5–15 × 1–2 cm; turuncu, öbek hâlinde kaynaşık.",
         ring=YOK, volva=YOK, flesh="Turuncu.",
         spores="Spor izi krem. Sporlar 3,5–5 µm; küremsi, düz.",
         lifestyle="Saprotrof / zayıf parazit", hosts="Meşe ve diğer yapraklıların kütük ve kökleri", phenology="Temmuz–Kasım",
         toxins="İlludin S ve M", tox_note="Şiddetli kusma ve ishal yapar; Kuzey Amerika'da O. olearius'un karşılığıdır. Horoz mantarı (Cantharellus) ile karıştırılır.")

    kart("psilocybe_serbica", author="M.M. Moser & E. Horak",
         cap="1,5–4 cm; dışbükey-tümsekli. Karamel – açık kahve, nem çekici, kururken açılır.",
         gills="Sapa bağlı; açık kahve, sonra mor-kahve.", stem="4–10 × 0,2–0,4 cm; beyazımsı, dokununca maviye döner.",
         ring=YOK, volva=YOK, flesh="İnce; ezilince mavileşir.",
         spores="Spor izi mor-kahve. Sporlar 10–13 × 5,5–7 µm; elipsoit.",
         lifestyle="Saprotrof", hosts="Çürüyen dal, yaprak ve odun parçaları; yapraklı orman", phenology="Eylül–Kasım",
         toxins="Psilosibin ve psilosin", tox_note="Sanrı yapar; Galerina türleriyle karışma tehlikesi vardır.")

    kart("russula_silvestris", author="(Singer) Reumaux",
         cap="2–6 cm; dışbükey, sonra çukur. Parlak kırmızı, ortası koyu, kolay soyulan deri.",
         gills="Sapa bağlı; beyaz.", stem="3–5 × 0,7–1,2 cm; beyaz, kırılgan.",
         ring=YOK, volva=YOK, flesh="Beyaz; meyvemsi koku, çok yakıcı tat.",
         spores="Spor izi beyaz. Sporlar 7–9 × 6–7 µm; amiloit siğilli.",
         lifestyle="Ektomikorizal", hosts="Kayın, meşe; asidik topraklar", phenology="Temmuz–Ekim",
         toxins=ACI, tox_note=MIDE + " R. emetica grubunun yapraklı orman üyesidir.")

    kart("turbinellus_floccosus", author="(Schwein.) Earle ex Giachini & Castellano",
         cap="5–15 cm genişlik, 10–20 cm yükseklik; derin huni – vazo biçimli. İç yüz turuncu-kızıl, iri kalkık pullu.",
         gills="Lamel yok; dış yüz krem-sarı, sapa inen kalın kırışık damarlı.", stem="Kısa, huni ile kaynaşık.",
         ring=YOK, volva=YOK, flesh="Beyaz, lifli.",
         spores="Spor izi okr. Sporlar 12–16 × 6–7,5 µm; elipsoit, siğilli.",
         lifestyle="Ektomikorizal", hosts="İğne yapraklılar (göknar, ladin)", phenology="Temmuz–Ekim",
         toxins=BILINMIYOR, tox_note=MIDE + " Eşanlam: Gomphus floccosus.")

    kart("cortinarius_camphoratus", author="(Fr.) Fr.",
         cap="5–10 cm; dışbükey. Soluk leylak – mavimsi beyaz, ipeksi.",
         gills="Sapa bağlı; menekşe-mavi, sonra pas kahvesi.", stem="6–10 × 1–2 cm; leylak, tabanı şişkin.",
         ring="Yok; kortina izi.", volva=YOK, flesh="Leylak; çok güçlü, iğrenç patates-keçi kokusu.",
         spores="Spor izi pas kahvesi. Sporlar 8–11 × 5–6 µm; badem biçimli, siğilli.",
         lifestyle="Ektomikorizal", hosts="Ladin, göknar; asidik dağ ormanları", phenology="Ağustos–Ekim",
         toxins=BILINMIYOR, tox_note=CORT + " Mor Lepista türleriyle karıştırılmamalı; Lepista'nın spor izi pembe-kremdir.")

    kart("entoloma_prunuloides", author="(Fr.) Quél.",
         cap="3–8 cm; konik-tümsekli. Krem – soluk gri-sarı, ipeksi.",
         gills="Sapa girintili bağlı; beyaz, sonra pembe.", stem="4–8 × 0,8–1,5 cm; beyaz.",
         ring=YOK, volva=YOK, flesh="Beyaz; güçlü taze un kokusu.",
         spores="Spor izi pembe. Sporlar 6–8 × 6–7 µm; köşeli.",
         lifestyle="Saprotrof (çayır)", hosts="Kireçli, eski çayır ve meralar", phenology="Mayıs–Ekim",
         toxins=BILINMIYOR, tox_note="Zehirli sayılır. Un kokusu yenir Clitopilus prunulus ve Calocybe gambosa ile karıştırılmasına yol açar; spor izi ve lamel bağlantısı ayırt edicidir.")
