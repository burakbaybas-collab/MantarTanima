"""Mikolojik kartlar, 18. parti (77 tür): yenmez Lactarius, Lactifluus ve Russula türleri. TASLAK; spor ölçüsü yazılmamıştır."""
from mikoloji_parti10 import k, YOK, EKTO

AC = "Yenmez; acı ya da yakıcı tadı vardır ve mide-bağırsak rahatsızlığı yapabilir."
AZ = "Yenmez sayılır; az bilinir ya da tadı hoş değildir."
DGFM = " DGfM (2026) iyi pişirildiğinde yenir saymaktadır; uygulamada temkinli olarak yenmez gösterilir."


def ekle(kart):
    L = [
        # id, yazar, şapka, süt ve et, ağaç, not
        ("lactarius_quietus", "(Fr.) Fr.", "3–8 cm; kızıl kahve, belirsiz bantlı.", "Beyaz-krem süt, değişmez; yaprak böceği (tahtakurusu) kokusu.", "Meşe", AZ),
        ("lactarius_fulvissimus", "Romagn.", "3–8 cm; turuncu-kahve.", "Beyaz süt, değişmez; tat hafif.", "Yapraklı ağaçlar, kireçli toprak", AZ),
        ("lactarius_blennius", "(Fr.) Fr.", "4–10 cm; gri-yeşil, yapışkan, lekeli halkalar.", "Beyaz süt, kuruyunca grileşir; yakıcı.", "Kayın", AC),
        ("lactarius_controversus", "(Pers.) Pers.", "6–20 cm; beyaz, pembe-mor lekeli, kenarı içe kıvrık.", "Beyaz süt, acı; lameller pembe.", "Kavak ve söğüt", AC),
        ("lactarius_subdulcis", "(Pers.) Gray", "2–6 cm; tarçın kahvesi, ortası memecikli.", "Beyaz süt, önce tatlı sonra acımsı.", "Kayın", AZ),
        ("lactarius_rufus", "(Scop.) Fr.", "3–10 cm; kızıl kahve, ortasında küçük meme.", "Beyaz süt; birkaç saniye sonra çok yakıcı.", "Çam ve ladin; asidik toprak",
         AC + " Kuzey Avrupa'da haşlanıp tuzlanarak yenir; özel işlem gerektirir (DGfM 2026)."),
        ("lactarius_pallidus", "Pers.", "5–12 cm; soluk pembe-krem, yapışkan.", "Beyaz süt; acımsı.", "Kayın", AZ),
        ("lactarius_aurantiacus", "(Pers.) Gray", "2–5 cm; turuncu.", "Beyaz süt; acımsı.", "İğne yapraklılar", AZ),
        ("lactarius_pyrogalus", "(Bull.) Fr.", "4–8 cm; gri-kahve, belirsiz bantlı.", "Beyaz süt, çok yakıcı; lameller seyrek, sarımsı.", "Fındık", AC),
        ("lactarius_tabidus", "Fr.", "2–5 cm; turuncu-kahve, ortası memecikli.", "Beyaz süt, mendil üzerinde sararır.", "Huş; nemli orman", AZ),
        ("lactarius_circellatus", "Fr.", "4–8 cm; gri-kahve, belirgin halkalı.", "Beyaz süt; acı.", "Yalnızca gürgen", AC),
        ("lactarius_alnicola", "A.H. Sm.", "6–15 cm; sarı-krem, kuşaklı, kenarı tüylü.", "Beyaz süt; yakıcı.", "Kızılağaç ve meşe; Kuzey Amerika'nın batısı", AC),
        ("lactarius_hepaticus", "Plowr.", "3–6 cm; ciğer kahvesi.", "Beyaz süt, mendil üzerinde sararır; acımsı.", "Çam; kumlu toprak", AZ),
        ("lactarius_pterosporus", "Romagn.", "3–7 cm; kahve, kadifemsi, buruşuk.", "Beyaz süt, eti hızla pembe-kırmızıya boyar.", "Gürgen ve kayın", AC),
        ("lactarius_azonites", "(Bull.) Fr.", "3–7 cm; kahve-gri, kadifemsi.", "Beyaz süt, eti pembeye boyar; acı.", "Meşe", AC),
        ("lactarius_acris", "(Bolton) Gray", "4–9 cm; gri-kahve, yapışkan.", "Beyaz süt, hızla pembeleşir; çok yakıcı.", "Kayın; kireçli toprak", AC),
        ("lactarius_albocarneus", "Britzelm.", "4–8 cm; soluk leylak-krem, yapışkan.", "Beyaz süt, sararır; acı.", "Göknar ve ladin", AC),
        ("lactarius_acerrimus", "Britzelm.", "6–15 cm; krem-sarı, bantlı, iri.", "Beyaz süt, çok yakıcı; lameller çatallı, kırışık.", "Meşe", AC),
        ("lactarius_atlanticus", "Bon", "2–5 cm; turuncu-kahve.", "Beyaz süt.", "Meşe; Atlas kıyısı ve Akdeniz", AZ),
        ("lactarius_lignyotus", "Fr.", "3–8 cm; koyu kahve – siyahımsı, kadifemsi, kırışık.", "Beyaz süt, kesik yüzeyi pembeleştirir; lameller beyaz.", "Ladin; dağ ormanları",
         AZ + DGFM),
        ("lactarius_glyciosmus", "(Fr.) Fr.", "2–5 cm; leylak-gri, ortası tümsekli.", "Beyaz süt; hindistan cevizi kokusu.", "Huş", AZ),
        ("lactarius_serifluus", "(DC.) Fr.", "3–6 cm; kahve-turuncu.", "Sulu, saydam süt; hafif kötü koku.", "Meşe", AZ),
        ("lactarius_flexuosus", "(Pers.) Gray", "5–10 cm; gri-mor, kalın etli, kenarı dalgalı.", "Beyaz süt; acı.", "Huş ve ladin", AC),
        ("lactarius_fuliginosus", "(Fr.) Fr.", "4–8 cm; is rengi kahve, kadifemsi.", "Beyaz süt, eti pembeleştirir.", "Yapraklı ağaçlar", AC),
        ("lactarius_hysginus", "(Fr.) Fr.", "4–8 cm; kızıl kahve, yapışkan.", "Beyaz süt; acı.", "İğne yapraklı ve karışık ormanlar", AC),
        ("lactarius_lacunarum", "Romagn. ex Hora", "2–5 cm; turuncu-kızıl.", "Beyaz süt.", "Su kenarı, nemli çukurlar (söğüt, kızılağaç)", AZ),
        ("lactarius_lilacinus", "(Lasch) Fr.", "2–5 cm; leylak-pembe, ince pullu.", "Beyaz süt.", "Kızılağaç", AZ),
        ("lactarius_mammosus", "Fr.", "3–6 cm; koyu gri-kahve, ortası memecikli.", "Beyaz süt; hindistan cevizi kokusu.", "İğne yapraklılar; kumlu toprak", AZ),
        ("lactarius_musteus", "Fr.", "4–9 cm; soluk krem-gri, yapışkan.", "Beyaz süt.", "Çam; kumlu toprak", AZ),
        ("lactarius_obscuratus", "(Lasch) Fr.", "1–3 cm; zeytin-kahve, küçük.", "Beyaz süt.", "Kızılağaç", AZ),
        ("lactarius_picinus", "Fr.", "4–9 cm; koyu kahve, kadifemsi.", "Beyaz süt, eti pembeleştirir; acı.", "Ladin", AC),
        ("lactarius_rubrocinctus", "Fr.", "3–7 cm; kahve-turuncu.", "Beyaz süt; sap tepesinde kırmızı kuşak.", "Kayın", AZ),
        ("lactarius_spinosulus", "Quél. & Le Bret.", "2–5 cm; pembe-kahve, halkalı, kenarı tüylü-dikencikli.", "Beyaz süt; acı.", "Huş", AC),
        ("lactarius_vietus", "(Fr.) Fr.", "3–7 cm; gri-leylak.", "Beyaz süt, kuruyunca griye döner; acı.", "Huş; nemli yer", AC),
        ("lactarius_zonarioides", "Kühner & Romagn.", "5–10 cm; turuncu-sarı, halkalı.", "Beyaz süt; acı.", "Ladin; dağ ormanları", AC),
        ("lactarius_fluens", "Boud.", "6–12 cm; zeytin-gri, kenarı açık halkalı.", "Bol beyaz süt, kuruyunca grileşir; acı.", "Kayın", AC),
        ("lactarius_resimus", "(Fr.) Fr.", "8–20 cm; beyaz-krem, kenarı tüylü ve kıvrık.", "Beyaz süt, havada sararır; acı.", "Huş",
         AC + " Doğu Avrupa ve Rusya'da tuzlanarak yenir."),
        ("lactarius_argillaceifolius", "Hesler & A.H. Sm.", "6–15 cm; gri-leylak, yapışkan.", "Beyaz süt; lameller kil rengi.", "Meşe; Kuzey Amerika'nın doğusu", AC),
        ("lactarius_badiosanguineus", "Kühner & Romagn.", "2–4 cm; koyu kızıl kahve, ortası koyu.", "Beyaz süt, tatlı-acımsı.", "İğne yapraklılar; yosun arası", AZ),
        ("lactarius_chelidonium", "Peck", "3–7 cm; sarımsı gri, mavi-yeşil lekelenir.", "Sarı-kahve süt.", "Çam; Kuzey Amerika", AZ),
        ("lactarius_cinereus", "Peck", "3–7 cm; gri-kahve, ortası çukur.", "Beyaz süt; acı.", "Kayın", AC),
        ("lactarius_griseus", "Peck", "1–4 cm; gri, ince pullu.", "Beyaz süt, kâğıt üzerinde sararır.", "Huş; yosunlu bataklık", AZ),
        ("lactarius_porniniae", "", "3–7 cm; turuncu-sarı, yapışkan.", "Beyaz süt.", "Melez (Larix)", AZ),
        ("lactarius_psammicola", "A.H. Sm.", "5–12 cm; turuncu-pembe bantlı, kenarı tüylü.", "Beyaz süt; acı.", "Meşe; Kuzey Amerika'nın doğusu", AC),
        ("lactarius_scoticus", "Berk. & Broome", "1–3 cm; krem-soluk, kenarı tüylü.", "Beyaz süt; acı.", "Huş; bataklık", AC),
    ]
    for sid, a, cap, milk, hosts, note in L:
        k(kart, sid, a, cap, "Sapa bağlı ya da hafif inen; krem – pembemsi, sık; kesilince süt verir.", "Şapka renginde ya da daha soluk, kırılgan, yaşlıda içi boş.",
          YOK, YOK, "Kırılgan; " + milk[0].lower() + milk[1:], "Spor izi krem. Sporlar amiloid, siğilli-ağlı.", EKTO, hosts, "Ağustos–Kasım", note)
    for sid, a, cap, milk, hosts, note in [
        ("lactifluus_vellereus", "(Fr.) Kuntze", "10–25 cm; beyaz, kadifemsi, huni.", "Lameller seyrek; beyaz süt, acı.", "Yapraklı ağaçlar", AC),
        ("lactifluus_piperatus", "(L.) Roussel", "6–16 cm; beyaz, huni, kuru.", "Lameller çok sık; bol beyaz süt, çok yakıcı.", "Yapraklı ağaçlar", AC + DGFM),
        ("lactifluus_gerardii", "(Peck) Kuntze", "3–10 cm; koyu kahve, kadifemsi, buruşuk.", "Lameller seyrek, beyaz; beyaz, tatlı süt.", "Yapraklı ağaçlar; Kuzey Amerika'nın doğusu", AZ),
    ]:
        k(kart, sid, a, cap, "Sapa bağlı ya da inen; beyaz-krem.", "Kısa, kalın, beyaz ya da şapka renginde.", YOK, YOK, milk, "Spor izi beyaz-krem.",
          EKTO, hosts, "Temmuz–Ekim", note)
    R = [
        # id, yazar, şapka, et/tat, ağaç, not
        ("russula_nigricans", "Fr.", "8–20 cm; kirli beyaz, sonra kahve-siyah.", "Kesilince önce kızarır sonra kararır; lameller çok seyrek ve kalın.", "Yapraklı ve iğne yapraklılar",
         AZ + " Asyalı akrabası R. subnigricans ölümcüldür."),
        ("russula_foetens", "Pers.", "8–15 cm; bal-kahve, yapışkan, kenarı oluklu.", "Kötü, yağımsı koku; yakıcı tat.", "Yapraklı ve iğne yapraklılar", AC),
        ("russula_sanguinea", "Fr.", "4–10 cm; kan kırmızısı.", "Yakıcı tat; lameller hafif inen, krem; sap pembe.", "Çam", AC),
        ("russula_ochroleuca", "Fr.", "4–10 cm; okr sarısı.", "Tat hafif – yakıcı; lameller beyaz.", "Her tür orman",
         "Yenmez sayılır; özellikle çiğken ya da bol yenince rahatsızlık yapar (BfR)."),
        ("russula_fellea", "(Fr.) Fr.", "4–8 cm; saman sarısı-okr.", "Çok acı-yakıcı; elma kokusu.", "Kayın", AC),
        ("russula_recondita", "Melera & Ostellari", "5–10 cm; soluk sarımsı-okr, kenarı oluklu.", "Acı tat; sap tabanı kahve lekeli.", "Yapraklı ağaçlar", AC),
        ("russula_solaris", "Ferd. & Winge", "3–6 cm; parlak sarı, yapışkan.", "Yakıcı tat.", "Kayın", AC),
        ("russula_rosea", "Pers.", "5–10 cm; pembe-kırmızı, mat.", "Sert et; tat hafif ama reçinemsi; sap pembe tonlu.", "Kayın ve meşe", AZ),
        ("russula_atropurpurea", "(Krombh.) Britzelm.", "5–10 cm; koyu mor-bordo, ortası siyahımsı.", "Hafif yakıcı; lameller beyaz.", "Meşe ve kayın", AC),
        ("russula_densifolia", "Secr. ex Gillet", "6–12 cm; kirli beyaz-kahve.", "Kesilince önce kızarır sonra kararır; lameller sık.", "Yapraklı ve iğne yapraklılar", AZ),
        ("russula_puellaris", "Fr.", "2–5 cm; mor-kahve, ortası koyu, kırılgan.", "Tat hafif; yaşlanınca sararır.", "Karışık orman", AZ),
        ("russula_chloroides", "(Krombh.) Bres.", "6–15 cm; kirli beyaz huni.", "Lameller sık, mavimsi-yeşil tonlu; tat hafif-acımsı.", "Yapraklı ve iğne yapraklılar", AZ),
        ("russula_grata", "Britzelm.", "4–10 cm; okr-sarı, kenarı tırtıklı.", "Acıbadem kokusu; acı tat.", "Yapraklı ağaçlar", AC),
        ("russula_nauseosa", "(Pers.) Fr.", "2–5 cm; şarap kahvesi, kırılgan.", "Tat hafif; lameller sarı.", "İğne yapraklılar", AZ),
        ("russula_luteotacta", "Rea", "3–7 cm; kırmızı.", "Lameller beyaz; yaralanınca sararır; yakıcı.", "Meşe ve gürgen", AC),
        ("russula_brevipes", "Peck", "8–20 cm; beyaz, huni.", "Kısa sap; tat hafif – yakıcı.", "İğne yapraklılar; Kuzey Amerika", AZ),
        ("russula_torulosa", "Bres.", "4–10 cm; mor-bordo.", "Sapta mor ton; acı.", "Çam", AC),
        ("russula_cerolens", "Shaffer", "4–10 cm; kahve-sarı, kenarı oluklu.", "Kötü koku; yakıcı.", "Yaprak döken orman", AC),
        ("russula_albonigra", "(Krombh.) Fr.", "6–12 cm; beyaz, ellenince doğrudan kararır.", "Mentol benzeri serinletici tat.", "Orman", AZ),
        ("russula_maculata", "Quél.", "5–10 cm; turuncu-kırmızı, pas lekeli.", "Acı tat.", "Kireçli toprakta yapraklı ağaçlar", AC),
        ("russula_acrifolia", "Romagn.", "5–12 cm; kahve-siyah.", "Et kızarıp kararır; lameller yakıcı.", "Orman", AC),
        ("russula_odorata", "Romagn.", "3–6 cm; mor-kahve.", "Meyve kokusu; tat hafif.", "Yaprak döken orman", AZ),
        ("russula_veternosa", "Fr.", "4–8 cm; pembe-kırmızı.", "Lameller sarı; yakıcı.", "Kayın", AC),
        ("russula_amoenolens", "Romagn.", "4–8 cm; kahve-zeytin, kenarı çizgili.", "Peynir benzeri hoş olmayan koku; yakıcı.", "Yapraklı ağaçlar, özellikle meşe", AC),
        ("russula_adusta", "(Pers.) Fr.", "8–15 cm; kirli beyaz – gri-kahve, yaşlandıkça kararır, sert.", "Lameller sık, kirli beyaz; tat hafif.", "Çam", AZ),
        ("russula_pectinatoides", "Peck", "3–7 cm; gri-kahve, kenarı oluklu.", "Hafif kötü koku; tat hafif-acımsı.", "Yapraklı ağaçlar, park", AZ),
        ("russula_compacta", "Frost", "6–12 cm; kahve-turuncu, kalın ve sert.", "Ezilince kızıl kahveye döner; balık kokusu.", "Yapraklı ve iğne yapraklılar", AZ),
        ("russula_depallens", "Fr.", "5–10 cm; soluk gri-kahve.", "Lameller beyaz; et kesilince önce kızarır sonra grileşir.", "Yapraklı ağaçlar", AZ),
        ("russula_brunneoviolacea", "Crawshay", "4–8 cm; mor-kahve, kenarı çizgili.", "Lameller krem; tat hafif.", "Yapraklı ağaçlar", AZ),
        ("russula_parvovirescens", "Buyck, D. Mitch. & Parrent", "4–8 cm; mavi-yeşil, küçük yamalara çatlar.", "Lameller beyaz; tat hafif.", "Meşe; Kuzey Amerika'nın doğusu",
         AZ + " Yenir R. virescens'in akrabasıdır."),
        ("russula_subrubens", "(J.E. Lange) Bon", "4–8 cm; kırmızı-pembe.", "Yaşlıda sap tabanı griye döner; yakıcı.", "Söğüt ve kavak; nemli yer", AC),
    ]
    for sid, a, cap, flesh, hosts, note in R:
        k(kart, sid, a, cap, "Sapa bağlı; beyaz – krem ya da sarı, kırılgan.", "Beyaz ya da renkli, kırılgan (tebeşir gibi kırılır).", YOK, YOK,
          "Kırılgan, sütsüz; " + flesh[0].lower() + flesh[1:], "Spor izi beyaz – sarı. Sporlar amiloid, siğilli-ağlı.", EKTO, hosts, "Temmuz–Ekim", note)
