"""Mikolojik kartlar, 9. parti (39 tür): E-10 ile eklenen zehirli türler (çoğu Kuzey Amerika ve Avustralya).
TASLAK; emin olunmayan ölçüler yazılmamıştır."""
from mikoloji_parti6 import cort, ent, gal, ino, hel, YOK, BILINMIYOR, MIDE, MUSKARIN, PEMBE
from mikoloji_parti8 import rus

AMAT = "Amatoksinler (α-, β-amanitin)"
IBO = "İbotenik asit ve muskimol"
PSI = "Psilosibin, psilosin"
PSI_NOT = "Halüsinasyon, kaygı ve bilinç bozukluğu yapar; yasal düzenlemeye tabidir. Ölümcül Galerina'larla karıştırılabilir."
AMA_NOT = "Amanita türleri ölümcül türlerle karışabildiği için uzman dışında toplanmamalıdır."


def ekle(kart):
    kart("agaricus_californicus", author="Peck",
         cap="5–10 cm; dışbükey-düz. Beyaz – açık kahve, ortası koyu, ince lifli; ovulunca sararır.", gills="Serbest; pembe, sonra çikolata kahvesi.",
         stem="3–6 × 1–2 cm; beyaz, tabanı soğansız.", ring="Zarsı, tek katlı halka.", volva=YOK,
         flesh="Beyaz; mürekkep – fenol kokusu (ayırt edici).", spores="Spor izi çikolata kahvesi.", lifestyle="Saprotrof",
         hosts="Çimenlik, park, meşe altı; Kaliforniya", phenology="Sonbahar–kış (yağışlı dönem)", toxins="Fenollü bileşikler",
         tox_note=MIDE + " A. xanthodermus grubundandır; yenir çayır mantarıyla karışır.")
    kart("agaricus_hondensis", author="Murrill",
         cap="6–12 cm; dışbükey. Soluk pembemsi-kahve lifli; ovulunca hafif sararır.", gills="Serbest; soluk pembe, sonra çikolata kahvesi.",
         stem="6–12 × 1–2 cm; beyaz, tabanı hafif şişkin.", ring="Kalın, keçe gibi, alt yüzü pamuksu halka.", volva=YOK,
         flesh="Beyaz, bazen pembeleşir; fenol kokusu.", spores="Spor izi çikolata kahvesi.", lifestyle="Saprotrof",
         hosts="İğne yapraklı ve karışık orman; Kuzey Amerika'nın batısı", phenology="Sonbahar", toxins="Fenollü bileşikler", tox_note=MIDE)
    for sid, a, cap, gills, stem, ring, volva, flesh, hosts, phen, tox, note in [
        ("amanita_abrupta", "Peck", "4–10 cm; dışbükey-düz. Beyaz, sivri piramit pullu.", "Serbest; beyaz, sık.",
         "8–12 × 1–1,5 cm; beyaz, tabanda birden genişleyen kenarlı soğan.", "Zarsı, sarkık, beyaz halka.", "Soğanın üst kenarında belirsiz pul kalıntısı.",
         "Beyaz.", "Yapraklı ve karışık orman; Kuzey Amerika'nın doğusu, Doğu Asya", "Yaz–sonbahar", "Böbrek ve karaciğere zararlı, tam tanımlanmamış zehirler",
         "Japonya'da karaciğer hasarlı zehirlenmelerden sorumlu tutulmuştur. " + AMA_NOT),
        ("amanita_frostiana", "(Peck) Sacc.", "3–7 cm; dışbükey-düz. Turuncu-kırmızı, sarı pullu, kenar çizgili.", "Serbest; beyaz-krem.",
         "5–10 × 0,5–1 cm; sarımsı, tabanda yakalı küçük soğan.", "Sarı, zarsı, düşebilen halka.", "Soğan kenarında sarı pul halkası.",
         "Beyaz.", "Karışık orman; Kuzey Amerika'nın doğusu", "Yaz–sonbahar", IBO, "Sinek mantarı akrabasıdır. " + AMA_NOT),
        ("amanita_multisquamosa", "Peck", "3–8 cm; dışbükey-düz. Krem – açık kahve, beyaz pullu, kenar çizgili.", "Serbest; beyaz.",
         "5–10 × 0,5–1 cm; beyaz, tabanda yakalı soğan.", "Zarsı, beyaz halka.", "Soğanın üstünde yakalı kenar (ayırt edici).",
         "Beyaz.", "Karışık orman; Kuzey Amerika'nın doğusu", "Yaz–sonbahar", IBO, "Küçük panter mantarı olarak bilinir. " + AMA_NOT),
        ("amanita_ocreata", "Peck", "5–12 cm; yarım küre, sonra dışbükey-düz. Beyaz – krem, ortası soluk sarımsı olabilir; pulsuz.", "Serbest; beyaz, sık.",
         "8–15 × 1–2,5 cm; beyaz, tabanı soğanlı.", "Beyaz, zarsı, kolay düşen halka.", "Kalın, beyaz, torba biçimli volva.",
         "Beyaz; yaşlıda kötü koku.", "Canlı meşe altında; Kuzey Amerika'nın batısı (Kaliforniya)", "Kış–ilkbahar (Ocak–Nisan)", AMAT,
         "Batı ölüm meleği. Pişirme, kurutma ve dondurma zehri yok etmez; yenir A. velosa ile aynı dönemde çıkar."),
        ("amanita_persicina", "(Dav.T. Jenkins) Tulloss & Geml", "5–12 cm; dışbükey-düz. Şeftali-turuncu, krem pullu.", "Serbest; beyaz-krem.",
         "6–12 × 1–2 cm; beyaz-krem, tabanda halkalı soğan.", "Krem, zarsı halka.", "Soğan üstünde 2–3 pul halkası.",
         "Beyaz.", "Çam ve meşe; Kuzey Amerika'nın doğusu", "Yaz–sonbahar", IBO, "Doğu Amerika'nın sinek mantarıdır. " + AMA_NOT),
        ("amanita_spreta", "(Peck) Sacc.", "5–12 cm; dışbükey-düz. Gri-kahve, pulsuz, kenar hafif çizgili.", "Serbest; beyaz.",
         "8–14 × 1–2 cm; beyaz, tabanı soğansız.", "Beyaz, zarsı halka.", "Beyaz, uzun, torba biçimli volva.",
         "Beyaz.", "Meşe; kumlu toprak; Kuzey Amerika'nın doğusu", "Yaz–sonbahar", BILINMIYOR, "Zehirli olduğundan şüphelenilir. " + AMA_NOT),
    ]:
        kart(sid, author=a, cap=cap, gills=gills, stem=stem, ring=ring, volva=volva, flesh=flesh, spores="Spor izi beyaz.",
             reactions="Sporlar amiloid." if sid in ("amanita_ocreata", "amanita_abrupta") else "",
             lifestyle="Ektomikorizal", hosts=hosts, phenology=phen, toxins=tox, tox_note=note)
    for sid, a, cap, stem, flesh, hosts, extra in [
        ("calonarius_alcalinophilus", "(Rob. Henry) Niskanen & Liimat.", "5–10 cm; dışbükey. Altın sarısı – turuncu-sarı, yapışkan.",
         "4–7 × 1,5–2 cm; sarı, kenarı keskin soğanlı.", "Sarı; hafif koku.", "Kayın, meşe; kireçli toprak", "Eşanlam: Cortinarius alcalinophilus."),
        ("calonarius_callochrous", "(Pers.) Niskanen & Liimat.", "4–8 cm; dışbükey. Sarı-okr, yapışkan.",
         "4–7 × 1–1,5 cm; beyaz-sarımsı, kenarı keskin soğanlı.", "Beyaz-sarımsı; hafif koku.", "Kayın, meşe; kireçli toprak", "Eşanlam: Cortinarius callochrous. Gençken lameller leylaktır."),
    ]:
        cort(kart, sid, a, cap, stem, flesh, hosts, "Eylül–Kasım", gills="Sapa girintili bağlı; sarı ya da leylak, sonra pas kahvesi.", extra=extra)
    kart("coprinopsis_variegata", author="(Peck) Redhead, Vilgalys & Moncalvo",
         cap="3–7 cm; yumurta biçimli, sonra çan. Gri-kahve, beyaz-krem yamalı pullar.", gills="Serbest; beyaz, sonra siyah ve mürekkebe döner.",
         stem="5–12 × 0,5–1 cm; beyaz, tabanda halka izi.", ring="Tabanda belirsiz halka izi.", volva=YOK, flesh="İnce, beyaz; hoş olmayan koku.",
         spores="Spor izi siyah.", lifestyle="Saprotrof", hosts="Yapraklı ağaç kütükleri, odun talaşı; öbek hâlinde",
         phenology="İlkbahar–sonbahar (Mayıs–Kasım)", toxins="Koprin benzeri tepki şüphesi",
         tox_note=MIDE + " Alkolle birlikte tepki verebilir. Eşanlam: Coprinus quadrifidus.")
    for sid, a, cap, stem, flesh, extra in [
        ("cortinarius_archeri", "Berk.", "3–8 cm; dışbükey. Mor-menekşe, çok yapışkan.", "5–10 × 0,8–1,5 cm; mor, yapışkan.", "Mor.", "Avustralya'nın mor Myxacium türüdür."),
        ("cortinarius_austrovenetus", "Cleland", "3–7 cm; dışbükey. Yeşil-sarı, ipeksi.", "4–8 × 0,6–1 cm; sarı-zeytin.", "Sarı-yeşil.", "Yeşil tonlu Dermocybe grubundan; boyar madde içerir."),
    ]:
        cort(kart, sid, a, cap, stem, flesh, "Okaliptüs altında (Avustralya)", "Sonbahar", extra=extra)
    for sid, a, cap, stem, flesh, hosts, extra in [
        ("cortinarius_corrugatus", "Peck", "5–10 cm; çan-dışbükey. Okr-kahve, yapışkan, belirgin buruşuk.", "6–12 × 1–1,5 cm; sarımsı, tabanı soğanlı.",
         "Beyazımsı.", "Yapraklı orman; Kuzey Amerika'nın doğusu", "Buruşuk şapkası ayırt edicidir."),
        ("cortinarius_foetens", "(M.M. Moser) M.M. Moser", "4–8 cm; dışbükey. Kahverengi.", "5–8 × 1–1,5 cm; mor tonlu, tabanı soğanlı.",
         "Leylak-kahve; güçlü, hoş olmayan koku.", "İğne yapraklılar", "Kötü kokusu ayırt edicidir."),
        ("cortinarius_kauffmanianus", "A.H. Sm.", "8–15 cm; dışbükey, iri. Okr-kahve, yapışkan.", "6–10 × 2–3 cm; beyazımsı, keskin kenarlı soğanlı.",
         "Beyaz; hafif koku.", "İğne yapraklılar; Kuzey Amerika'nın batısı", ""),
        ("cortinarius_malachius", "(Fr.) Fr.", "4–9 cm; dışbükey. Gümüşi-leylak lifli, sonra kahve.", "5–9 × 1–2 cm; leylak tonlu, beyaz lifli.",
         "Leylak-kahve.", "İğne yapraklılar; asidik toprak", ""),
    ]:
        cort(kart, sid, a, cap, stem, flesh, hosts, "Ağustos–Ekim", extra=extra)
    for sid, a, cap, stem, hosts in [
        ("entoloma_incarnatofuscescens", "(Britzelm.) Noordel.", "1–3 cm; dışbükey. Lacivert – siyahımsı, ince lifli.", "3–6 × 0,2–0,3 cm; mavi.", "Eski çayırlar"),
        ("entoloma_murrayi", "(Berk. & M.A. Curtis) Sacc.", "1–4 cm; sivri konik. Tamamen sarı, ipeksi.", "4–10 × 0,2–0,4 cm; sarı, ince uzun.", "Nemli orman, yosun; Kuzey Amerika"),
        ("entoloma_quadratum", "(Berk. & M.A. Curtis) E. Horak", "1–4 cm; sivri konik. Somon-turuncu.", "4–10 × 0,2–0,4 cm; turuncu.", "Nemli orman, yosun; Kuzey Amerika"),
    ]:
        ent(kart, sid, a, cap, stem, hosts, "Yaz–sonbahar", extra="Sporları köşeli, dörtgen biçimlidir." if sid != "entoloma_incarnatofuscescens" else "")
    gal(kart, "galerina_mniophila", "(Lasch) Kühner", "0,5–1,5 cm; çan biçimli. Bal sarısı, çizgili.", "3–7 × 0,1 cm; şapka renginde, uzun.", "Yosun arasında", "Yaz–sonbahar")
    gal(kart, "galerina_triscopa", "(Fr.) Kühner", "0,5–1,5 cm; konik. Turuncu-kahve, kuruyunca açılır.", "2–4 × 0,1 cm; kahve.", "Çürük iğne yapraklı odun", "Sonbahar")
    for sid, a, cap, hosts in [
        ("gymnopilus_dilepis", "(Berk. & Broome) Singer", "3–7 cm; dışbükey. Mor-kahve, kalkık pullu.", "Odun ve malç; tropik bölgeler"),
        ("gymnopilus_luteus", "(Peck) Hesler", "4–10 cm; dışbükey. Sarı-turuncu, ipeksi lifli.", "Yapraklı ağaç odunu; Kuzey Amerika'nın doğusu"),
    ]:
        kart(sid, author=a, cap=cap, gills="Sapa bağlı; sarı, sonra pas kahvesi.", stem="4–8 × 0,5–1 cm; şapka renginde, lifli.",
             ring="İnce, lifli halka ya da halka izi.", volva=YOK, flesh="Sarımsı; acı tat.", spores="Spor izi pas turuncusu.",
             lifestyle="Saprotrof (odun)", hosts=hosts, phenology="Yaz–sonbahar", toxins=PSI, tox_note=PSI_NOT)
    hel(kart, "helvella_vespertina", "N.H. Nguyen & Vellinga", "3–8 cm; düzensiz loblu eyer. Gri – siyah.",
        "4–10 × 1,5–3 cm; beyaz-gri, derin oluklu-kaburgalı.", "İğne yapraklılar; Kuzey Amerika'nın batısı", "Sonbahar",
        extra="Batı Amerika'nın H. lacunosa benzeri türüdür.")
    ino(kart, "inocybe_stellatospora", "(Peck) Massee", "2–4 cm; dışbükey. Kahve, pullu.", "3–6 × 0,3–0,5 cm; kahve.",
        "Beyazımsı; meni kokusu.", "Karışık orman; Kuzey Amerika", "Yaz–sonbahar", spores="Spor izi kahve. Sporlar yıldız biçimli dikenli.")
    kart("lactarius_xanthogalactus", author="Peck",
         cap="4–9 cm; dışbükey, ortası çukur. Turuncu-kahve, belirsiz bantlı.", gills="Sapa bağlı; krem-pembemsi.",
         stem="3–6 × 1–1,5 cm; şapka renginde, sonra oyuk.", ring=YOK, volva=YOK,
         flesh="Krem; süt beyaz, havada hızla kükürt sarısına döner; yakıcı tat.", spores="Spor izi krem.",
         lifestyle="Ektomikorizal", hosts="Meşe ve iğne yapraklılar; Kuzey Amerika'nın batısı", phenology="Sonbahar–kış",
         toxins=BILINMIYOR, tox_note=MIDE + " Sararan sütlü L. chrysorrheus grubundandır.")
    for sid, a, cap, extra in [
        ("leucocoprinus_cretaceus", "(Bull.) Locq.", "3–7 cm; yumurta, sonra çan. Tebeşir beyazı, unlu-pullu.", "Kenarı hafif çizgili."),
        ("leucocoprinus_ianthinus", "(Sacc.) Locq.", "1,5–4 cm; çan-dışbükey. Mor-leylak pulcuklu, ortası koyu.", "Kenarı çizgili."),
    ]:
        kart(sid, author=a, cap=cap + " " + extra, gills="Serbest; beyaz.", stem="4–8 × 0,3–0,6 cm; şapka renginde, tabanı şişkin.",
             ring="Küçük, zarsı, kolay düşen halka.", volva=YOK, flesh="İnce, beyaz.", spores="Spor izi beyaz.",
             lifestyle="Saprotrof", hosts="Saksı toprağı, sera, kompost", phenology="Yıl boyu (sera); yaz–sonbahar",
             toxins=BILINMIYOR, tox_note=MIDE + " Saksıdaki sarı L. birnbaumii'nin akrabasıdır.")
    kart("panaeolus_cyanescens", author="(Berk. & Broome) Sacc.",
         cap="1,5–4 cm; çan-dışbükey. Açık gri-beyaz, kuruyunca çatlar; ellenince maviye döner.", gills="Sapa bağlı; siyah benekli, kenarı beyaz.",
         stem="7–12 × 0,2–0,4 cm; beyaz-gri, ellenince mavileşir.", ring=YOK, volva=YOK, flesh="İnce; maviye döner.",
         spores="Spor izi siyah.", lifestyle="Saprotrof (gübre)", hosts="İnek ve at gübresi; tropik ve sıcak bölgeler",
         phenology="Yağışlı dönem", toxins=PSI, tox_note=PSI_NOT.replace(" Ölümcül Galerina'larla karıştırılabilir.", ""))
    kart("prunulus_diosmus", author="(Krieglst. & Schwöbel) Mešić & Tkalčec",
         cap="2–5 cm; dışbükey-tümsekli. Koyu leylak-mor, kenar çizgili.", gills="Sapa bağlı; soluk leylak.",
         stem="4–7 × 0,3–0,6 cm; leylak.", ring=YOK, volva=YOK, flesh="İnce; güçlü tatlı tütün-turp kokusu.",
         spores="Spor izi beyaz.", lifestyle="Saprotrof", hosts="Kayın yaprak çöpü", phenology="Sonbahar", toxins=MUSKARIN,
         tox_note="Eşanlam: Mycena diosma. Mycena pura akrabasıdır.")
    kart("pseudorhizina_californica", author="(W. Phillips) Harmaja",
         cap="5–15 cm; beyin gibi kıvrımlı, düzensiz başlık. Kahve – zeytin-kahve.", gills="Yok; spor tabakası başlık yüzeyinde.",
         stem="5–12 × 2–5 cm; beyaz-pembemsi, derin oluklu-odacıklı.", ring=YOK, volva=YOK, flesh="İnce, kırılgan, içi boşluklu.",
         spores="Spor izi beyaz.", lifestyle="Saprotrof (odun)", hosts="Çürük iğne yapraklı odun; Kuzey Amerika'nın batısı",
         phenology="Yaz–sonbahar", toxins="Giromitrin şüphesi", tox_note="Eşanlam: Gyromitra californica. Yalancı kuzugöbeği akrabasıdır; yenmemelidir.")
    for sid, a, cap, stem, hosts, phen in [
        ("psilocybe_allenii", "Borov., Rockefeller & P.G. Werner", "2–5 cm; dışbükey-düz, kenarı dalgalı. Karamel-kahve, kuruyunca açılır.",
         "4–8 × 0,3–0,6 cm; beyaz, maviye döner.", "Odun yongası; Kuzey Amerika'nın batısı", "Sonbahar–kış"),
        ("psilocybe_caerulescens", "Murrill", "3–8 cm; dışbükey. Zeytin-kahve, yapışkan.", "5–12 × 0,5–1 cm; beyaz-kahve, mavileşir.",
         "Tropik ve subtropik bölgeler; toprak, odun artığı", "Yağışlı dönem"),
        ("psilocybe_caerulipes", "(Peck) Sacc.", "1–3 cm; dışbükey. Kahverengi, kuruyunca açılır.", "3–6 × 0,2–0,3 cm; beyaz, tabanı mavi lekeli.",
         "Yapraklı ağaç odun artığı; Kuzey Amerika'nın doğusu", "Yaz–sonbahar"),
        ("psilocybe_pelliculosa", "(A.H. Sm.) Singer & A.H. Sm.", "1–2,5 cm; konik. Zeytin-kahve, yapışkan, derisi soyulur.", "5–8 × 0,1–0,3 cm; soluk.",
         "İğne yapraklı döküntü; Kuzey Amerika'nın batısı", "Sonbahar"),
    ]:
        kart(sid, author=a, cap=cap, gills="Sapa bağlı; gri-kahve, sonra mor-kahve.", stem=stem, ring=YOK, volva=YOK,
             flesh="İnce; ellenince ya da kesilince maviye döner.", spores="Spor izi mor-kahve.", lifestyle="Saprotrof", hosts=hosts,
             phenology=phen, toxins=PSI, tox_note=PSI_NOT)
    rus(kart, "russula_atrorubens", "Quél.", "3–6 cm; dışbükey, ortası çukur. Koyu şarap kırmızısı, ortası siyahımsı.", "3–6 × 0,8–1,2 cm; beyaz.",
        "Beyaz; yakıcı tat.", "İğne yapraklılar, turbalık", "Yaz–sonbahar", spores="Spor izi beyaz.")
    rus(kart, "russula_cremoricolor", "Earle", "4–9 cm; dışbükey-düz. Krem – soluk sarı, bazen pembe tonlu.", "4–7 × 1–2 cm; beyaz.",
        "Beyaz; çok yakıcı tat.", "İğne yapraklılar; Kuzey Amerika'nın batısı", "Sonbahar–kış", spores="Spor izi beyaz.")
    kart("suillellus_amygdalinus", author="(Thiers) Vizzini, Simonini & Gelardi",
         cap="6–15 cm; dışbükey. Kızıl-kahve, kadifemsi.", gills="Gözenekli; kırmızı, basınca anında lacivert.",
         stem="5–10 × 2–4 cm; sarı-kırmızı, kırmızı noktacıklı; ağ yok.", ring=YOK, volva=YOK,
         flesh="Sarı, kesilince hızla koyu maviye döner.", spores="Spor izi zeytin-kahve.", lifestyle="Ektomikorizal",
         hosts="Canlı meşe; Kuzey Amerika'nın batısı", phenology="Sonbahar–kış", toxins="Tam bilinmiyor (şeytan mantarı grubu)",
         tox_note=MIDE + " Kırmızı gözenekli ve hızla maviye dönen boletler yenmemelidir.")
