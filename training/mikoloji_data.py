"""Mikolojik ayrıntı kartları (app/src/main/assets/mikoloji.tsv) için kaynak veri.

Çalıştırınca mikoloji.tsv yazılır. Uzman kontrolünden geçmesi gereken TASLAK veridir.
Ölçüler (şapka çapı, spor boyu) genel Avrupa literatüründeki aralıklardır.
"turkiye" sütunu elle yazılmaz: tr_adlari_kitap.tsv (Sesli vd. 2020) ve mly_turkiye.tsv'den üretilir.

Sütunlar: id, author, cap, gills, stem, ring, volva, flesh, spores, reactions,
          lifestyle, hosts, phenology, turkiye, toxins, tox_note, status
"""
import csv
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COLS = ["author", "genel", "cap", "gills", "stem", "ring", "volva", "flesh", "spores", "reactions",
        "lifestyle", "hosts", "phenology", "toxins", "tox_note"]

AMATOKSIN = "Amatoksinler (α-, β-amanitin)"
MUSKARIN = "Muskarin"
GIROMITRIN = "Giromitrin (vücutta monometilhidrazine dönüşür)"
ORELLANIN = "Orellanin"
IBOTENIK = "İbotenik asit ve muskimol"
PISIRME = "Pişirme, kurutma ve dondurma zehri yok etmez."
YOK = "Yok"

K = {}


def kart(sid, **kw):
    assert sid not in K, sid
    assert set(kw) <= set(COLS) | {"_durum"}, set(kw) - set(COLS)
    K[sid] = kw


# ---------------- ÖLÜMCÜL (16) ----------------
kart("amanita_phalloides", author="(Vaill. ex Fr.) Link",
     cap="5–15 cm; önce yarımküre, sonra dışbükey-düz. Zeytin yeşili, sarımsı yeşil, bronz; nadiren beyazımsı. Işınsal koyu lifli, ipeksi; kenar çizgisiz, çoğunlukla velum kalıntısı yok.",
     gills="Serbest, sık, beyaz; yaşlıda hafif krem-yeşilimsi.",
     stem="8–15 × 1–2 cm; beyaz, üzerinde soluk yeşilimsi zikzak desen; tabanı soğan gibi şişkin.",
     ring="Üstte, sarkık, zarsı, beyaz-yeşilimsi; düşebilir.",
     volva="Beyaz, zarsı, torba biçimli, serbest kenarlı. Toprağa gömülü olabilir: mantarı kazıyarak çıkarın.",
     flesh="Beyaz, şapka derisi altında yeşilimsi; renk değiştirmez.",
     spores="Spor izi beyaz. Sporlar 8–11 × 7–9 µm; yuvarlağımsı–geniş elipsoit, düz, renksiz.",
     reactions="Sporlar Melzer'de amiloit (mavi-siyah).",
     lifestyle="Ektomikorizal", hosts="Meşe, kestane, kayın, gürgen; nadiren iğne yapraklılar",
     phenology="Temmuz–Kasım (en çok Eylül–Ekim)",
     toxins=AMATOKSIN + ", fallotoksinler",
     tox_note="Tek bir şapka bir yetişkini öldürebilir. " + PISIRME)

kart("amanita_verna", author="(Bull.) Lam.",
     cap="4–10 cm; yarımküre, sonra düz. Saf beyaz, ortası bazen krem; düz, ipeksi, kenar çizgisiz.",
     gills="Serbest, sık, beyaz.",
     stem="6–12 × 1–1,5 cm; beyaz, düz ya da hafif lifli; tabanı soğanımsı.",
     ring="Üstte, zarsı, beyaz, sarkık.",
     volva="Beyaz, zarsı, torba biçimli; gömülü olabilir.",
     flesh="Beyaz, renk değiştirmez.",
     spores="Spor izi beyaz. Sporlar 8–11 × 7–9 µm; yuvarlağımsı, düz.",
     reactions="Sporlar amiloit. Şapka KOH ile sararmaz (A. virosa'dan farkı).",
     lifestyle="Ektomikorizal", hosts="Meşe (özellikle Akdeniz meşelikleri), kestane",
     phenology="İlkbahar: Nisan–Haziran",
     toxins=AMATOKSIN,
     tox_note="Bahar aylarında çayır mantarı ya da beyaz Agaricus sanılarak toplanır. " + PISIRME)

kart("amanita_virosa", author="(Fr.) Bertill.",
     cap="5–12 cm; konik-çan biçimli, çoğu zaman bir yana çarpık. Saf beyaz, ipeksi parlak.",
     gills="Serbest, sık, beyaz.",
     stem="9–15 × 1–1,5 cm; beyaz, belirgin pamuksu-püsküllü; tabanı soğanımsı.",
     ring="Zarsı, beyaz, kırılgan; çoğu zaman yırtık ya da düşmüş.",
     volva="Beyaz, zarsı, torba biçimli.",
     flesh="Beyaz, renk değiştirmez; yaşlıda tatsız, hoş olmayan koku.",
     spores="Spor izi beyaz. Sporlar 8–11 × 7–9 µm; küremsi, düz.",
     reactions="Sporlar amiloit. Şapka derisi KOH ile hemen parlak sarı olur.",
     lifestyle="Ektomikorizal", hosts="Ladin, çam, huş; asidik, nemli topraklar",
     phenology="Temmuz–Ekim",
     toxins=AMATOKSIN,
     tox_note=PISIRME)

kart("lepiota_brunneoincarnata", author="Chodat & C. Martín",
     cap="2–5 cm; dışbükey, sonra düz. Krem zemin üzerinde halka halka dizilmiş pembemsi-şarap kahvesi pullar; ortası koyu ve düz.",
     gills="Serbest, sık, beyaz-krem.",
     stem="2–5 × 0,4–1 cm; üst kısım beyaz, halka bölgesinin altı şarap kahvesi pul kuşaklı.",
     ring="Belirsiz halka bölgesi; zarsı halka yok.", volva=YOK,
     flesh="Beyaz, sap tabanında pembemsi; hafif meyvemsi koku.",
     spores="Spor izi beyaz. Sporlar 7–9,5 × 4–5 µm; elipsoit, düz.",
     reactions="Sporlar dekstrinoit (Melzer'de kızıl kahve).",
     lifestyle="Saprotrof (çürükçül)", hosts="Park, bahçe, çimenlik, orman kenarı; besince zengin toprak",
     phenology="Eylül–Kasım; ılık bölgelerde ilkbaharda da",
     toxins=AMATOKSIN,
     tox_note="Küçük boyu nedeniyle hafife alınır; ölümcül zehirlenmeler bildirilmiştir. " + PISIRME)

kart("galerina_marginata", author="(Batsch) Kühner",
     cap="1,5–5 cm; dışbükey, sonra düz-tümsekli. Bal-okr kahve, nem çekici (kuruyunca açılır); nemliyken kenarı çizgili.",
     gills="Sapa bağlı, okr sarı, sonra pas kahvesi.",
     stem="2–7 × 0,3–0,8 cm; halkanın üstü açık renk, altı kahverengi zemin üzerinde gümüşi lifli.",
     ring="Küçük, zarsı, spordan pas renkli; düşebilir.", volva=YOK,
     flesh="İnce, kahverengimsi; un kokusu hafif.",
     spores="Spor izi pas kahvesi. Sporlar 8–11 × 5–6,5 µm; badem biçimli, siğilli.",
     reactions="—",
     lifestyle="Saprotrof, odun çürükçülü", hosts="Çürüyen iğne yapraklı ve yapraklı ağaç kütükleri, dalları",
     phenology="Eylül–Kasım; ılık kışlarda da",
     toxins=AMATOKSIN,
     tox_note="Aynı kütüklerde öbek halinde çıkan yenir Kuehneromyces mutabilis ile karıştırılır. " + PISIRME)

