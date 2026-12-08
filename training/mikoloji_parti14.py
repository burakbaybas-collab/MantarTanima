"""Mikolojik kartlar, 14. parti (61 tür): yenen ve dikkatle yenen türler (5. bölüm, R–X).
TASLAK; emin olunmayan spor ölçüleri yazılmamıştır."""
from mikoloji_parti10 import k, YOK, EKTO, SAP
from mikoloji_parti13 import RUS

SUIL = "Yenir; pişirmeden önce yapışkan şapka derisi soyulmalı, gözenek tabakası yaşlıda çıkarılmalıdır. Bazı kişilerde ishal ve deri tepkisi yapabilir."
TRI = "Yenir; Tricholoma'larda zehirli türler de vardır (T. pardinum, T. equestre), yalnızca kesin tanınırsa toplanmalıdır."
XER = "Yenir; çabuk bozulur, genç ve sağlam örnekler toplanmalıdır."


def ekle(kart):
    for sid, a, cap, hosts in [
        ("russula_risigallina", "(Batsch) Sacc.", "2–5 cm; dışbükey. Sarı-turuncu-pembe karışık; lameller sarı.", "Yapraklı ve karışık orman"),
        ("russula_romellii", "Maire", "6–12 cm; dışbükey. Mor-yeşil-şarap karışık; lameller sarı.", "Kayın"),
        ("russula_turci", "Bres.", "3–8 cm; dışbükey. Mor-şarap; sap tabanında iyodoform kokusu.", "İğne yapraklılar"),
        ("russula_velenovskyi", "Melzer & Zvára", "3–7 cm; dışbükey. Tuğla kırmızısı; lameller krem-sarı.", "Huş ve meşe"),
        ("russula_vesca", "Fr.", "5–10 cm; dışbükey. Pembe-kahve; şapka derisi kenardan geri çekilir (dişler görünür).", "Yapraklı orman"),
        ("russula_vinosa", "Lindblad", "5–10 cm; dışbükey. Şarap kırmızısı; et grileşir.", "Ladin; nemli yer"),
        ("russula_violeipes", "Quél.", "4–9 cm; dışbükey. Sarı-yeşil ya da mor; sapı mor tonlu.", "Yaprak döken orman"),
        ("russula_xerampelina", "(Schaeff.) Fr.", "5–12 cm; dışbükey. Şarap kırmızısı-mor-kahve; balık-yengeç kokusu, et kahveleşir.", "Çam ve ladin"),
    ]:
        k(kart, sid, a, cap, "Sapa bağlı; beyaz-krem ya da sarı, kırılgan.", "4–8 × 1–2,5 cm; beyaz, kırılgan.", YOK, YOK,
          "Beyaz, kırılgan; tat yumuşak.", "Spor izi krem – sarı.", EKTO, hosts, "Haziran–Ekim", RUS)
    k(kart, "sarcodon_imbricatus", "(L.) P. Karst.", "8–20 cm; dışbükey, ortası çukur. Kahve, iri kalkık kiremit gibi pullu.",
      "Dikenli spor yüzeyi; gri-kahve.", "3–6 × 2–4 cm; kısa, kalın.", YOK, YOK, "Beyaz-gri; acımsı.", "Spor izi kahve.", EKTO,
      "Çam ve ladin", "Eylül–Kasım", "Dikkatle yenir; acımsı tadı nedeniyle daha çok kurutulup baharat olarak kullanılır. Acı Sarcodon türleriyle karışabilir.")
    k(kart, "sarcomyxa_serotina", "(Pers.) P. Karst.", "4–10 cm; yelpaze. Zeytin-yeşil-kahve, yapışkan.", "Sapa bağlı; turuncu-sarı, sık.",
      "Kısa, yanal, sarı pullu.", YOK, YOK, "Beyaz, jelatinimsi tabakalı.", "Spor izi soluk sarı.", "Saprotrof (odun)",
      "Yaprak döken ağaç gövdeleri", "Ekim–Aralık", "Geç istiridye mantarı. Dikkatle yenir; acımsı olabilir, iyi pişirilmelidir.")
    for sid, a, cap, hosts in [
        ("sparassis_brevipes", "Krombh.", "20–40 cm; geniş, düz yapraklı lahana biçimli öbek. Krem-okr, bantlı.", "Meşe ve köknar dipleri"),
        ("sparassis_spathulata", "(Schwein.) Fr.", "15–30 cm; düz, kaşık biçimli yapraklardan oluşan öbek. Krem, bantlı.", "Meşe; Kuzey Amerika"),
    ]:
        k(kart, sid, a, cap, "Yok; spor tabakası yaprakların yüzeyinde.", "Kalın, kök gibi ortak taban.", YOK, YOK, "Beyaz, elastik; hoş koku.",
          "Spor izi beyaz-krem.", "Parazit ve saprotrof (kök)", hosts, "Temmuz–Ekim", "Karnabahar mantarı. Yenir; kıvrımlar arasındaki toprak iyi temizlenmelidir.")
    k(kart, "strobilomyces_strobilaceus", "(Scop.) Berk.", "5–12 cm; dışbükey. Gri-siyah, iri yünlü pullu (kozalak gibi).",
      "Gözenekli; beyaz-gri, sonra siyah; basınca kızarır.", "Gri-siyah, yünlü pullu.", "Pamuksu örtü kalıntısı.", YOK,
      "Beyaz, kesilince kızarıp siyahlaşır.", "Spor izi siyah.", EKTO, "Yapraklı ve karışık orman", "Temmuz–Ekim",
      "Yaşlı adam mantarı. Dikkatle yenir; lezzeti düşüktür, yalnızca gençler toplanmalıdır.")
    k(kart, "strobilurus_stephanocystis", "(Hora) Singer", "1–2 cm; dışbükey. Krem-gri kahve.", "Sapa bağlı; beyaz.",
      "3–6 × 0,1–0,2 cm; ince, sarımsı; tabanı kılcal köklerle kozalağa bağlı.", YOK, YOK, "İnce, beyaz.", "Spor izi beyaz.", SAP,
      "Gömülü çam kozalakları", "Mart–Mayıs", "Yenir; çok küçük ve az etlidir.")
    k(kart, "stropharia_rugosoannulata", "Farl. ex Murrill", "5–20 cm; dışbükey. Şarap kırmızısı-kahve, yaşlıda solar.",
      "Sapa bağlı; gri-mor, sonra koyu mor-kahve.", "8–15 × 1–3 cm; beyaz, tabanı şişkin.", "Kalın, alt yüzü dişli-kanatlı (çark gibi) halka.", YOK,
      "Beyaz, sıkı.", "Spor izi mor-siyah.", SAP, "Odun yongası, saman ve bahçe malçı", "Mayıs–Ekim",
      "Şarap renkli kral mantar. Yenir; kültürü yapılır. Bazı kişilerde mide rahatsızlığı yapabilir.")
    for sid, a, cap, stem, flesh, note in [
        ("suillellus_luridus", "(Schaeff.) Murrill", "6–15 cm; dışbükey. Zeytin-kahve, kadifemsi.", "Sarı-turuncu, kırmızı belirgin ağlı.",
         "Sarı, kesilince hızla mavi-siyaha döner; sap tabanı şarap kırmızısı.",
         "Dikkatle yenir; çiğken zehirlidir, iyi pişirilmelidir. Alkolle birlikte yenmesi önerilmez. Zehirli Rubroboletus satanas ile karıştırılmamalıdır."),
        ("suillellus_queletii", "(Schulzer) Vizzini, Simonini & Gelardi", "6–12 cm; dışbükey. Turuncu-kızıl kahve.", "Sarı, tabanı kızıl; ağ yok.",
         "Sarı, kesilince maviye döner; sap tabanı pancar kırmızısı.",
         "Dikkatle yenir; çiğken zehirlidir, iyi pişirilmelidir. Zehirli Rubroboletus türleriyle karıştırılmamalıdır."),
    ]:
        k(kart, sid, a, cap, "Gözenekli; turuncu-kırmızı, basınca anında maviye döner.", stem, YOK, YOK, flesh, "Spor izi zeytin-kahve.", EKTO,
          "Kireçli topraklarda yapraklı ağaç altı", "Haziran–Ekim", note)
    S = [
        ("suillus_acidus", "(Peck) Singer", "3–8 cm; dışbükey. Beyaz-sarımsı, çok yapışkan.", "Beyaz, noktacıklı.", "Jelatinimsi halka.", "Çam; Kuzey Amerika"),
        ("suillus_americanus", "(Peck) Snell", "3–8 cm; dışbükey. Sarı, kırmızı pullu, yapışkan.", "Sarı, kahve noktacıklı.", "Pamuksu halka izi.", "Beşyapraklı çam"),
        ("suillus_bellinii", "(Inzenga) Kuntze", "4–10 cm; dışbükey. Beyaz-krem, ortası kahve, yapışkan.", "Kısa, beyaz, kahve noktacıklı.", YOK, "Akdeniz çam ormanları; kumlu toprak"),
        ("suillus_bovinus", "(L.) Roussel", "3–10 cm; dışbükey. Pas-turuncu kahve, yapışkan.", "Şapka renginde, noktasız.", YOK, "Kumlu topraklı çam ormanları"),
        ("suillus_brevipes", "(Peck) Kuntze", "4–10 cm; dışbükey. Koyu kahve, yapışkan.", "Kısa, beyaz, noktasız.", YOK, "Çam"),
        ("suillus_caerulescens", "A.H. Sm. & Thiers", "5–12 cm; dışbükey. Kahve-sarı, yapışkan; sap tabanı kesilince maviye döner.", "Sarı.", "Lifli halka.", "Duglas köknarı; Kuzey Amerika'nın batısı"),
        ("suillus_cavipes", "(Opat.) A.H. Sm. & Thiers", "4–10 cm; dışbükey. Kızıl-kahve, kuru, keçeli.", "Şapka renginde, içi boş.", "Beyaz, lifli halka.", "Melez (Larix)"),
        ("suillus_collinitus", "(Fr.) Kuntze", "4–10 cm; dışbükey. Kahve, yapışkan.", "Sarı, kahve noktacıklı; tabanı pembe miselyumlu.", YOK, "Çam; kireçli toprak"),
        ("suillus_flavidus", "(Fr.) J. Presl", "2–6 cm; dışbükey, tümsekli. Sarı, yapışkan.", "Sarı.", "Jelatinimsi halka.", "Turbalıkta çam"),
        ("suillus_grevillei", "(Klotzsch) Singer", "4–12 cm; dışbükey. Altın sarısı-turuncu, yapışkan.", "Sarı, ağımsı.", "Beyaz-sarı, zarsı halka.", "Melez (Larix)"),
        ("suillus_hirtellus", "(Peck) Snell", "4–10 cm; dışbükey. Sarı, tüylü-pullu.", "Sarı, kahve noktacıklı.", YOK, "Çam; Kuzey Amerika'nın doğusu"),
        ("suillus_lakei", "(Murrill) A.H. Sm. & Thiers", "5–12 cm; dışbükey. Kırmızı-kahve pullu, sarı zemin.", "Sarı.", "Lifli halka.", "Duglas köknarı"),
        ("suillus_mediterraneensis", "(Jacquet. & J. Blum) Redeuilh", "4–10 cm; dışbükey. Sarı-kahve, yapışkan.", "Sarı, noktacıklı.", YOK, "Akdeniz çam (kızılçam, fıstıkçamı) ormanları"),
        ("suillus_placidus", "(Bonord.) Singer", "4–10 cm; dışbükey. Fildişi beyaz, sonra sarı, yapışkan.", "Beyaz, gri-mor noktacıklı.", YOK, "Beşyapraklı çam"),
        ("suillus_pseudobrevipes", "A.H. Sm. & Thiers", "4–10 cm; dışbükey. Sarı-kahve, yapışkan.", "Kısa, beyaz.", "İnce, lifli halka.", "Çam"),
        ("suillus_punctipes", "(Peck) Singer", "4–10 cm; dışbükey. Sarı-kahve, tüylü; meyve kokusu.", "Sarı, kahve noktacıklı.", YOK, "Çam; Kuzey Amerika'nın doğusu"),
        ("suillus_pungens", "Thiers & A.H. Sm.", "5–12 cm; dışbükey. Beyaz-zeytin-kahve karışık, yapışkan.", "Beyaz-sarı, noktacıklı.", YOK, "Çam; Kuzey Amerika'nın batısı"),
        ("suillus_spraguei", "(Berk. & M.A. Curtis) Kuntze", "4–12 cm; dışbükey. Kırmızı keçeli pullu, sarı zemin.", "Sarı, aşağısı kızıl.", "Beyaz, lifli halka.", "Beşyapraklı çam"),
        ("suillus_tomentosus", "Singer", "5–12 cm; dışbükey. Sarı-turuncu, keçeli-pullu.", "Sarı, kahve noktacıklı.", YOK, "Çam"),
        ("suillus_tridentinus", "(Bres.) Singer", "4–10 cm; dışbükey. Turuncu-kızıl, pullu.", "Turuncu, ağlı.", "Beyaz, zarsı halka.", "Melez; kireçli toprak"),
        ("suillus_variegatus", "(Sw.) Richon & Roze", "5–12 cm; dışbükey. Sarı-okr, ince keçeli-pulcuklu.", "Sarı-kahve.", YOK, "Çam; asidik toprak"),
    ]
    for sid, a, cap, stem, ring, hosts in S:
        flesh = "Sarı, kesilince hafif maviye döner." if sid in ("suillus_variegatus", "suillus_caerulescens", "suillus_tomentosus") else "Sarımsı-beyaz."
        k(kart, sid, a, cap, "Gözenekli; sarı-zeytin, sapa yapışık.", stem, ring, YOK, flesh, "Spor izi kahve-zeytin.", EKTO, hosts, "Ağustos–Kasım", SUIL)
    T = [
        ("tricholoma_argyraceum", "(Bull.) Gillet", "3–7 cm; dışbükey. Gümüşi gri, ince pullu.", "Beyaz; un kokusu.", "Yaprak döken ve karışık orman"),
        ("tricholoma_atrosquamosum", "Sacc.", "4–8 cm; dışbükey. Gri, siyah pullu.", "Beyaz; biber kokusu.", "Yapraklı ve iğne yapraklı orman; kireçli toprak"),
        ("tricholoma_caligatum", "(Viv.) Ricken", "6–15 cm; dışbükey. Kahve pullu, krem zemin; sapı çizme gibi kahve kınlı.", "Beyaz, sıkı; baharatlı-acı koku.", "Akdeniz çam ormanları"),
        ("tricholoma_cingulatum", "(Almfelt ex Fr.) Jacobashch", "3–6 cm; dışbükey. Gri, keçeli.", "Beyaz; un kokusu. Sapında belirgin pamuksu halka.", "Söğüt"),
        ("tricholoma_columbetta", "(Fr.) P. Kumm.", "5–10 cm; dışbükey. Saf beyaz, ipeksi; bazen mavi-yeşil lekeli.", "Beyaz.", "Asidik topraklı yapraklı orman"),
        ("tricholoma_imbricatum", "(Fr.) P. Kumm.", "5–12 cm; dışbükey. Kahve, kiremit gibi lifli pullu.", "Beyaz; acımsı.", "Çam"),
        ("tricholoma_matsutake", "(S. Ito & S. Imai) Singer", "8–20 cm; dışbükey, etli. Kahve lifli pullu, krem zemin; sapı kınlı.", "Beyaz, sıkı; güçlü baharat-tarçın kokusu.", "Çam; kumlu toprak"),
        ("tricholoma_populinum", "J.E. Lange", "5–12 cm; dışbükey. Pembe-kahve, yapışkan.", "Beyaz; un kokusu.", "Kavak"),
        ("tricholoma_scalpturatum", "(Fr.) Quél.", "3–7 cm; dışbükey. Gri-kahve, ince pullu; yaşlıda sararır.", "Beyaz; un kokusu.", "Park, kavak ve çam"),
        ("tricholoma_squarrulosum", "Bres.", "4–8 cm; dışbükey. Gri-siyah pullu; sapı siyah pullu.", "Beyaz; un kokusu.", "Kireçli yaprak döken orman"),
    ]
    for sid, a, cap, flesh, hosts in T:
        extra = " Matsutake. Japonya'da çok değerlidir; Türkiye'de toplanıp ihraç edilen akrabası T. anatolicum'dur." if sid == "tricholoma_matsutake" else ""
        ring = "Pamuksu halka ya da kın." if sid in ("tricholoma_caligatum", "tricholoma_cingulatum", "tricholoma_matsutake") else YOK
        k(kart, sid, a, cap, "Sapa girintili; beyaz-krem.", "4–10 × 1–2 cm; beyazımsı, lifli.", ring, YOK, flesh, "Spor izi beyaz.", EKTO, hosts,
          "Eylül–Kasım", TRI + extra)
    k(kart, "tricholomella_constricta", "(Fr.) Zerova ex Kalamees", "4–8 cm; dışbükey. Beyaz-krem, ipeksi.", "Sapa girintili; beyaz.",
      "3–6 × 1–2 cm; beyaz, tabanı şişkin.", "Sapı daraltan beyaz pamuksu halka.", YOK, "Beyaz; un kokusu.", "Spor izi beyaz.", SAP,
      "Gübreli çayır, bahçe", "Eylül–Kasım", "Dikkatle yenir; muskarinli beyaz Clitocybe ve ölümcül beyaz Amanita türleriyle karıştırılmamalıdır.")
    for sid, a, cap, flesh, phen, note in [
        ("tuber_aestivum", "Vittad.", "3–10 cm; yumru. Siyah, piramit biçimli iri siğilli.", "Gençken beyaz, sonra fındık kahvesi, beyaz damarlı; fındık kokusu.",
         "Mayıs–Kasım", "Yaz trüfü (Burgonya trüfü). Değerli yenir türdür; Türkiye'de de bulunur."),
        ("tuber_melanosporum", "Vittad.", "3–10 cm; yumru. Siyah, küçük piramit siğilli.", "Mor-siyah, ince beyaz damarlı; güçlü koku.",
         "Kasım–Mart", "Périgord siyah trüfü. En değerli yenir mantarlardandır; kültürü yapılır."),
    ]:
        k(kart, sid, a, cap, "Yok; spor tabakası iç dokuda.", "Yok.", YOK, YOK, flesh, "Askosporlar kahve, süslü.", EKTO,
          "Meşe, fındık ve çam kökleri; kireçli toprak, toprak altında", phen, note)
    k(kart, "volvariella_bombycina", "(Schaeff.) Singer", "5–20 cm; yumurta, sonra çan-dışbükey. Beyaz-krem, ipeksi tüylü.", "Serbest; beyaz, sonra pembe.",
      "6–15 × 1–2 cm; beyaz.", YOK, "İri, zarsı, kahve-sarı torba biçimli volva.", "Beyaz.", "Spor izi pembe.", "Saprotrof (odun)",
      "Yaşlı yapraklı ağaçların yaralı gövdeleri", "Haziran–Eylül",
      "İpek kın mantarı. Yenir; ağaç üzerinde çıkması ve pembe spor izi ile ölümcül Amanita'lardan ayrılır.")
    k(kart, "volvariella_volvacea", "(Bull.) Singer", "5–12 cm; yumurta, sonra dışbükey. Gri-kahve, ortası koyu, ince lifli.", "Serbest; beyaz, sonra pembe.",
      "4–10 × 0,5–1,5 cm; beyaz.", YOK, "Kahve-gri, torba biçimli volva.", "Beyaz.", "Spor izi pembe.", SAP,
      "Saman ve pirinç sapı; tropik kültür türü", "Sıcak mevsim (kültür)",
      "Saman mantarı. Yenir; Asya'da yaygın kültürü yapılır. Yabanda toplanırken volvalı ölümcül Amanita türleriyle karıştırılmamalıdır (spor izi beyaz değil pembe olmalıdır).")
    k(kart, "xanthoconium_affine", "(Peck) Singer", "4–10 cm; dışbükey. Kahve, kuru, kadifemsi.", "Gözenekli; beyaz, sonra sarı-kahve; renk değiştirmez.",
      "Beyaz-kahve, düz.", YOK, YOK, "Beyaz, renk değiştirmez.", "Spor izi sarı-kahve.", EKTO, "Meşe ve kayın; Kuzey Amerika'nın doğusu",
      "Yaz–sonbahar", "Yenir.")
    for sid, a, cap, hosts in [
        ("xerocomellus_chrysenteron", "(Bull.) Šutara", "3–8 cm; dışbükey. Zeytin-kahve, kadifemsi, çatlaklardan kırmızı et görünür.", "Yapraklı ve iğne yapraklı orman"),
        ("xerocomellus_cisalpinus", "(Simonini, H. Ladurner & Peintner) Klofac", "3–7 cm; dışbükey. Kahve, çatlar; sap tabanı kesilince maviye döner.", "Yapraklı ve karışık orman"),
        ("xerocomellus_porosporus", "(Imler ex Watling) Šutara", "3–7 cm; dışbükey. Gri-zeytin, çatlaklar beyaz-sarı.", "Yaprak döken orman, park"),
        ("xerocomellus_pruinatus", "(Fr. & Hök) Šutara", "4–9 cm; dışbükey. Koyu bordo-kahve, pudralı.", "Kayın ve meşe"),
        ("xerocomus_ferrugineus", "(Schaeff.) Alessio", "4–10 cm; dışbükey. Zeytin-kahve, kadifemsi.", "İğne yapraklı orman"),
        ("xerocomus_subtomentosus", "(L.) Quél.", "4–10 cm; dışbükey. Zeytin-kahve, kadifemsi.", "Yapraklı ve iğne yapraklı orman"),
    ]:
        k(kart, sid, a, cap, "Gözenekli; sarı, iri köşeli, basınca hafif maviye döner.", "Sarı-kırmızımsı, ince, lifli.", YOK, YOK,
          "Sarımsı, kesilince hafif maviye döner ya da değişmez.", "Spor izi zeytin-kahve.", EKTO, hosts, "Temmuz–Ekim", XER)
    k(kart, "xerula_pudens", "(Pers.) Singer", "3–8 cm; dışbükey. Gri-kahve, kadifemsi-tüylü.", "Sapa bağlı; beyaz, seyrek.",
      "8–15 × 0,5–1 cm; kahve tüylü, toprağa kök gibi uzanır.", YOK, YOK, "Beyaz.", "Spor izi beyaz.", SAP, "Yapraklı orman (köklere bağlı)",
      "Haziran–Ekim", "Yenir; az etlidir, yalnızca şapka kullanılır.")
