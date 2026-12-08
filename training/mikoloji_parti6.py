"""Mikolojik kartlar, 6. parti (50 tür): kalan zehirli ve şüpheli türler (4. bölüm) — Hebeloma, Helvella,
Galerina, Conocybe, Entoloma, Inocybe, Cortinarius (Telamonia, Calonarius, Aureonarius) ve diğerleri.
TASLAK; emin olunmayan ölçüler ve ayrıntılar yazılmamıştır.
"""
YOK = "Yok"
MUSKARIN = "Muskarin"
MIDE = "Mide-bağırsak zehirlenmesi yapar."
BILINMIYOR = "Kesin bilinmiyor"
KAHVE = "Spor izi kahve."
PAS = "Spor izi pas kahvesi."
PEMBE = "Spor izi pembe; sporlar köşeli."
BEYAZ = "Spor izi beyaz."
INO = "Inocybe ve yakın cinslerdeki türlerin çoğu muskarin içerir; hiçbiri yenmemelidir."
ENT = "Pembe spor izli Entoloma'ların hiçbiri yenmemelidir."
GAL = "Aynı cinste ölümcül amatoksinli türler (G. marginata) bulunur; küçük kahverengi mantarların hiçbiri yenmemelidir."
CORT = "Cortinarius ve yakın cinslerde ölümcül orellaninli türler bulunduğundan hiçbiri yenmemelidir."
HEB = "Hebeloma türleri mide-bağırsak zehirlenmesi yapar; hiçbiri yenmemelidir."
HEL = "Çiğken zehirlidir; Helvella türlerinin pişmiş hâlde bile yenmesi önerilmez (hidrazin türevleri şüphesi)."
CON = "Conocybe ve Pholiotina cinslerinde ölümcül amatoksinli türler bulunur; hiçbiri yenmemelidir."
CAL = "Calonarius (eski Cortinarius alt cinsi Phlegmacium/Calochroi) türleri yapışkan şapkalı ve kenarı keskin soğanlı saplıdır."


def ino(kart, sid, author, cap, stem, flesh, hosts, phen, spores=KAHVE, gills="Sapa bağlı; krem-gri, sonra kahve.", extra=""):
    kart(sid, author=author, cap=cap, gills=gills, stem=stem, ring=YOK, volva=YOK, flesh=flesh, spores=spores,
         lifestyle="Ektomikorizal", hosts=hosts, phenology=phen, toxins=MUSKARIN, tox_note=(extra + " " + INO).strip())


def heb(kart, sid, author, cap, stem, flesh, hosts, phen, extra=""):
    kart(sid, author=author, cap=cap, gills="Sapa girintili bağlı; krem, sonra kil kahvesi; kenarı beyaz saçaklı.", stem=stem,
         ring=YOK, volva=YOK, flesh=flesh, spores=KAHVE, lifestyle="Ektomikorizal", hosts=hosts, phenology=phen,
         toxins=BILINMIYOR, tox_note=(extra + " " + HEB).strip())


def hel(kart, sid, author, cap, stem, hosts, phen, extra=""):
    kart(sid, author=author, cap=cap, gills="Yok; spor tabakası şapkanın/kadehin dış yüzünde.", stem=stem, ring=YOK, volva=YOK,
         flesh="İnce, kırılgan, mumsu.", spores=BEYAZ, lifestyle="Mikorizal veya saprotrof", hosts=hosts, phenology=phen,
         toxins=BILINMIYOR, tox_note=(extra + " " + HEL).strip())


def gal(kart, sid, author, cap, stem, hosts, phen, ring=YOK, extra=""):
    kart(sid, author=author, cap=cap, gills="Sapa bağlı; okr – pas kahvesi.", stem=stem, ring=ring, volva=YOK,
         flesh="Çok ince; belirgin koku yok.", spores=PAS, lifestyle="Saprotrof (yosun, çim, döküntü)", hosts=hosts,
         phenology=phen, toxins=BILINMIYOR, tox_note=(extra + " " + GAL).strip())