kart("gyromitra_esculenta", author="(Pers.) Fr.",
     cap="3–10 cm; beyin gibi kıvrımlı, düzensiz; kızıl kahve – koyu kahve. İçi oyuk odacıklı.",
     gills="Lamel yok; sporlar şapka yüzeyindeki askuslarda oluşur.",
     stem="2–6 × 1,5–3 cm; beyazımsı, düzensiz oluklu, içi odacıklı.",
     ring=YOK, volva=YOK,
     flesh="İnce, kırılgan, mumsu.",
     spores="Sporlar 18–24 × 9–12 µm; elipsoit, düz, iki yağ damlalı; askus başına 8 spor.",
     reactions="—",
     lifestyle="Saprotrof (kısmen mikorizal olabilir)", hosts="Çam ormanları, kumlu toprak, kesim alanları",
     phenology="Mart–Mayıs",
     toxins=GIROMITRIN,
     tox_note="Kuzu göbeği (Morchella) ile karıştırılır; Morchella'nın şapkası petek gibi çukurlu ve içi tek boşluktur. Kaynatma buharı da zehirlidir.")

kart("cortinarius_orellanus", author="Fr.",
     cap="3–8 cm; dışbükey-tümsekli. Turuncu-tilki kızılı, ince lifli-pulcuklu, kuru.",
     gills="Sapa bağlı, seyrek, kalın; turuncu, sonra pas kahvesi.",
     stem="3–8 × 0,5–1,5 cm; sarımsı-turuncu, kızıl lifli; soğansız.",
     ring="Yok; gençken sarımsı örümcek ağı (kortina), iz bırakır.", volva=YOK,
     flesh="Sarımsı; hafif turp kokusu.",
     spores="Spor izi pas kahvesi. Sporlar 9–12 × 5,5–7 µm; elipsoit-badem, siğilli.",
     reactions="Et UV ışıkta mavimsi parlar (orellanin içeren türlerde görülür).",
     lifestyle="Ektomikorizal", hosts="Meşe, kestane, kayın; asidik toprak",
     phenology="Ağustos–Ekim",
     toxins=ORELLANIN,
     tox_note="Belirtiler 2–20 gün sonra başlar; kalıcı böbrek yetmezliği yapabilir. " + PISIRME)

kart("cortinarius_rubellus", author="Cooke",
     cap="3–8 cm; konik, belirgin sivri tümsekli. Turuncu-kızıl kahve, ince lifli.",
     gills="Sapa bağlı, seyrek; turuncu-kahve, sonra pas.",
     stem="5–11 × 0,5–1,5 cm; turuncu-kahve, üzerinde sarı kuşaklar (kortina kalıntısı).",
     ring="Yok; sarı kortina kuşakları.", volva=YOK,
     flesh="Açık turuncu-kahve; hafif turp kokusu.",
     spores="Spor izi pas kahvesi. Sporlar 8,5–12 × 6,5–8,5 µm; yuvarlağımsı-geniş elipsoit, siğilli.",
     reactions="Et UV ışıkta mavimsi parlar.",
     lifestyle="Ektomikorizal", hosts="Ladin, çam; nemli, yosunlu, asidik toprak",
     phenology="Ağustos–Ekim",
     toxins=ORELLANIN,
     tox_note="Eşanlam: Cortinarius speciosissimus. Belirtiler günler sonra başlar. " + PISIRME)

kart("paxillus_involutus", author="(Batsch) Fr.",
     cap="5–15 cm; huni biçimli, kenarı belirgin içe kıvrık ve keçemsi. Sarımsı-zeytin kahvesi, nemliyken yapışkan.",
     gills="Sapa doğru inen, sık; sarımsı-okr, dokununca kahverengileşir; şapkadan kolayca ayrılır.",
     stem="4–8 × 1–2 cm; kısa, şapka renginde, dokununca kararır.",
     ring=YOK, volva=YOK,
     flesh="Sarımsı, kesilince yavaşça kahverengileşir.",
     spores="Spor izi kahverengi. Sporlar 7–10 × 4,5–6 µm; elipsoit, düz.",
     reactions="—",
     lifestyle="Ektomikorizal", hosts="Huş, meşe, çam, ladin; çok geniş konak yelpazesi",
     phenology="Temmuz–Kasım",
     toxins="Bağışıklık kaynaklı kan yıkımı (Paxillus sendromu)",
     tox_note="Yıllarca sorunsuz yenip sonra ölümcül olabilir: tekrarlı yeme kan hücrelerine karşı bağışıklık tepkisi yaratır. Çiğken de mide-bağırsak zehirlenmesi yapar.")

kart("gyromitra_infula", author="(Schaeff.) Quél.",
     cap="3–10 cm; eyer biçimli, 2–3 loblu, kıvrımlı; tarçın – koyu kızıl kahve.",
     gills="Lamel yok; sporlar şapka yüzeyindeki askuslarda oluşur.",
     stem="3–8 × 1–2 cm; beyazımsı-pembemsi, düzensiz, içi boş.",
     ring=YOK, volva=YOK,
     flesh="İnce, kırılgan.",
     spores="Sporlar 17–23 × 7–10 µm; elipsoit, iki yağ damlalı; askus başına 8 spor.",
     reactions="—",
     lifestyle="Saprotrof, odun çürükçülü", hosts="Çürümüş iğne yapraklı odun ve kütükler",
     phenology="Ağustos–Ekim (sonbahar)",
     toxins=GIROMITRIN,
     tox_note="Sonbaharda çıkar; ilkbahar kuzu göbekleriyle zaman olarak ayrışır ama şekli yanıltıcı olabilir.")

kart("lepiota_subincarnata", author="J.E. Lange",
     cap="2–5 cm; dışbükey-düz. Krem zemin üzerinde halka halka pembemsi-et rengi kahve pullar.",
     gills="Serbest, beyaz-krem.",
     stem="2–5 × 0,4–0,8 cm; üstte beyaz, aşağısı pembemsi-kahve pullu.",
     ring="Belirsiz halka bölgesi.", volva=YOK,
     flesh="Beyaz-pembemsi; tatlımsı-meyvemsi koku.",
     spores="Spor izi beyaz. Sporlar 5,5–7 × 3–4 µm; elipsoit, düz.",
     reactions="Sporlar dekstrinoit.",
     lifestyle="Saprotrof", hosts="Park, bahçe, yapraklı orman; besince zengin toprak",
     phenology="Ağustos–Kasım",
     toxins=AMATOKSIN,
     tox_note="Eşanlam: Lepiota josserandii. " + PISIRME)

kart("lepiota_castanea", author="Quél.",
     cap="1,5–4 cm; çan-dışbükey, tümsekli. Okr zemin üzerinde kestane kahvesi tanecikli pullar; tepe koyu.",
     gills="Serbest, beyaz-krem; yaşlıda pas lekeli olabilir.",
     stem="2–5 × 0,2–0,5 cm; kestane kahvesi lifli-pullu kuşaklı.",
     ring="Belirsiz, lifli halka bölgesi.", volva=YOK,
     flesh="Beyazımsı; hafif koku.",
     spores="Spor izi beyaz. Sporlar 9–13 × 3,5–5 µm; mermi biçimli (bir ucu mahmuzlu).",
     reactions="Sporlar dekstrinoit.",
     lifestyle="Saprotrof", hosts="Yapraklı ve iğne yapraklı ormanda zengin toprak, yaprak çöpü",
     phenology="Eylül–Kasım",
     toxins=AMATOKSIN,
     tox_note=PISIRME)

kart("conocybe_rugosa", author="(Peck) Watling",
     cap="0,7–2,5 cm; konik-çan biçimli. Okr kahve, nem çekici; nemliyken çizgili.",
     gills="Sapa bağlı, pas kahvesi.",
     stem="2–6 × 0,1–0,3 cm; ince, açık kahve.",
     ring="Zarsı, hareketli halka; üst yüzü çoğu zaman çizgili.", volva=YOK,
     flesh="Çok ince.",
     spores="Spor izi pas kahvesi. Sporlar 8–12 × 4,5–6,5 µm; elipsoit, düz, çimlenme gözenekli.",
     reactions="—",
     lifestyle="Saprotrof", hosts="Odun yongası, malç, bahçe ve sera toprağı",
     phenology="Mayıs–Ekim",
     toxins=AMATOKSIN,
     tox_note="Eşanlam: Pholiotina rugosa. Bahçe malçında çıkar; çocuk ve evcil hayvanlar için risk. " + PISIRME)

