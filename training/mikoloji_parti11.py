"""Mikolojik kartlar, 11. parti (60 tür): yenen ve dikkatle yenen türler (2. bölüm, C–H).
TASLAK; emin olunmayan spor ölçüleri yazılmamıştır."""
from mikoloji_parti10 import k, YOK, EKTO, SAP

CANTH = "Yenir. Zehirli Omphalotus olearius (gerçek lamelli, kütükte öbek hâlinde) ve Hygrophoropsis aurantiaca (ince, çatallı gerçek lameller) ile karıştırılmamalıdır."
CHROO = "Yenir; pişince et kırmızımsı-mor olur. Az bilinen türlerle karışmaması için dikkatli tanınmalıdır."
GOMP = "Yenir; pişirmeden önce yapışkan şapka derisi soyulur. Lameller siyahlaşır."
HER = "Yenir ve değerlidir; gençken toplanmalıdır. Bazı ülkelerde nadirdir ve korunur."
BOL = "Yenir; yalnızca iyi tanınırsa toplanmalıdır."


def ekle(kart):
    for sid, a, cap, hosts, phen, extra in [
        ("cantharellus_appalachiensis", "R.H. Petersen", "2–5 cm; huni. Sarı-kahve, ortası koyu.", "Meşe ve yapraklı orman; Kuzey Amerika'nın doğusu", "Yaz–sonbahar", ""),
        ("cantharellus_californicus", "D. Arora & Dunham", "5–25 cm; iri, etli, huni. Turuncu-sarı.", "Canlı meşe; Kaliforniya", "Sonbahar–kış", " Dünyanın en iri cantharellus türüdür."),
        ("cantharellus_cinereus", "(Pers.) Fr.", "2–5 cm; huni, ortası delik. Gri-siyah.", "Kayın ve meşe; yapraklı orman", "Ağustos–Ekim", " Meyve kokusu belirgindir."),
        ("cantharellus_cinnabarinus", "(Schwein.) Schwein.", "1–4 cm; huni. Zinober kırmızısı-pembe.", "Meşe ve yapraklı orman; Kuzey Amerika'nın doğusu", "Yaz–sonbahar", ""),
        ("cantharellus_ferruginascens", "P.D. Orton", "3–8 cm; huni. Soluk sarı-turuncu; ellenince pas lekesi.", "Yapraklı orman; kireçli toprak", "Temmuz–Ekim", ""),
        ("cantharellus_friesii", "Quél.", "1–4 cm; huni. Turuncu-somon, kadifemsi.", "Kayın ve meşe; asidik toprak", "Temmuz–Ekim", ""),
        ("cantharellus_melanoxeros", "Desm.", "3–8 cm; huni. Sarı-turuncu; ellenince ve kuruyunca siyahlaşır.", "Yapraklı orman", "Temmuz–Ekim", ""),
        ("cantharellus_pallens", "Pilát", "3–10 cm; huni, etli. Soluk sarı, beyaz pudralı.", "Meşe ve kayın", "Haziran–Ekim", ""),
        ("cantharellus_subalbidus", "A.H. Sm. & Morse", "5–15 cm; huni, etli. Beyaz-krem, ellenince turuncu lekelenir.", "İğne yapraklı orman; Kuzey Amerika'nın batısı", "Sonbahar", ""),
    ]:
        k(kart, sid, a, cap, "Sapa inen, kalın, çatallanan damarlar (gerçek lamel değil).", "2–6 × 0,5–2 cm; şapka renginde, dolgun.", YOK, YOK,
          "Beyaz-sarımsı, lifli; meyve (kayısı) kokusu.", "Spor izi krem-pembemsi.", EKTO, hosts, phen, CANTH + extra)
    k(kart, "cerioporus_squamosus", "(Huds.) Quél.", "10–40 cm; yelpaze biçimli raf. Krem zemin üzerinde koyu kahve iri pullar (sülün tüyü deseni).",
      "Gözenekli; beyaz-krem, iri köşeli gözenekler.", "Kısa, yanal, tabanı siyah.", YOK, YOK, "Beyaz; gençken yumuşak, sonra sert; karpuz kabuğu kokusu.",
      "Spor izi beyaz.", "Parazit ve saprotrof (odun)", "Karaağaç, akçaağaç, ceviz, kavak gövdeleri", "Nisan–Temmuz",
      "Eşanlam: Polyporus squamosus. Yalnızca genç ve yumuşak kenarları yenir.")
    for sid, a, cap, hosts, phen, note in [
        ("chlorophyllum_brunneum", "(Farl. & Burt) Vellinga", "8–15 cm; dışbükey-düz. Kahve kabuk iri pullara ayrılır, zemin beyaz-lifli.",
         "Bahçe, kompost, gübreli yer", "Temmuz–Ekim", "DGfM (2026) zehirli mantarlar listesindedir; yenmemelidir. Yenir C. olivieri ve Macrolepiota türleriyle karışır."),
        ("chlorophyllum_olivieri", "(Barla) Vellinga", "8–15 cm; dışbükey-düz. Zeytin-kahve lifli pullu.",
         "Orman ve park", "Eylül–Kasım", "Dikkatle yenir; bazı kişilerde mide rahatsızlığı yapar. Zehirli C. molybdites (yeşil spor izli) ile karıştırılmamalıdır."),
    ]:
        k(kart, sid, a, cap, "Serbest; beyaz, sapı yakalı.", "10–20 × 1–2 cm; beyaz-kahve, düz, tabanı soğanlı.", "Çift katlı, hareket edebilen halka.", YOK,
          "Beyaz, kesilince turuncu-kızıla döner.", "Spor izi beyaz.", SAP, hosts, phen, note,
          toxins="Mide-bağırsak tahriş edici maddeler" if sid == "chlorophyllum_brunneum" else YOK)
    for sid, a, cap, hosts in [
        ("chroogomphus_helveticus", "(Singer) M.M. Moser", "2–6 cm; dışbükey, tümsekli. Turuncu-kahve, keçeli, kuru.", "Ladin, köknar ve çam; dağ ormanları"),
        ("chroogomphus_mediterraneus", "(Finschow) Vila, Pérez-De-Greg. & G. Mir", "3–8 cm; dışbükey. Turuncu-kızıl, yapışkan.", "Akdeniz çam ormanları (kızılçam, fıstık çamı)"),
        ("chroogomphus_rutilus", "(Schaeff.) O.K. Mill.", "3–10 cm; dışbükey, sivri tümsekli. Bakır-kızıl, yapışkan, kuruyunca parlak.", "Çam (özellikle sarıçam)"),
        ("chroogomphus_tomentosus", "(Murrill) O.K. Mill.", "2–6 cm; dışbükey. Turuncu, keçeli-yünlü, kuru.", "İğne yapraklı orman; Kuzey Amerika'nın batısı"),
        ("chroogomphus_vinicolor", "(Peck) O.K. Mill.", "2–6 cm; dışbükey, tümsekli. Şarap kırmızısı-kahve, yapışkan.", "Çam; Kuzey Amerika"),
    ]:
        k(kart, sid, a, cap, "Sapa inen, seyrek, kalın; turuncu, sonra mor-siyah.", "4–10 × 0,8–1,5 cm; turuncu, aşağıya doğru daralır.", "Lifli örtü izi.", YOK,
          "Turuncu-somon; pişince mor-kızıl.", "Spor izi siyah-zeytin.", "Ektomikorizal (Suillus üzerinde parazit)", hosts, "Eylül–Kasım", CHROO)
    k(kart, "clavariadelphus_truncatus", "(Quél.) Donk", "5–15 cm yüksekliğinde, tepesi düz kesik topuz. Sarı-turuncu, aşağısı kırışık.",
      "Yok; spor tabakası yan yüzeyde.", "Topuzun alt kısmı, tabanda beyaz miselyum.", YOK, YOK, "Beyaz, süngerimsi; tatlı.", "Spor izi okr-sarı.", EKTO,
      "İğne yapraklı ormanlar; kireçli toprak", "Ağustos–Ekim", "Yenir; tadı tatlımsıdır.")
    for sid, a, cap, hosts in [
        ("clavulina_cinerea", "(Bull.) J. Schröt.", "3–8 cm yüksekliğinde, mercan gibi dallı. Gri, dal uçları küt.", "Orman toprağı"),
        ("clavulina_rugosa", "(Bull.) J. Schröt.", "4–10 cm yüksekliğinde, az dallı, kırışık topuz. Beyaz-krem.", "Orman toprağı, yosun"),
    ]:
        k(kart, sid, a, cap, "Yok; spor tabakası dal yüzeyinde.", "Kısa ortak taban.", YOK, YOK, "Beyazımsı, kırılgan.", "Spor izi beyaz.", EKTO,
          hosts, "Temmuz–Kasım", "Dikkatle yenir; bazı örnekler parazit mantarla kararır. Zehirli Ramaria türleriyle karıştırılmamalıdır.")
    k(kart, "coprinellus_micaceus", "(Bull.) Vilgalys, Hopple & Jacq. Johnson", "1,5–4 cm; yumurta, sonra çan. Okr-bal sarısı, kenar çizgili; gençken mika gibi parlak tanecikli.",
      "Sapa bağlı; beyaz, sonra siyah ve kısmen mürekkebe döner.", "4–8 × 0,3–0,5 cm; beyaz, içi boş.", YOK, YOK, "İnce, kırılgan.", "Spor izi siyah-kahve.", SAP,
      "Kütük diplerinde, gömülü odun üzerinde kalabalık öbekler", "Nisan–Kasım", "Az miktarda koprin içerir: yemekten önceki ve sonraki günlerde alkol alınırsa kızarma ve çarpıntı yapabilir (DGfM 2026). Gençken toplanmalı ve hemen pişirilmelidir.", toxins="Az miktarda koprin")
    k(kart, "cordyceps_militaris", "(L.) Fr.", "2–8 cm; turuncu, topuz biçimli stroma; üst kısmı pürtüklü.", "Yok; peritesyumlar topuz yüzeyinde.",
      "Topuzun alt kısmı; toprağa gömülü böcek pupasından çıkar.", YOK, YOK, "Turuncu, lifli.", "Askosporlar ipliksi, parçalanır.", "Parazit (kelebek pupaları)",
      "Orman tabanında gömülü pupalar; ticari olarak kültürü yapılır", "Eylül–Kasım", "Kültürü yapılan ürün gıda takviyesi ve yemek olarak kullanılır; yabanda nadirdir.")
    k(kart, "cortinarius_praestans", "(Cordier) Gillet", "10–25 cm; yarım küre, iri. Mor-kahve, yapışkan, beyaz örtü pulları.",
      "Sapa girintili bağlı; gençken soluk leylak, sonra pas kahvesi.", "10–15 × 3–5 cm; beyaz-leylak, soğanlı, örtü kuşaklı.", "Örümcek ağı gibi kortina.", YOK,
      "Beyaz; hoş koku.", "Spor izi pas kahvesi.", EKTO, "Kayın ve gürgen; kireçli toprak", "Eylül–Ekim",
      "Bazı ülkelerde yenir, ancak ölümcül orellaninli Cortinarius'larla karışabileceği için toplanması önerilmez.")
    for sid, a, cap, hosts, phen, note in [
        ("craterellus_calicornucopioides", "D. Arora & J.L. Frank", "3–8 cm; borazan/boru biçimli, ortası boş. Gri-siyah.", "Kayın ve meşe", "Temmuz–Kasım", "Borazan mantarı (siyah borazan). Değerli yenir türdür."),
        ("craterellus_ignicolor", "(R.H. Petersen) Dahlman, Danell & Spatafora", "1–5 cm; huni. Turuncu-sarı.", "Yapraklı orman, yosun; Kuzey Amerika'nın doğusu", "Yaz–sonbahar", "Yenir."),
        ("craterellus_lutescens", "(Fr.) Fr.", "2–6 cm; huni. Kahve-turuncu, altı turuncu-pembe ve hemen hemen düz.", "Yosunlu, nemli iğne yapraklı orman", "Eylül–Kasım", "Yenir."),
        ("craterellus_odoratus", "(Schwein.) Fr.", "2–8 cm; öbek hâlinde huniler. Parlak turuncu.", "Meşe; Kuzey Amerika'nın doğusu", "Yaz", "Yenir; meyve kokusu güçlüdür."),
        ("craterellus_tubaeformis", "(Fr.) Quél.", "2–5 cm; huni, ortası delik. Kahve-gri.", "Yosunlu, nemli iğne yapraklı orman", "Eylül–Aralık", "Kış cantharellus'u. Yenir."),
        ("craterellus_undulatus", "(Pers.) E. Campo & Papetti", "1–4 cm; dalgalı huni. Gri-kahve.", "Meşe altında, yapraklı orman", "Temmuz–Ekim", "Eşanlam: C. sinuosus. Yenir."),
    ]:
        stem = "Şapkayla kesintisiz, içi boş; sarı-turuncu." if sid != "craterellus_calicornucopioides" else "Şapkayla kesintisiz, içi boş; gri."
        k(kart, sid, a, cap, "Düz ya da sığ damarlı spor yüzeyi; gri-krem ya da sarımsı.", stem, YOK, YOK, "İnce, elastik; hoş koku.", "Spor izi beyaz-krem.",
          EKTO, hosts, phen, note)
    for sid, a, cap, hosts, note in [
        ("cuphophyllus_pratensis", "(Fr.) Bon", "3–8 cm; dışbükey, sonra huni. Turuncu-somon, kuru.", "Eski çayırlar ve meralar", "Yenir; eski çayırların göstergesidir."),
        ("cuphophyllus_virgineus", "(Wulfen) Kovalenko", "2–5 cm; dışbükey. Fildişi beyaz.", "Otlaklar ve çayırlar", "Dikkatle yenir; muskarinli beyaz Clitocybe türleriyle karıştırılmamalıdır."),
    ]:
        k(kart, sid, a, cap, "Sapa inen, kalın, seyrek, mumsu.", "3–7 × 0,5–1,5 cm; şapka renginde.", YOK, YOK, "Beyaz-krem, mumsu.", "Spor izi beyaz.",
          "Çayır mantarı (yosun ile ilişkili)", hosts, "Eylül–Kasım", note)
    k(kart, "cyanoboletus_pulverulentus", "(Opat.) Gelardi, Vizzini & Simonini", "4–10 cm; dışbükey. Kahve, ellenince hemen siyah-mavi lekelenir.",
      "Gözenekli; sarı, basınca hemen koyu maviye döner.", "Sarı, aşağısı kızıl; ağ yok.", YOK, YOK, "Sarı, kesilince anında mürekkep mavisine döner.",
      "Spor izi zeytin-kahve.", EKTO, "Meşe ve kestane", "Haziran–Ekim", BOL + " Kırmızı gözenekli şeytan mantarlarıyla karıştırılmamalıdır.")
    for sid, a, cap, hosts in [
        ("cyclocybe_aegerita", "(V. Brig.) Vizzini", "4–10 cm; dışbükey. Kahve, kenara doğru açılır, kuruyunca çatlar.", "Kavak ve söğüt kütükleri; öbek hâlinde"),
        ("cyclocybe_cylindracea", "(DC.) Vizzini & Angelini", "4–10 cm; dışbükey. Krem-beyaz, ortası açık kahve.", "Kavak ve söğüt kütükleri; öbek hâlinde"),
    ]:
        k(kart, sid, a, cap, "Sapa bağlı; krem, sonra tütün kahvesi.", "5–10 × 0,8–1,5 cm; beyaz-krem.", "Zarsı halka.", YOK, "Beyaz; hoş koku.",
          "Spor izi tütün kahvesi.", "Saprotrof (odun)", hosts, "Nisan–Kasım", "Kavak mantarı. Yenir; kültürü yapılır.")
    k(kart, "desarmillaria_tabescens", "(Scop.) R.A. Koch & Aime", "3–8 cm; dışbükey. Bal-kahve, ince pullu.", "Hafif sapa inen; krem, kahve lekeli.",
      "5–10 × 0,5–1 cm; şapka renginde; çok sayıda sap tabanda birleşik.", YOK, YOK, "Beyaz; acımsı.", "Spor izi beyaz.", "Parazit ve saprotrof (kök)",
      "Meşe ve diğer yapraklı ağaçların dibinde öbek hâlinde", "Ağustos–Ekim",
      "Halkasız bal mantarı. İyi pişirilmelidir; bazı kişilerde mide rahatsızlığı yapar. Ölümcül Galerina marginata ile karışabilir.")
    k(kart, "disciotis_venosa", "(Pers.) Arnould", "4–15 cm; kase, sonra yassı disk. İçi kahve, ortası damarlı; dışı beyazımsı.",
      "Yok; spor tabakası kasenin içinde.", "Çok kısa ya da yok.", YOK, YOK, "Kırılgan; çamaşır suyu (klor) kokusu.", "Spor izi beyaz.", SAP,
      "Nemli yapraklı orman, akarsu kenarı", "Mart–Mayıs", "Dikkatle yenir; çiğken zararlı olabilir, iyi pişirilmelidir.")
    k(kart, "entoloma_clypeatum", "(L.) P. Kumm.", "4–10 cm; çan-tümsekli. Gri-kahve, ipeksi lifli.", "Sapa bağlı; beyaz, sonra pembe.",
      "5–10 × 0,8–1,5 cm; beyaz, lifli.", YOK, YOK, "Beyaz; un kokusu.", "Spor izi pembe. Sporlar köşeli.", "Ektomikorizal (gülgiller)",
      "Erik, elma, alıç, kuşburnu gibi gülgiller altında", "Nisan–Haziran (ilkbahar)",
      "Dikkatle yenir; zehirli Entoloma sinuatum ve diğer Entoloma'larla karışabileceği için uzman dışında toplanmamalıdır.")
    for sid, a, cap, hosts, phen, note in [
        ("flammulina_elastica", "(Lasch) Redhead & R.H. Petersen", "1–5 cm; dışbükey. Bal sarısı, yapışkan.", "Söğüt ve kavak", "Ekim–Nisan",
         "Yenir; kış mantarına çok benzer."),
        ("flammulina_velutipes", "(Curtis) Singer", "2–8 cm; dışbükey. Turuncu-bal sarısı, ortası koyu, yapışkan.", "Ölü yapraklı ağaç kütükleri", "Ekim–Mart (donlu havalarda da)",
         "Kış mantarı; enoki'nin yabani formudur. Yenir; ölümcül Galerina marginata (halkalı, pas kahvesi spor izli) ile karıştırılmamalıdır."),
    ]:
        k(kart, sid, a, cap, "Sapa bağlı; beyaz-krem.", "3–8 × 0,3–0,8 cm; aşağısı koyu kahve-siyah kadifemsi; öbek hâlinde.", YOK, YOK, "Beyaz-sarımsı.",
          "Spor izi beyaz.", "Saprotrof (odun)", hosts, phen, note)
    for sid, a, cap, hosts in [
        ("gomphidius_glutinosus", "(Schaeff.) Fr.", "4–10 cm; dışbükey. Gri-mor kahve, çok yapışkan; siyah lekeli.", "Ladin"),
        ("gomphidius_maculatus", "(Scop.) Fr.", "3–8 cm; dışbükey. Pembe-kahve, siyah lekeli.", "Karaçam (Larix)"),
        ("gomphidius_oregonensis", "Peck", "3–10 cm; dışbükey, düzensiz. Somon-kahve, yapışkan.", "İğne yapraklı orman; Kuzey Amerika'nın batısı"),
        ("gomphidius_roseus", "(Fr.) Oudem.", "2–5 cm; dışbükey. Gül pembesi-kırmızı, yapışkan.", "Çam; Suillus bovinus yanında"),
        ("gomphidius_subroseus", "Kauffman", "3–7 cm; dışbükey. Pembe-kırmızı, yapışkan.", "İğne yapraklı orman; Kuzey Amerika'nın batısı"),
    ]:
        k(kart, sid, a, cap, "Sapa inen, seyrek, kalın; beyaz, sonra gri-siyah.", "4–8 × 0,8–2 cm; beyaz, tabanı sarı.", "Yapışkan örtü kalıntısı.", YOK,
          "Beyaz, tabanda sarı.", "Spor izi siyah.", "Ektomikorizal (Suillus üzerinde parazit)", hosts, "Ağustos–Ekim", GOMP)
    k(kart, "gomphus_clavatus", "(Pers.) Gray", "4–10 cm; düz kesik huni. Mor-leylak, sonra okr.", "Sapa inen, kırışık-damarlı spor yüzeyi; mor.",
      "Şapkayla kesintisiz, kısa.", YOK, YOK, "Beyaz, sıkı.", "Spor izi okr.", EKTO, "Köknar ve ladin", "Temmuz–Ekim",
      "Domuz kulağı. Yenir; birçok ülkede nadir ve korunur.")
    k(kart, "grifola_frondosa", "(Dicks.) Gray", "15–50 cm; çok sayıda yaprak gibi şapkadan oluşan öbek. Gri-kahve.",
      "Gözenekli; beyaz, sapçıklara iner.", "Ortak, dallanan, beyaz taban.", YOK, YOK, "Beyaz; hoş koku.", "Spor izi beyaz.", "Parazit ve saprotrof (kök)",
      "Yaşlı meşe ağaçlarının dibinde", "Ağustos–Ekim", "Maitake. Değerli yenir türdür; kültürü yapılır.")
    k(kart, "guepinia_helvelloides", "(DC.) Fr.", "3–10 cm; dil ya da kulak biçimli, jelatinimsi. Somon-pembe – turuncu-kırmızı.",
      "Yok; spor yüzeyi dış tarafta.", "Kısa, aşağı doğru daralan.", YOK, YOK, "Jelatinimsi, lastiksi.", "Spor izi beyaz.", SAP,
      "İğne yapraklı orman; kireçli toprak, gömülü odun", "Temmuz–Ekim", "Eşanlam: Tremiscus helvelloides. Çiğ salatalara katılabilir; tatsızdır.")
    k(kart, "gymnopus_dryophilus", "(Bull.) Murrill", "2–6 cm; dışbükey-düz. Kızıl-kahve, kenara doğru açılır.", "Sapa serbest; beyaz-krem, sık.",
      "3–8 × 0,2–0,5 cm; şapka renginde, içi boş.", YOK, YOK, "İnce, beyaz.", "Spor izi beyaz-krem.", SAP, "Meşe ve çam altında yaprak çöpü",
      "Mayıs–Kasım", "Dikkatle yenir; bazı kişilerde mide rahatsızlığı yapar. Zehirli küçük beyaz sporlu türlerle karışabilir.")
    k(kart, "gyrodon_lividus", "(Bull.) Sacc.", "4–10 cm; dışbükey-düz. Soluk sarı-kahve.", "Labirent gibi gözenekli, sapa inen; sarı, basınca mavi-yeşil.",
      "Kısa, sarımsı.", YOK, YOK, "Sarı, kesilince hafif maviye döner.", "Spor izi zeytin-kahve.", EKTO, "Yalnızca kızılağaç (Alnus) altında", "Temmuz–Ekim", BOL)
    for sid, a, cap, flesh in [
        ("gyroporus_castaneus", "(Bull.) Quél.", "3–8 cm; dışbükey. Kestane kahvesi, kadifemsi.", "Beyaz, renk değiştirmez; sap içi odacıklı."),
        ("gyroporus_cyanescens", "(Bull.) Quél.", "4–10 cm; dışbükey. Saman sarısı, kaba keçeli.", "Beyaz, kesilince hemen parlak çivit mavisine döner; sap içi odacıklı."),
    ]:
        k(kart, sid, a, cap, "Gözenekli; beyaz, sonra sarı.", "Şapka renginde, kırılgan, içi boşluklu.", YOK, YOK, flesh, "Spor izi soluk sarı.", EKTO,
          "Meşe ve kestane; kumlu, asidik toprak", "Temmuz–Ekim", BOL + " Bazı ülkelerde nadirdir.")
    k(kart, "hemileccinum_impolitum", "(Fr.) Šutara", "5–15 cm; dışbükey. Kirli sarı-kahve, keçeli.", "Gözenekli; sarı, renk değiştirmez.",
      "Sarı, ince pütürlü.", YOK, YOK, "Sarı; kesilince renk değiştirmez; iyot kokusu (sap tabanı).", "Spor izi zeytin-kahve.", EKTO,
      "Meşe; kireçli toprak", "Haziran–Eylül", BOL)
    for sid, a, cap, hosts in [
        ("hericium_americanum", "Ginns", "10–30 cm; dallı, uçlarından sarkan uzun dikenler. Beyaz.", "Yapraklı ağaç odunu; Kuzey Amerika"),
        ("hericium_cirrhatum", "(Pers.) Nikol.", "5–15 cm; üst üste raflar, altta kısa dikenler. Krem-beyaz.", "Kayın ve diğer yapraklı ağaçların ölü odunu"),
        ("hericium_coralloides", "(Scop.) Pers.", "10–30 cm; ince, mercan gibi dallı, kısa dikenli. Beyaz.", "Kayın ve diğer yapraklı ağaçların ölü odunu"),
        ("hericium_erinaceus", "(Bull.) Pers.", "10–30 cm; tek top, uzun sarkan dikenli (aslan yelesi). Beyaz, yaşlıda sarımsı.", "Yaşlı ya da yaralı meşe ve kayın gövdeleri"),
    ]:
        k(kart, sid, a, cap, "Dikenli spor yüzeyi.", "Yok ya da kısa taban.", YOK, YOK, "Beyaz, sünger gibi; hoş koku.", "Spor izi beyaz.",
          "Saprotrof ve zayıf parazit (odun)", hosts, "Ağustos–Kasım", HER)
    k(kart, "hohenbuehelia_petaloides", "(Bull.) Schulzer", "3–10 cm; dil ya da kaşık biçimli. Krem-kahve.", "Sapa inen; beyaz-krem, sık.",
      "Kısa, yanal.", YOK, YOK, "Beyaz, jelatinimsi tabaka içerir.", "Spor izi beyaz.", "Saprotrof (nematod yakalayıcı)", "Gömülü odun, talaş",
      "Eylül–Kasım", "Dikkatle yenir; az bilinir.")
    for sid, a, cap, hosts in [
        ("hortiboletus_bubalinus", "(Oolbekk. & Duin) L. Albert & Dima", "3–7 cm; dışbükey. Kirli sarı-pembe-kahve.", "Park, bahçe, yol kenarı (kavak, ıhlamur)"),
        ("hortiboletus_engelii", "(Hlaváček) Biketova & Wasser", "3–7 cm; dışbükey. Kahve-zeytin, kadifemsi.", "Meşe"),
        ("hortiboletus_rubellus", "(Krombh.) Simonini, Vizzini & Gelardi", "2–6 cm; dışbükey. Parlak kırmızı, kadifemsi.", "Park, yapraklı ağaç altı"),
    ]:
        k(kart, sid, a, cap, "Gözenekli; sarı, basınca maviye döner.", "Sarı, aşağısı kızıl noktacıklı.", YOK, YOK, "Sarı, kesilince hafif maviye döner.",
          "Spor izi zeytin-kahve.", EKTO, hosts, "Haziran–Ekim", BOL)
