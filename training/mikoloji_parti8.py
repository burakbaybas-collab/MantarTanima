"""Mikolojik kartlar, 8. parti (36 tür): kalan zehirli türler — Cortinarius, Phlegmacium, Thaxterogaster, Entoloma,
Galerina, Russula ve Ramaria. TASLAK; emin olunmayan ölçüler yazılmamıştır."""
from mikoloji_parti6 import cort, ent, gal, YOK, BILINMIYOR, MIDE

RUS = "Acı-yakıcı tadlı Russula'lar mide-bağırsak zehirlenmesi yapar."
THAX = "Eski adıyla bir Cortinarius'tur (Phlegmacium grubu); yapışkan şapkalı ve acı tatlıdır."


def rus(kart, sid, author, cap, stem, flesh, hosts, phen, spores="Spor izi krem.", gills="Sapa bağlı; krem, kırılgan.", extra=""):
    kart(sid, author=author, cap=cap, gills=gills, stem=stem, ring=YOK, volva=YOK, flesh=flesh, spores=spores,
         lifestyle="Ektomikorizal", hosts=hosts, phenology=phen, toxins=BILINMIYOR, tox_note=(extra + " " + RUS).strip())


def ekle(kart):
    C = [
        ("cortinarius_caninus", "(Fr.) Fr.", "4–9 cm; dışbükey-tümsekli. Mor-kahve, sonra pas kahvesi, ipeksi lifli.",
         "6–10 × 1–2 cm; gençken leylak, beyaz kuşaklı, tabanı şişkin.", "Açık kahve, sap üstünde leylak; hafif koku.", "İğne yapraklılar ve kayın", "Ağustos–Ekim", ""),
        ("cortinarius_elatior", "Fr.", "6–12 cm; çan biçimli. Zeytin-kahve, çok yapışkan, kenara doğru ışınsal buruşuk.",
         "10–20 × 1–2 cm; uzun, mor tonlu, yapışkan kuşaklı.", "Beyazımsı; hafif bal kokusu.", "Kayın", "Ağustos–Ekim", "Eşanlam: Cortinarius lividoochraceus. Myxacium grubunun yapışkan, uzun saplı türüdür."),
        ("cortinarius_gentilis", "(Fr.) Fr.", "1,5–4 cm; konik-tümsekli. Turuncu-kahve, kuruyunca açılır.",
         "5–9 × 0,3–0,6 cm; sarı kuşaklı.", "Sarımsı-kahve; turp kokusu.", "İğne yapraklılar; nemli, yosunlu yerler", "Ağustos–Ekim",
         "Ölümcül C. rubellus'a yakın küçük turuncu-kahve türlerdendir; orellanin şüphesi vardır."),
        ("cortinarius_laniger", "Fr.", "4–10 cm; dışbükey. Kızıl-kahve, kenarında beyaz yünlü örtü kalıntısı.",
         "6–10 × 1–2 cm; beyaz yünlü kuşaklarla örtülü, tabanı şişkin.", "Kahverengi; turp kokusu.", "İğne yapraklılar (ladin, çam)", "Ağustos–Ekim", ""),
        ("cortinarius_lucorum", "(Fr.) J.E. Lange", "4–9 cm; dışbükey. Mor-kahve, kuruyunca açılır; ipeksi.",
         "6–10 × 1–2 cm; leylak tonlu, beyaz kuşaklı, tabanı soğanlı.", "Mor tonlu; hafif koku.", "Titrek kavak", "Ağustos–Ekim", ""),
        ("cortinarius_raphanoides", "(Pers.) Fr.", "3–6 cm; dışbükey-tümsekli. Zeytin-kahve, ipeksi lifli.",
         "5–8 × 0,5–1 cm; zeytin-sarı lifli.", "Zeytin-sarı; güçlü turp kokusu.", "Huş; nemli asidik toprak", "Ağustos–Ekim", ""),
        ("cortinarius_salor", "Fr.", "3–6 cm; dışbükey. Mavi-leylak, çok yapışkan; ortası kahveleşir.",
         "5–9 × 0,8–1,5 cm; leylak, yapışkan.", "Beyazımsı-leylak; koku yok.", "Kayın ve iğne yapraklılar", "Eylül–Kasım", ""),
        ("cortinarius_saturninus", "(Fr.) Fr.", "3–7 cm; dışbükey-tümsekli. Koyu kahve, kuruyunca açılır; kenarda beyaz lif kalıntısı.",
         "5–8 × 0,8–1,5 cm; üstü leylak, beyaz kuşaklı.", "Kahverengi, sap ucunda leylak.", "Söğüt, kavak; nemli yerler, parklar", "Eylül–Kasım", ""),
        ("cortinarius_spilomeus", "(Fr.) Fr.", "2–5 cm; dışbükey. Gri-kahve, ipeksi.",
         "4–8 × 0,4–0,8 cm; üstü leylak, aşağısı kızıl-kahve pul yamalı.", "Soluk leylak-kahve.", "Huş ve iğne yapraklılar", "Ağustos–Ekim", "Sapın kızıl-kahve pul yamaları ayırt edicidir."),
        ("cortinarius_umbrinolens", "P.D. Orton", "3–6 cm; dışbükey-tümsekli. Koyu kahve-umber, kuruyunca açılır.",
         "5–8 × 0,5–1 cm; kahve, beyaz kuşaklı.", "Kahverengi; toprak-pancar kokusu.", "Huş", "Ağustos–Ekim", ""),
        ("cortinarius_variecolor", "(Pers.) Fr.", "6–12 cm; dışbükey. Mor kenarlı kahve, yapışkan.",
         "6–10 × 1,5–3 cm; leylak-mor, tabanı şişkin.", "Beyazımsı-leylak; güçlü toprak kokusu.", "İğne yapraklılar (ladin)", "Ağustos–Ekim", ""),
    ]
    for sid, a, cap, stem, flesh, hosts, phen, extra in C:
        cort(kart, sid, a, cap, stem, flesh, hosts, phen, extra=extra)
    P = [
        ("phlegmacium_balteatocumatile", "(Rob. Henry ex P.D. Orton) Niskanen & Liimat.", "6–12 cm; dışbükey. Mor-kahve, kenarda leylak, yapışkan.",
         "6–10 × 1,5–3 cm; leylak, kahve kuşaklı, tabanı şişkin.", "Beyaz-leylak; hafif koku.", "Kayın, meşe", "Eylül–Kasım", "Eşanlam: Cortinarius balteatocumatilis."),
        ("phlegmacium_balteatum", "(Fr.) Wünsche", "8–15 cm; dışbükey, iri ve etli. Kahverengi, kenar mor-leylak, yapışkan.",
         "5–8 × 2–4 cm; kalın, beyazımsı.", "Beyaz; hafif koku.", "İğne yapraklılar", "Eylül–Kasım", "Eşanlam: Cortinarius balteatus."),
        ("phlegmacium_vulpinum", "(Velen.) Niskanen & Liimat.", "6–12 cm; dışbükey. Tilki kızılı-kahve, yapışkan.",
         "6–10 × 1,5–3 cm; beyazımsı, kahve kuşaklı.", "Beyazımsı; hafif koku.", "Kayın; kireçli toprak", "Eylül–Kasım", "Eşanlam: Cortinarius vulpinus."),
    ]
    for sid, a, cap, stem, flesh, hosts, phen, extra in P:
        cort(kart, sid, a, cap, stem, flesh, hosts, phen, gills="Sapa girintili bağlı; gri-leylak, sonra pas kahvesi.", extra=extra)
    T = [
        ("thaxterogaster_croceocoeruleus", "(Pers.) Niskanen & Liimat.", "2–4 cm; dışbükey. Mavi-mor, sonra okr; çok yapışkan.",
         "4–7 × 0,5–1 cm; beyazımsı, yapışkan.", "Beyaz; acı tat, hoş koku.", "Kayın; kireçli toprak", "Eylül–Kasım"),
        ("thaxterogaster_multiformis", "(Fr.) Niskanen & Liimat.", "5–10 cm; dışbükey. Bal sarısı-okr, kenar beyaz ipeksi.",
         "6–10 × 1,5–2 cm; beyaz, tabanı soğanlı.", "Beyaz; bal kokusu.", "İğne yapraklılar", "Ağustos–Ekim"),
        ("thaxterogaster_sphagnophilus", "(Peck) Niskanen & Liimat.", "3–7 cm; dışbükey. Gri-kahve, leylak tonlu, ipeksi.",
         "6–10 × 0,8–1,5 cm; leylak, kuşaklı.", "Beyazımsı-leylak.", "Turba yosunu (sfagnum) arasında; çam, huş", "Ağustos–Ekim"),
        ("thaxterogaster_talus", "(Fr.) Niskanen & Liimat.", "4–8 cm; dışbükey. Soluk okr-krem, yapışkan.",
         "5–8 × 1–1,5 cm; beyaz, tabanı soğanlı.", "Beyaz; bal kokusu.", "Kayın, ıhlamur; kireçli toprak", "Eylül–Kasım"),
        ("thaxterogaster_turmalis", "(Fr.) Niskanen & Liimat.", "5–10 cm; dışbükey. Turuncu-okr, yapışkan.",
         "6–10 × 1,5–2 cm; beyaz, beyaz kuşaklı.", "Beyaz; hafif koku.", "İğne yapraklılar", "Ağustos–Ekim"),
        ("thaxterogaster_vibratilis", "(Fr.) Niskanen & Liimat.", "2–5 cm; dışbükey. Okr-sarı, çok yapışkan.",
         "4–7 × 0,5–1 cm; beyaz, yapışkan, tabanı daralan.", "Beyaz; çok acı tat.", "İğne yapraklılar", "Ağustos–Ekim"),
    ]
    for sid, a, cap, stem, flesh, hosts, phen in T:
        cort(kart, sid, a, cap, stem, flesh, hosts, phen, gills="Sapa bağlı; soluk krem, sonra pas kahvesi.",
             extra=f"Eşanlam: Cortinarius {sid.split('_')[1]}. {THAX}")
    E = [
        ("entoloma_araneosum", "(Quél.) M.M. Moser", "2–5 cm; dışbükey. Gri-kahve, lifli-pulcuklu.", "4–8 × 0,3–0,6 cm; gri-kahve, lifli.", "Çayır, otlak", "Eylül–Kasım"),
        ("entoloma_exile", "(Fr.) Hesler", "1–3 cm; dışbükey, ortası çukurca. Gri-kahve, çizgili.", "3–6 × 0,2–0,3 cm; mavi-gri.", "Çayır, yosunlu yerler", "Eylül–Kasım"),
        ("entoloma_griseocyaneum", "(Fr.) P. Kumm.", "1,5–4 cm; konik-dışbükey. Gri-mavi, leylak tonlu, lifli.", "3–6 × 0,2–0,4 cm; leylak-gri.", "Eski, gübresiz çayırlar", "Eylül–Kasım"),
        ("entoloma_infula", "(Fr.) Noordel.", "1–3 cm; sivri konik. Kahverengi, ipeksi.", "3–6 × 0,1–0,3 cm; kahve.", "Çayır ve yosunlu orman", "Eylül–Kasım"),
        ("entoloma_jubatum", "(Fr.) P. Karst.", "2–5 cm; konik-tümsekli. Koyu gri-kahve, lifli-pullu.", "4–8 × 0,3–0,6 cm; gri-kahve, lifli.", "Eski çayırlar", "Eylül–Kasım"),
        ("entoloma_pleopodium", "(Bull.) Noordel.", "1–3 cm; dışbükey. Sarı-zeytin, çizgili.", "3–6 × 0,2–0,3 cm; sarımsı.", "Çayır, orman kenarı", "Ağustos–Ekim"),
        ("entoloma_porphyrophaeum", "(Fr.) P. Karst.", "3–7 cm; konik-tümsekli. Mor-kahve, lifli.", "5–10 × 0,4–0,8 cm; mor-kahve, lifli.", "Eski çayırlar", "Eylül–Kasım"),
    ]
    for sid, a, cap, stem, hosts, phen in E:
        flesh = "İnce; şeker-meyve kokusu (ayırt edici)." if sid == "entoloma_pleopodium" else "İnce; un kokusu ya da kokusuz."
        ent(kart, sid, a, cap, stem, hosts, phen, flesh=flesh, extra="Eşanlam: Entoloma icterinum." if sid == "entoloma_pleopodium" else "")
    gal(kart, "galerina_sideroides", "(Bull.) Kühner", "1–3 cm; dışbükey. Okr-turuncu, yapışkan, kuruyunca açılır.",
        "3–6 × 0,2–0,3 cm; okr, üstünde ince halka izi.", "İğne yapraklıların çürük odunu", "Eylül–Kasım", ring="İnce, lifli halka izi.")
    gal(kart, "galerina_uncialis", "(Britzelm.) Kühner", "0,5–1,5 cm; çan biçimli. Bal sarısı – okr, çizgili.",
        "2–5 × 0,1 cm; şapka renginde.", "Yosun arasında", "Haziran–Kasım")
    R = [
        ("russula_aquosa", "Leclair", "4–8 cm; dışbükey-düz. Sulu görünümlü pembe-kırmızı, kenar çizgili.", "4–8 × 1–1,5 cm; beyaz, sulu.", "Beyaz, sulu; turp kokusu, hafif acı.", "Turbalık, sfagnum; huş, ladin", "Ağustos–Ekim"),
        ("russula_laccata", "Huijsman", "2–4 cm; dışbükey, ortası çukur. Mor-kırmızı, parlak.", "2–4 × 0,5–1 cm; beyaz.", "Beyaz; yakıcı tat.", "Söğüt; nemli yerler, kumul", "Ağustos–Ekim"),
        ("russula_nana", "Killerm.", "2–4 cm; dışbükey. Parlak kırmızı.", "2–3 × 0,6–1 cm; beyaz.", "Beyaz; yakıcı tat.", "Alpin ve kutup bölgeleri; bodur söğüt, Dryas", "Temmuz–Eylül"),
        ("russula_persicina", "Krombh.", "4–8 cm; dışbükey. Kırmızı – pembe-kırmızı.", "4–7 × 1–2 cm; beyaz, bazen pembe tonlu.", "Beyaz; yakıcı tat, meyve kokusu.", "Kayın", "Ağustos–Ekim"),
        ("russula_rhodopus", "Zvára", "4–9 cm; dışbükey. Koyu kan kırmızısı.", "4–8 × 1–2 cm; beyaz, pembe-kırmızı tonlu.", "Beyaz; yakıcı tat.", "Turbalık çam ve ladin ormanları", "Ağustos–Ekim"),
        ("russula_versicolor", "Jul. Schäff.", "3–6 cm; dışbükey. Pembe, leylak, sarımsı tonlar karışık.", "3–6 × 0,8–1,2 cm; beyaz.", "Beyaz; hafif yakıcı.", "Huş", "Temmuz–Ekim"),
    ]
    for sid, a, cap, stem, flesh, hosts, phen in R:
        rus(kart, sid, a, cap, stem, flesh, hosts, phen)
    kart("ramaria_testaceoflava", author="(Bres.) Corner",
         cap="6–12 cm yüksekliğinde, mercan gibi sık dallanan gövde. Dallar okr-turuncu, uçları sarı.", gills="Yok; spor tabakası dalların yüzeyinde.",
         stem="Kalın, beyazımsı ortak taban; ellenince kahveleşir.", ring=YOK, volva=YOK, flesh="Beyazımsı, lifli; acımsı tat.",
         spores="Spor izi okr-sarı.", lifestyle="Ektomikorizal", hosts="İğne yapraklılar", phenology="Ağustos–Ekim", toxins=BILINMIYOR,
         tox_note=MIDE + " Sarı-turuncu Ramaria'ların bir kısmı müshil etkilidir; türler arası ayrım zordur.")