kart("lepiota_brunneolilacea", author="Bon & Boiffard",
     cap="2–5 cm; dışbükey-düz. Beyazımsı zemin üzerinde koyu kahve-leylak pullar.",
     gills="Serbest, beyaz-krem.",
     stem="2–4 × 0,4–0,8 cm; halka bölgesinin altı kahve-leylak pullu kuşaklı.",
     ring="Belirsiz halka bölgesi.", volva=YOK,
     flesh="Beyaz; hafif meyvemsi koku.",
     spores="Spor izi beyaz. Sporlar 7–9 × 4–5 µm; elipsoit, düz.",
     reactions="Sporlar dekstrinoit.",
     lifestyle="Saprotrof", hosts="Kıyı kumulları, kumlu çimenlik",
     phenology="Ekim–Aralık (Akdeniz)",
     toxins=AMATOKSIN,
     tox_note="Akdeniz kıyılarında ölümcül zehirlenmeler bildirilmiştir. " + PISIRME)

kart("lepiota_felina", author="(Pers.) P. Karst.",
     cap="1,5–3 cm; dışbükey, tümsekli. Beyaz zemin üzerinde kara-kahve ince pullar; tepe neredeyse siyah.",
     gills="Serbest, beyaz.",
     stem="2–5 × 0,2–0,4 cm; beyaz zemin üzerinde koyu pullu.",
     ring="Küçük, kenarı siyahımsı halka.", volva=YOK,
     flesh="Beyaz; hafif koku.",
     spores="Spor izi beyaz. Sporlar 6–8 × 3–4,5 µm; elipsoit, düz.",
     reactions="Sporlar dekstrinoit.",
     lifestyle="Saprotrof", hosts="İğne yapraklı ormanlarda (özellikle ladin) yaprak çöpü",
     phenology="Ağustos–Ekim",
     toxins="Amatoksin içerdiği düşünülüyor",
     tox_note="Küçük pullu Lepiota'ların hepsi ölümcül sayılmalıdır.")

kart("amanita_bisporigera", author="G.F. Atk.",
     cap="3–10 cm; yarımküre, sonra düz. Saf beyaz, ipeksi.",
     gills="Serbest, sık, beyaz.",
     stem="6–14 × 0,7–1,5 cm; beyaz, pamuksu; tabanı soğanımsı.",
     ring="Zarsı, beyaz, sarkık.",
     volva="Beyaz, zarsı, torba biçimli.",
     flesh="Beyaz, renk değiştirmez.",
     spores="Spor izi beyaz. Sporlar 7,5–10 × 6,5–9 µm; küremsi; bazidyumlar çoğunlukla 2 sporlu.",
     reactions="Sporlar amiloit. Şapka KOH ile sarı olur.",
     lifestyle="Ektomikorizal", hosts="Meşe, huş, çam",
     phenology="Temmuz–Ekim",
     toxins=AMATOKSIN,
     tox_note="Kuzey Amerika türüdür; Avrupa'daki karşılıkları A. virosa ve A. verna'dır. " + PISIRME)

# ---------------- ZEHİRLİ (34) ----------------
kart("amanita_muscaria", author="(L.) Lam.",
     cap="8–20 cm; yarımküre, sonra düz. Parlak kırmızı-turuncu, üzerinde yağmurla dökülebilen beyaz siğiller; kenar hafif çizgili.",
     gills="Serbest, sık, beyaz.",
     stem="10–20 × 1,5–3 cm; beyaz; tabanı soğanlı.",
     ring="Üstte, zarsı, beyaz, sarkık.",
     volva="Torba değil: soğanın üst kenarında halka halka beyaz pul kuşakları.",
     flesh="Beyaz, şapka derisi altında turuncu-sarı.",
     spores="Spor izi beyaz. Sporlar 9–12 × 6,5–8,5 µm; elipsoit, düz.",
     reactions="Sporlar amiloit değil.",
     lifestyle="Ektomikorizal", hosts="Huş, çam, ladin",
     phenology="Ağustos–Kasım",
     toxins=IBOTENIK,
     tox_note="Yemekten 30 dk – 2 saat sonra sarhoşluk, sanrı, kas seğirmesi, derin uyku (panterin sendromu). Siğilleri dökülmüş genç örnekler yumurta mantarı (A. caesarea) ile karıştırılabilir.")

kart("amanita_pantherina", author="(DC.) Krombh.",
     cap="5–12 cm; dışbükey-düz. Kahverengi, üzerinde saf beyaz küçük siğiller; kenar belirgin çizgili.",
     gills="Serbest, sık, beyaz.",
     stem="6–12 × 1–2 cm; beyaz; tabanı soğanlı.",
     ring="Ortada, zarsı, beyaz; üst yüzü çizgisiz.",
     volva="Soğanın üstünde keskin kenarlı bir yaka ('çorap kenarı') ve üstünde 1–2 halka kuşağı.",
     flesh="Beyaz, renk değiştirmez; koku belirsiz.",
     spores="Spor izi beyaz. Sporlar 9–12 × 7–8,5 µm; geniş elipsoit, düz.",
     reactions="Sporlar amiloit değil.",
     lifestyle="Ektomikorizal", hosts="Meşe, kayın, çam",
     phenology="Haziran–Ekim",
     toxins=IBOTENIK,
     tox_note="Sinek mantarından daha zehirlidir. Yenir A. rubescens'in (kızaran amanita) eti kızarır ve halkası üstten çizgilidir.")

kart("amanita_proxima", author="Dumée",
     cap="5–12 cm; yumurta biçimli, sonra dışbükey. Beyaz-krem, üzerinde beyaz yamalar; kenar püsküllü.",
     gills="Serbest, sık, beyaz-krem.",
     stem="8–15 × 1,5–3 cm; beyaz, unlu.",
     ring="Zarsı, beyaz-krem.",
     volva="Kalın, zarsı, torba biçimli; turuncu-okr renkli (ayırt edici).",
     flesh="Beyaz.",
     spores="Spor izi beyaz. Sporlar 9–12 × 6,5–8 µm; elipsoit, düz.",
     reactions="Sporlar amiloit.",
     lifestyle="Ektomikorizal", hosts="Akdeniz meşe ve çamlıkları; kireçli toprak",
     phenology="Ekim–Aralık",
     toxins="Allenik norlösin (2-amino-4,5-hekzadienoik asit)",
     tox_note="Gecikmeli böbrek hasarı yapar. Yenir A. ovoidea ile karıştırılır; A. ovoidea'nın volvası beyazdır.")

kart("amanita_gemmata", author="(Fr.) Bertill.",
     cap="4–10 cm; dışbükey-düz. Soluk sarı-saman renkli, beyaz siğilli; kenar çizgili.",
     gills="Serbest, beyaz.",
     stem="6–10 × 1–1,5 cm; beyaz; tabanı küçük soğanlı.",
     ring="İnce, kırılgan; çoğu zaman erken kaybolur.",
     volva="Soğanın üstünde dar, yaka gibi kenar.",
     flesh="Beyaz.",
     spores="Spor izi beyaz. Sporlar 8,5–11,5 × 6,5–8 µm; geniş elipsoit, düz.",
     reactions="Sporlar amiloit değil.",
     lifestyle="Ektomikorizal", hosts="Çam (özellikle kumlu toprak), bazen yapraklılar",
     phenology="Mayıs–Kasım",
     toxins=IBOTENIK + " (miktarı değişken)",
     tox_note="Panterin sendromu yapar.")

kart("agaricus_xanthodermus", author="Genev.",
     cap="5–15 cm; genç iken üstü düz, kutu biçimli. Beyaz, bazen ortası gri-kahve; kenar ovulunca hemen krom sarısı olur.",
     gills="Serbest, sık; önce pembemsi-gri, sonra çikolata kahvesi.",
     stem="6–15 × 1–2 cm; beyaz; tabanı hafif soğanlı.",
     ring="Büyük, çift katlı, beyaz.", volva=YOK,
     flesh="Beyaz; sap tabanı kesilince hemen parlak krom sarısı olur. Fenol (mürekkep, iyot) kokusu; pişirince belirginleşir.",
     spores="Spor izi çikolata kahvesi. Sporlar 5–6,5 × 3–4,5 µm; elipsoit, düz.",
     reactions="Schaeffer tepkisi olumsuz.",
     lifestyle="Saprotrof", hosts="Bahçe, park, çit dibi, çimenlik",
     phenology="Temmuz–Kasım",
     toxins="Fenollü bileşikler",
     tox_note="Mide-bağırsak zehirlenmesi yapar; yenir Agaricus türleriyle karıştırılır. Sap tabanını kesip sararmaya bakın.")

