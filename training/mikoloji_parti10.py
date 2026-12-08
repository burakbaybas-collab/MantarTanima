"""Mikolojik kartlar, 10. parti (55 tür): yenen ve dikkatle yenen türler (1. bölüm, A–C).
TASLAK; emin olunmayan spor ölçüleri yazılmamıştır."""
YOK = "Yok"
EKTO = "Ektomikorizal"
SAP = "Saprotrof"
PUF = "Yalnızca içi baştan sona beyaz ve sıkı olan gençler yenir; ikiye kesip Amanita yumurtası ve Scleroderma olmadığı kontrol edilmelidir."
AGAR = "Sararan ve mürekkep-fenol kokan zehirli A. xanthodermus ile, gençken de beyaz ölümcül Amanita'larla karıştırılmamalıdır (Agaricus'ta lameller pembe-kahve, volva yoktur)."
ARM = "Çiğ ya da az pişmiş yenirse mide rahatsızlığı yapar; iyi pişirilmeli, yalnızca genç şapkalar toplanmalıdır. Ölümcül Galerina marginata ve kükürt başı (Hypholoma) ile karışabilir."
AMA = "Yenir olarak bilinir, ancak ölümcül Amanita türleriyle karışabildiği için uzman dışında toplanmamalıdır; çiğ yenmez."


def k(kart, sid, author, cap, gills, stem, ring, volva, flesh, spores, life, hosts, phen, note, toxins=YOK, reactions=""):
    kart(sid, author=author, cap=cap, gills=gills, stem=stem, ring=ring, volva=volva, flesh=flesh, spores=spores,
         reactions=reactions, lifestyle=life, hosts=hosts, phenology=phen, toxins=toxins, tox_note=note)


