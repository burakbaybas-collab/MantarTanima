# FungiLens – bilgi kaynakları ve kullanım ilkeleri

Bu dosya, mikolojik kartlarda, yenebilirlik kararlarında ve tür ekleme seçiminde kullanılan kaynakları listeler.
Kapsam matrisi: `training/kaynak/kapsam.tsv` (`python training/kaynak_kapsam.py <metin_klasörü>` ile yeniden üretilir).
Hiçbir kaynakta geçmeyen türler: `training/kaynak/kaynaksiz_turler.tsv`.

## Kaynaklar (kısa ad → künye, ne için kullanılır)

### Yenebilirlik ve zehirlilik (öncelik sırası)
1. **DGfM-zehirli / DGfM-yenir / DGfM-tartışmalı** – DGfM Fachausschuss Pilzverwertung und Toxikologie, Giftpilze nach Taxa (01.06.2026),
   Positivliste der Speisepilze (01.05.2026), Pilze mit uneinheitlich beurteiltem Speisewert (01.05.2026). Zehirli listede olan tür uygulamada
   asla yenir gösterilmez. Güvenli listede olup bizde yenmez olan türler temkin gereği yükseltilmez, karta not düşülür.
   **VAPKO2024** – VAPKO (İsviçre resmî mantar kontrol organları birliği), *Giftpilzliste / Liste des champignons vénéneux* (sürüm 10.01.2024,
   K. Schenk). Kontrolörlerin sınavında "eleyici" sayılan 15 tür + 3 grup (bütün Inocybe, Macrolepiota dışındaki Lepiota, küçük beyaz Clitocybe)
   ve 5 puan düşüren 18 tür + 3 grup. DGfM ile aynı öncelikte kullanılır. Karşılaştırma (2026-12-09): listedeki 34 türün 30.u uygulamada var, 29.u zehirli/ölümcül;
   tek fark Caloboletus radicans (bizde yenmez). Uygulamada olmayanlar: Inocybe fibrosa, Tricholoma filamentosum,
   Imperator torosus, Paralepistopsis amoenolens.
   **Madrid-RD30/2009** – Comunidad de Madrid, *Setas no comercializables* (Real Decreto 30/2009'a göre satılamayan 88 tür/cins).
   Karşılaştırma (2026-12-09): uygulamada olan türlerin hiçbiri bizde yenir değil; 7'si bizde "yenmez" (Clitocybe nebularis, Conocybe apala,
   Pholiota squarrosa, Stropharia cyanea, Coprinopsis romagnesiana, Hypholoma lateritium, Protostropharia semiglobata). Liste "satılamaz"
   listesidir, hepsi zehirli demek değildir. Uygulamada olmayan zehirliler: Paralepistopsis amoenolens ve P. acromelalga, Chlorophyllum
   venenatum, Tricholoma filamentosum ve T. josserandii, Amanita porrinensis, Rubroboletus pulchrotinctus, Entoloma niphoides.
   **NAMA2018-2020** – Beug, M.W. 2021, *Summary of the Poisoning Reports in the NAMA Mushroom Poisoning Case Registry: 2018 through 2020*,
   McIlvainea 30. Vaka kayıtlarıdır (tek vaka = tek kişinin tepkisi olabilir): yenir türlerde bile çiğ/az pişmiş/alkolle/bozulmuş tüketimde
   şikâyet bildirilmiştir. Etiket değiştirmek için değil, kartlardaki "iyi pişirin / alkolle almayın / tazeyken tüketin" uyarıları için kullanılır.
   **ÇinCDC2024** – Li vd. 2025, *Mushroom Poisoning Outbreaks — China, 2024*, China CDC Weekly 7(19): 645–649. Doğu Asya zehirli türleri;
   adı geçen 22 türün 5'i uygulamada var ve hepsi zehirli/ölümcül. Asya genişletmesi için aday: Amanita exitialis, A. subpallidorosea,
   A. molliuscula, Galerina sulciceps, Russula subnigricans, Amanita oberwinklerana, A. pseudoporphyria.