kart("chlorophyllum_molybdites", author="(G. Mey.) Massee",
     cap="10–30 cm; yumurta, sonra düz. Beyaz zemin üzerinde kahverengi pullar.",
     gills="Serbest; önce beyaz, sonra gri-yeşil.",
     stem="10–25 × 1–2,5 cm; beyaz, düz.",
     ring="Çift katlı, hareketli halka.", volva=YOK,
     flesh="Beyaz; kesilince hafif kızarabilir.",
     spores="Spor izi yeşil (ayırt edici). Sporlar 8–13 × 6,5–8 µm; elipsoit, çimlenme gözenekli.",
     reactions="Sporlar dekstrinoit.",
     lifestyle="Saprotrof", hosts="Çimenlik, park, çayır; sıcak iklim",
     phenology="Haziran–Ekim",
     toxins="Mide-bağırsak zehiri (protein yapılı)",
     tox_note="Dünyada en sık zehirlenmeye yol açan türlerdendir. Yenir şemsiye mantarlarıyla (Macrolepiota) karıştırılır; spor izi alın.")

kart("lepiota_cristata", author="(Bolton) P. Kumm.",
     cap="2–5 cm; çan-düz. Beyaz zemin üzerinde halka halka kızıl kahve pullar; ortası düz kahve.",
     gills="Serbest, beyaz.",
     stem="2–6 × 0,3–0,6 cm; beyazımsı, kırılgan.",
     ring="İnce, beyaz, kolay düşen halka.", volva=YOK,
     flesh="Beyaz; güçlü, hoş olmayan lastik kokusu.",
     spores="Spor izi beyaz. Sporlar 6–8 × 3–4 µm; mermi biçimli (bir ucu mahmuzlu).",
     reactions="Sporlar dekstrinoit.",
     lifestyle="Saprotrof", hosts="Çimenlik, bahçe, orman kenarı, yol kenarı",
     phenology="Temmuz–Kasım",
     toxins="Toksini kesin bilinmiyor",
     tox_note="Mide-bağırsak zehirlenmesi bildirilmiştir. Ölümcül küçük Lepiota'larla karıştığı için hiçbir küçük Lepiota yenmemelidir.")

kart("rubroboletus_satanas", author="(Lenz) Kuan Zhao & Zhu L. Yang",
     cap="8–30 cm; dışbükey, iri. Tebeşir beyazı – açık gri, kadifemsi.",
     gills="Lamel yerine gözenek: kırmızı-turuncu, dokununca maviye döner.",
     stem="5–15 × 4–10 cm; şişkin; üstü sarı, aşağısı kırmızı, üzerinde kırmızı ağ deseni.",
     ring=YOK, volva=YOK,
     flesh="Beyazımsı-sarı, kesilince yavaşça ve hafifçe maviler; yaşlıda leş kokusu.",
     spores="Spor izi zeytin kahvesi. Sporlar 11–15 × 4,5–6 µm; iğ biçimli, düz.",
     reactions="—",
     lifestyle="Ektomikorizal", hosts="Meşe, kayın, ıhlamur; kireçli, ılık topraklar",
     phenology="Temmuz–Eylül",
     toxins="Bolesatin (protein)",
     tox_note="Şiddetli kusma ve ishal yapar; çiğ ya da az pişmişken daha tehlikelidir.")

kart("omphalotus_olearius", author="(DC.) Singer",
     cap="5–15 cm; huni biçimli. Parlak turuncu – turuncu kahve, düz.",
     gills="Sapa doğru inen, sık; turuncu. Karanlıkta hafif ışıldayabilir.",
     stem="5–12 × 1–2 cm; şapka renginde, aşağı doğru incelir; tabanda öbekler birleşik.",
     ring=YOK, volva=YOK,
     flesh="Turuncu-sarı, lifli.",
     spores="Spor izi krem-sarımsı. Sporlar 5–7 × 4,5–6 µm; yuvarlağımsı, düz.",
     reactions="Sporlar amiloit değil.",
     lifestyle="Saprotrof / zayıf parazit", hosts="Zeytin, meşe, kestane kütük ve kökleri; öbek halinde",
     phenology="Eylül–Aralık",
     toxins="İlludin S ve M",
     tox_note="Şiddetli kusma ve ishal yapar. Yenir Cantharellus (horoz mantarı) ile karıştırılır: Cantharellus tek tek topraktan çıkar, lameli yerine sığ damarlıdır.")

kart("lactarius_torminosus", author="(Schaeff.) Pers.",
     cap="4–12 cm; ortası çukur. Somon pembesi, koyu halkalı kuşaklı; kenar içe kıvrık, yoğun yünlü-tüylü.",
     gills="Sapa bağlı-hafif inen, sık; soluk pembemsi.",
     stem="3–7 × 1–2 cm; soluk pembe, içi boşalır.",
     ring=YOK, volva=YOK,
     flesh="Beyazımsı. Süt beyaz, değişmez; çok acı-yakıcı.",
     spores="Spor izi krem. Sporlar 7–9 × 5,5–7 µm; elipsoit, amiloit siğil ve sırtlı.",
     reactions="Spor süsleri amiloit.",
     lifestyle="Ektomikorizal", hosts="Huş",
     phenology="Temmuz–Ekim",
     toxins="Acı reçinemsi bileşikler",
     tox_note="Mide-bağırsak zehirlenmesi yapar. Yenir Lactarius deliciosus ile karıştırılır: onun sütü turuncudur, kenarı tüysüzdür.")

kart("russula_emetica", author="(Schaeff.) Pers.",
     cap="3–10 cm; dışbükey, sonra hafif çukur. Parlak kırmızı; derisi kolay soyulur, altı pembemsi.",
     gills="Sapa bağlı, beyaz.",
     stem="4–9 × 1–2 cm; saf beyaz, tebeşir gibi kırılır.",
     ring=YOK, volva=YOK,
     flesh="Beyaz, kırılgan; çok acı-yakıcı. Koku hafif meyvemsi.",
     spores="Spor izi beyaz. Sporlar 8–11 × 7–8,5 µm; yumurtamsı, amiloit siğilli, kısmen ağlı.",
     reactions="Spor süsleri amiloit.",
     lifestyle="Ektomikorizal", hosts="Çam, ladin; nemli, yosunlu, asidik toprak",
     phenology="Temmuz–Kasım",
     toxins="Acı reçinemsi bileşikler",
     tox_note="Kusma ve ishal yapar. Kırmızı Russula'ların çoğu benzer; tadı acı olanlar yenmez.")

kart("hypholoma_fasciculare", author="(Huds.) P. Kumm.",
     cap="2–7 cm; dışbükey-düz. Kükürt sarısı, ortası turuncu.",
     gills="Sapa bağlı, sık; kükürt sarısı, sonra yeşilimsi, en sonda mor-siyah.",
     stem="4–10 × 0,4–1 cm; sarı, aşağısı turuncu-kahve; kortina izi.",
     ring="Yok; spordan kararan lifli halka izi.", volva=YOK,
     flesh="Sarı; çok acı.",
     spores="Spor izi mor-kahve. Sporlar 6–7,5 × 3,5–4,5 µm; elipsoit, düz, çimlenme gözenekli.",
     reactions="—",
     lifestyle="Saprotrof, odun çürükçülü", hosts="Yapraklı ve iğne yapraklı kütükler, gömülü odun; yoğun öbekler",
     phenology="Yıl boyu, en çok sonbahar",
     toxins="Fasikülol türevleri",
     tox_note="Mide-bağırsak zehirlenmesi yapar, nadiren ağır seyreder. Yenir Kuehneromyces ve Hypholoma capnoides ile karıştırılır: H. capnoides'in lamelleri gri ve tadı acı değildir.")

kart("verpa_bohemica", author="(Krombh.) J. Schröt.",
     cap="2–5 cm; yüksük gibi, boyuna kalın kırışıklı; sarımsı-kahve. Yalnızca tepeden sapa bağlı, alt kenarı serbest etek gibi.",
     gills="Lamel yok; sporlar şapka yüzeyindeki askuslarda oluşur.",
     stem="6–12 × 1–2,5 cm; beyazımsı, içi pamuksu dolgulu.",
     ring=YOK, volva=YOK,
     flesh="İnce, kırılgan.",
     spores="Sporlar çok iri: 60–80 × 15–18 µm; askus başına 2 spor.",
     reactions="—",
     lifestyle="Saprotrof / mikorizal olabilir", hosts="Kavak, dişbudak, akarsu kenarları",
     phenology="Mart–Mayıs",
     toxins="Kesin bilinmiyor",
     tox_note="Bol yenince mide-bağırsak ve denge bozukluğu bildirilmiştir. Kuzu göbeği (Morchella) ile karıştırılır: Morchella'da şapka sapla kaynaşıktır, içi baştan sona tek boşluktur.")

