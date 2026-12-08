"""Mikolojik kartlar, 5. parti (50 tür): kalan zehirli türler (3. bölüm) — Inocybe, Hebeloma, Entoloma,
küçük Lepiota, Galerina, Cortinarius ve Tricholoma. TASLAK; emin olunmayan ölçüler yazılmamıştır.
"""
YOK = "Yok"
MUSKARIN = "Muskarin"
MIDE = "Mide-bağırsak zehirlenmesi yapar."
BILINMIYOR = "Kesin bilinmiyor"
INO = "Inocybe ve yakın cinslerdeki türlerin çoğu muskarin içerir; hiçbiri yenmemelidir."
ENT = "Pembe spor izli Entoloma'ların hiçbiri yenmemelidir."
LEP = "Küçük pullu Lepiota türlerinin bir kısmı ölümcül amatoksin içerir; hiçbiri yenmemelidir."
GAL = "Aynı cinste ölümcül amatoksinli türler (G. marginata) bulunur."
CORT = "Cortinarius cinsinde ölümcül türler bulunduğundan hiçbiri yenmemelidir."
KAHVE = "Spor izi kahve."
PAS = "Spor izi pas kahvesi."
PEMBE = "Spor izi pembe; sporlar köşeli."


def ino(kart, sid, author, cap, stem, flesh, hosts, phen, spores=KAHVE, gills="Sapa bağlı; krem-gri, sonra kahve.", extra=""):
    kart(sid, author=author, cap=cap, gills=gills, stem=stem, ring=YOK, volva=YOK, flesh=flesh, spores=spores,
         lifestyle="Ektomikorizal", hosts=hosts, phenology=phen, toxins=MUSKARIN, tox_note=(extra + " " + INO).strip())