2. **BfR2005** – Liebenow, Hahn & Michalak, *Risiko Pilze – Einschätzung und Hinweise*, BfR. Sendromlar, gecikme süreleri, ilk yardım.
3. **Graeme2014** – Graeme, K.A. 2014, *Mycetism: a review of the recent literature*, J. Med. Toxicol. Yeni sendromlar (Proxima/A. smithiana, eritromelalji, Trogia, R. subnigricans).
4. **Liu2021** – Liu vd., *Reviewing the World's Edible Mushroom Species* (Ek 1, küresel liste). YALNIZCA uyarı için: "P/U" sonucu yenir türü düşürmeye
   yeter; "E1" sonucu bir türü yükseltmeye YETMEZ (listede Pleurocybella porrigens bile E1'dir).
5. **Terzi2021** – Terzi, Â. 2021, *Kelimeler-Zehirler: Türkçede makro mantar adları*, Türk Dili 840. Yöre adları; çelişen yenebilirlik iddiaları alınmaz.
6. Kullanıcı (uzman) bilgisi ve Mantarlı Yaşam notları – ör. Pluteus cervinus yenmez.

### Tanım, ölçü ve ekoloji
- **FTE / FTE-çark** – Læssøe, Petersen, Frøslev & Heilmann-Clausen, *Keys to the fungi of temperate Europe* (2024–2025): hygrocyboids, tricholomatoids,
  gomphidioids, paxilloids, truffles, Geastrum, Tulostoma, saplı Thelephoraceae; ve tanı çarkları. Spor ölçüleri ve ayırt edici özellikler.
- **Klofac2018** – Klofac & Krisai-Greilhuber 2018, *Revised key for … European Boletales with tubulate hymenophore*, Österr. Z. Pilzk. 27: 81–303.
  Bolet spor ölçüleri, kimyasal tepkiler, güncel adlar.
- **Hall2003** (Edible and Poisonous Mushrooms of the World), **Harris2014**, **Jordan2015**, **McKnight1987** (Peterson), **OGM2023** (Türkiye ve Akdeniz
  yenen mantarları), **Ohio**, **Missouri**, **Mekong2014**, **Book1**, **CREAM**, **HealingMushrooms**, **Leacock**, **Cornell-eski**, **Cins-tablosu**.
- Web (indirme: `.github/workflows/kaynak-indir.yml`, robots.txt'e uyarak): **PNW Key Council** (svims.ca/council), **MykoWeb** Kaliforniya anahtarları
  (Thiers bolet anahtarı dahil), **MycoKey** cins tanımları. mycodb.fr robots.txt ile kapalı olduğundan kullanılmaz.

- **Mycomorphbox** – İngilizce Wikipedia tür sayfalarındaki yapısal özellik kutusu (himenyum tipi, şapka biçimi, lamel bağlanışı, halka/volva,
  spor izi rengi, yaşam biçimi, yenebilirlik); 887 türde var (`training/kaynak/mycomorphbox.tsv`, `mycomorphbox_getir.py`). İçerik CC BY-SA 4.0:
  yalnızca yapısal değerler kullanılır ve kartta kaynak gösterilir. Yenebilirlik değeri KARAR için kullanılmaz, yalnızca çelişki denetimi için.

- **FungalTraits** – Põlme vd. 2020, *FungalTraits: a user-friendly traits database of fungi and fungus-like stramenopiles*, Fungal Diversity
  105: 1–16 (doi:10.1007/s13225-020-00466-2). Cins düzeyinde yaşam biçimi, çürüklük tipi, meyve gövdesi ve himenyum tipi; uygulamadaki 686 cinsin
  631'i bulundu (`training/kaynak/fungaltraits_cins.tsv`). Cins düzeyi bilgidir: kartta "cins düzeyinde" diye belirtilir; tür düzeyi kaynak varsa o geçerlidir.

- **Cins monografileri ve anahtarlar** (zor cinslerde tür ayrımı ve ölçüler için): hebeloma.org (135 güncel Hebeloma türü, tür tanımları ve
  dağılım); Funga Nordica *Russula* anahtarı (Knudsen, Ruotsalainen & Vauras 2008: spor izi renk kodları, tat, koku, kimyasal tepkiler);
  De Lange vd. 2023, *Russula subgenus Compactae in Europe revised*, Persoonia 51: 152–193 (R. nigricans grubu: yeni türler ve eş anlamlılar);
  Russulales News (muse.it: Lactarius sect. Deliciosi ve K. Amerika Russula anahtarları).

### Türkiye kayıtları
- **Sesli2005** – Sesli, E. & Denchev, C.M. 2005, *Checklists of the myxomycetes and macromycetes in Turkey*, Mycologia Balcanica 2: 119–160.
  1915–2005 arası 294 yayından 1.778 tür (177 miksomiset, 1.601 makromantar) ve eş anlamlılar dizini. Uygulamadaki 800 türle eşleşti
  (`training/kaynak/sesli2005_turkiye.tsv`, üretim: eş anlamlılar dahil ad eşleştirme). Kullanım: kartlardaki "Türkiye" satırı ve bölge
  önceliğinde Türkiye'de "görülür" sayılan türler. Yenebilirlik bilgisi içermez.
- **Sesli vd. 2020** (*Türkiye Mantarları Listesi*, kitap) ve Mantarlı Yaşam kayıtları – Türkçe adlar ve güncel Türkiye kayıtları.

## İlkeler
- Metin kopyalanmaz; bilgi kendi cümlelerimizle ve kaynak adıyla karta yazılır. Fotoğraflar kullanılmaz.
- Kaynaklar çelişirse temkinli olan seçilir (yenmez > dikkatle yenir > yenir) ve karta not düşülür.
- Kartın "kaynak" satırına kullanılan kaynakların künyesi yazılır (`training/mikoloji_kaynaklar.tsv`, `mikoloji_duzeltme.KAYNAK_ADI`).

## Yeni tür ekleme (E-11 ve sonrası)
1. Aday türün kapsam matrisinde en az bir tanım/ölçü kaynağı ve yenebilirlik kararı için en az bir kaynak bulunmalı.
   Kaynaksız adaylar ancak yeterli fotoğraf varsa ve "yenmez" olarak eklenebilir; yenir/dikkatle yenir işaretlenemez.
2. Yenebilirlik sırası: DGfM zehirli listesi → DGfM tartışmalı → BfR/Graeme → bölgesel rehber (Avrupa: FTE/Jordan/Harris; K. Amerika: McKnight, PNW,
   MykoWeb; Türkiye: OGM) → Liu (yalnızca uyarı).
3. Ölü/ölümcül türlerle karışabilen cinsler (Amanita, Lepiota, Galerina, Conocybe, Cortinarius, Inocybe, Entoloma, Gyromitra) kaynak yoksa zehirli işaretlenir.
4. Yeni kaynak geldikçe `kaynak_kapsam.py` yeniden çalıştırılır; kaynaksız listedeki zehirli ve yenir türlere öncelik verilir.