kart("coprinopsis_atramentaria", author="(Bull.) Redhead, Vilgalys & Moncalvo",
     cap="3–7 cm; yumurta, sonra çan biçimli. Gri-kahve, boyuna oluklu; yaşlanınca kenardan siyah mürekkebe dönüşür.",
     gills="Serbest, çok sık; beyaz, sonra siyah, eriyerek akar.",
     stem="5–15 × 0,8–1,5 cm; beyaz, içi boş; tabana yakın halka bölgesi.",
     ring="Tabana yakın belirsiz halka bölgesi.", volva=YOK,
     flesh="İnce, beyazımsı-gri.",
     spores="Spor izi siyah. Sporlar 8–11 × 5–6,5 µm; elipsoit, çimlenme gözenekli.",
     reactions="—",
     lifestyle="Saprotrof", hosts="Bahçe, çimenlik, gömülü odun; öbek halinde",
     phenology="Nisan–Kasım",
     toxins="Koprin",
     tox_note="Tek başına zehirli değildir; yemekten önce ya da sonraki 3 gün içinde alkol alınırsa yüz kızarması, çarpıntı, bulantı yapar.")

kart("clitocybe_dealbata", author="(Sowerby) P. Kumm.",
     cap="1–4 cm; düz, sonra hafif çukur. Beyaz, kırağı gibi mat-unlu.",
     gills="Sapa bağlı-hafif inen, sık; beyaz-krem.",
     stem="2–4 × 0,3–0,6 cm; beyaz.",
     ring=YOK, volva=YOK,
     flesh="İnce, beyaz; un kokusu.",
     spores="Spor izi beyaz. Sporlar 4–5,5 × 2,5–3,5 µm; elipsoit, düz.",
     reactions="Sporlar amiloit değil.",
     lifestyle="Saprotrof", hosts="Çayır, çimenlik, mera; çoğu zaman halka halinde",
     phenology="Temmuz–Kasım",
     toxins=MUSKARIN,
     tox_note="Yarım saat içinde terleme, salya, göz yaşarması, ishal yapar. Aynı çimenlikte çıkan yenir Marasmius oreades ile karıştırılır. Bazı yazarlar C. rivulosa ile aynı tür kabul eder.")

kart("clitocybe_rivulosa", author="(Pers.) P. Kumm.",
     cap="2–5 cm; düz-çukur. Pembemsi-devetüyü, üzerinde kırağı gibi beyaz halkalı lekeler ve çatlaklar.",
     gills="Sapa doğru inen, sık; krem.",
     stem="2–4 × 0,4–0,8 cm; şapka renginde.",
     ring=YOK, volva=YOK,
     flesh="İnce, beyazımsı; un kokusu.",
     spores="Spor izi beyaz. Sporlar 4–5,5 × 2,5–3,5 µm; elipsoit, düz.",
     reactions="Sporlar amiloit değil.",
     lifestyle="Saprotrof", hosts="Çayır, çimenlik, park; halka halinde",
     phenology="Temmuz–Kasım",
     toxins=MUSKARIN,
     tox_note="Muskarin miktarı yüksektir. Marasmius oreades ve Clitopilus prunulus ile karıştırılır.")

kart("tricholoma_equestre", author="(L.) P. Kumm.",
     cap="5–12 cm; dışbükey-düz. Sarı-yeşilimsi, ortası küçük kahve pullu; nemliyken yapışkan.",
     gills="Sapa girintili bağlı, kükürt sarısı.",
     stem="4–9 × 1–2 cm; sarı.",
     ring=YOK, volva=YOK,
     flesh="Beyaz-sarımsı; un kokusu.",
     spores="Spor izi beyaz. Sporlar 6–8 × 4–5,5 µm; elipsoit, düz.",
     reactions="—",
     lifestyle="Ektomikorizal", hosts="Çam; kumlu topraklar",
     phenology="Eylül–Kasım",
     toxins="Kas yıkımı (rabdomiyoliz) yapan bileşik, kesin tanımlanmadı",
     tox_note="Uzun yıllar yenen bir tür olarak bilindi. Art arda birkaç öğün yenince kas yıkımı ve ölüm bildirilmiştir (Fransa, Polonya).")

kart("tricholoma_pardinum", author="(Pers.) Quél.",
     cap="6–15 cm; dışbükey-düz, iri. Beyazımsı-gri zemin üzerinde halka halka koyu gri pullar.",
     gills="Sapa girintili bağlı; beyazımsı, bazen sarımsı-yeşilimsi yansımalı, su damlacıklı.",
     stem="5–10 × 1,5–3 cm; beyaz, tabanı bazen okr lekeli.",
     ring=YOK, volva=YOK,
     flesh="Beyaz, sıkı; güçlü un kokusu.",
     spores="Spor izi beyaz. Sporlar 8–10 × 5,5–6,5 µm; elipsoit, düz.",
     reactions="—",
     lifestyle="Ektomikorizal", hosts="Kayın, ladin, göknar; kireçli dağ ormanları",
     phenology="Ağustos–Ekim",
     toxins="Kesin bilinmiyor",
     tox_note="Saatler süren şiddetli kusma ve ishal yapar. Yenir Tricholoma terreum ile karıştırılır; T. terreum daha küçük ve kokusuzdur.")

kart("entoloma_sinuatum", author="(Bull.) P. Kumm.",
     cap="6–20 cm; dışbükey-düz, iri. Fildişi-gri – açık gri kahve, ipeksi.",
     gills="Sapa girintili bağlı; gençken sarımsı, sonra somon pembesi.",
     stem="5–15 × 1,5–3 cm; beyaz, iri.",
     ring=YOK, volva=YOK,
     flesh="Beyaz, kalın; un ya da ekşimiş un kokusu.",
     spores="Spor izi somon pembesi. Sporlar 8–10 × 7–9 µm; 5–6 köşeli.",
     reactions="—",
     lifestyle="Ektomikorizal", hosts="Meşe, kayın, gürgen; kireçli killi topraklar",
     phenology="Ağustos–Ekim",
     toxins="Kesin bilinmiyor",
     tox_note="Şiddetli mide-bağırsak zehirlenmesi yapar, karaciğer etkilenebilir. Sarımsı genç lamelleri ve pembe spor izi ayırt edicidir.")

kart("inosperma_erubescens", author="(A. Blytt) Matheny & Esteve-Rav.",
     cap="3–9 cm; konik-tümsekli, kenarı yarılır. Beyazımsı-krem, ışınsal lifli; yaşlanınca ve ezilince kızarır.",
     gills="Sapa yakın serbest; beyazımsı, sonra zeytin kahvesi, kızıl lekeli.",
     stem="4–10 × 1–2 cm; beyaz, kızaran.",
     ring=YOK, volva=YOK,
     flesh="Beyaz, kesilince kızarır; meyvemsi koku.",
     spores="Spor izi kahverengi. Sporlar 10–13 × 5,5–7 µm; fasulye biçimli, düz.",
     reactions="—",
     lifestyle="Ektomikorizal", hosts="Kayın, ıhlamur, meşe; kireçli toprak, park",
     phenology="Mayıs–Temmuz (erken çıkar)",
     toxins=MUSKARIN + " (çok yüksek miktarda)",
     tox_note="Eşanlam: Inocybe erubescens, I. patouillardii. Ölümle sonuçlanan muskarin zehirlenmeleri bildirilmiştir. İlkbahar mantarı (Calocybe gambosa) ile aynı dönemde çıkar.")

kart("hebeloma_crustuliniforme", author="(Bull.) Quél.",
     cap="4–10 cm; dışbükey-düz. Krem-devetüyü, ortası koyu; nemliyken yapışkan.",
     gills="Sapa bağlı, sık; soluk kil kahvesi; kenarı beyaz, nemli havada su damlacıklı.",
     stem="4–8 × 1–1,5 cm; beyaz, üstü unlu-pulcuklu.",
     ring=YOK, volva=YOK,
     flesh="Beyaz; turp kokusu, acı tat.",
     spores="Spor izi kil kahvesi. Sporlar 9–12 × 5,5–7 µm; badem biçimli, ince siğilli.",
     reactions="Sporlar zayıf dekstrinoit.",
     lifestyle="Ektomikorizal", hosts="Yapraklı ve iğne yapraklı ağaçlar; çok geniş konak yelpazesi",
     phenology="Eylül–Kasım",
     toxins="Kesin bilinmiyor",
     tox_note="Mide-bağırsak zehirlenmesi yapar.")

