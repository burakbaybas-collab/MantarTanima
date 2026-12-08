"""Mikolojik kartlar, 16. parti (37 tür): mumsu lamelli çayır mantarları (Hygrocybe, Gliophorus, Cuphophyllus vb.) ve Hygrophorus.
Kaynak: Læssøe vd. 2025, Keys to the fungi of temperate Europe – hygrocyboids anahtarı (ölçüler oradan). TASLAK."""
from mikoloji_parti10 import k, YOK, EKTO

CAY = "Çayır mantarı (bitki kökleriyle ilişkili, biyotrof)"
NOT = "Yenmez sayılır. Eski, gübrelenmemiş çayırların değerli göstergesidir; birçok ülkede nadir ve koruma altındadır."
HNOT = "Yenmez sayılır; az bilinir ya da kokusu hoş değildir."


def ekle(kart):
    H = [
        # id, yazar, şapka, lamel, sap, et, sporlar, yer
        ("hygrocybe_punicea", "(Fr.) P. Kumm.", "30–150 mm; çan-dışbükey, kan kırmızısı, yağlı.", "Sapa dar bağlı; sarı-turuncu, kalın, seyrek.",
         "Belirgin boyuna lifli; sarı-kırmızı, tabanı beyaz.", "Sarımsı.", "(7–) 8,5–10 (–11) × (4–) 4,5–5,5 (–7) µm; çoğu boğumlu.", "Gübrelenmemiş çayırlar"),
        ("hygrocybe_coccinea", "(Schaeff.) P. Kumm.", "10–60 mm; kırmızı – karmin, koyu gölgesiz, hafif yapışkan.", "Sapa bağlı; turuncu-kırmızı, sarı kenarlı.",
         "Kırmızı, düz.", "Kırmızımsı.", "(6,5–) 7,5–10 (–13) × (4–) 4,5–5,5 (–7) µm; çoğu boğumsuz.", "Gübrelenmemiş çayırlar, nadiren çalılık ve orman"),
        ("hygrocybe_phaeococcinea", "(Arnolds) Bon", "3–30 mm; karmin, en azından ortası koyu gölgeli, kuru.", "Sapa bağlı; kırmızı-turuncu.",
         "Kırmızı.", "Kırmızımsı.", "(6–) 7,5–10 (–12,5) × (4–) 4,5–5,5 (–7,5) µm; biçimi çok değişken.", "Gübrelenmemiş çayır, bataklık kenarı, kurumuş göl tabanı"),
        ("hygrocybe_acutoconica", "(Clem.) Singer", "10–70 mm; sivri konik, sarı – turuncu, yağlı.", "Sapa dar bağlı ya da serbest; sarı.",
         "Sarı, boyuna lifli.", "Sarımsı.", "(8–) 10–12,5 (–15) × 4,5–6,5 (–8) µm; dar elips – silindir.", "Kireçli, gübrelenmemiş çayırlar"),
        ("hygrocybe_ceracea", "(Sowerby) P. Kumm.", "5–30 mm; yağlı-yapışkan, sarı, kenarı çizgili.", "Sapa inen; soluk sarı.",
         "Sarı, ince.", "Sarı; kokusuz.", "(5,5–) 6–8 (–10) × 3–4 (–5,5) µm; çoğu boğumlu.", "Gübrelenmemiş çayır, çalılık, eski çimenlik"),
        ("hygrocybe_chlorophana", "(Fr.) Wünsche", "20–70 mm; düz, limon sarısı, yapışkan.", "Sapa dar bağlı; soluk sarı.",
         "Sarı, çoğu zaman yağlı ya da ıslak.", "Sarı.", "7–9 (–10,5) × 4–5,5 (–6,5) µm; boğumsuz.", "Gübrelenmemiş çayır ve çalılık"),
        ("hygrocybe_miniata", "(Fr.) P. Kumm.", "6–50 mm; kırmızı, ince pullu.", "Sapa bağlı; turuncu-kırmızı.", "Kırmızı, düz.", "Kırmızımsı.",
         "(6–) 7–9 (–10) × (4–) 4,5–5,5 (–6,5) µm; bir kısmı armut ya da yuvarlak üçgen biçimli.", "Asidik çayırlar, çoğu zaman Hieracium pilosella ile"),
        ("hygrocybe_reidii", "Kühner", "10–50 mm; turuncu – kırmızı-turuncu.", "Geniş bağlı ya da hafif inen; turuncu-sarı.", "Turuncu.",
         "Bal kokusu (özellikle kururken); çoğu zaman öbek hâlinde.", "(6–) 6,5–8,5 (–10) × 4–5 (–7,5) µm.", "Gübrelenmemiş çayırlar, nadiren orman"),
        ("hygrocybe_aurantiosplendens", "R. Haller Aar.", "20–50 mm; turuncu, yapışkan, belirgin higrofan.", "Sapa bağlı; turuncu-sarı.",
         "İnce boyuna lifli, tepesi beyaz pudralı.", "Kokusuz.", "(6,5–) 7,5–9 (–11) × 4–5 (–6) µm; çoğu boğumlu.", "Gübrelenmemiş çayır ve çalılık; nadir"),
        ("hygrocybe_citrinovirens", "(J.E. Lange) Jul. Schäff.", "25–90 mm; sivri konik, sarı, yeşilimsi ya da turuncu tonlu.", "Sapa dar bağlı; sarı.",
         "Düz, sarı.", "Sarı.", "9–12 × 5–7 µm; nadiren boğumlu.", "Kireçli, gübrelenmemiş çayırlar; nadir"),
        ("hygrocybe_coccineocrenata", "(P.D. Orton) M.M. Moser", "6–20 mm; turuncu-kırmızı, yalnızca ortasında siyahımsı pullar.", "Sapa inen; turuncu.",
         "Kırmızı.", "İnce.", "(8–) 9,5–11,5 (–13) × (5–) 5,5–6,5 (–8) µm; boğumsuz.", "Nemli yerler, çoğunlukla Sphagnum yosunu arasında"),
        ("hygrocybe_conicoides", "(P.D. Orton) P.D. Orton & Watling", "25–50 mm; konik, gençken kırmızımsı; ellenince kararır.", "Tabana doğru turuncu-kırmızımsı.",
         "Sarı-turuncu, kararır.", "Kararır.", "Ortalama 10–12,5 × 5–6 µm.", "Kumullar (beyaz ve gri kumul); açık kıyılar"),
        ("hygrocybe_glutinipes", "(J.E. Lange) R. Haller Aar.", "5–30 mm; turuncu – sarı, yapışkan.", "Turuncu – sarı.", "Turuncu-sarı, yapışkan.", "İnce.",
         "7–8,5 (–10) × 4–5 µm.", "Gübrelenmemiş eski çimenlik, çayır ve çalılık"),
        ("hygrocybe_helobia", "(Arnolds) Bon", "8–20 mm; parlak kırmızı, dik sivri pullu.", "Sapa bağlı; turuncu-kırmızı.", "Kırmızı.", "Hafif sarımsak kokusu.",
         "8–10 × 5–6 (–7) µm; boğumsuz.", "Gübrelenmemiş, çoğu zaman nemli çayırlar; mevsim başında"),
        ("hygrocybe_mucronella", "(Fr.) P. Karst.", "4–35 mm; kırmızı-turuncu.", "Sapa bağlı; turuncu.", "Turuncu-kırmızı.", "Acı tat.",
         "6,5–9 × (4–) 4,5–6 µm; çoğu üçgenimsi.", "Çalılık ve gübrelenmemiş çayırlar"),
        ("hygrocybe_quieta", "(Kühner) Singer", "10–80 mm; turuncu, kuru ya da gençken yapışkan, hafif higrofan.", "Sapa bağlı; turuncu-sarı.", "Düz, turuncu.",
         "Lactarius quietus ya da yaprak böceği kokusu.", "(7–) 7,5–9 (–11) × 4–5 (–6) µm; çoğu boğumlu.", "Gübrelenmemiş çayır, çalılık ve orman"),
        ("hygrocybe_spadicea", "(Scop.) P. Karst.", "25–80 mm; konik, koyu hurma kahvesi, lifli.", "Neredeyse serbest; limon sarısı.", "Sarı, lifli.", "Sarı.",
         "9–12 × 5–7 µm.", "Gübrelenmemiş, çoğunlukla kireçli çayırlar; düzensiz çıkar"),
        ("hygrocybe_turunda", "(Fr.) P. Karst.", "8–30 mm; sarı – turuncu, siyahımsı pullu.", "Sapa inen; sarı.", "Sarı-turuncu.", "İnce.",
         "(8–) 9,5–11,5 (–12,5) × (4,5–) 5,5–7 (–8) µm.", "Kurak, asidik, gübrelenmemiş çayırlar; nadir"),
        ("hygrocybe_lepida", "Arnolds", "3–30 mm; turuncu, pullar şapka renginde (kuruyunca sarımsı).", "Sapa inen; turuncu.", "Turuncu.", "İnce.",
         "(7,5–) 9–10,5 (–11,5) × (5–) 5,5–7 (–9) µm.", "Bataklık ve nemli çayırlar"),
        ("gliophorus_psittacinus", "(Schaeff.) Herink", "10–35 mm; çok yapışkan, yeşil – sarı ya da leylak tonlu (papağan mantarı).", "Yeşilimsi-sarı.",
         "Yapışkan, tepesi yeşil.", "İnce.", "7–9,5 × 5–6 µm.", "Gübrelenmemiş çayır ve çalılık"),
        ("gliophorus_irrigatus", "(Pers.) A.M. Ainsw. & P.M. Kirk", "10–50 mm; kül grisi – kahve, çok yapışkan.", "Beyazımsı.", "Gri, yapışkan.", "İnce.",
         "(5–) 6,5–8 (–9) × (3,5–) 4,5–5 (–6) µm.", "Gübrelenmemiş çayırlar"),
        ("gliophorus_laetus", "(Pers.) Herink", "10–50 mm; kahve-turuncu ya da soluk kızıl kahve, bazen yeşil ve mavi tonlu; çok yapışkan.", "Sapa inen; pembemsi.",
         "Yapışkan.", "Yanık lastik kokusu.", "(5–) 6–7 (–8,5) × (3,5–) 4–4,5 (–5) µm.", "Asidik çayır ve fundalık"),
        ("gliophorus_reginae", "", "15–55 mm; mavimsi kırmızı – grimsi şarap kırmızısı, yapışkan.", "Grimsi.", "Soluk.", "İnce.",
         "6–8,5 (–9) × 4–5,5 (–6) µm.", "Gübrelenmemiş çayırlar; nadir"),
        ("gloioxanthomyces_vitellinus", "(Fr.) Lodge, Vizzini, Ercole & Boertm.", "3–20 mm; sarı, yapışkan.", "Sarı.", "Sarı.", "Belirgin koku yok.",
         "6,5–8 (–9) × 5–7,5 µm.", "Kurak – nemli gübrelenmemiş çayır, ardıç arası, söğüt bataklıkları"),
        ("porpolomopsis_calyptriformis", "(Berk.) Bresinsky", "25–100 mm; sivri konik, gül pembesi, yağlı; iri, etli ve çok kırılgan.", "Pembe.",
         "Beyaz, kırılgan.", "Beyazımsı.", "6–9 × 4–7 µm; boğumsuz.", "Kireçli ya da killi gübrelenmemiş çayır, mezarlık, eski çimenlik"),
        ("cuphophyllus_russocoriaceus", "(Berk. & T.K. Mill.) Bon", "Küçük; krem-beyaz.", "Sapa inen, kalın, seyrek.", "Beyaz.",
         "Güçlü süet deri ya da sedir ağacı kokusu.", "(6–) 7,5–9 (–10) × 4,5–5,5 (–6) µm.", "Gübrelenmemiş çayır, otlu yol kenarı"),
        ("cuphophyllus_colemannianus", "(A. Bloxam) Bon", "7–50 mm; turuncu-kahve – kızıl kahve.", "Sapa inen; pembemsi bej.", "Soluk.", "İnce.",
         "(6–) 7,5–9 (–10) × (4–) 5–6 (–7) µm.", "Kireçli, gübrelenmemiş çayırlar"),
        ("cuphophyllus_lacmus", "(Schumach.) Bon", "25–60 mm; gri-leylak – gri-kahve.", "Sapa inen; grimsi.", "Beyaz, düz.", "Tadı bazen ekşi ve hoş değil.",
         "(6–) 7–8 (–8,5) × (4–) 4,5–6 (–6,5) µm.", "Gübrelenmemiş çayırlar"),
        ("cuphophyllus_flavipes", "(Britzelm.) Bon", "10–40 mm; gri-kahve.", "Sapa inen; grimsi.", "Gümüşi gri, boyuna lifli; tabanı sarı.", "Tat belirsiz.",
         "Ortalama 7,1 × 5,6 µm.", "Gübrelenmemiş çayırlar"),
        ("cuphophyllus_fornicatus", "(Fr.) Lodge, Padamsee & Vizzini", "20–80 mm; beyazımsı – kül grisi.", "Beyaz.", "Beyaz; tabanda ellenince hafif kayısı turuncusu.",
         "Beyaz.", "(6–) 7–8,5 (–9,5) × (4–) 4,5–5,5 (–6) µm.", "Kireçli, gübrelenmemiş çayırlar"),
        ("neohygrocybe_nitrata", "(Pers.) Kovalenko", "20–70 mm; gri-kahve, yaşlıda ince pullu.", "Gri.", "Gri.", "Güçlü nitrik asit (klor) kokusu; et nadiren kızıl kahveleşir.",
         "(7–) 8–9 (–10) × (4–) 4,5–5,5 (–6) µm.", "Gübrelenmemiş çayırlar"),
        ("neohygrocybe_ovina", "(Bull.) Kovalenko", "20–90 mm; gri, kahve – siyahımsı; ellenince bütün kısımları kızarır.", "Gri-kahve.", "Gri.",
         "Hoş olmayan ya da hafif nitrik koku.", "(7–) 7,5–9 (–11) × 5–6 (–7) µm.", "Tür çeşitliliği yüksek gübrelenmemiş çayırlar; nadir"),
        ("camarophyllopsis_schulzeri", "(Bres.) Herink", "5–50 mm; tarçın – koyu sarı-kahve, çoğu zaman ince pullu.", "Gri-kahve, seyrek.", "Kahverengimsi.",
         "Kokusu belirsiz.", "4–5 × 3,5–5 µm.", "Gübrelenmemiş çayır ya da çalılık"),
    ]
    for sid, a, cap, gills, stem, flesh, spores, hosts in H:
        k(kart, sid, a, cap, gills, stem, YOK, YOK, flesh, "Spor izi beyaz. Sporlar " + spores, CAY, hosts, "Ağustos–Kasım", NOT)
    Y = [
        ("hygrophorus_cossus", "(Sowerby) Fr.", "20–80 mm; beyaz – krem, yapışkan.", "Sap 5–15 mm kalın; beyaz.", "Güçlü, hoş olmayan (keçi güvesi) kokusu.",
         "5,5–7 (–9) × 3–4,5 µm.", "Meşe"),
        ("hygrophorus_purpurascens", "(Alb. & Schwein.) Fr.", "60–120 (–150) mm; şarap kırmızısı lifli.", "Sap 10–25 mm; ipliksi örtüden halka izi.", "Tat yumuşak, koku belirsiz.",
         "7,5–9,5 × 4,5–7 µm.", "Ladin, büyük ihtimalle çam; nadir"),
        ("hygrophorus_lucorum", "Kalchbr.", "15–60 mm; sarı, yapışkan.", "Sap 4–10 mm; yapışkan.", "Koku ve tat belirsiz.", "7–10 × 4–6 µm.",
         "Melez (Larix); yüksek kesimler"),
        ("hygrophorus_glutinifer", "", "30–80 mm; koyu kahve, kenara doğru açılır.", "Sap 6–15 mm; aşağıda yapışkan kuşaklar.", "Beyaz.", "9–12 × 5–7 µm.",
         "Meşe; nadir"),
        ("hygrophorus_agathosmoides", "", "20–60 mm; soluk kül grisi – gri-kahve.", "Sap 3–10 mm.", "Acıbadem benzeri koku (H. agathosmus grubu).",
         "(7–) 8,8–9,5 (–11,5) × (4–) 5–5,5 (–6,5) µm.", "İğne yapraklılar; nadir"),
    ]
    for sid, a, cap, stem, flesh, spores, hosts in Y:
        k(kart, sid, a, cap, "Sapa bağlı ya da inen; beyaz-krem, kalın, mumsu.", stem, YOK, YOK, flesh, "Spor izi beyaz. Sporlar " + spores, EKTO, hosts,
          "Eylül–Kasım", HNOT)
