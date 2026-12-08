"""Mikolojik kartlar, 12. parti (65 tür): yenen ve dikkatle yenen türler (3. bölüm, H–L).
TASLAK; emin olunmayan spor ölçüleri yazılmamıştır."""
from mikoloji_parti10 import k, YOK, EKTO, SAP

HYG = "Yenir; çoğu yapışkan şapkalıdır, temizlenirken şapka derisi soyulabilir. Beyaz türler muskarinli Clitocybe'lerle karıştırılmamalıdır."
LAC = "Laccaria. Yenir; küçük ve az etlidir. Toprakta arsenik biriktirebilir. Küçük kahve Cortinarius ve Inocybe türleriyle karıştırılmamalıdır."
LACT = "Yenir; sütü tatlı ya da hafif acıdır. Yakıcı tatlı süt veren Lactarius türleri yenmez; az miktarda tadılıp tükürülerek ayırt edilebilir."
LECC = "Yenir; iyi pişirilmelidir. Az pişmiş Leccinum (özellikle turuncu şapkalılar) mide rahatsızlığı yapabilir."
BOL = "Yenir; yalnızca iyi tanınırsa toplanmalıdır."


def ekle(kart):
    for sid, a, cap, hosts in [
        ("hydnum_albidum", "Peck", "3–8 cm; dışbükey. Beyaz, ellenince sarı-turuncu lekelenir.", "Meşe ve karışık orman; Kuzey Amerika"),
        ("hydnum_rufescens", "Pers.", "2–6 cm; dışbükey, ortası çukur. Turuncu-kızıl kahve.", "Yapraklı ve iğne yapraklı orman"),
        ("hydnum_umbilicatum", "Peck", "2–5 cm; ortası göbekli-delik. Turuncu-okr.", "Nemli iğne yapraklı orman, yosun"),
    ]:
        k(kart, sid, a, cap, "Dikenli spor yüzeyi; krem-somon, kolay kopar.", "3–6 × 0,5–1,5 cm; beyazımsı.", YOK, YOK,
          "Beyaz, kırılgan; yaşlıda acımsı.", "Spor izi beyaz.", EKTO, hosts, "Temmuz–Kasım",
          "Kirpi mantarı. Yenir; dikenli alt yüzü nedeniyle zehirli benzeri yoktur. Yaşlı örnekler acılaşır.")
    for sid, a, cap in [
        ("hygrocybe_intermedia", "(Pass.) Fayod", "3–7 cm; konik-tümsekli, kenarı yırtık. Turuncu-sarı, lifli."),
        ("hygrocybe_splendidissima", "(P.D. Orton) M.M. Moser", "3–8 cm; dışbükey. Parlak kırmızı-turuncu."),
    ]:
        k(kart, sid, a, cap, "Sapa bağlı; sarı-turuncu, kalın, mumsu.", "4–8 × 0,5–1 cm; şapka renginde, lifli.", YOK, YOK, "Turuncu-sarı, mumsu.",
          "Spor izi beyaz.", "Çayır mantarı", "Eski, gübrelenmemiş çayırlar", "Ağustos–Kasım",
          "Dikkatle yenir; eski çayırların değerli göstergesidir ve birçok ülkede korunur, toplanmaması önerilir.")
    H = [
        ("hygrophorus_agathosmus", "(Fr.) Fr.", "4–8 cm; dışbükey. Kül grisi, yapışkan.", "Beyaz; güçlü acıbadem kokusu.", "Ladin ve çam"),
        ("hygrophorus_camarophyllus", "(Alb. & Schwein.) Dumée, Grandjean & Maire", "5–12 cm; dışbükey. Gri-sepya kahve, lifli.", "Beyaz; hoş koku.", "Çam ve ladin"),
        ("hygrophorus_chrysodon", "(Batsch) Fr.", "3–7 cm; dışbükey. Beyaz, altın sarısı pulcuklu (özellikle kenarda).", "Beyaz.", "Yapraklı ve iğne yapraklı orman"),
        ("hygrophorus_discoideus", "(Pers.) Fr.", "2–5 cm; dışbükey. Kızıl-kahve, ortası koyu, yapışkan.", "Beyaz-krem.", "İğne yapraklılar"),
        ("hygrophorus_discoxanthus", "(Fr.) Rea", "3–6 cm; dışbükey. Beyaz, yaşlanınca sarı-kahveleşir.", "Beyaz; hoş koku.", "Kayın; kireçli toprak"),
        ("hygrophorus_eburneus", "(Bull.) Fr.", "3–8 cm; dışbükey. Fildişi beyazı, çok yapışkan.", "Beyaz; hafif koku.", "Kayın"),
        ("hygrophorus_erubescens", "(Fr.) Fr.", "4–10 cm; dışbükey. Beyaz zemin üzerinde pembe-kızıl lifler, sararır.", "Beyaz, pembe lekelenir; acımsı.", "İğne yapraklılar (ladin)"),
        ("hygrophorus_hedrychii", "(Velen.) K. Kult", "3–6 cm; dışbükey. Beyaz-pembemsi.", "Beyaz.", "Huş"),
        ("hygrophorus_hypothejus", "(Fr.) Fr.", "3–6 cm; dışbükey. Zeytin-kahve, çok yapışkan; lameller sarı.", "Beyaz-sarımsı.", "Çam; ilk donlardan sonra çıkar"),
        ("hygrophorus_latitabundus", "Britzelm.", "5–12 cm; dışbükey. Gri-kahve, çok yapışkan.", "Beyaz.", "Akdeniz çam ormanları"),
        ("hygrophorus_marzuolus", "(Fr.) Bres.", "4–10 cm; dışbükey, etli. Beyaz-gri, sonra koyu gri.", "Beyaz-gri, sıkı.", "Dağlık iğne yapraklı orman; karların altından"),
        ("hygrophorus_nemoreus", "(Pers.) Fr.", "5–10 cm; dışbükey. Turuncu-sarı, ince lifli.", "Beyaz-krem; un kokusu.", "Meşe"),
        ("hygrophorus_olivaceoalbus", "(Fr.) Fr.", "3–6 cm; dışbükey. Zeytin-kahve, yapışkan; sapı yılan derisi gibi bantlı.", "Beyaz.", "Ladin ve köknar"),
        ("hygrophorus_penarius", "Fr.", "5–15 cm; dışbükey, sert. Beyaz-krem, kuru.", "Beyaz, çok sıkı.", "Kayın ve meşe; kireçli toprak"),
        ("hygrophorus_pustulatus", "(Pers.) Fr.", "2–5 cm; dışbükey. Gri, yapışkan; sap üstü gri noktacıklı.", "Beyaz.", "Ladin"),
        ("hygrophorus_russula", "(Schaeff.) Kauffman", "5–12 cm; dışbükey, etli. Şarap kırmızısı-pembe benekli.", "Beyaz, pembe lekelenir; acımsı.", "Meşe"),
        ("hygrophorus_unicolor", "Gröger", "3–8 cm; dışbükey. Turuncu-kahve, yapışkan.", "Beyazımsı.", "Kayın"),
    ]
    for sid, a, cap, flesh, hosts in H:
        phen = "Şubat–Mayıs (kar erirken)" if sid == "hygrophorus_marzuolus" else ("Ekim–Aralık" if sid in ("hygrophorus_hypothejus", "hygrophorus_latitabundus") else "Eylül–Kasım")
        k(kart, sid, a, cap, "Sapa bağlı ya da inen; seyrek, kalın, mumsu.", "4–10 × 0,8–2 cm; beyazımsı, üstü çoğu türde noktacıklı.", YOK, YOK, flesh,
          "Spor izi beyaz.", EKTO, hosts, phen, HYG)
    k(kart, "hymenopellis_radicata", "(Relhan) R.H. Petersen", "3–10 cm; dışbükey-düz, ortası tümsekli. Zeytin-kahve, yapışkan, buruşuk.",
      "Sapa bağlı; beyaz, seyrek.", "8–20 × 0,5–1 cm; beyaz-kahve, toprağa derin kök gibi uzanır.", YOK, YOK, "İnce, beyaz.", "Spor izi beyaz.",
      SAP, "Kayın ve meşe kökleri üzerinde", "Haziran–Kasım", "Eşanlam: Xerula radicata. Yalnızca şapkalar yenir; az etlidir.")
    k(kart, "hypomyces_lactifluorum", "(Schwein.) Tul. & C. Tul.", "Konak mantarın üzerini kaplayan parlak turuncu-kırmızı kabuk; lameller belirsizleşir.",
      "Konak lamelleri körelmiş sırtlar hâlinde.", "Konak mantarın sapı, turuncu kaplı.", YOK, YOK, "Beyaz, sıkı; deniz ürünü kokusu.",
      "Askosporlar iğ biçimli, siğilli.", "Parazit (Russula ve Lactarius üzerinde)", "Russula ve Lactarius türlerinin üzerinde", "Temmuz–Ekim",
      "Istakoz mantarı. Yenir; konağı tanınamadığı için yalnızca taze ve sıkı örnekler toplanmalıdır.")
    for sid, a, cap, hosts, note in [
        ("hypsizygus_tessulatus", "(Bull.) Singer", "4–12 cm; dışbükey. Krem-beyaz, ortası mermer gibi desenli.", "Ölü kayın ve diğer yapraklı ağaçlar",
         "Buna shimeji. Yenir; kültürü yapılır."),
        ("hypsizygus_ulmarius", "(Bull.) Redhead", "5–15 cm; dışbükey. Beyaz-krem, kuruyunca çatlar.", "Karaağaç ve diğer yapraklı ağaçların gövdesi",
         "Karaağaç mantarı. Yenir; kültürü yapılır."),
    ]:
        k(kart, sid, a, cap, "Sapa bağlı; beyaz-krem.", "Kalın, beyaz, çoğu zaman yanal ve eğri.", YOK, YOK, "Beyaz, sıkı.", "Spor izi beyaz.",
          "Saprotrof ve zayıf parazit (odun)", hosts, "Eylül–Kasım", note)
    k(kart, "imleria_pallida", "(Frost) Klofac", "5–12 cm; dışbükey. Soluk krem-kahve, kuru.", "Gözenekli; beyaz-sarı, basınca hafif maviye döner.",
      "Beyaz-krem, ağ yok ya da belirsiz.", YOK, YOK, "Beyaz; hafif tatlı.", "Spor izi zeytin-kahve.", EKTO, "Meşe; Kuzey Amerika'nın doğusu",
      "Yaz–sonbahar", BOL + " Acı Tylopilus türleriyle karıştırılmamalıdır.")
    k(kart, "infundibulicybe_gibba", "(Pers.) Harmaja", "3–8 cm; huni. Somon-deri rengi, ipeksi.", "Sapa inen; beyaz, sık.",
      "3–6 × 0,5–1 cm; beyazımsı.", YOK, YOK, "Beyaz, ince; acıbadem kokusu.", "Spor izi beyaz.", SAP, "Yapraklı ve iğne yapraklı orman, yaprak çöpü",
      "Temmuz–Kasım", "Eşanlam: Clitocybe gibba. Dikkatle yenir; muskarinli beyaz Clitocybe türleriyle karıştırılmamalıdır.")
    for sid, a, cap, hosts in [
        ("laccaria_amethystina", "Cooke", "1–5 cm; dışbükey, ortası çukur. Koyu ametist moru, kuruyunca solar.", "Kayın ve meşe; nemli yerler"),
        ("laccaria_bicolor", "(Maire) P.D. Orton", "2–6 cm; dışbükey. Turuncu-kahve; lameller leylak, sap tabanı mor tüylü.", "İğne ve yapraklı orman"),
        ("laccaria_laccata", "(Scop.) Cooke", "1–5 cm; dışbükey, kenarı dalgalı. Turuncu-kızıl kahve, kuruyunca solar.", "Her tür orman"),
        ("laccaria_macrocystidiata", "Pázmány", "2–5 cm; dışbükey. Turuncu-kahve.", "Çam ve meşe"),
        ("laccaria_ochropurpurea", "(Berk.) Peck", "4–12 cm; dışbükey, iri. Mor-kahve, kuruyunca solar; lameller mor.", "Meşe; Kuzey Amerika'nın doğusu"),
        ("laccaria_proxima", "(Boud.) Pat.", "2–6 cm; dışbükey. Turuncu-kahve, ince pullu.", "Asidik, nemli orman ve fundalık"),
    ]:
        k(kart, sid, a, cap, "Sapa bağlı; kalın, seyrek; pembe-mor ya da şapka renginde.", "4–10 × 0,3–1 cm; şapka renginde, lifli, sert.", YOK, YOK,
          "İnce, şapka renginde.", "Spor izi beyaz. Sporlar dikenli, yuvarlak.", EKTO, hosts, "Temmuz–Kasım", LAC)
    k(kart, "lacrymaria_lacrymabunda", "(Bull.) Pat.", "3–8 cm; çan-dışbükey. Kahve, yünlü-lifli; kenarında örtü saçakları.",
      "Sapa bağlı; siyah-kahve benekli, kenarı beyaz; nemliyken damla bırakır.", "5–10 × 0,5–1 cm; beyazımsı-kahve, lifli.", "Lifli örtü izi.", YOK,
      "Kahverengimsi.", "Spor izi siyah-kahve.", SAP, "Yol kenarı, çimen, bozulmuş alanlar", "Mayıs–Ekim",
      "Ağlayan mantar. Dikkatle yenir; tadı acımsıdır.")
    L = [
        ("lactarius_camphoratus", "(Bull.) Fr.", "2–5 cm; dışbükey, ortası çukur. Kızıl-kahve.", "Sulu, beyaz süt; kurutulunca kuvvetli kızılcık/çemen otu kokusu.", "İğne yapraklı orman",
         "Dikkatle yenir; daha çok kurutulup baharat olarak kullanılır."),
        ("lactarius_deterrimus", "Gröger", "4–10 cm; huni. Turuncu, yeşile döner lekeli.", "Turuncu süt, kısa sürede şarap kırmızısına döner.", "Ladin", LACT),
        ("lactarius_fennoscandicus", "Verbeken & Vesterh.", "4–10 cm; huni. Turuncu, gri-yeşil bantlı.", "Turuncu süt.", "Ladin", LACT),
        ("lactarius_indigo", "(Schwein.) Fr.", "5–15 cm; huni. Lacivert-çivit mavisi, gümüşi bantlı, yaşlıda yeşil lekeli.", "Lacivert süt, yeşile döner.", "Meşe ve çam; Kuzey Amerika", "Yenir; renginden kolay tanınır."),
        ("lactarius_quieticolor", "Romagn.", "4–10 cm; huni. Turuncu-mavi-yeşil tonlu.", "Turuncu süt, yavaşça kızarır.", "Çam", LACT),
        ("lactarius_rubrilacteus", "Hesler & A.H. Sm.", "4–12 cm; huni. Turuncu-kahve, bantlı, yeşil lekeli.", "Koyu kırmızı (kan rengi) süt.", "Çam; Kuzey Amerika'nın batısı", LACT),
        ("lactarius_salmonicolor", "R. Heim & Leclair", "5–12 cm; huni. Somon turuncusu, belirsiz bantlı.", "Turuncu süt, renk değiştirmez.", "Köknar", LACT),
        ("lactarius_semisanguifluus", "R. Heim & Leclair", "4–10 cm; huni. Turuncu, yeşil lekeli.", "Turuncu süt, birkaç dakikada şarap kırmızısına döner.", "Çam; kireçli toprak", LACT),
        ("lactarius_subpurpureus", "Peck", "3–8 cm; huni. Pembe-kırmızı, bantlı, yeşil lekeli.", "Koyu şarap kırmızısı süt.", "İğne yapraklı orman; Kuzey Amerika'nın doğusu", LACT),
        ("lactarius_vinosus", "(Quél.) Bataille", "4–10 cm; huni. Şarap kırmızısı-turuncu.", "Şarap kırmızısı süt.", "Akdeniz çam ormanları", LACT),
    ]
    for sid, a, cap, milk, hosts, note in L:
        k(kart, sid, a, cap, "Sapa bağlı ya da hafif inen; sık, süt veren.", "3–7 × 1–2 cm; şapka renginde, çoğu türde çukurcuklu, içi boş.", YOK, YOK,
          "Kırılgan; " + milk[0].lower() + milk[1:], "Spor izi krem.", EKTO, hosts, "Ağustos–Kasım", note)
    k(kart, "lactifluus_volemus", "(Fr.) Kuntze", "5–12 cm; dışbükey, sonra çukur. Turuncu-kahve, kadifemsi, kuru.", "Sapa hafif inen; krem, ellenince kahve lekelenir.",
      "5–10 × 1–2 cm; şapka renginde.", YOK, YOK, "Beyaz; bol, beyaz, tatlı süt verir, kahveleşir; balık kokusu.", "Spor izi beyaz.", EKTO,
      "Yapraklı ve iğne yapraklı orman", "Temmuz–Ekim", "Yenir; bol sütü ve balık kokusundan tanınır.")
    k(kart, "laetiporus_gilbertsonii", "Burds.", "10–40 cm; üst üste raflar. Turuncu üst yüz, kenarı sarı.", "Gözenekli; sarı.",
      "Yok ya da kısa taban.", YOK, YOK, "Sarı-beyaz, sulu; yaşlıda sertleşir.", "Spor izi beyaz.", "Parazit ve saprotrof (odun)",
      "Okaliptüs ve meşe; Kuzey Amerika'nın batısı", "Ağustos–Kasım", "Kükürt mantarı akrabası. Dikkatle yenir; iyi pişirilmelidir, okaliptüs üzerindekiler mide rahatsızlığı yapabilir.")
    k(kart, "lanmaoa_fragrans", "(Vittad.) Vizzini, Gelardi & Simonini", "6–15 cm; dışbükey, etli. Koyu kahve-kızıl, kenarı taşkın.",
      "Gözenekli; sarı, basınca hafif maviye döner.", "Sarı, tabanı kızıl, kök gibi sivrilen.", YOK, YOK, "Sarı, kesilince hafif maviye döner; meyve kokusu.",
      "Spor izi zeytin-kahve.", EKTO, "Akdeniz meşe ormanları; sıcak, kireçli toprak", "Haziran–Ekim", BOL)
    LE = [
        ("leccinellum_crocipodium", "(Letell.) Della Magg. & Trassin.", "5–12 cm; dışbükey. Sarı-kahve, yaşlıda mozaik gibi çatlar.", "Sarı, sarı pullu.", "Sarı, kesilince kızarıp siyahlaşır.", "Meşe"),
        ("leccinellum_lepidum", "(H. Bouchet ex Essette) Bresinsky & Manfr. Binder", "6–15 cm; dışbükey. Sarı-kahve, buruşuk.", "Sarı, ince pullu.", "Sarı-beyaz, kesilince pembeleşir.", "Akdeniz bölgesinde meşe ve pırnal"),
        ("leccinellum_pseudoscabrum", "(Kallenb.) Mikšík", "5–12 cm; dışbükey. Zeytin-kahve, buruşuk.", "Beyaz, gri-siyah pullu.", "Beyaz, kesilince mor-siyahlaşır.", "Gürgen"),
        ("leccinum_albostipitatum", "den Bakker & Noordel.", "6–15 cm; dışbükey. Turuncu.", "Beyaz, beyaz pullu (sonra kızıl-kahve).", "Beyaz, kesilince mor-siyahlaşır.", "Kavak"),
        ("leccinum_cyaneobasileucum", "Lannoy & Estadès", "5–12 cm; dışbükey. Gri-kahve.", "Beyaz, koyu pullu; tabanı mavi lekeli.", "Beyaz, tabanda maviye döner.", "Gürgen"),
        ("leccinum_duriusculum", "(Schulzer ex Kalchbr.) Singer", "6–15 cm; dışbükey, sert. Gri-kahve.", "Beyaz, koyu pullu.", "Beyaz, kesilince pembe sonra siyah.", "Kavak"),
        ("leccinum_holopus", "(Rostk.) Watling", "4–10 cm; dışbükey. Beyaz-krem, yaşlıda yeşilimsi.", "Beyaz, beyaz pullu.", "Beyaz, renk değiştirmez.", "Sfagnum bataklığında huş"),
        ("leccinum_longicurvipes", "(Snell & A.H. Sm.) Watling", "3–8 cm; dışbükey. Turuncu-kahve, yapışkan.", "Uzun, eğri, sarımsı-pullu.", "Beyaz, renk değiştirmez.", "Meşe; Kuzey Amerika'nın doğusu"),
        ("leccinum_manzanitae", "Thiers", "8–20 cm; dışbükey. Koyu kızıl-kahve.", "Beyaz, siyah pullu.", "Beyaz, kesilince pembe sonra siyah.", "Manzanita ve meşe; Kuzey Amerika'nın batısı"),
        ("leccinum_melaneum", "(Smotl.) Pilát & Dermek", "4–8 cm; dışbükey. Siyahımsı-kahve.", "Gri, siyah pullu.", "Beyaz, kesilince sararır.", "Huş"),
        ("leccinum_variicolor", "Watling", "5–12 cm; dışbükey. Gri-kahve benekli.", "Beyaz, siyah pullu; tabanı mavi-yeşil lekeli.", "Beyaz, kesilince pembe, tabanda mavi.", "Huş; nemli yer"),
        ("leccinum_versipelle", "(Fr. & Hök) Snell", "8–20 cm; dışbükey. Turuncu, kenarında deri saçakları.", "Beyaz, siyah pullu.", "Beyaz, kesilince mor-siyahlaşır.", "Huş"),
        ("leccinum_vulpinum", "Watling", "6–15 cm; dışbükey. Tilki kızılı.", "Beyaz, koyu kahve pullu.", "Beyaz, kesilince mor-siyahlaşır.", "Çam"),
    ]
    for sid, a, cap, stem, flesh, hosts in LE:
        k(kart, sid, a, cap, "Gözenekli; beyaz-gri ya da sarı.", stem, YOK, YOK, flesh, "Spor izi kahve.", EKTO, hosts, "Haziran–Ekim", LECC)
    k(kart, "lentinula_edodes", "(Berk.) Pegler", "5–15 cm; dışbükey. Koyu kahve, beyaz pullu, kenarı içe kıvrık.", "Sapa bağlı; beyaz, kenarı tırtıklı.",
      "3–6 × 1–1,5 cm; lifli, sert.", "Gençken lifli örtü.", YOK, "Beyaz, sıkı; güçlü mantar kokusu.", "Spor izi beyaz.", "Saprotrof (odun)",
      "Meşe ve sert odunlarda kültür; yabanda Doğu Asya", "Yıl boyu (kültür)",
      "Şitake. Yenir; çiğ ya da az pişmiş yenirse bazı kişilerde kaşıntılı çizgisel deri döküntüsü (şitake dermatiti) yapabilir.")
    for sid, a, cap, hosts, phen, note in [
        ("lentinus_sajor-caju", "(Fr.) Fr.", "5–15 cm; huni. Beyaz-krem, ince.", "Tropik ormanda çürük odun", "Yağışlı dönem", "Yenir; tropik bölgelerde toplanır, kültürü yapılır."),
        ("lentinus_squarrosulus", "Mont.", "3–10 cm; huni. Beyaz, kahve pulcuklu.", "Tropik ormanda çürük odun", "Yağışlı dönem", "Yenir; Afrika ve Asya'da yaygın olarak toplanır."),
        ("lentinus_tigrinus", "(Bull.) Fr.", "3–8 cm; dışbükey, ortası çukur. Beyaz, siyah-kahve kaplan pulcuklu.", "Söğüt ve kavak odunu; su kenarı", "Mayıs–Ağustos", "Dikkatle yenir; gençken yumuşaktır, sonra sertleşir."),
    ]:
        k(kart, sid, a, cap, "Sapa inen; beyaz, kenarı tırtıklı.", "Kısa, sert, merkezi ya da yanal.", "Bazı türlerde zarsı halka.", YOK, "Beyaz, sert-lastiksi.",
          "Spor izi beyaz.", "Saprotrof (odun)", hosts, phen, note)