kart("mycena_pura", author="(Pers.) P. Kumm.",
     cap="2–6 cm; çan, sonra düz-tümsekli. Pembe-leylak – mor, nem çekici; kenar çizgili.",
     gills="Sapa bağlı; soluk leylak-pembe.",
     stem="4–8 × 0,3–0,8 cm; şapka renginde, içi boş.",
     ring=YOK, volva=YOK,
     flesh="İnce; güçlü turp kokusu.",
     spores="Spor izi beyaz. Sporlar 6–9 × 3–4 µm; elipsoit, düz.",
     reactions="Sporlar amiloit.",
     lifestyle="Saprotrof", hosts="Yapraklı ve iğne yapraklı orman çöpü",
     phenology="Haziran–Kasım",
     toxins=MUSKARIN + " (az miktarda)",
     tox_note="Leylak renkli yenir Laccaria amethystina ve Lepista türleriyle karıştırılabilir; turp kokusu ayırt edicidir.")

kart("scleroderma_citrinum", author="Pers.",
     cap="5–10 cm, patates biçimli yumru meyve gövdesi; sarımsı-okr, kalın sert kabuklu, kaba pullu-çatlaklı.",
     gills="Lamel yok; içi (gleba) önce beyaz, kısa sürede mor-siyah ve beyaz damarlı mermer görünümlü.",
     stem="Sap yok; tabanda kök gibi miselyum kordonları.",
     ring=YOK, volva=YOK,
     flesh="Kabuk 2–4 mm kalın, kesilince hafif pembeleşebilir.",
     spores="Sporlar 8–13 µm; küresel, kahverengi, dikenli-ağlı süslü.",
     reactions="—",
     lifestyle="Ektomikorizal", hosts="Meşe, huş, çam; asidik kumlu toprak",
     phenology="Temmuz–Kasım",
     toxins="Kesin bilinmiyor",
     tox_note="Mide-bağırsak zehirlenmesi yapar. Genç puf mantarları (içi tamamen beyaz ve yumuşak) ve trüf ile karıştırılır.")

kart("ramaria_formosa", author="(Pers.) Quél.",
     cap="10–20 cm, mercan gibi çok dallı meyve gövdesi; dallar pembemsi-turuncu – somon, uçları limon sarısı.",
     gills="Lamel yok; sporlar dal yüzeyinde oluşur.",
     stem="Ortak kalın taban, beyazımsı.",
     ring=YOK, volva=YOK,
     flesh="Beyaz, ezilince kızarabilir; acımsı tat.",
     spores="Spor izi okr-sarı. Sporlar 9–14 × 4–6 µm; elipsoit, kaba siğilli.",
     reactions="—",
     lifestyle="Ektomikorizal", hosts="Kayın, meşe; kireçli toprak",
     phenology="Ağustos–Ekim",
     toxins="Kesin bilinmiyor",
     tox_note="İshal ve karın ağrısı yapar. Mercan mantarlarının birçoğu birbirine çok benzer; tür düzeyinde ayırmak mikroskop ister.")

kart("inocybe_geophylla", author="(Bull.) P. Kumm.",
     cap="1–3 cm; konik, sonra tümsekli-düz. İpek beyazı, parlak lifli; leylak renkli formu var.",
     gills="Sapa bağlı; krem, sonra kil kahvesi.",
     stem="2–5 × 0,2–0,5 cm; beyaz, ipeksi; gençken kortina.",
     ring=YOK, volva=YOK,
     flesh="Beyaz; toprak-meni kokusu.",
     spores="Spor izi kahverengi. Sporlar 7–10 × 4,5–6 µm; elipsoit, düz.",
     reactions="—",
     lifestyle="Ektomikorizal", hosts="Karışık orman, yol ve patika kenarları",
     phenology="Ağustos–Kasım",
     toxins=MUSKARIN,
     tox_note="Beyaz, küçük mantarlar yenmemelidir; muskarin zehirlenmesi yapar.")

kart("gymnopilus_junonius", author="(Fr.) P.D. Orton",
     cap="5–15 cm; dışbükey-düz, iri. Altın sarısı-turuncu, ışınsal lifli-pulcuklu.",
     gills="Sapa bağlı, sık; sarı, sonra pas kahvesi.",
     stem="5–15 × 1–3 cm; şapka renginde, iri, tabanı şişkin.",
     ring="Zarsı halka, spordan pas renkli.", volva=YOK,
     flesh="Sarı; çok acı.",
     spores="Spor izi pas-turuncu. Sporlar 7–10 × 4,5–6 µm; elipsoit, siğilli.",
     reactions="Sporlar dekstrinoit.",
     lifestyle="Saprotrof, odun çürükçülü", hosts="Yapraklı ağaç kütük ve kökleri; öbek halinde",
     phenology="Haziran–Kasım",
     toxins="Acı gimnopilinler; bazı bölgelerde psilosibin bildirilmiştir",
     tox_note="Mide-bağırsak zehirlenmesi yapar. Yenir Armillaria (pıtrak) türleriyle karıştırılabilir; pas renkli spor izi ayırt edicidir.")

kart("pleurocybella_porrigens", author="(Pers.) Singer",
     cap="2–10 cm; kulak-yelpaze biçimli, ince. Saf beyaz.",
     gills="Tabana doğru inen, çok sık, dar; beyaz.",
     stem="Sap yok ya da çok kısa, yan bağlı.",
     ring=YOK, volva=YOK,
     flesh="İnce, beyaz, kokusuz.",
     spores="Spor izi beyaz. Sporlar 5–7 × 4,5–6 µm; yuvarlağımsı, düz.",
     reactions="Sporlar amiloit değil.",
     lifestyle="Saprotrof, odun çürükçülü", hosts="Çok çürümüş iğne yapraklı odun (özellikle ladin, köknar)",
     phenology="Ağustos–Ekim",
     toxins="Kesin bilinmiyor (aziridin yapılı bir amino asit öne sürülüyor)",
     tox_note="2004'te Japonya'da özellikle böbrek hastalarında ölümcül beyin hasarı (ensefalopati) bildirilmiştir. İstiridye mantarı (Pleurotus) ile karıştırılır.")

kart("clitocybe_fragrans", author="(With.) P. Kumm.",
     cap="1,5–4 cm; düz, ortası hafif çukur. Soluk devetüyü-beyazımsı, nem çekici; nemliyken kenarı çizgili.",
     gills="Sapa bağlı-hafif inen; beyazımsı.",
     stem="3–6 × 0,3–0,6 cm; şapka renginde.",
     ring=YOK, volva=YOK,
     flesh="İnce; güçlü anason kokusu.",
     spores="Spor izi beyaz. Sporlar 6–8 × 3,5–4,5 µm; elipsoit, düz.",
     reactions="Sporlar amiloit değil.",
     lifestyle="Saprotrof", hosts="Yapraklı ve iğne yapraklı orman çöpü",
     phenology="Eylül–Aralık",
     toxins=MUSKARIN + " içerdiği düşünülüyor",
     tox_note="Anason kokulu yenir Clitocybe odora ile karıştırılır: C. odora'nın şapkası mavi-yeşildir.")

kart("entoloma_sericeum", author="Quél.",
     cap="2–5 cm; düz, tümsekli ya da hafif çukur. Koyu kahve, nem çekici; kuruyunca ipeksi parlak.",
     gills="Sapa bağlı; gri-kahve, sonra pembemsi kahve.",
     stem="3–6 × 0,3–0,6 cm; gri-kahve, lifli.",
     ring=YOK, volva=YOK,
     flesh="İnce; güçlü un-ekşi un kokusu.",
     spores="Spor izi pembe. Sporlar 7–10 × 6,5–8 µm; köşeli.",
     reactions="—",
     lifestyle="Saprotrof", hosts="Çayır, mera, çimenlik",
     phenology="Ağustos–Kasım",
     toxins="Kesin bilinmiyor",
     tox_note="Mide-bağırsak zehirlenmesi yapar. Çayırda çıkan kahverengi küçük mantarlar yenmemelidir.")