def ekle(kart):
    A = [
        ("agaricus_augustus", "Fr.", "10–25 cm; gençken köşeli-yarım küre, sonra düz. Krem zemin üzerinde altın-kahve lifli pullar.",
         "Sapa sarkık, zarsı, alt yüzü pamuksu pullu halka.", "Beyaz; güçlü acıbadem (badem) kokusu.", "İğne yapraklı ve karışık orman, park", "Temmuz–Ekim",
         "Spor izi çikolata kahvesi. Sporlar 7–10 × 4,5–6 µm.", "Prens mantarı. Kadmiyum biriktirebilir; sık ve çok yenmemelidir. " + AGAR),
        ("agaricus_bernardii", "Quél.", "6–15 cm; dışbükey, etli. Beyaz-kirli beyaz, yaşlıda kahve pullara çatlar.",
         "Kalın, çift katlı, kın gibi halka.", "Beyaz, kesilince pembe-kızıl; tuzlu-balık kokusu.", "Kıyı çayırları, tuzlu topraklar, yol kenarı", "Haziran–Ekim",
         "Spor izi çikolata kahvesi.", AGAR),
        ("agaricus_bisporus", "(J.E. Lange) Imbach", "4–10 cm; dışbükey. Beyaz ya da kahve lifli (kültürdeki beyaz şampinyon ve portobello).",
         "İnce, zarsı halka.", "Beyaz, kesilince hafif pembeleşir; hoş mantar kokusu.", "Gübreli toprak, kompost, bahçe", "Haziran–Ekim",
         "Spor izi çikolata kahvesi. Bazitler 2 sporlu (adı buradan).", "Kültür şampinyonunun yabani atasıdır. " + AGAR),
        ("agaricus_bitorquis", "(Quél.) Sacc.", "5–15 cm; dışbükey-düz, sert, etli. Beyaz-krem.",
         "Çift, kın gibi aşağı ve yukarı açılan halka (ayırt edici).", "Beyaz, kesilince hafif pembeleşir; ekşimsi koku.", "Yol kenarı, sıkışmış toprak, kaldırım arası", "Mayıs–Ekim",
         "Spor izi çikolata kahvesi.", AGAR),
        ("agaricus_bohusii", "Bon", "8–20 cm; dışbükey. Kahve pullu, öbek hâlinde çıkar.",
         "Zarsı, sarkık halka.", "Beyaz, kesilince turuncu-kırmızı.", "Yapraklı orman, park; öbek hâlinde", "Temmuz–Ekim", "Spor izi çikolata kahvesi.", AGAR),
        ("agaricus_brunneolus", "(J.E. Lange) Pilát", "4–8 cm; dışbükey. Beyaz zemin üzerinde kahve-mor lifli pullar.",
         "Zarsı halka.", "Beyaz, ovulunca hafif sararır; badem kokusu.", "Yapraklı ve iğne yapraklı orman", "Ağustos–Ekim", "Spor izi çikolata kahvesi.", AGAR),
        ("agaricus_butyreburneus", "Bon", "6–12 cm; dışbükey. Krem-tereyağı sarısı, ipeksi.",
         "Zarsı halka.", "Beyaz; badem kokusu.", "Kumlu kıyı çam ormanları", "Eylül–Kasım", "Spor izi çikolata kahvesi.", AGAR),
        ("agaricus_crocodilinus", "Murrill", "10–25 cm; dışbükey, iri. Beyaz, timsah derisi gibi çatlayan pullu.",
         "Kalın, zarsı halka.", "Beyaz; badem kokusu.", "Kıyı çayırları, mera", "Eylül–Kasım", "Spor izi çikolata kahvesi.", AGAR),
        ("agaricus_devoniensis", "P.D. Orton", "2–5 cm; dışbükey. Beyaz, ipeksi; kuma gömülü çıkar.",
         "Sapın alt kısmında küçük halka.", "Beyaz, hafif kızarır.", "Kumul", "Ağustos–Kasım", "Spor izi çikolata kahvesi.", AGAR),
        ("agaricus_langei", "(F.H. Møller) F.H. Møller", "8–15 cm; dışbükey. Kızıl-kahve pullu.",
         "Zarsı, sarkık halka.", "Beyaz, kesilince hızla kan kırmızısına döner.", "İğne yapraklı orman", "Temmuz–Ekim", "Spor izi çikolata kahvesi.", AGAR),
        ("agaricus_litoralis", "(Wakef. & A. Pearson) Pilát", "6–12 cm; dışbükey. Beyaz-krem, sonra açık kahve lifli.",
         "Zarsı, kalın halka.", "Beyaz; hafif koku.", "Kumul ve kıyı çayırları", "Eylül–Kasım", "Spor izi çikolata kahvesi.", AGAR),
        ("agaricus_subperonatus", "(J.E. Lange) Singer", "8–15 cm; dışbükey. Kahve lifli-pullu.",
         "Sapı kın gibi saran, alt kenarı kahve halka.", "Beyaz, hafif kızarır.", "Kompost, gübreli yerler, park", "Temmuz–Ekim", "Spor izi çikolata kahvesi.", AGAR),
        ("agaricus_sylvaticus", "Schaeff.", "5–10 cm; dışbükey. Kızıl-kahve lifli pullu.",
         "Zarsı, sarkık halka.", "Beyaz, kesilince kan kırmızısına döner.", "İğne yapraklı orman", "Temmuz–Ekim", "Spor izi çikolata kahvesi.", AGAR),
    ]
    for sid, a, cap, ring, flesh, hosts, phen, spores, note in A:
        stem = "Beyaz, tabanı " + ("soğanlı." if sid in ("agaricus_augustus", "agaricus_brunneolus") else "silindirik.")
        k(kart, sid, a, cap, "Serbest; gençken pembe-gri, sonra çikolata kahvesi.", stem, ring, YOK, flesh, spores, SAP, hosts, phen, note)
    k(kart, "agrocybe_praecox", "(Pers.) Fayod", "3–7 cm; dışbükey. Krem – açık kahve, kuruyunca çatlar.", "Sapa bağlı; krem, sonra kahve.",
      "4–8 × 0,5–1 cm; beyazımsı, tabanında beyaz miselyum kordonları.", "Zarsı, beyaz halka; düşebilir.", YOK, "Beyaz; un kokusu, acımsı tat.",
      "Spor izi kahve.", SAP, "Park, malç, çayır, orman kenarı", "Nisan–Temmuz (ilkbahar)", "Dikkatle yenir; ara sıra mide-bağırsak rahatsızlığı yapar (DGfM 2026). Acımsı örnekler atılmalıdır.")
    for sid, a, cap, hosts in [
        ("albatrellus_confluens", "(Alb. & Schwein.) Kotl. & Pouzar", "8–20 cm; birleşik şapkalar. Turuncu-pembe – krem, gözenekleri beyaz-krem.", "İğne yapraklılar (ladin, çam); kireçli toprak"),
        ("albatrellus_ovinus", "(Schaeff.) Kotl. & Pouzar", "5–15 cm; düzensiz. Beyaz-krem, yaşlıda çatlar; gözenekler beyaz, sararır.", "Ladin; asidik toprak"),
    ]:
        k(kart, sid, a, cap, "Gözenekli; küçük, beyaz-krem, sapa iner.", "3–7 × 1–3 cm; beyaz, kısa, kalın.", YOK, YOK,
          "Beyaz, sert; hafif acı.", "Spor izi beyaz.", EKTO, hosts, "Ağustos–Ekim",
          "Dikkatle yenir; bazı kişilerde müshil etkisi bildirilmiştir. Bazı ülkelerde nadir ve korunur.")
    for sid, a, cap, stem, hosts, phen in [
        ("amanita_battarrae", "(Boud.) Bon", "5–12 cm; dışbükey-düz. Zeytin-kahve, ortası koyu, kenar çizgili; pulsuz.", "10–18 × 1–2 cm; gri-kahve desenli.", "İğne yapraklılar (ladin)", "Temmuz–Ekim"),
        ("amanita_fulva", "Fr.", "4–9 cm; dışbükey, tümsekli. Turuncu-kahve, kenar belirgin çizgili; pulsuz.", "8–14 × 0,8–1,5 cm; beyazımsı-kahve.", "Huş, meşe, kayın; asidik toprak", "Haziran–Ekim"),
    ]:
        k(kart, sid, a, cap, "Serbest; beyaz-krem.", stem, YOK, "Beyaz-paslı lekeli, torba biçimli volva.",
          "Beyaz, kırılgan.", "Spor izi beyaz.", EKTO, hosts, phen, AMA)
    k(kart, "amanita_ponderosa", "Malençon & R. Heim", "8–20 cm; yarım küre, iri ve etli. Beyaz, ellenince kahve-pembe lekelenir.", "Serbest; beyaz-krem.",
      "6–12 × 3–5 cm; beyaz, kalın.", "Kolay düşen ince halka.", "Kalın, beyaz, torba biçimli volva; toprağa gömülü.", "Beyaz; kesilince pembeleşir.",
      "Spor izi beyaz.", EKTO, "Mantar meşesi, pınar meşesi; kumlu topraklar (Akdeniz)", "Mart–Mayıs (ilkbahar)",
      "İspanya ve Portekiz'de değerli yabani mantardır, ancak ölümcül A. phalloides ve A. verna ile karıştırılabilir; uzman dışında toplanmamalıdır.")
    k(kart, "apioperdon_pyriforme", "(Schaeff.) Vizzini", "2–5 cm; armut biçimli puf. Beyaz, sonra kahve; ince granüllü.", "Yok; içte spor kütlesi.",
      "Daralan taban; altında beyaz miselyum kordonları.", YOK, YOK, "Gençken beyaz ve sıkı, sonra zeytin-kahve toz.", "Spor kütlesi zeytin-kahve.",
      "Saprotrof (odun)", "Çürük kütük ve odun üzerinde, öbek hâlinde", "Ağustos–Kasım", "Eşanlam: Lycoperdon pyriforme. Odun üzerinde çıkan tek yaygın puf mantarıdır. " + PUF)
    for sid, a, cap, ring, hosts in [
        ("armillaria_borealis", "Marxm. & Korhonen", "3–8 cm; dışbükey. Bal sarısı – kahve, ortası koyu pullu.", "Beyaz, zarsı halka.", "Huş ve iğne yapraklılar; kuzey ormanları"),
        ("armillaria_cepistipes", "Velen.", "3–8 cm; dışbükey. Kahve, koyu sivri pullu; kenar çizgili.", "İnce, beyaz, örümcek ağı gibi halka.", "Yapraklı ve iğne yapraklı ağaç kütükleri"),
        ("armillaria_gallica", "Marxm. & Romagn.", "3–8 cm; dışbükey. Bal-kahve, sarımsı-kahve pullu.", "İnce, örümcek ağı gibi, sarı lekeli halka.", "Yapraklı ağaçların kökleri; toprakta tek ya da grup"),
        ("armillaria_lutea", "Gillet", "4–10 cm; dışbükey. Bal sarısı, kahve pullu.", "Beyaz-sarı, pamuksu halka.", "Yapraklı ağaçlar"),
        ("armillaria_luteobubalina", "Watling & Kile", "4–10 cm; dışbükey. Sarımsı-kahve pullu.", "Sarı, zarsı halka.", "Okaliptüs; Avustralya"),
        ("armillaria_ostoyae", "(Romagn.) Herink", "5–12 cm; dışbükey. Kahverengi, koyu kahve pullu.", "Kalın, beyaz, alt kenarı kahve halka.", "İğne yapraklılar; tehlikeli kök parazitidir"),
        ("armillaria_sinapina", "Bérubé & Dessur.", "3–7 cm; dışbükey. Sarı-kahve, sarı pullu.", "İnce, sarı, örümcek ağı gibi halka.", "Yapraklı ve iğne yapraklılar; Kuzey Amerika"),
    ]:
        k(kart, sid, a, cap, "Sapa bağlı ya da hafif inen; beyaz-krem, sonra kahve lekeli.", "5–12 × 0,5–1,5 cm; şapka renginde, aşağısı koyu; çoğunlukla öbek hâlinde.",
          ring, YOK, "Beyaz; mantar kokusu, acımsı.", "Spor izi beyaz.", "Parazit ve saprotrof (kök ve odun)", hosts, "Eylül–Kasım", ARM)
    k(kart, "artomyces_pyxidatus", "(Pers.) Jülich", "5–12 cm yüksekliğinde, mercan gibi dallanan gövde. Krem-sarı, sonra kahve; dal uçları taç gibi.",
      "Yok; spor tabakası dalların yüzeyinde.", "Kısa, ortak taban.", YOK, YOK, "Beyazımsı, lifli; hafif biber tadı.", "Spor izi beyaz.",
      "Saprotrof (odun)", "Çürük yapraklı ağaç odunu (kavak, söğüt)", "Haziran–Ekim", "Dikkatle yenir; dal uçlarının taç biçimi ayırt edicidir.")
    for sid, a, cap, hosts in [
        ("aureoboletus_betula", "(Schwein.) M. Kuo & B. Ortiz", "3–9 cm; dışbükey. Parlak sarı-kırmızı, yapışkan.", "Meşe, çam; Kuzey Amerika'nın doğusu"),
        ("aureoboletus_gentilis", "(Quél.) Pouzar", "2–5 cm; dışbükey. Pembemsi-kahve, yapışkan.", "Meşe, kayın; Avrupa"),
        ("aureoboletus_mirabilis", "(Murrill) Halling", "5–15 cm; dışbükey. Koyu kızıl-kahve, pürüzlü.", "Çürük köknar odunu; Kuzey Amerika'nın batısı"),
        ("aureoboletus_projectellus", "(Murrill) Halling", "5–15 cm; dışbükey. Kızıl-kahve, kenarı taşkın.", "Çam; kumlu toprak; Kuzey Amerika'nın doğusu"),
        ("aureoboletus_russellii", "(Frost) G. Wu & Zhu L. Yang", "3–10 cm; dışbükey. Kahve, kadifemsi, çatlayan.", "Meşe, çam; Kuzey Amerika'nın doğusu"),
    ]:
        stem = "Uzun, derin ağ desenli ya da oluklu." if sid in ("aureoboletus_betula", "aureoboletus_russellii", "aureoboletus_projectellus") else "Sarımsı-kızıl, ağ desensiz."
        k(kart, sid, a, cap, "Gözenekli; altın sarısı, renk değiştirmez ya da az değişir.", stem, YOK, YOK, "Sarımsı-beyaz.",
          "Spor izi zeytin-kahve.", EKTO, hosts, "Yaz–sonbahar", "Dikkatle yenir; yalnızca iyi tanınırsa toplanmalıdır.")
    for sid, a, cap, hosts in [
        ("auricularia_auricula_judae", "(Bull.) Quél.", "3–10 cm; kulak biçimli, jelatinimsi. Kızıl-kahve, dışı ince tüylü, içi damarlı.", "Mürver ve diğer yapraklı ağaçların ölü dalları"),
        ("auricularia_cornea", "Ehrenb.", "3–15 cm; kulak biçimli. Kahve, üst yüzü belirgin tüylü.", "Yapraklı ağaç odunu; tropik ve ılıman bölgeler"),
        ("auricularia_delicata", "(Mont. ex Fr.) Henn.", "3–8 cm; kulak biçimli. Kahve, alt yüzü belirgin ağ desenli.", "Tropik ormanlarda çürük odun"),
        ("auricularia_mesenterica", "(Dicks.) Pers.", "3–10 cm; yarım raf, bantlı, tüylü. Gri-kahve, alt yüzü mor-kahve buruşuk.", "Karaağaç ve diğer yapraklı ağaç kütükleri"),
    ]:
        ed = "Yenir; Asya mutfağında yaygındır, kurutularak satılır. Kan sulandırıcı etkisi olabileceği bildirilmiştir." if sid != "auricularia_mesenterica" else "Sert ve lezzetsizdir; çoğunlukla yenmez sayılır, zehirli değildir."
        k(kart, sid, a, cap, "Yok; spor tabakası alt yüzde.", "Yok ya da çok kısa.", YOK, YOK, "Jelatinimsi-lastiksi; kuruyunca sertleşir, ıslanınca açılır.",
          "Spor izi beyaz.", "Saprotrof (odun)", hosts, "Yıl boyu", ed)
    k(kart, "boletopsis_leucomelaena", "(Pers.) Fayod", "5–12 cm; dışbükey. Gri-siyah, ince keçeli.", "Gözenekli; beyaz-gri, çok küçük, sapa iner.",
      "3–6 × 1–2 cm; gri, kısa.", YOK, YOK, "Beyaz, kesilince pembe-gri sonra siyahlaşır; acımsı.", "Spor izi beyaz-kahverengimsi.", EKTO,
      "Ladin, çam; kireçli toprak", "Eylül–Kasım", "Japonya'da yenir; acı tadı nedeniyle Avrupa'da pek toplanmaz. Nadir ve koruma altında olabilir.")
    for sid, a, cap, stem, hosts, phen, note in [
        ("boletus_pinophilus", "Pilát & Dermek", "8–25 cm; dışbükey, etli. Koyu kızıl-kahve, şarap tonlu.", "Kalın, kızıl-kahve tonlu, açık renk ağlı.",
         "Çam, bazen ladin ve kayın", "Haziran–Ekim", "Çam ayı mantarı. Çok değerli yenir türdür; zehirli benzeri olarak acı Tylopilus felleus (pembe gözenekli) ile karıştırılmamalıdır."),
        ("boletus_reticulatus", "Schaeff.", "8–20 cm; dışbükey. Açık kahve, kadifemsi, kuruyunca çatlar.", "Kalın, açık kahve, baştan sona belirgin ağlı.",
         "Meşe, kayın, kestane", "Mayıs–Eylül (yaz)", "Yaz ayı mantarı. Çok değerli yenir türdür; acı Tylopilus felleus ile karıştırılmamalıdır."),
        ("boletus_rex-veris", "D. Arora & Simonini", "8–20 cm; dışbükey. Kızıl-kahve, yapışkanımsı.", "Kalın, şişkin, beyaz ağlı.",
         "İğne yapraklılar; Kuzey Amerika'nın batısı (dağlar)", "İlkbahar", "İlkbahar ayı mantarı. Değerli yenir türdür."),
        ("boletus_variipes", "Peck", "6–15 cm; dışbükey. Açık – koyu kahve, kuru, kadifemsi.", "Uzun, beyaz-kahve, belirgin ağlı.",
         "Meşe; Kuzey Amerika'nın doğusu", "Yaz–sonbahar", "Değerli yenir türdür; acı Tylopilus felleus ile karıştırılmamalıdır."),
    ]:
        k(kart, sid, a, cap, "Gözenekli; gençken beyaz, sonra sarı-zeytin; renk değiştirmez.", stem, YOK, YOK, "Beyaz, sıkı; renk değiştirmez; hoş koku, fındık tadı.",
          "Spor izi zeytin-kahve. Sporlar iğ biçimli (yaklaşık 13–17 × 4–5 µm).", EKTO, hosts, phen, note)
    k(kart, "bonomyces_sinopicus", "(Fr.) Vizzini", "3–6 cm; dışbükey, ortası çukur. Kızıl-kahve, kuruyunca çatlar.", "Sapa inen; beyaz-krem, sık.",
      "3–5 × 0,5–1 cm; şapka renginde.", YOK, YOK, "Beyaz; güçlü un kokusu.", "Spor izi beyaz.", SAP,
      "Yanık alanlar, iğne yapraklı orman kenarı", "Mart–Mayıs (ilkbahar)", "Eşanlam: Clitocybe sinopica. Dikkatle yenir; beyaz, muskarinli Clitocybe'lerle karıştırılmamalıdır.")
    for sid, a, cap, hosts, note in [
        ("bovista_aestivalis", "(Bonord.) Demoulin", "1–4 cm; küre biçimli puf. Beyaz, ince granüllü.", "Kumlu çayır, kurak otlak", PUF),
        ("bovista_nigrescens", "Pers.", "3–6 cm; küre. Beyaz, olgunlukta dış kabuk dökülür, iç kabuk mor-siyah.", "Çayır, mera", PUF),
        ("bovistella_utriformis", "(Bull.) Demoulin & Rebriev", "6–15 cm; yassı küre, yaşlıda üstü mozaik gibi çatlar. Beyaz, sonra kahve.", "Kumlu çayır, mera", PUF),
    ]:
        k(kart, sid, a, cap, "Yok; içte spor kütlesi.", "Yok ya da kısa kısır taban.", YOK, YOK, "Gençken beyaz ve sıkı; olgunlukta kahve-mor toz.",
          "Spor kütlesi kahve – mor-kahve.", "Saprotrof (toprak)", hosts, "Yaz–sonbahar", note)
    for sid, a, cap, stem, hosts in [
        ("butyriboletus_appendiculatus", "(Schaeff.) D. Arora & J.L. Frank", "8–20 cm; dışbükey. Kızıl-kahve, kuru.", "Sarı, ağlı, tabanı kök gibi sivrilen.", "Meşe, kayın, köknar"),
        ("butyriboletus_regius", "(Krombh.) D. Arora & J.L. Frank", "8–20 cm; dışbükey. Pembe-kırmızı, kadifemsi.", "Sarı, ince ağlı.", "Meşe, kayın; sıcak, kireçli yerler"),
        ("butyriboletus_subappendiculatus", "(Dermek, Lazebn. & J. Veselský) D. Arora & J.L. Frank", "8–15 cm; dışbükey. Açık kahve-okr.", "Sarı, ağlı.", "Ladin, köknar"),
    ]:
        k(kart, sid, a, cap, "Gözenekli; parlak sarı, basınca hafif maviye döner.", stem, YOK, YOK, "Sarı, kesilince hafifçe maviye döner; tatlı.",
          "Spor izi zeytin-kahve.", EKTO, hosts, "Haziran–Ekim", "Değerli yenir türdür; bazı ülkelerde nadir ve korunur.")
    k(kart, "calocybe_ionides", "(Bull.) Donk", "2–5 cm; dışbükey. Mor-menekşe.", "Sapa bağlı; beyaz-krem, sık.", "3–5 × 0,4–0,8 cm; mor tonlu.", YOK, YOK,
      "Beyaz; un kokusu.", "Spor izi beyaz-pembemsi.", SAP, "Yapraklı orman, çayır kenarı", "Eylül–Kasım",
      "Dikkatle yenir; mor Inocybe ve Cortinarius türleriyle karıştırılmamalıdır.")
    for sid, a, cap, hosts in [
        ("calvatia_booniana", "A.H. Sm.", "15–60 cm; yassı, iri puf. Beyaz, üstü büyük çokgen pullara çatlar.", "Kurak çayır, bozkır; Kuzey Amerika'nın batısı"),
        ("calvatia_craniiformis", "(Schwein.) Fr.", "8–20 cm; kafatası biçimli, tabanı daralan. Krem – açık kahve.", "Yapraklı orman; Kuzey Amerika'nın doğusu"),
        ("calvatia_cyathiformis", "(Bosc) Morgan", "8–20 cm; armut-küre. Beyaz – açık kahve, olgunlukta mor-kahve tozlu; kase biçimli taban kalır.", "Çayır, mera; Kuzey Amerika"),
    ]:
        k(kart, sid, a, cap, "Yok; içte spor kütlesi.", "Kısır taban (bazı türlerde).", YOK, YOK, "Gençken beyaz ve sıkı; olgunlukta toz.",
          "Spor kütlesi zeytin-kahve ya da mor-kahve.", "Saprotrof (toprak)", hosts, "Yaz–sonbahar", PUF)
    k(kart, "cantharellula_umbonata", "(J.F. Gmel.) Singer", "1,5–4 cm; huni, ortası tümsekli. Gri, ince keçeli.", "Sapa inen; beyaz, çatallanan, ellenince kızarır.",
      "4–8 × 0,3–0,5 cm; gri-beyaz.", YOK, YOK, "Beyaz; hafif koku.", "Spor izi beyaz.", SAP, "Saçkıran yosunu (Polytrichum) arasında", "Ağustos–Kasım",
      "Dikkatle yenir; küçük ve az etlidir.")
    k(kart, "cantharellus_amethysteus", "(Quél.) Sacc.", "3–8 cm; huni. Sarı, üzeri leylak-mor pulcuklu.", "Sapa inen, çatallanan damarlar; sarı.",
      "3–6 × 1–2 cm; sarı.", YOK, YOK, "Beyaz-sarımsı; meyve kokusu.", "Spor izi krem-pembemsi.", EKTO, "Kayın, meşe; asidik toprak", "Haziran–Ekim",
      "Yenir; zehirli Omphalotus olearius (gerçek lamelli, kütükte öbek) ile karıştırılmamalıdır.")