def con(kart, sid, author, cap, stem, hosts, phen, ring=YOK, toxins=BILINMIYOR, extra=""):
    kart(sid, author=author, cap=cap, gills="Sapa bağlı; okr – pas kahvesi.", stem=stem, ring=ring, volva=YOK,
         flesh="Çok ince, kırılgan.", spores=PAS, lifestyle="Saprotrof", hosts=hosts, phenology=phen,
         toxins=toxins, tox_note=(extra + " " + CON).strip())


def ent(kart, sid, author, cap, stem, hosts, phen, gills="Sapa bağlı; beyazımsı, sonra pembe.", flesh="İnce; un kokusu ya da kokusuz.", extra=""):
    kart(sid, author=author, cap=cap, gills=gills, stem=stem, ring=YOK, volva=YOK, flesh=flesh, spores=PEMBE,
         lifestyle="Saprotrof veya mikorizal", hosts=hosts, phenology=phen, toxins=BILINMIYOR, tox_note=(extra + " " + ENT).strip())


def cort(kart, sid, author, cap, stem, flesh, hosts, phen, gills="Sapa bağlı; açık kahve, sonra pas kahvesi.", extra=""):
    kart(sid, author=author, cap=cap, gills=gills, stem=stem, ring="Kortina (örümcek ağı gibi örtü); sapta pas renkli iz bırakır.",
         volva=YOK, flesh=flesh, spores=PAS, lifestyle="Ektomikorizal", hosts=hosts, phenology=phen,
         toxins=BILINMIYOR, tox_note=(extra + " " + CORT).strip())