kart("inocybe_curvipes", author="P. Karst.",
     cap="1,5–4 cm; tümsekli. Kahverengi, lifli – ince pulcuklu.",
     gills="Sapa bağlı; bej, sonra kahve.",
     stem="3–6 × 0,3–0,6 cm; kahverengimsi, beyaz lifli, çoğu zaman eğri; soğansız.",
     ring=YOK, volva=YOK,
     flesh="Açık kahve; hafif meni kokusu.",
     spores="Spor izi kahverengi. Sporlar 8–11 × 5,5–7 µm; yumrulu (köşeli-çıkıntılı).",
     reactions="—",
     lifestyle="Ektomikorizal", hosts="Söğüt ve kavak; kumlu topraklar",
     phenology="Eylül–Kasım",
     toxins=MUSKARIN + " (cinste yaygın)",
     tox_note="Russula türleriyle karıştırılmaması için: Inocybe'de şapka lifli, et esnektir; Russula'da şapka lifsiz, et tebeşir gibi kırılır.")

kart("psilocybe_semilanceata", author="(Fr.) P. Kumm.",
     cap="0,5–2,5 cm; sivri memecikli konik. Zeytin kahvesi – saman, nem çekici; yapışkan, soyulan deri.",
     gills="Sapa bağlı; gri, sonra mor-siyah.",
     stem="4–10 × 0,1–0,3 cm; ince, dalgalı, açık renkli; tabanı maviye dönebilir.",
     ring=YOK, volva=YOK,
     flesh="Çok ince.",
     spores="Spor izi mor-kahve. Sporlar 11–15 × 6,5–8,5 µm; elipsoit, çimlenme gözenekli.",
     reactions="—",
     lifestyle="Saprotrof", hosts="Çayır, mera; çürüyen ot kökleri (doğrudan gübrede değil)",
     phenology="Eylül–Kasım",
     toxins="Psilosibin ve psilosin",
     tox_note="Sanrı, kaygı, panik ve algı bozukluğu yapar. Küçük kahverengi çayır mantarları birbirine çok benzer.")

kart("entoloma_rhodopolium", author="(Fr.) P. Kumm.",
     cap="3–10 cm; dışbükey, sonra düz-çukur. Gri-kahve, nem çekici, kuruyunca ipeksi.",
     gills="Sapa girintili bağlı; beyazımsı, sonra pembe.",
     stem="5–10 × 0,5–1,5 cm; beyaz, içi boş, kırılgan.",
     ring=YOK, volva=YOK,
     flesh="İnce, beyaz; kokusuz ya da çamaşır suyu kokulu (f. nidorosum).",
     spores="Spor izi pembe. Sporlar 8–10,5 × 7–8 µm; köşeli.",
     reactions="—",
     lifestyle="Ektomikorizal", hosts="Kayın, gürgen, meşe",
     phenology="Ağustos–Ekim",
     toxins="Kesin bilinmiyor",
     tox_note="Mide-bağırsak zehirlenmesi yapar; muskarin benzeri belirtiler de bildirilmiştir.")

kart("leucocoprinus_birnbaumii", author="(Corda) Singer",
     cap="2–6 cm; yumurta, sonra çan biçimli. Limon sarısı, tozlu-pulcuklu; kenar çizgili.",
     gills="Serbest, sarı.",
     stem="4–8 × 0,2–0,5 cm; sarı, tabanı topuz gibi şişkin.",
     ring="Küçük, sarı, kolay kaybolan halka.", volva=YOK,
     flesh="İnce, sarımsı.",
     spores="Spor izi beyaz. Sporlar 8–11 × 5–7 µm; elipsoit, çimlenme gözenekli.",
     reactions="Sporlar dekstrinoit.",
     lifestyle="Saprotrof", hosts="Saksı toprağı, sera, kış bahçesi",
     phenology="Yıl boyu (kapalı ortamlarda)",
     toxins="Kesin bilinmiyor",
     tox_note="Saksı bitkisine zarar vermez; çocukların ve evcil hayvanların yemesi önlenmelidir.")

kart("helvella_crispa", author="(Scop.) Fr.",
     cap="2–5 cm; düzensiz eyer biçimli, loblar serbest ve dalgalı. Beyaz-krem.",
     gills="Lamel yok; sporlar şapka üst yüzündeki askuslarda oluşur.",
     stem="4–10 × 1–3 cm; beyaz, derin boyuna oluklu ve delikli.",
     ring=YOK, volva=YOK,
     flesh="İnce, kırılgan, mumsu.",
     spores="Sporlar 18–21 × 10–13 µm; elipsoit, bir iri yağ damlalı; askus başına 8 spor.",
     reactions="—",
     lifestyle="Saprotrof / mikorizal olabilir", hosts="Yapraklı orman, yol kenarı",
     phenology="Ağustos–Kasım",
     toxins="Kesin bilinmiyor (çiğken zehirli bileşikler)",
     tox_note="Çiğ ya da az pişmişken mide-bağırsak zehirlenmesi yapar; yenmesi önerilmez.")


# ---------------- 2. PARTİ (50): ilk partideki zehirlilerle karıştırılan yenir türler ----------------
import sys as _sys
_sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mikoloji_parti2  # noqa: E402
mikoloji_parti2.ekle(kart)
import mikoloji_parti3  # noqa: E402
mikoloji_parti3.ekle(kart)
import mikoloji_parti4  # noqa: E402
mikoloji_parti4.ekle(kart)
import mikoloji_parti5  # noqa: E402
mikoloji_parti5.ekle(kart)
import mikoloji_parti6  # noqa: E402
mikoloji_parti6.ekle(kart)
import mikoloji_parti7  # noqa: E402
mikoloji_parti7.ekle(kart)
import mikoloji_parti8  # noqa: E402
mikoloji_parti8.ekle(kart)
import mikoloji_parti9  # noqa: E402
mikoloji_parti9.ekle(kart)
import mikoloji_parti10  # noqa: E402
mikoloji_parti10.ekle(kart)
import mikoloji_parti11  # noqa: E402
mikoloji_parti11.ekle(kart)
import mikoloji_parti12  # noqa: E402
mikoloji_parti12.ekle(kart)
import mikoloji_parti13  # noqa: E402
mikoloji_parti13.ekle(kart)
import mikoloji_parti14  # noqa: E402
mikoloji_parti14.ekle(kart)
import mikoloji_parti15  # noqa: E402
mikoloji_parti15.ekle(kart)
import mikoloji_parti16  # noqa: E402
mikoloji_parti16.ekle(kart)
import mikoloji_parti21  # noqa: E402
mikoloji_parti21.ekle(kart)
import mikoloji_parti17  # noqa: E402
mikoloji_parti17.ekle(kart)
import mikoloji_parti18  # noqa: E402
mikoloji_parti18.ekle(kart)
import mikoloji_parti19  # noqa: E402
mikoloji_parti19.ekle(kart)