def ekle(kart):
    ino(kart, "inocybe_petiginosa", "(Fr.) Gillet", "1–2 cm; küçük, dışbükey-tümsekli. Gri-kahve, gümüşi ipeksi liflerle örtülü.",
        "2–4 × 0,1–0,3 cm; pembemsi-kahve, ince.", "İnce; hafif meni kokusu.", "Kayın; kireçli toprak", "Ağustos–Ekim",
        spores=KAHVE + " Sporlar yumrulu.")
    ino(kart, "inocybe_cincinnata", "(Fr.) Quél.", "2–4 cm; dışbükey. Kahve, yünlü-pulcuklu.",
        "3–6 × 0,3–0,5 cm; kahverengi, üst kısmı leylak-mor (ayırt edici).", "Açık kahve, sap üstünde leylak; meni kokusu.",
        "İğne yapraklı ve karışık orman", "Ağustos–Ekim")
    ino(kart, "inocybe_dulcamara", "(Pers.) P. Kumm.", "2–5 cm; dışbükey-düz. Okr-zeytin – sarı kahve, keçemsi-yünlü; gençken kortina.",
        "3–5 × 0,4–0,8 cm; şapka renginde, lifli.", "Sarımsı; bal–toprak kokusu.", "Kumlu yerler; söğüt, çam, kavak", "Haziran–Ekim",
        gills="Sapa bağlı; zeytin-kahve.")
    ino(kart, "inocybe_mixtilis", "(Britzelm.) Sacc.", "2–5 cm; dışbükey-tümsekli. Saman sarısı – açık kahve, yapışkanımsı, ışınsal lifli.",
        "3–6 × 0,3–0,6 cm; beyazımsı, tabanında keskin kenarlı soğan.", "Beyaz; zayıf koku.", "İğne yapraklı orman", "Ağustos–Ekim",
        spores=KAHVE + " Sporlar yumrulu.")
    ino(kart, "inocybe_napipes", "J.E. Lange", "2–5 cm; dışbükey, belirgin tümsekli. Koyu kahve, ışınsal lifli.",
        "4–8 × 0,4–0,7 cm; açık kahve, tabanında şalgam gibi beyaz soğan.", "Beyazımsı; meni kokusu.",
        "Çam, ladin, huş; nemli asidik topraklar", "Ağustos–Ekim", spores=KAHVE + " Sporlar yumrulu.")
    ino(kart, "inocybe_nitidiuscula", "(Britzelm.) Lapl.", "2–4 cm; konik-tümsekli. Kızıl kahve, tümseği koyu, ışınsal lifli.",
        "4–7 × 0,3–0,5 cm; kızılımsı, tabanında küçük beyaz soğan.", "Beyazımsı; meni kokusu.", "Yapraklı ve iğne yapraklı orman", "Ağustos–Ekim")
    ino(kart, "inocybe_whitei", "(Berk. & Broome) Sacc.", "2–5 cm; konik-tümsekli. Saf beyaz, ipeksi; yaşlanınca ve ezilince pembe-kızıl olur.",
        "3–6 × 0,4–0,8 cm; beyaz, kızaran.", "Beyaz, kesilince kızarır.", "İğne yapraklı orman", "Ağustos–Ekim",
        extra="Eşanlam: Inocybe pudica. Beyaz I. geophylla ile karışır; bu türün kızarması ayırt edicidir.")
    ino(kart, "inocybe_flocculosa", "Sacc.", "2–4 cm; dışbükey-tümsekli. Kahverengi, kalkık yünlü pulcuklu.",
        "3–6 × 0,3–0,5 cm; açık kahve, beyaz unlu.", "Beyazımsı; meni kokusu.", "Yapraklı ve iğne yapraklı orman", "Temmuz–Ekim")
    ino(kart, "inocybe_fraudans", "(Britzelm.) Sacc.", "3–7 cm; dışbükey-tümsekli. Okr-kahve, ışınsal lifli; yaşlıda kızıl lekeli.",
        "4–8 × 0,5–1 cm; beyazımsı, kızaran.", "Beyaz, kesilince kızarır; güçlü olgun armut kokusu.", "Yapraklı orman, park", "Temmuz–Ekim",
        extra="Eşanlam: Inocybe pyriodora.")
    ino(kart, "inocybe_hirtella", "Bres.", "1–3 cm; konik-tümsekli. Okr-sarı – saman, ince lifli.",
        "2–5 × 0,2–0,4 cm; açık renkli.", "İnce; acıbadem kokusu.", "Yapraklı orman", "Ağustos–Ekim")
    ino(kart, "inocybe_sindonia", "(Fr.) P. Karst.", "2–5 cm; konik-tümsekli. Soluk krem – saman, yünlü-ipeksi.",
        "3–6 × 0,3–0,6 cm; beyazımsı, unlu.", "Beyaz; meni kokusu.", "İğne yapraklı orman", "Ağustos–Ekim")
    ino(kart, "inocybe_lanuginosa", "(Bull.) P. Kumm.", "1,5–4 cm; dışbükey. Koyu kahve, yoğun kalkık pullu-yünlü.",
        "3–6 × 0,3–0,5 cm; kahve, pullu.", "Açık kahve; hafif koku.", "Çürük odun ve yosun üzerinde; iğne yapraklı orman", "Temmuz–Ekim",
        spores=KAHVE + " Sporlar yumrulu.")
    ino(kart, "inocybe_griseolilacina", "J.E. Lange", "1,5–4 cm; dışbükey. Gri-leylak, lifli-pulcuklu.",
        "3–6 × 0,3–0,5 cm; leylak tonlu, unlu.", "Beyazımsı-leylak; meni kokusu.", "Yapraklı orman; kireçli toprak", "Ağustos–Ekim")
    ino(kart, "inosperma_adaequatum", "(Britzelm.) Matheny & Esteve-Rav.", "4–9 cm; dışbükey-tümsekli. Kızıl-şarap kahvesi, ışınsal lifli, kızaran.",
        "5–9 × 1–1,5 cm; beyaz-pembe, kızaran.", "Beyaz, kesilince şarap kırmızısı.", "Yapraklı orman (kayın, meşe)", "Temmuz–Ekim",
        spores=KAHVE + " Sporlar fasulye biçimli, düz.", extra="Eşanlam: Inocybe adaequata, I. jurana.")
    ino(kart, "pseudosperma_sororium", "(Kauffman) Matheny & Esteve-Rav.", "3–7 cm; konik-tümsekli. Saman sarısı, ışınsal lifli, kenardan yarılır.",
        "5–9 × 0,5–1 cm; beyazımsı-sarımsı.", "Beyaz; yeşil mısır kokusu.", "Yapraklı ve iğne yapraklı orman", "Temmuz–Ekim",
        spores=KAHVE + " Sporlar fasulye biçimli, düz.", extra="P. rimosum'un yakın türüdür.")

    kart("hebeloma_sacchariolens", author="Quél.",
         cap="2–5 cm; dışbükey. Krem – soluk kil rengi, nemliyken yapışkan.", gills="Sapa bağlı; açık kil kahvesi.",
         stem="3–6 × 0,3–0,7 cm; beyazımsı.", ring=YOK, volva=YOK, flesh="Beyaz; güçlü, tatlı yanık şeker – çiçek kokusu.",
         spores="Spor izi kil kahvesi. Sporlar badem biçimli, iri.",
         lifestyle="Ektomikorizal", hosts="Yapraklı ağaçlar; nemli yerler", phenology="Eylül–Kasım", toxins=BILINMIYOR, tox_note=MIDE)
    kart("hebeloma_velutipes", author="Bruchet",
         cap="3–7 cm; dışbükey. Krem – devetüyü, ortası koyu; yapışkan.", gills="Sapa bağlı; açık kahve, kenarı beyaz.",
         stem="4–8 × 0,5–1 cm; beyaz, baştan sona unlu-pulcuklu.", ring=YOK, volva=YOK, flesh="Beyaz; turp kokusu, acı.",
         spores="Spor izi kil kahvesi. Sporlar badem biçimli, ince siğilli.",
         lifestyle="Ektomikorizal", hosts="Yapraklı ve iğne yapraklılar; park", phenology="Eylül–Kasım", toxins=BILINMIYOR, tox_note=MIDE)
    kart("hebeloma_laterinum", author="(Batsch) Vesterh.",
         cap="5–10 cm; dışbükey. Tuğla – kızıl kahve, kenar açık renkli.", gills="Sapa girintili bağlı; kil kahvesi.",
         stem="5–9 × 1–2 cm; beyazımsı, unlu.", ring=YOK, volva=YOK, flesh="Beyaz; meyvemsi-turp kokusu.",
         spores="Spor izi kil kahvesi.", lifestyle="Ektomikorizal", hosts="İğne yapraklılar; kireçli toprak", phenology="Eylül–Kasım",
         toxins=BILINMIYOR, tox_note=MIDE + " Eşanlam: Hebeloma edurum.")

    def ent(sid, author, cap, stem, flesh, hosts, phen, gills="Sapa girintili bağlı; beyazımsı, sonra pembe.", extra=""):
        kart(sid, author=author, cap=cap, gills=gills, stem=stem, ring=YOK, volva=YOK, flesh=flesh, spores=PEMBE,
             lifestyle="Saprotrof / mikorizal", hosts=hosts, phenology=phen, toxins=BILINMIYOR, tox_note=(extra + " " + ENT).strip())
    ent("entoloma_lividoalbum", "(Kühner & Romagn.) Kubička", "4–8 cm; dışbükey-düz. Gri-kahve, nem çekici.",
        "5–9 × 1–1,5 cm; beyaz.", "Beyaz; un kokusu.", "Yapraklı orman, nemli yerler", "Ağustos–Ekim")
    ent("entoloma_sepium", "(Noulet & Dass.) Richon & Roze", "5–12 cm; dışbükey. Beyazımsı – açık gri-krem, ipeksi.",
        "5–10 × 1–2 cm; beyaz.", "Beyaz; un kokusu.", "Alıç, çakal eriği, elma gibi gülgiller altında; çalılık", "Nisan–Haziran",
        extra="Bazı ülkelerde pişirilerek yenir; zehirli Entoloma'larla karışma riski yüksektir.")
    ent("entoloma_hirtipes", "(Schumach.) M.M. Moser", "3–7 cm; konik, sivri tümsekli. Koyu kahve, nem çekici, çizgili.",
        "6–12 × 0,4–0,8 cm; kahverengi, tabanı tüylü.", "İnce; güçlü ekşimiş un – balık kokusu.", "İğne yapraklı dağ ormanları", "Nisan–Haziran")
    ent("entoloma_conferendum", "(Britzelm.) Noordel.", "2–5 cm; konik-dışbükey. Kızıl kahve, nem çekici.",
        "4–8 × 0,3–0,6 cm; gri-kahve, gümüşi çizgili.", "İnce; hafif un kokusu.", "Çayır, mera, orman kenarı", "Mayıs–Kasım",
        extra="Sporları yıldız (haç) biçimlidir.")
    ent("entoloma_aprile", "(Britzelm.) Sacc.", "3–7 cm; konik-tümsekli. Koyu gri-kahve, nem çekici.",
        "4–8 × 0,5–1 cm; gri, lifli.", "İnce; un kokusu.", "Karaağaç ve diğer yapraklılar altında", "Nisan–Haziran",
        extra="İlkbaharda kuzu göbeği döneminde çıkar.")
    ent("entoloma_cetratum", "(Fr.) M.M. Moser", "2–4 cm; konik-çan. Bal sarısı – kahve, nem çekici, çizgili.",
        "4–8 × 0,2–0,4 cm; sarı-kahve, gümüşi lifli.", "İnce; kokusuz.", "Yosunlu iğne yapraklı orman", "Ağustos–Ekim",
        gills="Sapa bağlı; açık kahve, sonra pembemsi.")
    ent("entoloma_serrulatum", "(Fr.) Hesler", "1–3 cm; düz, ortası çukur. Mavi-siyah, ince pullu.",
        "3–5 × 0,2–0,3 cm; mavi-siyah.", "İnce; hafif koku.", "Gübresiz çayır ve mera", "Temmuz–Ekim",
        gills="Sapa bağlı; açık mavimsi, sonra pembe; kenarı koyu mavi noktalı.")
    ent("entoloma_mougeotii", "(Fr.) Hesler", "2–5 cm; dışbükey. Gri-menekşe, ince pulcuklu.",
        "3–6 × 0,3–0,5 cm; gri-menekşe.", "İnce; hafif koku.", "Kireçli çayır", "Ağustos–Ekim")

    def lep(sid, author, cap, stem, ring, hosts, phen, flesh="Beyaz; hafif koku.", spores="Spor izi beyaz.", toxins=BILINMIYOR, extra=""):
        kart(sid, author=author, cap=cap, gills="Serbest; beyaz-krem.", stem=stem, ring=ring, volva=YOK, flesh=flesh, spores=spores,
             reactions="Sporlar dekstrinoit.", lifestyle="Saprotrof", hosts=hosts, phenology=phen, toxins=toxins, tox_note=(extra + " " + LEP).strip())
    lep("lepiota_boudieri", "Guég.", "2–4 cm; dışbükey. Turuncu-kahve, ince lifli-tanecikli.",
        "3–6 × 0,2–0,4 cm; krem, aşağısı kahve lifli.", "Belirsiz halka bölgesi.", "Yapraklı orman; kireçli toprak", "Ağustos–Kasım")
    lep("lepiota_grangei", "(Eyre) Kühner", "1,5–4 cm; dışbükey. Yeşil – zeytin tonlu kahve pullar.",
        "3–5 × 0,2–0,4 cm; krem, yeşilimsi-kahve pullu.", "Belirsiz halka bölgesi.", "Yapraklı orman; kireçli, besince zengin toprak",
        "Ağustos–Kasım", toxins="Amatoksin içerdiği düşünülüyor")
    lep("lepiota_oreadiformis", "Velen.", "2–4 cm; dışbükey-tümsekli. Krem – açık okr, ince pullu.",
        "4–6 × 0,3–0,5 cm; krem, aşağısı pamuksu-pullu.", "Belirsiz halka bölgesi.", "Çayır, kumul", "Eylül–Kasım")
    lep("lepiota_magnispora", "Murrill", "3–6 cm; çan-düz. Ortası kahve, geri kalanı sarımsı-krem pamuksu pullu.",
        "5–9 × 0,4–0,7 cm; sarı-krem, yoğun yünlü-pamuksu.", "Pamuksu halka bölgesi.", "Yapraklı ve iğne yapraklı orman", "Ağustos–Kasım",
        spores="Spor izi beyaz. Sporlar çok uzun iğ biçimli.", extra="Eşanlam: Lepiota ventriosospora.")
    lep("lepiota_ignivolvata", "Bousset & Joss. ex Joss.", "4–8 cm; dışbükey. Beyazımsı-krem, ortası kahve, ince pullu.",
        "6–10 × 0,5–1 cm; beyaz, tabanında turuncu-kırmızı halka gibi kuşak (ayırt edici).", "Zarsı halka.",
        "Yapraklı ve iğne yapraklı orman", "Eylül–Kasım", flesh="Beyaz; lastik kokusu.")
    lep("lepiota_lilacea", "Bres.", "1,5–3 cm; dışbükey. Krem zemin üzerinde leylak-mor kahve pullar.",
        "2–4 × 0,2–0,3 cm; krem, mor pullu.", "Küçük, mor kenarlı halka.", "Çimenlik, bahçe, sera; ılık bölgeler", "Haziran–Ekim",
        toxins="Amatoksin içerdiği bildirilmiştir")

    def gal(sid, author, cap, stem, hosts, phen, ring="Yok ya da belirsiz lifli halka izi."):
        kart(sid, author=author, cap=cap, gills="Sapa bağlı; okr, sonra pas kahvesi.", stem=stem, ring=ring, volva=YOK,
             flesh="Çok ince.", spores=PAS + " Sporlar badem biçimli, siğilli.", lifestyle="Saprotrof", hosts=hosts,
             phenology=phen, toxins=BILINMIYOR, tox_note=GAL + " Küçük kahverengi mantarlar yenmemelidir.")
    gal("galerina_pumila", "(Pers.) M. Lange", "0,5–2 cm; çan-dışbükey. Okr-bal sarısı, nem çekici, çizgili.",
        "2–5 × 0,1–0,2 cm; okr, ince.", "Yosun ve çimen arası", "Ağustos–Kasım")
    gal("galerina_hypnorum", "(Schrank) Kühner", "0,4–1,2 cm; çan. Bal sarısı, çizgili.",
        "2–4 × 0,1 cm; çok ince, okr.", "Yosun üzerinde", "Mayıs–Kasım")
    gal("galerina_paludosa", "(Fr.) Kühner", "1–3 cm; konik-çan. Bal kahvesi, nem çekici, çizgili.",
        "5–12 × 0,2–0,3 cm; uzun, kahve; üzerinde beyaz kuşaklar.", "Turbalık, bataklıkta Sphagnum yosunu içinde", "Haziran–Ekim",
        ring="Beyaz, lifli kuşaklar.")

    kart("conocybe_aporos", author="Kits van Wav.",
         cap="1–3 cm; çan-dışbükey. Okr-kahve, nem çekici.", gills="Sapa bağlı; pas kahvesi.",
         stem="3–6 × 0,2–0,4 cm; açık kahve.", ring="Zarsı, hareketli halka.", volva=YOK, flesh="İnce.",
         spores=PAS, lifestyle="Saprotrof", hosts="Orman kenarı, odun yongası", phenology="Nisan–Haziran",
         toxins=BILINMIYOR, tox_note="Aynı gruptaki C. rugosa ve C. filaris amatoksin içerir; yenmemelidir. Eşanlam: Pholiotina aporos.")

    kart("clitocybe_agrestis", author="Harmaja",
         cap="2–4 cm; düz, ortası çukur. Beyazımsı – devetüyü, mat.", gills="Sapa doğru inen, sık; krem.",
         stem="2–4 × 0,3–0,5 cm; beyazımsı.", ring=YOK, volva=YOK, flesh="İnce; hafif un kokusu.",
         spores="Spor izi beyaz.", lifestyle="Saprotrof", hosts="Çayır, çimenlik", phenology="Ağustos–Kasım",
         toxins=MUSKARIN, tox_note="Muskarin zehirlenmesi yapar; beyaz çayır Clitocybe'leri yenmemelidir.")
    kart("clitocybe_diatreta", author="(Fr.) P. Kumm.",
         cap="2–5 cm; düz, sonra huni. Et pembesi – devetüyü, nem çekici, kırağı gibi örtülü.", gills="Sapa doğru inen; krem-pembemsi.",
         stem="2–5 × 0,3–0,6 cm; şapka renginde.", ring=YOK, volva=YOK, flesh="İnce; hafif koku.",
         spores="Spor izi pembemsi-krem.", lifestyle="Saprotrof", hosts="İğne yapraklı orman çöpü", phenology="Eylül–Aralık",
         toxins="Muskarin içerdiği düşünülüyor", tox_note="Zehirli sayılır.")

    def cort(sid, author, cap, gills, stem, flesh, hosts, phen, extra=""):
        kart(sid, author=author, cap=cap, gills=gills, stem=stem, ring="Yok; kortina izi.", volva=YOK, flesh=flesh,
             spores=PAS + " Sporlar siğilli.", lifestyle="Ektomikorizal", hosts=hosts, phenology=phen,
             toxins=BILINMIYOR, tox_note=(extra + " " + CORT).strip())
    cort("cortinarius_hinnuleus", "Fr.", "3–6 cm; konik-tümsekli. Tarçın-turuncu kahve, nem çekici.",
         "Sapa bağlı, seyrek; tarçın kahvesi.", "5–9 × 0,5–1 cm; açık kahve, üzerinde beyaz kuşak.", "Kahverengimsi; güçlü toprak kokusu.",
         "Yapraklı orman (kayın, meşe, fındık)", "Eylül–Kasım")
    cort("cortinarius_cotoneus", "Fr.", "4–8 cm; dışbükey. Zeytin sarısı – zeytin kahvesi, keçemsi-pulcuklu.",
         "Sapa bağlı; zeytin-kahve.", "5–9 × 1–1,5 cm; zeytin-sarı, kahve kuşaklı.", "Zeytin-sarı; turp kokusu.",
         "Kayın; kireçli toprak", "Ağustos–Ekim")
    cort("cortinarius_obtusus", "(Fr.) Fr.", "2–4 cm; konik-tümsekli. Tarçın kahvesi, nem çekici, kururken açılır.",
         "Sapa bağlı; açık kahve.", "4–8 × 0,3–0,6 cm; beyazımsı-kahve.", "İnce; iyodoform kokusu.",
         "İğne yapraklı orman; asidik toprak", "Ağustos–Kasım")
    cort("cortinarius_venetus", "(Fr.) Fr.", "3–6 cm; dışbükey. Zeytin yeşili, keçemsi-pulcuklu.",
         "Sapa bağlı; zeytin-yeşil.", "4–7 × 0,6–1,2 cm; yeşilimsi-sarı.", "Sarı-yeşil; turp kokusu.",
         "İğne yapraklı ve kayın ormanları", "Eylül–Kasım", extra="UV ışıkta sarı parlar. Eşanlam: Dermocybe veneta.")
    cort("cortinarius_purpureus", "(Pers.) Fuckel", "3–6 cm; dışbükey. Mor-kahve – kızıl mor tonlu, ince lifli.",
         "Sapa bağlı; mor-kırmızı, sonra pas.", "4–7 × 0,5–1 cm; mor-kırmızı lifli.", "Mor tonlu.",
         "İğne yapraklı orman", "Ağustos–Ekim", extra="Eşanlam: Cortinarius phoeniceus, Dermocybe phoenicea.")
    cort("cortinarius_malicorius", "Fr.", "2–5 cm; dışbükey. Zeytin-sarı – turuncu kahve, ince lifli.",
         "Sapa bağlı; turuncu-kahve.", "3–7 × 0,4–0,8 cm; sarı-zeytin, turuncu lifli.", "Zeytin-sarı; turp kokusu.",
         "İğne yapraklı orman, yosunlu yerler", "Ağustos–Ekim", extra="Eşanlam: Dermocybe malicoria.")
    cort("cortinarius_uliginosus", "Berk.", "2–5 cm; konik-tümsekli. Bakır-kırmızı – turuncu kahve, ipeksi.",
         "Sapa bağlı; sarı, sonra pas.", "4–8 × 0,4–0,7 cm; sarı, kırmızı lifli.", "Sarımsı.",
         "Söğüt; bataklık ve ıslak alanlar", "Ağustos–Ekim", extra="Eşanlam: Dermocybe uliginosa.")
    cort("cortinarius_flexipes", "(Pers.) Fr.", "1,5–4 cm; sivri konik. Koyu kahve, kenarda beyaz lifli.",
         "Sapa bağlı; gri-mor, sonra kahve.", "4–8 × 0,3–0,5 cm; kahve, beyaz kuşak ve lifli.", "Kahve; sardunya kokusu.",
         "İğne yapraklı ve karışık orman, yosunlu yerler", "Ağustos–Kasım", extra="Eşanlam: Cortinarius paleaceus.")

    kart("tricholoma_ustaloides", author="Romagn.",
         cap="5–10 cm; dışbükey. Kestane kahvesi, kenar açık; çok yapışkan.", gills="Sapa girintili bağlı; beyaz, kızıl lekeli.",
         stem="5–9 × 1–2 cm; beyaz, aşağısı kahve lifli.", ring=YOK, volva=YOK, flesh="Beyaz; un kokusu, acı tat.",
         spores="Spor izi beyaz.", lifestyle="Ektomikorizal", hosts="Meşe", phenology="Eylül–Kasım", toxins=BILINMIYOR, tox_note=MIDE)
    kart("tricholoma_sciodes", author="(Pers.) C. Martín",
         cap="4–8 cm; konik-tümsekli. Gri, koyu ışınsal lifli, pembemsi tonlu.", gills="Sapa girintili bağlı; beyaz-gri, kenarı siyah noktalı.",
         stem="5–9 × 1–1,5 cm; beyaz.", ring=YOK, volva=YOK, flesh="Beyaz; acı-yakıcı tat.",
         spores="Spor izi beyaz.", lifestyle="Ektomikorizal", hosts="Kayın; kireçli toprak", phenology="Eylül–Kasım",
         toxins=BILINMIYOR, tox_note=MIDE + " Yenir T. terreum ile karıştırılır.")
    kart("tricholoma_frondosae", author="Kalamees & Shchukin",
         cap="5–10 cm; dışbükey-düz. Sarı-yeşil, ortası kahve pulcuklu.", gills="Sapa girintili bağlı; kükürt sarısı.",
         stem="5–8 × 1–2 cm; sarı.", ring=YOK, volva=YOK, flesh="Beyaz-sarımsı; un kokusu.",
         spores="Spor izi beyaz.", lifestyle="Ektomikorizal", hosts="Titrek kavak, huş", phenology="Eylül–Kasım",
         toxins="Kas yıkımı (rabdomiyoliz) bildirilen T. equestre grubundan",
         tox_note="Sarıkarakız (T. equestre) grubunun yapraklı ağaç üyesidir; art arda yenince kas yıkımı riski taşır.")
    kart("agaricus_iodosmus", author="Heinem.",
         cap="5–10 cm; dışbükey. Beyaz, ortası açık kahve pulcuklu; ovulunca sararır.", gills="Serbest; pembe-gri, sonra çikolata kahvesi.",
         stem="5–9 × 1–1,5 cm; beyaz, tabanı soğanlı.", ring="Zarsı, sarkık halka.", volva=YOK,
         flesh="Beyaz, sap tabanında kesilince sararır; iyot – mürekkep kokusu.", spores="Spor izi çikolata kahvesi.",
         lifestyle="Saprotrof", hosts="Park, bahçe, kireçli toprak", phenology="Temmuz–Kasım",
         toxins="Fenollü bileşikler", tox_note=MIDE + " A. xanthodermus'un yakınıdır.")