def ekle(kart):
    kart("lactarius_evosmus", author="Kühner & Romagn.",
         cap="5–12 cm; ortası çukur. Krem – soluk okr, belirsiz halkalı; kenar uzun süre içe kıvrık.", gills="Sapa bağlı; krem.",
         stem="3–5 × 1–2 cm; beyazımsı, kısa ve kalın.", ring=YOK, volva=YOK,
         flesh="Beyaz; meyve (elma) kokusu. Süt beyaz, renk değiştirmez, çok acı-yakıcı.", spores="Spor izi krem.",
         lifestyle="Ektomikorizal", hosts="Meşe, kavak; kireçli toprak", phenology="Ağustos–Kasım", toxins=BILINMIYOR,
         tox_note=MIDE + " Acı sütlü Lactarius'lar çiğken mide-bağırsak zehirlenmesi yapar; L. zonarius ile karışır.")
    cort(kart, "cystinarius_rubicundulus", "(Rea) Niskanen & Liimat.",
         "4–8 cm; dışbükey-düz. Soluk okr-krem, ipeksi lifli; ellenince sararır.",
         "5–9 × 0,8–1,5 cm; beyazımsı, sararan.", "Beyazımsı; kesilince önce sararır sonra turuncu-kızıla döner (ayırt edici).",
         "Kayın, meşe; bazen iğne yapraklılar", "Ağustos–Ekim", extra="Eşanlam: Cortinarius rubicundulus.")
    heb(kart, "hebeloma_cavipes", "Huijsman", "2–5 cm; dışbükey. Kahverengi, kenarı açık.",
        "3–6 × 0,4–0,8 cm; içi erken boşalan (adı buradan).", "Beyazımsı; turp kokusu.", "Yapraklı ve iğne yapraklı orman", "Eylül–Kasım")
    heb(kart, "hebeloma_limbatum", "Beller", "3–6 cm; dışbükey. Kızılımsı kahve, kenar açık.",
        "4–7 × 0,5–1 cm; beyazımsı.", "Beyazımsı; turp kokusu.", "Yapraklı orman", "Eylül–Kasım")
    heb(kart, "hebeloma_theobrominum", "Quadr.", "3–7 cm; dışbükey. Kızıl kahve – kakao rengi.",
        "4–8 × 0,6–1,2 cm; beyazımsı, aşağısı kahve.", "Beyazımsı; kakao benzeri koku (adı buradan).", "Yapraklı ve iğne yapraklı orman", "Eylül–Kasım")
    gal(kart, "galerina_atkinsoniana", "A.H. Sm.", "0,5–1,5 cm; çan biçimli. Bal sarısı – turuncu kahve, nemliyken çizgili.",
        "2–5 × 0,1 cm; şapka renginde, üstü ince tüylü.", "Yosun arasında", "Haziran–Kasım")
    con(kart, "conocybe_subpubescens", "P.D. Orton", "1–3 cm; konik-çan biçimli. Okr-kahve, nemliyken çizgili.",
        "4–8 × 0,1–0,3 cm; açık renkli, ince tüylü, tabanı hafif soğanlı.", "Çayır, ormanda çimenli yerler", "Haziran–Ekim")
    hel(kart, "helvella_monachella", "(Scop.) Fr.", "2–5 cm; düzensiz eyer biçimli, 2–3 loblu. Üstü kahverengi-siyah, altı beyazımsı.",
        "3–8 × 1–2 cm; saf beyaz, düz ya da hafif oluklu.", "Kumlu toprak; kavak altında", "Mart–Mayıs",
        extra="Eşanlam: Helvella leucopus. İlkbaharda kuzugöbeği mevsiminde çıkar; kuzugöbeği ile karıştırılmamalı.")
    kart("discina_brunnea", author="(Underw.) Pfister",
         cap="6–15 cm; düzensiz eyer ya da beyin biçimli, kıvrımlı. Kızıl kahve.", gills="Yok; spor tabakası şapka yüzeyinde.",
         stem="5–12 × 2–4 cm; beyaz, kalın, içi oyuklu.", ring=YOK, volva=YOK, flesh="Beyaz, ince, kırılgan.", spores="Spor izi beyaz.",
         lifestyle="Saprotrof veya mikorizal", hosts="Yapraklı orman (K. Amerika)", phenology="Nisan–Haziran",
         toxins="Giromitrin şüphesi",
         tox_note="Eşanlam: Gyromitra brunnea. Kuzugöbeği sanılır; yalancı kuzugöbeği (Gyromitra) akrabası olduğundan ölümcül giromitrin içerebilir.")
    kart("panaeolus_antillarum", author="(Fr.) Dennis",
         cap="3–7 cm; yarım küre – dışbükey. Beyaz – soluk gri, kuruyunca çatlayabilir.", gills="Sapa bağlı; gri, siyah benekli; kenarı beyaz.",
         stem="6–15 × 0,4–1 cm; beyazımsı, uzun.", ring=YOK, volva=YOK, flesh="Beyazımsı; belirgin koku yok.", spores="Spor izi siyah.",
         lifestyle="Saprotrof", hosts="Gübre (inek, at) üzerinde; sıcak bölgeler", phenology="Yağışlardan sonra, yıl boyu",
         toxins=BILINMIYOR, tox_note="Gübre üzerinde yetişen Panaeolus türleri yenmez; bazı akrabalarında halüsinojen maddeler bulunur.")
    kart("amanita_vittadinii", author="(Moretti) Vittad.",
         cap="8–15 cm; dışbükey-düz. Beyaz – krem, yoğun kalkık, piramit biçimli pullarla kaplı.", gills="Serbest; beyaz – yeşilimsi krem.",
         stem="8–15 × 1,5–3 cm; beyaz, halkanın altı halka halka pullu.", ring="Geniş, zarsı, sarkık halka.",
         volva="Belirgin çanak yok; sap tabanı köklü.", flesh="Beyaz; hafif koku.", spores="Spor izi beyaz.",
         lifestyle="Saprotrof (çayır)", hosts="Kurak çayır, mera; Akdeniz iklimi", phenology="Eylül–Kasım",
         toxins=BILINMIYOR, tox_note="Zehirliliği kesin değil; ölümcül beyaz Amanita'larla karıştırılma riski nedeniyle hiç yenmemelidir.")
    gal(kart, "galerina_vittiformis", "(Fr.) Singer", "0,5–1,5 cm; konik-çan biçimli. Okr – kızıl kahve, nemliyken çizgili.",
        "2–6 × 0,1 cm; kızıl kahve, ince tüylü.", "Yosun arasında; nemli çayır ve orman", "Mayıs–Kasım")
    cort(kart, "cortinarius_subtortus", "(Pers.) Fr.",
         "3–7 cm; dışbükey. Zeytin-sarı – okr, hafif yapışkan.", "5–8 × 0,8–1,5 cm; soluk zeytin-sarı.",
         "Soluk zeytin; tütsü – sedir kokusu.", "İğne yapraklılar; nemli, turbalık yerler", "Ağustos–Ekim",
         gills="Sapa bağlı; zeytin-gri, sonra kahve.")
    ent(kart, "entoloma_undatum", "(Gillet) M.M. Moser", "1–3 cm; ortası çukur – huni biçimli. Gri-kahve, belirgin halka bantlı.",
        "2–4 × 0,2–0,4 cm; gri-kahve.", "Çayır ve orman kenarı", "Ağustos–Kasım", gills="Sapa inen; gri, sonra pembe.")
    ent(kart, "entoloma_clandestinum", "(Fr.) Noordel.", "1–3 cm; dışbükey, ortası çukurca. Gri-kahve, nemliyken çizgili.",
        "2–5 × 0,1–0,3 cm; gri-kahve.", "Çayır, yosunlu yerler", "Eylül–Kasım")
    cort(kart, "cortinarius_decipiens", "(Pers.) Fr.",
         "1,5–4 cm; konik-tümsekli. Koyu kızıl kahve, tümsek siyahımsı; kuruyunca açılır.", "3–7 × 0,3–0,6 cm; leylak-kahve, beyaz kuşaklı.",
         "Kahverengi; hafif koku.", "Söğüt, kızılağaç, huş; nemli orman", "Ağustos–Kasım")
    hel(kart, "helvella_fibrosa", "(Wallr.) Korf", "1–3 cm; kâse biçimli. İçi gri-kahve, dışı tüylü.",
        "1–4 × 0,2–0,4 cm; gri-kahve, ince tüylü.", "Yosunlu, nemli orman toprağı", "Temmuz–Ekim")
    hel(kart, "helvella_corium", "(O. Weberb.) Massee", "1–3 cm; derin kâse biçimli. İçi siyah, dışı siyah tüylü.",
        "0,5–2 cm; kısa, siyah.", "Kumlu toprak, kumul; söğüt altı", "Nisan–Eylül")
    hel(kart, "helvella_solitaria", "P. Karst.", "2–5 cm; kâse biçimli, kenarı yukarı kıvrık. İçi gri-kahve, dışı açık ve tüylü.",
        "2–5 × 0,5–1,5 cm; beyazımsı, oluklu-kaburgalı.", "Yapraklı ve iğne yapraklı orman, kireçli toprak", "Nisan–Temmuz",
        extra="Eşanlam: Helvella queletii.")
    gal(kart, "galerina_graminea", "(Velen.) Kühner", "0,5–1,5 cm; çan – dışbükey. Turuncu-okr, nemliyken çizgili.",
        "2–5 × 0,1 cm; şapka renginde.", "Çimenli alanlar, çayır", "Haziran–Kasım")
    hel(kart, "helvella_fusca", "Gillet", "2–5 cm; eyer biçimli, loblu. Gri-kahve – kahverengi.",
        "3–6 × 1–2 cm; beyaz – krem, düz ya da hafif oluklu.", "Kavak altında; kumlu toprak", "Nisan–Haziran")
    cort(kart, "cortinarius_saniosus", "(Fr.) Fr.",
         "1–3 cm; konik-tümsekli. Sarı-kahve, sarı lifli örtü kalıntılı.", "3–6 × 0,2–0,4 cm; sarı kuşaklı.",
         "Sarımsı-kahve.", "Söğüt, kızılağaç, kavak; nemli yerler", "Ağustos–Kasım")
    kart("clitocybe_mediterranea", author="Vila, Contu & Ortega",
         cap="2–5 cm; düz, ortası hafif çukur. Beyaz – gri-beyaz, buzlu görünümlü.", gills="Sapa inen; beyazımsı, sık.",
         stem="2–4 × 0,4–0,8 cm; beyazımsı.", ring=YOK, volva=YOK, flesh="Beyaz; un kokusu.", spores="Spor izi beyaz.",
         lifestyle="Saprotrof", hosts="Çayır, çimenli yerler; Akdeniz iklimi", phenology="Ekim–Aralık", toxins=MUSKARIN,
         tox_note="Muskarinli beyaz Clitocybe'ler (C. rivulosa, C. dealbata) grubundandır; yenir çayır mantarları (Marasmius oreades, Clitopilus prunulus) ile karışır.")
    ent(kart, "entoloma_hebes", "(Romagn.) Trimbach", "1–3 cm; dışbükey. Gri-kahve, nemliyken çizgili.",
        "2–5 × 0,2–0,3 cm; gri-kahve.", "Çayır, nemli çimenli yerler", "Eylül–Kasım")
    con(kart, "conocybe_deliquescens", "Hauskn. & Krisai", "1–2 cm; konik-çan biçimli. Açık okr-kahve, çizgili.",
        "3–6 × 0,1–0,2 cm; soluk, kırılgan.", "Çayır, gübreli toprak", "Haziran–Ekim")
    kart("agaricus_impudicus", author="(Rea) Pilát",
         cap="5–10 cm; dışbükey-düz. Beyaz zemin üzerinde koyu kahve lifli pullar.", gills="Serbest; pembe-gri, sonra çikolata kahvesi.",
         stem="5–9 × 1–1,5 cm; beyaz, tabanı hafif soğanlı.", ring="Zarsı, sarkık halka.", volva=YOK,
         flesh="Beyaz, kesilince hafif kızarır; kötü, lastik – pırasa benzeri koku.", spores="Spor izi çikolata kahvesi.",
         lifestyle="Saprotrof", hosts="İğne yapraklı ve karışık orman", phenology="Ağustos–Ekim", toxins=BILINMIYOR,
         tox_note=MIDE + " Kötü kokusu ayırt edicidir.")
    cort(kart, "cortinarius_vernus", "H. Lindstr. & Melot",
         "2–5 cm; dışbükey-tümsekli. Koyu kahve – siyahımsı, kuruyunca açılır.", "3–7 × 0,4–0,8 cm; gri-kahve, beyaz lifli.",
         "Kahverengi; hafif koku.", "Yapraklı ve iğne yapraklı orman", "Nisan–Haziran (ilkbahar)",
         extra="İlkbaharda çıkan az sayıdaki Cortinarius'tandır.")
    con(kart, "conocybe_arrhenii", "(Fr.) Kits van Wav.", "1–3 cm; dışbükey. Kızıl kahve, nemliyken çizgili.",
        "2–5 × 0,2–0,3 cm; açık kahve.", "Bahçe, park, orman yolu kenarı", "Haziran–Ekim",
        ring="İnce, zarsı, çizgili halka.", toxins="Amatoksin şüphesi",
        extra="Eşanlam: Pholiotina arrhenii. Halkalı yakın türlerde (Pholiotina rugosa) ölümcül amatoksin bulunur.")
    cort(kart, "cortinarius_casimirii", "(Velen.) Huijsman",
         "1–3 cm; konik-dışbükey. Kızıl kahve, beyaz liflerle örtülü.", "3–6 × 0,2–0,5 cm; üstü leylak, aşağısı beyaz lifli.",
         "Kahverengi, sap ucunda leylak; turp kokusu.", "Yapraklı orman, park", "Eylül–Kasım")
    ino(kart, "inocybe_insinuata", "Kokkonen & Vauras", "2–4 cm; dışbükey-tümsekli. Kahverengi, ışınsal lifli.",
        "3–6 × 0,3–0,6 cm; açık kahve.", "Beyazımsı; meni kokusu.", "Yapraklı ve iğne yapraklı orman", "Ağustos–Ekim",
        extra="Kuzey Avrupa'dan tanımlanmış, ayrımı mikroskopla yapılır.")
    ino(kart, "inosperma_lanatodiscum", "(Kauffman) Matheny & Esteve-Rav.",
        "2–5 cm; dışbükey-düz. Beyazımsı – soluk kahve, ortası yünlü-pullu, kenarı ışınsal lifli.",
        "3–6 × 0,4–0,8 cm; beyazımsı.", "Beyaz; hafif koku.", "Yapraklı orman (K. Amerika)", "Haziran–Eylül",
        spores=KAHVE + " Sporlar düz.", extra="Eşanlam: Inocybe lanatodisca.")
    ino(kart, "inocybe_fuscidula", "Velen.", "1,5–4 cm; dışbükey-tümsekli. Gri-kahve, ince ışınsal lifli.",
        "3–6 × 0,2–0,4 cm; kahve, üstü unlu.", "Beyazımsı; meni kokusu.", "Yapraklı ve iğne yapraklı orman", "Ağustos–Ekim",
        spores=KAHVE + " Sporlar düz.")
    ino(kart, "inocybe_grammata", "Quél.", "2–5 cm; dışbükey-tümsekli. Krem – soluk okr, pembemsi tonlu, ipeksi.",
        "3–6 × 0,4–0,8 cm; beyaz-pembemsi, tabanı keskin kenarlı soğanlı.", "Beyaz; meni ya da turp kokusu.",
        "Yapraklı ve iğne yapraklı orman", "Ağustos–Ekim", spores=KAHVE + " Sporlar yumrulu.")
    kart("rubroboletus_lupinus", author="(Fr.) Costanzo, Gelardi, Simonini & Vizzini",
         cap="6–15 cm; dışbükey. Gri-krem – pembe-kızıl tonlu, kadifemsi.", gills="Gözenekli; sarı, sonra turuncu-kırmızı; basınca maviye döner.",
         stem="5–9 × 2–4 cm; sarı, aşağısı kırmızımsı; ağ deseni yok.", ring=YOK, volva=YOK,
         flesh="Sarı, kesilince hızla maviye döner; yaşlıda kötü koku.", spores="Spor izi zeytin-kahve.",
         lifestyle="Ektomikorizal", hosts="Meşe; sıcak, kireçli yerler", phenology="Haziran–Ekim", toxins=BILINMIYOR,
         tox_note=MIDE + " Kırmızı gözenekli şeytan mantarı (R. satanas) grubundandır.")
    ino(kart, "inocybe_calospora", "Quél.", "1–2,5 cm; dışbükey-tümsekli. Kahverengi, kalkık pulcuklu.",
        "2–5 × 0,2–0,3 cm; kızılımsı kahve, üstü unlu.", "Kahverengi; hafif koku.", "Yapraklı orman, nemli yerler", "Ağustos–Ekim",
        spores=KAHVE + " Sporlar uzun dikenli, yıldız gibi (mikroskopta ayırt edici).")
    heb(kart, "hebeloma_hiemale", "Bres.", "2–5 cm; dışbükey-düz. Krem – soluk kil kahvesi, ortası koyu.",
        "3–6 × 0,4–0,8 cm; beyazımsı, üstü unlu.", "Beyazımsı; turp kokusu, acı tat.", "Yapraklı ve iğne yapraklı orman, park",
        "Ekim–Aralık (geç sonbahar – kış)")
    kart("hypholoma_dispersum", author="(Fr.) Quél.",
         cap="1,5–4 cm; dışbükey. Turuncu-kahve, kenarı açık; gençken beyaz lifli kenar.", gills="Sapa bağlı; sarı-gri, sonra mor-kahve.",
         stem="5–10 × 0,2–0,4 cm; üstü sarımsı, aşağısı kahve, beyaz ipeksi liflerle kuşaklı.", ring=YOK, volva=YOK,
         flesh="Sarımsı; acı tat.", spores="Spor izi mor-kahve.", lifestyle="Saprotrof",
         hosts="İğne yapraklı odun döküntüsü, kütük çevresi", phenology="Eylül–Kasım", toxins=BILINMIYOR,
         tox_note=MIDE + " Kükürt başı (H. fasciculare) akrabasıdır.")
    cort(kart, "cortinarius_hemitrichus", "(Pers.) Fr.",
         "2–4 cm; konik-tümsekli. Gri-kahve, beyaz lifli pulcuklarla kırağılı görünümlü.", "3–6 × 0,3–0,5 cm; gri-kahve, beyaz kuşaklı.",
         "Kahverengi; hafif koku.", "Huş", "Ağustos–Ekim")
    ino(kart, "inocybe_nemorosa", "(R. Heim) Grund & D.E. Stuntz", "3–6 cm; dışbükey-tümsekli. Kahverengi, lifli-pulcuklu.",
        "4–7 × 0,5–1 cm; açık kahve.", "Beyazımsı; meni kokusu.", "İğne yapraklı orman", "Ağustos–Ekim")
    kart("leucoagaricus_badhamii", author="(Berk. & Broome) Singer",
         cap="4–8 cm; dışbükey-düz. Beyaz zemin üzerinde kahve-gri lifli pullar; ellenince kızarır, sonra kararır.",
         gills="Serbest; beyaz, ellenince kızaran.", stem="5–9 × 0,7–1,2 cm; beyaz, tabanı şişkin; ellenince kızarır.",
         ring="Zarsı, yukarı yönelik halka.", volva=YOK, flesh="Beyaz, kesilince kan kırmızısı, sonra siyahımsı.",
         spores="Spor izi beyaz.", lifestyle="Saprotrof", hosts="Zengin topraklı yapraklı orman, park, kompost", phenology="Ağustos–Ekim",
         toxins=BILINMIYOR, tox_note=MIDE + " Kızaran etiyle tanınır.")
    kart("paxillus_rubicundulus", author="P.D. Orton",
         cap="4–10 cm; ortası çukur, kenar içe kıvrık. Kızılımsı – sarı kahve, ince pullu.", gills="Sapa inen; sarı-okr, basınca kahveleşir.",
         stem="3–6 × 0,8–1,5 cm; şapka renginde.", ring=YOK, volva=YOK, flesh="Sarımsı, kesilince kahveleşir.",
         spores="Spor izi kahve.", lifestyle="Ektomikorizal", hosts="Kızılağaç", phenology="Temmuz–Ekim",
         toxins="Paxillus sendromu (bağışıklık kaynaklı kan yıkımı) şüphesi",
         tox_note="Ölümcül olabilen P. involutus'un kızılağaç altında yetişen akrabasıdır; hiçbir Paxillus yenmemelidir.")
    cort(kart, "aureonarius_limonius", "(Fr.) Niskanen & Liimat.",
         "4–8 cm; dışbükey-düz. Limon-turuncu – altın sarısı, kuruyunca açılır.", "6–10 × 0,8–1,5 cm; sarı, sarı kuşaklı.",
         "Sarı; hafif turp kokusu.", "İğne yapraklılar (çam, ladin); asidik toprak", "Ağustos–Ekim",
         gills="Sapa bağlı; sarı-turuncu, sonra pas kahvesi.", extra="Eşanlam: Cortinarius limonius.")
    for sid, author, cap, stem, flesh, hosts, extra in [
        ("calonarius_citrinus", "(J.E. Lange ex P.D. Orton) Niskanen & Liimat.",
         "4–8 cm; dışbükey. Parlak limon sarısı, yapışkan.", "4–7 × 1–1,5 cm; sarı, kenarı keskin soğanlı.",
         "Sarı; hafif koku.", "Kayın; kireçli toprak", "Eşanlam: Cortinarius citrinus."),
        ("calonarius_cupreorufus", "(Brandrud) Niskanen & Liimat.",
         "5–10 cm; dışbükey. Bakır kırmızısı – kızıl turuncu, yapışkan.", "4–8 × 1,5–2 cm; soluk, kenarı keskin soğanlı.",
         "Beyazımsı-sarı; hafif koku.", "İğne yapraklılar; kireçli toprak", "Eşanlam: Cortinarius cupreorufus."),
        ("calonarius_elegantissimus", "(Rob. Henry) Niskanen & Liimat.",
         "5–10 cm; dışbükey. Sarı-turuncu, ortası kızıl tonlu, yapışkan.", "5–8 × 1,5–2 cm; sarı, kenarı keskin soğanlı.",
         "Sarı; KOH ile kırmızıya döner.", "Kayın; kireçli toprak", "Eşanlam: Cortinarius elegantissimus."),
        ("calonarius_odorifer", "(Britzelm.) Niskanen & Liimat.",
         "5–10 cm; dışbükey. Bakır-turuncu, kenarı yeşilimsi-sarı, yapışkan.", "4–8 × 1,5–2 cm; yeşilimsi-sarı, kenarı keskin soğanlı.",
         "Sarı-yeşil; güçlü anason kokusu (ayırt edici).", "İğne yapraklılar (ladin); kireçli toprak", "Eşanlam: Cortinarius odorifer."),
    ]:
        cort(kart, sid, author, cap, stem, flesh, hosts, "Ağustos–Ekim", gills="Sapa girintili bağlı; sarımsı, sonra pas kahvesi.",
             extra=extra + " " + CAL)
    kart("clitocybe_barbularum", author="(Romagn.) P.D. Orton",
         cap="1,5–4 cm; düz, ortası hafif çukur. Gri-kahve, nemliyken koyu, kuruyunca açılır.", gills="Sapa inen; gri-beyaz.",
         stem="2–4 × 0,3–0,5 cm; gri-kahve.", ring=YOK, volva=YOK, flesh="İnce; un kokusu.", spores="Spor izi beyaz.",
         lifestyle="Saprotrof", hosts="Kumul, kumlu kıyı çayırları", phenology="Ekim–Aralık", toxins=BILINMIYOR,
         tox_note="Küçük gri-beyaz Clitocybe'lerin bir kısmı muskarin içerir; hiçbiri yenmemelidir.")
    kart("clitocybe_phaeophthalma", author="(Pers.) Kuyper",
         cap="2–5 cm; huni biçimli. Beyazımsı-gri, ortası koyu gözlü.", gills="Sapa inen; beyazımsı.",
         stem="2–5 × 0,3–0,6 cm; beyazımsı.", ring=YOK, volva=YOK, flesh="İnce; tavuk kümesi gibi hoş olmayan koku.",
         spores="Spor izi beyaz.", lifestyle="Saprotrof", hosts="Yapraklı ve iğne yapraklı orman döküntüsü", phenology="Ağustos–Kasım",
         toxins="Muskarin şüphesi", tox_note="Eşanlam: Clitocybe hydrogramma. Kötü kokusu ayırt edicidir; yenmez.")
    cort(kart, "cortinarius_acutus", "(Pers.) Fr.",
         "0,5–2 cm; sivri konik. Okr-kahve, nemliyken çizgili, kuruyunca açılır; kenarda beyaz lif kalıntısı.",
         "3–7 × 0,1–0,3 cm; soluk okr, beyaz lifli.", "İnce; belirgin koku yok.", "İğne yapraklılar; nemli, yosunlu yerler", "Ağustos–Kasım")
    cort(kart, "cortinarius_armeniacus", "(Schaeff.) Fr.",
         "4–8 cm; dışbükey-tümsekli. Kayısı-okr, kuruyunca açılır.", "5–9 × 1–1,5 cm; beyaz, tabanı şişkin.",
         "Beyazımsı-okr; hafif koku.", "İğne yapraklılar (ladin, çam)", "Eylül–Kasım")