def turkiye_kaydi():
    kayit = {}
    with open(os.path.join(ROOT, "training", "tr_adlari_kitap.tsv"), encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            s = r["sayfa"].strip()
            kayit[r["id"]] = "Türkiye Mantarları Listesi'nde kayıtlı (Sesli vd. 2020" + (f", s. {s})" if s.isdigit() else ")")
    with open(os.path.join(ROOT, "training", "kaynak", "sesli2005_turkiye.tsv"), encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            kayit.setdefault(r["id"], "Türkiye kontrol listesinde kayıtlı (Sesli & Denchev 2005)")
    mly = set()
    with open(os.path.join(ROOT, "training", "mly_turkiye.tsv"), encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            mly.add(r["latince"].strip().lower())
    return kayit, mly


def main():
    with open(os.path.join(ROOT, "app/src/main/assets/species.tsv"), encoding="utf-8") as f:
        sp = {r["id"]: r for r in csv.DictReader(f, delimiter="\t")}
    eksik = [s for s in K if s not in sp]
    assert not eksik, f"species.tsv'de olmayan türler: {eksik}"
    kayit, mly = turkiye_kaydi()
    import mikoloji_duzeltme
    with open(os.path.join(ROOT, "training/mikoloji_kaynaklar.tsv"), encoding="utf-8") as f:
        kaynaklar = {r["id"]: r["kaynaklar"].split(",") for r in csv.DictReader(f, delimiter="\t")}
    # Klofac & Krisai-Greilhuber 2018 (Avrupa gözenekli Boletales anahtarı): spor ölçüsü ve kimyasal tepkiler
    kf = os.path.join(ROOT, "training/kaynak/klofac_ekleri.tsv")
    for r in csv.DictReader(open(kf, encoding="utf-8"), delimiter="\t"):
        kw = K.get(r["id"])
        if kw is None:
            continue
        if r["sporlar"] and "µm" not in kw.get("spores", ""):
            ek = "Sporlar " + r["sporlar"] + (", " + r["q"] if r["q"] else "") + " (Klofac 2018)."
            kw["spores"] = (kw.get("spores", "").rstrip() + " " + ek).strip()
        if r["tepkiler"]:
            ek = "Kimyasal tepkiler (Klofac 2018): " + r["tepkiler"] + "."
            kw["reactions"] = (kw.get("reactions", "").rstrip() + " " + ek).strip()
        kaynaklar.setdefault(r["id"], [])
        if "Klofac" not in kaynaklar[r["id"]]:
            kaynaklar[r["id"]].append("Klofac")
    tr_ek, kaynak = mikoloji_duzeltme.uygula(K, kaynaklar)
    import mikoloji_parti20
    n_kalip = mikoloji_parti20.ekle_eksik(K)
    # MykoWeb (Kaliforniya mantarları) tür sayfalarından spor ölçüleri; yalnızca ölçüsü olmayan kartlara
    mf = os.path.join(ROOT, "training/kaynak/mykoweb_ekleri.tsv")
    for r in csv.DictReader(open(mf, encoding="utf-8"), delimiter="\t"):
        kw = K.get(r["id"])
        if kw is None or not r["sporlar"] or "µm" in kw.get("spores", ""):
            continue
        kw["spores"] = (kw.get("spores", "").rstrip() + " Sporlar " + r["sporlar"] + " (MykoWeb, Kaliforniya örnekleri).").strip()
        onceki = kaynak.get(r["id"], "")
        kaynak[r["id"]] = (onceki + ", " if onceki else "") + "MykoWeb – California Fungi (Wood & Stevens)"
    # Wikipedia Mycomorphbox: kalıp kartlarda lamel bağlanışı, halka/volva ve spor izi rengi (yapısal değerler; metin alınmaz)
    LAMEL = {"adnate": "sapa bitişik", "adnexed": "sapa dar bitişik", "decurrent": "sapa inen", "subdecurrent": "sapa hafif inen",
             "emarginate": "çentikli", "sinuate": "çentikli (girintili)", "free": "serbest", "seceding": "saptan ayrılan"}
    SAP = {"bare": "Halka ve volva yok.", "ring": "Sapta halka var; volva yok.", "volva": "Tabanda volva var; halka yok.",
           "ring and volva": "Sapta halka, tabanda volva var.", "cortina": "Gençken örümcek ağı gibi örtü (kortina) bulunur."}
    RENK = {"white": "beyaz", "cream": "krem", "buff": "devetüyü", "yellow": "sarı", "yellow-orange": "sarı-turuncu", "yellow-brown": "sarı-kahve",
            "ochre": "okra", "tan": "açık kahve", "brown": "kahve", "reddish-brown": "kızıl kahve", "pinkish-brown": "pembemsi kahve",
            "pink": "pembe", "salmon": "somon", "olive": "zeytin", "olive-brown": "zeytin kahvesi", "green": "yeşil", "purple": "mor",
            "purple-brown": "mor-kahve", "purple-black": "mor-siyah", "blackish-brown": "siyahımsı kahve", "black": "siyah"}
    n_morf = 0
    for r in csv.DictReader(open(os.path.join(ROOT, "training/kaynak/mycomorphbox.tsv"), encoding="utf-8"), delimiter="\t"):
        kw = K.get(r["id"])
        if kw is None or kw.get("_durum") != "kalip":
            continue
        ek = []
        lam = [LAMEL[x] for x in r["whichGills"].split("/") if x in LAMEL]
        if lam and "gills" in r["hymeniumType"]:
            ek.append(("gills", "Lamel bağlanışı: " + " veya ".join(lam) + "."))
        sap = [SAP[x] for x in r["stipeCharacter"].split("/") if x in SAP]
        if len(sap) == 1:
            ek.append(("ring", sap[0]))
        rk = [RENK[x] for x in r["sporePrintColor"].split("/") if x in RENK]
        if rk and "Spor izi" not in kw.get("spores", ""):
            ek.append(("spores", "Spor izi: " + " ile ".join(rk) + " arası." if len(rk) > 1 else "Spor izi: " + rk[0] + "."))
        if not ek:
            continue
        for alan, metin in ek:
            kw[alan] = (kw.get(alan, "").rstrip() + " " + metin).strip()
        onceki = kaynak.get(r["id"], "")
        kaynak[r["id"]] = (onceki + ", " if onceki else "") + "Wikipedia (Mycomorphbox, CC BY-SA 4.0)"
        n_morf += 1
    print("Mycomorphbox eklenen kalıp kart:", n_morf)
    # FungalTraits (Põlme vd. 2020): kalıp kartlarda cins düzeyinde yaşam biçimi ve çürüklük tipi
    YASAM = {"ectomycorrhizal": "ektomikorizal (ağaç kökleriyle ortak yaşar)", "wood_saprotroph": "odun çürükçülü",
             "litter_saprotroph": "döküntü (yaprak/ibre) çürükçülü", "soil_saprotroph": "toprak çürükçülü", "dung_saprotroph": "gübre çürükçülü",
             "plant_pathogen": "bitki paraziti", "mycoparasite": "başka mantarlar üzerinde parazit", "moss_symbiont": "yosunlarla ilişkili",
             "animal_parasite": "hayvan (böcek) paraziti", "lichenized": "likenleşmiş", "lichen_parasite": "liken paraziti",
             "unspecified_saprotroph": "çürükçül"}
    CURUK = {"white_rot": "beyaz çürüklük", "white-rot": "beyaz çürüklük", "brown_rot": "esmer çürüklük", "soft_rot": "yumuşak çürüklük"}
    ftr = {r["cins"]: r for r in csv.DictReader(open(os.path.join(ROOT, "training/kaynak/fungaltraits_cins.tsv"), encoding="utf-8"), delimiter="\t")}
    n_ft = 0
    for sid, kw in K.items():
        if kw.get("_durum") != "kalip":
            continue
        r = ftr.get(sp[sid]["taxon"].split()[0])
        if not r or r["primary_lifestyle"] not in YASAM:
            continue
        m = "Cins düzeyinde yaşam biçimi: " + YASAM[r["primary_lifestyle"]] + (", " + CURUK[r["decay_type"]] + " yapar" if r["decay_type"] in CURUK else "") + " (FungalTraits)."
        kw["lifestyle"] = (kw.get("lifestyle", "").rstrip() + " " + m).strip()
        onceki = kaynak.get(sid, "")
        kaynak[sid] = (onceki + ", " if onceki else "") + "FungalTraits (Põlme vd. 2020)"
        n_ft += 1
    print("FungalTraits eklenen kalıp kart:", n_ft)
    import mikoloji_otomatik
    n_ozet = mikoloji_otomatik.ekle(K)
    out = os.path.join(ROOT, "app/src/main/assets/mikoloji.tsv")
    with open(out, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_NONE, escapechar="\\")
        w.writerow(["id", *COLS[:14], "turkiye", *COLS[14:], "kaynak", "status"])
        for sid, kw in K.items():
            tr = kayit.get(sid)
            if not tr and sp[sid]["taxon"].lower() in mly:
                tr = "Türkiye'den gözlem kaydı var (Mantarlı Yaşam)"
            if sid in tr_ek:
                tr = (tr + ". " + tr_ek[sid]) if tr else tr_ek[sid]
            tr = tr or "Türkiye kaydı bulunamadı"
            row = [kw.get(c, "") for c in COLS]
            for v in row:
                assert "\t" not in v and "\n" not in v
            w.writerow([sid, *row[:14], tr, *row[14:], kaynak.get(sid, ""), kw.get("_durum", "taslak")])
    print(f"{len(K)} kart yazıldı ({n_kalip} kalıp, {n_ozet} özet): {out}")


if __name__ == "__main__":
    main()
