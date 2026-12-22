"""E-14 bitki patojeni mantar kayıtları (103 tür; Claviceps purpurea ve Mycosarcoma maydis katalogda zaten var).

Yazdıkları:
  app/src/main/assets/species.tsv, i18n/*/species.tsv  (101 yeni satır; tanım, konukçu, korunma notu)
  app/src/main/assets/taxonomy.tsv                     (eksik olanlar)
  app/src/main/assets/patojen.tsv                      (103 tür: grup, konukçu; uygulamada "Bitki Patojeni Mantarlar" bölümü)
  app/src/main/assets/i18n/names.tsv                   (İngilizce yaygın adı olanlar)
Ardından kökten: python training/yeni_dil_alanlar.py (17 yeni dilde mevsim ve spor izi çevirisi).
Tekrar çalıştırılabilir: aynı kimlikli eski satırlar önce silinir.

Dil sırası (10'lu listeler): tr, en, de, fr, it, es, zh, ru, pl, uk. Diğer 17 dilde serbest metin İngilizce kalır.
"""
import csv, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "app/src/main/assets")
L10 = ["en", "de", "fr", "it", "es", "zh", "ru", "pl", "uk"]
L17 = ["ja", "pt", "cs", "ko", "nl", "sv", "fi", "hu", "ro", "bg", "el", "az", "ka", "uz", "kk", "ky", "tk"]
MEVCUT = {"claviceps_purpurea", "mycosarcoma_maydis"}  # kayıtları değişmez, yalnız patojen.tsv'ye girer


def L(*a):
    assert len(a) == 10, a[0]
    return list(a)


# ---------------------------------------------------------------- belirti tanımları (description)
TANIM = {
    "kul": L("Külleme etkeni. Yaprakların üst yüzünde, sonra sap ve sürgünlerde beyaz-gri, unlu bir örtü oluşur; yaz sonunda bu örtünün içinde toplu iğne başı kadar siyah noktacıklar (kazmotesyumlar) belirir.",
             "Powdery mildew. A white to grey, flour-like coating forms on the upper leaf surface, later on stems and shoots; in late summer tiny black dots (chasmothecia) appear within it.",
             "Echter Mehltau. Weißgrauer, mehliger Belag auf der Blattoberseite, später an Stängeln und Trieben; im Spätsommer winzige schwarze Pünktchen (Chasmothecien) darin.",
             "Oïdium. Feutrage blanc-gris, farineux, sur la face supérieure des feuilles puis sur les tiges et pousses ; en fin d'été apparaissent de minuscules points noirs (chasmothèces).",
             "Mal bianco (oidio). Patina bianco-grigia farinosa sulla pagina superiore delle foglie, poi su fusti e germogli; a fine estate compaiono minuscoli punti neri (casmoteci).",
             "Oídio. Capa blanca-grisácea y harinosa en el haz de las hojas, luego en tallos y brotes; a finales de verano aparecen diminutos puntos negros (casmotecios).",
             "白粉病菌。叶片正面先出现白色至灰白色粉状层，随后蔓延至茎和嫩梢；夏末粉层中出现针尖大小的黑色小点（闭囊壳）。",
             "Мучнистая роса. На верхней стороне листьев, затем на стеблях и побегах — белый или сероватый мучнистый налёт; в конце лета в нём появляются мелкие чёрные точки (хазмотеции).",
             "Mączniak prawdziwy. Biało-szary, mączysty nalot na górnej stronie liści, potem na łodygach i pędach; pod koniec lata pojawiają się w nim drobne czarne kropki (chasmotecja).",
             "Борошниста роса. На верхньому боці листків, потім на стеблах і пагонах — білий або сіруватий борошнистий наліт; наприкінці літа в ньому з'являються дрібні чорні цятки (хазмотеції)."),
    "kul_alt": L("Külleme etkeni. Örtü çoğunlukla yaprağın alt yüzünde, seyrek ve lekeler hâlindedir; sonbaharda iğne gibi uzantılı, önce sarı sonra siyah noktacıklar (kazmotesyumlar) belirgindir.",
                 "Powdery mildew. The coating is mostly on the leaf underside, thin and patchy; in autumn conspicuous dots (chasmothecia) with needle-like appendages turn from yellow to black.",
                 "Echter Mehltau. Belag meist blattunterseits, dünn und fleckig; im Herbst auffällige, erst gelbe, dann schwarze Pünktchen (Chasmothecien) mit nadelartigen Anhängseln.",
                 "Oïdium. Feutrage surtout à la face inférieure, mince et en plaques ; en automne, points (chasmothèces) jaunes puis noirs, à appendices en aiguille.",
                 "Mal bianco. Patina soprattutto sulla pagina inferiore, sottile e a chiazze; in autunno punti (casmoteci) prima gialli poi neri, con appendici aghiformi.",
                 "Oídio. Capa sobre todo en el envés, fina y en manchas; en otoño, puntos (casmotecios) primero amarillos y luego negros, con apéndices aciculares.",
                 "白粉病菌。粉层多在叶背，稀薄成斑；秋季可见带针状附属丝的小点（闭囊壳），先黄后黑。",
                 "Мучнистая роса. Налёт в основном на нижней стороне листа, тонкий, пятнами; осенью заметны точки (хазмотеции) с игловидными придатками, сначала жёлтые, затем чёрные.",
                 "Mączniak prawdziwy. Nalot głównie na spodzie liścia, cienki i plamisty; jesienią wyraźne kropki (chasmotecja) z igiełkowatymi przyczepkami, najpierw żółte, potem czarne.",
                 "Борошниста роса. Наліт переважно на нижньому боці листка, тонкий, плямами; восени помітні цятки (хазмотеції) з голчастими придатками, спершу жовті, потім чорні."),
    "pas_tur": L("Pas etkeni. Yaprağın alt yüzünde sarı-turuncu, toz bırakan küçük püstüller, üst yüzünde bunlara karşılık gelen sarımsı lekeler oluşur; sonbaharda püstüller koyu kahve-siyaha döner.",
                 "Rust. Small yellow-orange, powdery pustules form on the leaf underside, with matching yellowish spots above; in autumn the pustules turn dark brown to black.",
                 "Rost. Kleine gelborange, stäubende Pusteln auf der Blattunterseite, oberseits entsprechende gelbliche Flecken; im Herbst werden die Pusteln dunkelbraun bis schwarz.",
                 "Rouille. Petites pustules jaune orangé, pulvérulentes, à la face inférieure, avec des taches jaunâtres correspondantes dessus ; en automne les pustules deviennent brun foncé à noires.",
                 "Ruggine. Piccole pustole giallo-arancio polverulente sulla pagina inferiore, con macchie giallastre corrispondenti sopra; in autunno le pustole diventano bruno scuro o nere.",
                 "Roya. Pequeñas pústulas amarillo-anaranjadas y pulverulentas en el envés, con manchas amarillentas en el haz; en otoño las pústulas se vuelven pardo oscuras a negras.",
                 "锈菌。叶背出现黄橙色、散粉的小孢子堆，叶面对应处有黄色斑；秋季孢子堆变为深褐色至黑色。",
                 "Ржавчина. На нижней стороне листа мелкие жёлто-оранжевые пылящие подушечки, сверху соответствующие желтоватые пятна; осенью подушечки становятся тёмно-бурыми или чёрными.",
                 "Rdza. Na spodzie liścia drobne żółtopomarańczowe, pylące skupienia zarodników, na wierzchu odpowiadające im żółtawe plamy; jesienią skupienia ciemnieją do brunatnoczarnych.",
                 "Іржа. На нижньому боці листка дрібні жовто-помаранчеві пилкі подушечки, згори відповідні жовтуваті плями; восени подушечки стають темно-бурими або чорними."),
    "pas_kah": L("Pas etkeni. Yapraklarda, saplarda ve damarlar boyunca kahverengi ya da çikolata renginde, toz bırakan püstüller; çevrelerinde çoğu zaman sarımsı bir hale bulunur.",
                 "Rust. Brown to chocolate-coloured, powdery pustules on leaves, stalks and along the veins, often surrounded by a yellowish halo.",
                 "Rost. Braune bis schokoladenfarbene, stäubende Pusteln auf Blättern, Stielen und entlang der Adern, oft mit gelblichem Hof.",
                 "Rouille. Pustules brunes à chocolat, pulvérulentes, sur les feuilles, les pétioles et le long des nervures, souvent entourées d'un halo jaunâtre.",
                 "Ruggine. Pustole brune o color cioccolato, polverulente, su foglie, piccioli e lungo le nervature, spesso con alone giallastro.",
                 "Roya. Pústulas pardas a color chocolate, pulverulentas, en hojas, pecíolos y a lo largo de los nervios, a menudo con un halo amarillento.",
                 "锈菌。叶片、叶柄及叶脉上出现褐色至巧克力色的散粉孢子堆，周围常有黄色晕圈。",
                 "Ржавчина. Бурые или шоколадные пылящие подушечки на листьях, черешках и вдоль жилок, часто с желтоватым ореолом.",
                 "Rdza. Brązowe do czekoladowych, pylące skupienia zarodników na liściach, ogonkach i wzdłuż nerwów, często z żółtawą obwódką.",
                 "Іржа. Бурі або шоколадні пилкі подушечки на листках, черешках і вздовж жилок, часто з жовтуватим ореолом."),
    "pas_kabarik": L("Pas etkeni. Yaprağın alt yüzünde kabarık, sert, pembemsi-kahve püstüller; üst yüzde sarı-turuncu lekeler. Ağır bulaşmada yapraklar kuruyup dökülür.",
                     "Rust. Raised, firm, pinkish-brown pustules on the leaf underside and yellow-orange spots above. Heavily infected leaves wither and drop.",
                     "Rost. Erhabene, feste, rosabraune Pusteln blattunterseits, oberseits gelborange Flecken. Stark befallene Blätter vertrocknen und fallen ab.",
                     "Rouille. Pustules saillantes, fermes, brun rosé à la face inférieure et taches jaune orangé dessus. Les feuilles très atteintes se dessèchent et tombent.",
                     "Ruggine. Pustole rilevate, sode, bruno-rosate sulla pagina inferiore e macchie giallo-arancio sopra. Le foglie molto colpite seccano e cadono.",
                     "Roya. Pústulas elevadas, firmes, pardo rosadas en el envés y manchas amarillo-anaranjadas en el haz. Las hojas muy afectadas se secan y caen.",
                     "锈菌。叶背生凸起、坚实的粉褐色孢子堆，叶面有黄橙色斑；重病叶片枯萎脱落。",
                     "Ржавчина. На нижней стороне листа выпуклые плотные розовато-бурые подушечки, сверху жёлто-оранжевые пятна. Сильно поражённые листья засыхают и опадают.",
                     "Rdza. Na spodzie liścia wypukłe, twarde, różowobrązowe skupienia zarodników, na wierzchu żółtopomarańczowe plamy. Silnie porażone liście zasychają i opadają.",
                     "Іржа. На нижньому боці листка опуклі щільні рожево-бурі подушечки, згори жовто-помаранчеві плями. Сильно уражені листки засихають і опадають."),
    "pas_mor": L("Pas etkeni. Yaprağın üst yüzünde mor-kırmızı lekeler, alt yüzünde önce sarı-turuncu, sonbaharda siyah püstüller oluşur.",
                 "Rust. Purple-red spots on the upper leaf surface; on the underside pustules are first yellow-orange, then black in autumn.",
                 "Rost. Violettrote Flecken auf der Blattoberseite; unterseits Pusteln zuerst gelborange, im Herbst schwarz.",
                 "Rouille. Taches rouge violacé sur la face supérieure ; dessous, pustules d'abord jaune orangé puis noires en automne.",
                 "Ruggine. Macchie rosso-violacee sulla pagina superiore; sotto, pustole prima giallo-arancio, in autunno nere.",
                 "Roya. Manchas rojo-violáceas en el haz; en el envés, pústulas primero amarillo-anaranjadas y en otoño negras.",
                 "锈菌。叶面出现紫红色斑，叶背孢子堆先为黄橙色，秋季变黑。",
                 "Ржавчина. Пурпурно-красные пятна на верхней стороне листа; снизу подушечки сначала жёлто-оранжевые, осенью чёрные.",
                 "Rdza. Purpurowoczerwone plamy na wierzchu liścia; na spodzie skupienia zarodników najpierw żółtopomarańczowe, jesienią czarne.",
                 "Іржа. Пурпурово-червоні плями на верхньому боці листка; знизу подушечки спершу жовто-помаранчеві, восени чорні."),
    "pas_kadeh": L("Pas etkeni (ekidyum evresi). Yaprağın alt yüzünde halka ya da öbek hâlinde dizilmiş, turuncu-sarı, ağzı tırtıklı küçük kadehler; üst yüzde sarımsı ya da mor kenarlı lekeler. Yaprak sapı ve gövdede şişkinlik yapabilir.",
                   "Rust (aecial stage). Small orange-yellow cups with toothed rims, arranged in rings or clusters on the leaf underside; yellowish or purple-edged spots above. Can cause swellings on stalks and stems.",
                   "Rost (Aecienstadium). Kleine orangegelbe Becherchen mit gezähntem Rand, in Ringen oder Gruppen blattunterseits; oberseits gelbliche oder violett umrandete Flecken. Kann Stiele und Stängel anschwellen lassen.",
                   "Rouille (stade écidien). Petites coupes jaune orangé à bord denté, en anneaux ou en groupes à la face inférieure ; taches jaunâtres ou bordées de pourpre dessus. Peut déformer pétioles et tiges.",
                   "Ruggine (stadio ecidico). Piccole coppette giallo-arancio a margine dentellato, in anelli o gruppi sulla pagina inferiore; macchie giallastre o bordate di viola sopra. Può gonfiare piccioli e fusti.",
                   "Roya (fase ecidial). Pequeñas copas amarillo-anaranjadas de borde dentado, en anillos o grupos en el envés; manchas amarillentas o con borde púrpura en el haz. Puede hinchar pecíolos y tallos.",
                   "锈菌（锈子器阶段）。叶背生成环状或簇生的橙黄色小杯状体，杯口有齿；叶面有黄色或紫边斑。可使叶柄和茎肿胀。",
                   "Ржавчина (эцидиальная стадия). Мелкие оранжево-жёлтые бокальчики с зубчатым краем, кольцами или группами на нижней стороне листа; сверху желтоватые или с пурпурной каймой пятна. Может вызывать вздутия черешков и стеблей.",
                   "Rdza (stadium ecjalne). Drobne pomarańczowożółte miseczki o ząbkowanym brzegu, w pierścieniach lub skupieniach na spodzie liścia; na wierzchu żółtawe lub fioletowo obrzeżone plamy. Może powodować zgrubienia ogonków i łodyg.",
                   "Іржа (еціальна стадія). Дрібні помаранчево-жовті келишки із зубчастим краєм, кільцями або групами на нижньому боці листка; згори жовтуваті або з пурпуровою облямівкою плями. Може спричиняти здуття черешків і стебел."),
    "pas_ardic": L("Ardıç pası. İlkbaharda ardıç dallarında yağmurla şişen turuncu, jelatinimsi dil ya da boynuzlar çıkar. Yazın ikinci konukçunun yaprak üstünde turuncu-kırmızı lekeler, altında püskül ya da boynuz biçimli kahverengi çıkıntılar oluşur.",
                   "Juniper rust. In spring, orange jelly-like tongues or horns swell on juniper branches after rain. In summer the alternate host shows orange-red spots on the upper leaf surface and brown tufted or horn-like outgrowths beneath.",
                   "Wacholderrost. Im Frühjahr quellen an Wacholderzweigen nach Regen orange, gallertartige Zungen oder Hörnchen hervor. Im Sommer zeigt der Zwischenwirt orangerote Flecken oberseits und braune, büschel- oder hornförmige Auswüchse unterseits.",
                   "Rouille du genévrier. Au printemps, des languettes ou cornes orange gélatineuses gonflent sur les rameaux de genévrier après la pluie. En été, l'hôte alternant porte des taches rouge orangé dessus et des excroissances brunes en houppes ou en cornes dessous.",
                   "Ruggine del ginepro. In primavera, dopo la pioggia, sui rami di ginepro si gonfiano linguette o cornetti arancioni gelatinosi. In estate l'ospite alternativo mostra macchie rosso-arancio sopra ed escrescenze brune a ciuffo o a corno sotto.",
                   "Roya del enebro. En primavera, tras la lluvia, se hinchan en las ramas del enebro lengüetas o cuernos anaranjados gelatinosos. En verano el hospedante alterno muestra manchas rojo-anaranjadas en el haz y excrecencias pardas en penacho o cuerno en el envés.",
                   "桧锈菌。春季雨后刺柏枝上胀出橙色胶质舌状或角状体；夏季转主寄主叶面出现橙红色斑，叶背生褐色簇状或角状突起。",
                   "Можжевеловая ржавчина. Весной после дождя на ветвях можжевельника набухают оранжевые студенистые язычки или рожки. Летом на промежуточном хозяине — оранжево-красные пятна сверху и бурые кисточки или рожки снизу листа.",
                   "Rdza jałowcowa. Wiosną po deszczu na gałązkach jałowca pęcznieją pomarańczowe, galaretowate języczki lub różki. Latem na żywicielu pośrednim pomarańczowoczerwone plamy na wierzchu i brązowe pędzelkowate lub rożkowate wyrostki na spodzie liścia.",
                   "Ялівцева іржа. Навесні після дощу на гілках ялівцю набухають помаранчеві драглисті язички або ріжки. Улітку на проміжному живителі — помаранчево-червоні плями зверху та бурі китички або ріжки знизу листка."),
    "pas_sistem": L("Sistemik pas etkeni. Bütün bitki etkilenir: yapraklar soluk, dik ve olağandan ince kalır; alt yüz baştan sona koyu kahve ya da turuncu, toz bırakan spor yığınlarıyla kaplanır. Bulaşık bitkiler genellikle çiçek açmaz.",
                    "Systemic rust. The whole plant is affected: leaves stay pale, upright and narrower than usual, and the underside is covered all over with dark brown or orange powdery spore masses. Infected plants usually do not flower.",
                    "Systemischer Rost. Die ganze Pflanze ist befallen: Blätter bleiben blass, aufrecht und schmaler als üblich; die Unterseite ist ganz mit dunkelbraunen oder orangen, stäubenden Sporenlagern bedeckt. Befallene Pflanzen blühen meist nicht.",
                    "Rouille systémique. Toute la plante est atteinte : feuilles pâles, dressées et plus étroites que d'habitude, face inférieure entièrement couverte de masses de spores brun foncé ou orange. Les plantes atteintes ne fleurissent généralement pas.",
                    "Ruggine sistemica. Tutta la pianta è colpita: foglie pallide, erette e più strette del normale, pagina inferiore interamente coperta di masse di spore bruno scuro o arancio. Le piante infette di solito non fioriscono.",
                    "Roya sistémica. Toda la planta queda afectada: hojas pálidas, erguidas y más estrechas de lo normal, con el envés cubierto por masas de esporas pardo oscuras o anaranjadas. Las plantas infectadas no suelen florecer.",
                    "系统性锈菌。整株受害：叶片苍白、直立、比正常窄，叶背布满深褐色或橙色散粉孢子堆。病株通常不开花。",
                    "Системная ржавчина. Поражено всё растение: листья бледные, прямостоячие, уже обычного, нижняя сторона сплошь покрыта тёмно-бурыми или оранжевыми пылящими спороношениями. Больные растения обычно не цветут.",
                    "Rdza systemiczna. Porażona cała roślina: liście blade, wzniesione, węższe niż zwykle, spód w całości pokryty ciemnobrązowymi lub pomarańczowymi, pylącymi skupieniami zarodników. Porażone rośliny zwykle nie kwitną.",
                    "Системна іржа. Уражена вся рослина: листки бліді, прямовисні, вужчі, ніж зазвичай, нижній бік суцільно вкритий темно-бурими або помаранчевими пилкими спороношеннями. Хворі рослини зазвичай не цвітуть."),
    "rast_yap": L("Rastık etkeni. Yaprak, yaprak sapı ve gövdede uzunca kabarcıklar oluşur; üstlerindeki zar yırtılınca siyah-kahve, toz hâlinde spor kütlesi açığa çıkar.",
                  "Smut. Elongated blisters form on leaves, leaf stalks and stems; when the covering membrane splits, a black-brown powdery spore mass is exposed.",
                  "Brand. Längliche Blasen auf Blättern, Blattstielen und Stängeln; reißt die Deckhaut auf, wird eine schwarzbraune, pulverige Sporenmasse frei.",
                  "Charbon. Cloques allongées sur feuilles, pétioles et tiges ; quand la membrane se déchire, une masse de spores brun-noir pulvérulente apparaît.",
                  "Carbone. Vesciche allungate su foglie, piccioli e fusti; quando la membrana si lacera, compare una massa di spore bruno-nera polverulenta.",
                  "Carbón. Ampollas alargadas en hojas, pecíolos y tallos; al romperse la membrana queda expuesta una masa de esporas pardo-negra pulverulenta.",
                  "黑粉菌。叶片、叶柄和茎上形成长形疱斑，表膜破裂后露出黑褐色粉状孢子团。",
                  "Головня. На листьях, черешках и стеблях продолговатые вздутия; когда покрывающая плёнка лопается, обнажается чёрно-бурая порошащая масса спор.",
                  "Głownia. Podłużne pęcherze na liściach, ogonkach i łodygach; po pęknięciu okrywy odsłania się czarnobrązowa, pyląca masa zarodników.",
                  "Сажка. На листках, черешках і стеблах довгасті здуття; коли покривна плівка лопається, оголюється чорно-бура пилка маса спор."),
    "rast_cicek": L("Rastık etkeni. Başak ya da salkımdaki başakçıkların yerini siyah, isli, toz hâlinde spor kütlesi alır; bulaşık bitki tohum vermez.",
                    "Smut. The spikelets of the flower head are replaced by a black, sooty, powdery spore mass; infected plants set no seed.",
                    "Brand. Die Ährchen des Blütenstands werden durch eine schwarze, rußige, pulverige Sporenmasse ersetzt; befallene Pflanzen bilden keine Samen.",
                    "Charbon. Les épillets de l'inflorescence sont remplacés par une masse de spores noire, fuligineuse et pulvérulente ; les plantes atteintes ne produisent pas de graines.",
                    "Carbone. Le spighette dell'infiorescenza sono sostituite da una massa di spore nera, fuligginosa e polverulenta; le piante infette non producono semi.",
                    "Carbón. Las espiguillas de la inflorescencia son sustituidas por una masa de esporas negra, tiznada y pulverulenta; las plantas infectadas no forman semillas.",
                    "黑粉菌。花序中的小穗被黑色烟灰状粉末孢子团取代，病株不结实。",
                    "Головня. Колоски соцветия замещены чёрной, сажистой, порошащей массой спор; больные растения не дают семян.",
                    "Głownia. Kłoski kwiatostanu zastępuje czarna, sadzowata, pyląca masa zarodników; porażone rośliny nie wydają nasion.",
                    "Сажка. Колоски суцвіття заміщені чорною, сажистою, пилкою масою спор; хворі рослини не дають насіння."),
    "taph_kiv": L("Yaprak kıvırcıklığı etkeni. İlkbaharda genç yapraklar kalınlaşır, kabarıp kıvrılır, kırmızı-mor ve sarı renk alır; sonra üzerleri beyazımsı, ince bir tabakayla kaplanır ve yapraklar dökülür.",
                  "Leaf curl. In spring young leaves thicken, blister and curl, turning red-purple and yellow; later they are covered with a thin whitish bloom and drop.",
                  "Kräuselkrankheit. Im Frühjahr verdicken junge Blätter, werden blasig und gekräuselt, rotviolett und gelb; später mit dünnem weißlichem Belag überzogen, dann fallen sie ab.",
                  "Cloque. Au printemps les jeunes feuilles s'épaississent, se boursouflent et se recroquevillent en virant au rouge violacé et au jaune ; puis elles se couvrent d'une fine pruine blanchâtre et tombent.",
                  "Bolla. In primavera le foglie giovani si ispessiscono, si increspano e si arricciano diventando rosso-violacee e gialle; poi si coprono di una sottile patina biancastra e cadono.",
                  "Lepra (abolladura). En primavera las hojas jóvenes se engrosan, se abollan y se rizan, tomando tonos rojo-púrpura y amarillos; luego se cubren de una fina capa blanquecina y caen.",
                  "缩叶病菌。春季嫩叶增厚、肿胀卷曲，呈红紫色和黄色；随后表面覆一层薄白粉层，最后脱落。",
                  "Курчавость листьев. Весной молодые листья утолщаются, вздуваются и скручиваются, становятся красно-фиолетовыми и жёлтыми; затем покрываются тонким беловатым налётом и опадают.",
                  "Kędzierzawość liści. Wiosną młode liście grubieją, stają się pęcherzykowate i skręcone, czerwonofioletowe i żółte; później pokrywa je cienki białawy nalot i opadają.",
                  "Кучерявість листків. Навесні молоді листки товщають, здуваються й скручуються, стають червоно-фіолетовими й жовтими; потім вкриваються тонким білуватим нальотом і опадають."),
    "taph_cep": L("Cep hastalığı etkeni. Meyveler çekirdeksiz, içi boş, uzamış ve kıvrık, muz ya da kese biçiminde büyür; önce yeşil-sarı, sonra beyaz-gri bir tozla kaplanır ve kuruyup dökülür.",
                  "Pocket disease. Fruits grow stoneless, hollow, elongated and curved, shaped like a pod or bag; first green-yellow, then covered with a white-grey bloom, they dry and fall.",
                  "Narrenkrankheit. Früchte wachsen ohne Stein, hohl, verlängert und gekrümmt, taschen- oder schotenförmig; zuerst grüngelb, dann mit weißgrauem Belag, trocknen sie ein und fallen ab.",
                  "Maladie des pochettes. Les fruits deviennent sans noyau, creux, allongés et courbés, en forme de gousse ou de pochette ; d'abord vert-jaune puis couverts d'une pruine gris-blanc, ils se dessèchent et tombent.",
                  "Bozzacchioni. I frutti crescono senza nocciolo, cavi, allungati e ricurvi, a forma di sacchetto; prima verde-gialli, poi coperti da una patina bianco-grigia, seccano e cadono.",
                  "Bolsas (ciruelas de bolsa). Los frutos crecen sin hueso, huecos, alargados y curvados, en forma de bolsa; primero verde-amarillos, luego cubiertos de una capa blanco-grisácea, se secan y caen.",
                  "袋果病菌。果实无核、中空、伸长弯曲呈袋状；初为黄绿色，后覆灰白色粉层，干枯脱落。",
                  "Кармашки. Плоды вырастают без косточки, полыми, вытянутыми и изогнутыми, мешковидными; сначала зелёно-жёлтые, затем с бело-серым налётом, засыхают и опадают.",
                  "Szarka (torbiel). Owoce rosną bez pestki, puste, wydłużone i wygięte, workowate; najpierw zielonożółte, potem z białoszarym nalotem, zasychają i opadają.",
                  "Кишеньки. Плоди виростають без кісточки, порожні, видовжені й вигнуті, мішкоподібні; спершу зелено-жовті, потім із біло-сірим нальотом, засихають і опадають."),
    "taph_sup": L("Cadı süpürgesi etkeni. Dallarda bir noktadan çıkan çok sayıda ince, dik sürgün sık bir öbek (kuş yuvası) oluşturur; bu sürgünlerin yaprakları erken açar, küçük kalır ve alt yüzleri beyazımsı bir tabakayla kaplanır.",
                  "Witches' broom. Many thin, upright shoots arise from one point on a branch and form a dense, nest-like cluster; their leaves open early, stay small and have a whitish bloom underneath.",
                  "Hexenbesen. Aus einer Stelle eines Astes wachsen viele dünne, aufrechte Triebe zu einem dichten, nestartigen Büschel; deren Blätter treiben früh aus, bleiben klein und sind unterseits weißlich bereift.",
                  "Balai de sorcière. De nombreuses pousses fines et dressées naissent d'un même point d'une branche et forment une touffe dense en nid ; leurs feuilles débourrent tôt, restent petites et portent une pruine blanchâtre dessous.",
                  "Scopazzo. Molti germogli sottili ed eretti nascono da un unico punto del ramo formando un ciuffo fitto a nido; le loro foglie si aprono presto, restano piccole e hanno una patina biancastra sotto.",
                  "Escoba de bruja. Muchos brotes finos y erguidos nacen de un mismo punto de la rama y forman un mechón denso en forma de nido; sus hojas brotan pronto, quedan pequeñas y tienen una capa blanquecina en el envés.",
                  "丛枝病菌。枝条同一点长出许多细而直立的新梢，形成鸟巢状密丛；其叶片早发、较小，叶背有白色粉层。",
                  "Ведьмина метла. Из одной точки ветви вырастает множество тонких прямых побегов, образующих густой гнездовидный пучок; их листья распускаются рано, остаются мелкими и снизу покрыты беловатым налётом.",
                  "Czarcia miotła. Z jednego miejsca gałęzi wyrasta wiele cienkich, prostych pędów tworzących gęsty, gniazdowaty pęk; ich liście rozwijają się wcześnie, są drobne i od spodu pokryte białawym nalotem.",
                  "Відьмина мітла. З одного місця гілки виростає безліч тонких прямих пагонів, що утворюють густий гніздоподібний пучок; їхні листки розпускаються рано, лишаються дрібними і знизу мають білуватий наліт."),
    "taph_dil": L("Kozalak dil uru etkeni. Dişi kozalakların pullarından dil gibi uzanan, kıvrık, önce yeşil sonra kırmızı-mor, etli çıkıntılar çıkar; yaz sonunda kararıp kozalak üzerinde kalır.",
                  "Cone tongue gall. Curled, tongue-like fleshy outgrowths emerge from the scales of the female cones, first green, then red-purple; by late summer they darken and stay on the cone.",
                  "Erlen-Zungenkrankheit. Aus den Schuppen der weiblichen Zäpfchen wachsen gekrümmte, zungenförmige, fleischige Auswüchse, erst grün, dann rotviolett; im Spätsommer werden sie dunkel und bleiben am Zäpfchen.",
                  "Langue de l'aulne. Des excroissances charnues, recourbées, en forme de langue sortent des écailles des cônes femelles, vertes puis rouge violacé ; en fin d'été elles noircissent et restent sur le cône.",
                  "Linguetta dell'ontano. Dalle squame dei coni femminili escono escrescenze carnose ricurve a forma di lingua, prima verdi poi rosso-violacee; a fine estate scuriscono e restano sul cono.",
                  "Lengüeta del aliso. De las escamas de los conos femeninos salen excrecencias carnosas, curvadas, en forma de lengua, primero verdes y luego rojo-púrpura; a finales de verano se oscurecen y permanecen en el cono.",
                  "桤木舌状瘿。雌球果鳞片上伸出弯曲舌状肉质突起，先绿后红紫；夏末变黑并留在球果上。",
                  "Язычковая болезнь ольхи. Из чешуй женских шишечек вырастают изогнутые языковидные мясистые выросты, сначала зелёные, затем красно-фиолетовые; к концу лета темнеют и остаются на шишечке.",
                  "Języczki olszy. Z łusek żeńskich szyszeczek wyrastają wygięte, języczkowate, mięsiste wyrostki, najpierw zielone, potem czerwonofioletowe; pod koniec lata ciemnieją i pozostają na szyszeczce.",
                  "Язичкова хвороба вільхи. З лусок жіночих шишечок виростають вигнуті язикоподібні м'ясисті вирости, спершу зелені, потім червоно-фіолетові; наприкінці літа темніють і лишаються на шишечці."),
    "katran": L("Katran lekesi etkeni. Yazın yapraklarda sarı halkalı solgun lekeler belirir; sonbahara doğru bunlar 1–2 cm çapında, parlak siyah, hafif kabarık, katrana benzer lekelere dönüşür.",
                "Tar spot. In summer pale spots with a yellow ring appear on the leaves; towards autumn they become glossy black, slightly raised, tar-like spots 1–2 cm across.",
                "Teerfleckenkrankheit. Im Sommer erscheinen blasse Flecken mit gelbem Rand; gegen Herbst werden daraus glänzend schwarze, leicht erhabene, teerartige Flecken von 1–2 cm.",
                "Maladie des taches goudronneuses. En été apparaissent des taches pâles cerclées de jaune ; vers l'automne elles deviennent noires, brillantes, légèrement saillantes, comme du goudron, de 1 à 2 cm.",
                "Macchie catramose. In estate compaiono macchie pallide con anello giallo; verso l'autunno diventano nere lucide, leggermente rilevate, simili a catrame, di 1–2 cm.",
                "Mancha alquitranada. En verano aparecen manchas pálidas con un anillo amarillo; hacia el otoño se vuelven negras, brillantes, algo elevadas, como alquitrán, de 1–2 cm.",
                "漆斑病菌。夏季叶上出现带黄色晕圈的淡色斑；近秋季变成直径1–2厘米、有光泽、略隆起、似沥青的黑斑。",
                "Чёрная пятнистость (смоляная). Летом на листьях появляются бледные пятна с жёлтым кольцом; к осени они превращаются в блестящие чёрные, слегка выпуклые смолоподобные пятна 1–2 см.",
                "Plamistość smołowata. Latem na liściach pojawiają się blade plamy z żółtą obwódką; ku jesieni zmieniają się w lśniąco czarne, lekko wypukłe, smołowate plamy o średnicy 1–2 cm.",
                "Смолиста плямистість. Улітку на листках з'являються бліді плями з жовтим обідком; до осені вони перетворюються на блискучі чорні, трохи опуклі смолоподібні плями 1–2 см."),
    "igne": L("İğne yaprak dökümü etkeni. İğne yapraklar kahverengileşir; üzerlerinde ince siyah çizgilerle bölünmüş, boyuna yarıklı, parlak siyah, oval meyve yapıları (1 mm kadar) dizilir. Çoğunlukla yere düşmüş ya da zayıf iğne yapraklarda görülür.",
              "Needle cast. Needles turn brown and bear glossy black, oval fruit bodies about 1 mm long with a lengthwise slit, separated by thin black cross-lines. Mostly seen on fallen or weakened needles.",
              "Nadelschütte. Nadeln werden braun und tragen glänzend schwarze, ovale, etwa 1 mm lange Fruchtkörper mit Längsspalt, getrennt durch feine schwarze Querlinien. Meist an abgefallenen oder geschwächten Nadeln.",
              "Rouge des aiguilles. Les aiguilles brunissent et portent des fructifications ovales noires brillantes d'environ 1 mm, fendues en long, séparées par de fines lignes noires transversales. Surtout sur aiguilles tombées ou affaiblies.",
              "Arrossamento degli aghi. Gli aghi imbruniscono e portano fruttificazioni ovali nere lucide di circa 1 mm, con fessura longitudinale, separate da sottili linee nere trasversali. Soprattutto su aghi caduti o deperiti.",
              "Caída de acículas. Las acículas se vuelven pardas y llevan fructificaciones ovaladas negras brillantes de alrededor de 1 mm, con una hendidura longitudinal, separadas por finas líneas negras transversales. Sobre todo en acículas caídas o debilitadas.",
              "落针病菌。针叶变褐，其上排列长约1毫米、有纵裂缝的椭圆形亮黑色子实体，并被细黑横线分隔。多见于落地或衰弱的针叶。",
              "Шютте. Хвоя буреет, на ней — блестящие чёрные овальные плодовые тела около 1 мм с продольной щелью, разделённые тонкими чёрными поперечными линиями. Чаще на опавшей или ослабленной хвое.",
              "Osutka. Igły brązowieją i pokrywają się lśniąco czarnymi, owalnymi owocnikami długości ok. 1 mm z podłużną szczeliną, oddzielonymi cienkimi czarnymi poprzecznymi liniami. Głównie na opadłych lub osłabionych igłach.",
              "Шютте. Хвоя буріє, на ній — блискучі чорні овальні плодові тіла близько 1 мм з поздовжньою щілиною, розділені тонкими чорними поперечними лініями. Найчастіше на опалій або ослабленій хвої."),
    "epi": L("Kın (boğulma) hastalığı etkeni. Çiçeklenme döneminde ot sapının üst kısmında, yaprak kınını saran 2–5 cm uzunluğunda bir manşon oluşur; önce beyaz, sonra turuncu-sarı olur. Bulaşık sap başak çıkaramaz.",
             "Choke disease. At flowering a sleeve 2–5 cm long forms around the leaf sheath on the upper grass stem; it is white at first, then orange-yellow. Infected stems cannot produce a flower head.",
             "Erstickungsschimmel. Zur Blütezeit bildet sich am oberen Halm eine 2–5 cm lange Manschette um die Blattscheide, zuerst weiß, dann orangegelb. Befallene Halme bilden keine Blütenstände.",
             "Quenouille des graminées. À la floraison, un manchon de 2 à 5 cm entoure la gaine foliaire en haut de la tige ; blanc puis jaune orangé. Les tiges atteintes ne forment pas d'épi.",
             "Malattia della manichetta. Alla fioritura si forma sulla parte alta del culmo un manicotto di 2–5 cm attorno alla guaina fogliare, prima bianco poi giallo-arancio. I culmi infetti non formano la spiga.",
             "Enfermedad del ahogo. En la floración se forma en la parte alta del tallo un manguito de 2–5 cm alrededor de la vaina foliar, primero blanco y luego amarillo anaranjado. Los tallos infectados no forman espiga.",
             "禾草香柱病菌。开花期在禾草茎上部叶鞘外形成长2–5厘米的套状物，先白色后橙黄色；病茎不能抽穗。",
             "Чехловидная головня (эпихлоэ). В период цветения на верхней части стебля вокруг листового влагалища образуется муфта длиной 2–5 см, сначала белая, затем оранжево-жёлтая. Поражённые стебли не выметывают соцветие.",
             "Zgorzel źdźbła (dławica). W czasie kwitnienia na górnej części źdźbła wokół pochwy liściowej tworzy się mankiet długości 2–5 cm, najpierw biały, potem pomarańczowożółty. Porażone źdźbła nie wydają kwiatostanu.",
             "Чохлова хвороба злаків. Під час цвітіння на верхній частині стебла довкола листкової піхви утворюється муфта завдовжки 2–5 см, спершу біла, потім помаранчево-жовта. Уражені стебла не викидають суцвіття."),
    "exo_ur": L("Yaprak uru etkeni. Genç yapraklarda ve tomurcuklarda 1–3 cm çapında, yuvarlak, etli, elma gibi urlar oluşur; önce açık yeşil ya da pembe-kırmızıdır, sonra üzerleri beyaz, unlu bir tabakayla kaplanır.",
                "Leaf gall. Round, fleshy, apple-like galls 1–3 cm across form on young leaves and buds; pale green or pinkish red at first, later covered with a white floury bloom.",
                "Blattgalle. An jungen Blättern und Knospen bilden sich runde, fleischige, apfelartige Gallen von 1–3 cm; zuerst hellgrün oder rosarot, später weiß mehlig bereift.",
                "Galle foliaire. Galles rondes, charnues, en forme de petite pomme, de 1 à 3 cm, sur jeunes feuilles et bourgeons ; vert pâle ou rose-rouge au début, puis couvertes d'une pruine blanche farineuse.",
                "Galla fogliare. Su foglie giovani e gemme si formano galle rotonde, carnose, simili a mele, di 1–3 cm; prima verde chiaro o rosso-rosate, poi coperte da una patina bianca farinosa.",
                "Agalla foliar. En hojas jóvenes y yemas se forman agallas redondas, carnosas, como manzanitas, de 1–3 cm; al principio verde pálido o rojo rosado, luego cubiertas de una capa blanca harinosa.",
                "叶瘿菌。嫩叶和芽上形成直径1–3厘米的圆形、肉质、苹果状瘿；初为淡绿色或粉红色，后覆白色粉层。",
                "Листовой галл. На молодых листьях и почках образуются округлые мясистые «яблочки» 1–3 см; сначала светло-зелёные или розово-красные, затем покрытые белым мучнистым налётом.",
                "Galas liściowy. Na młodych liściach i pąkach tworzą się okrągłe, mięsiste, jabłuszkowate galasy o średnicy 1–3 cm; najpierw jasnozielone lub różowoczerwone, później pokryte białym, mączystym nalotem.",
                "Листковий гал. На молодих листках і бруньках утворюються округлі м'ясисті «яблучка» 1–3 см; спершу світло-зелені або рожево-червоні, згодом укриті білим борошнистим нальотом."),
    "exo_vac": L("Yaprak kızarıklığı etkeni. Yapraklar ve genç sürgünler şişip kalınlaşır; üst yüz parlak pembe-kırmızı olur, alt yüz beyaz, unlu bir tabakayla kaplanır.",
                 "Leaf gall (red leaf). Leaves and young shoots swell and thicken; the upper surface turns bright pinkish red and the underside is covered with a white floury bloom.",
                 "Preiselbeer-Nacktbasidie. Blätter und junge Triebe schwellen an und verdicken sich; die Oberseite wird leuchtend rosarot, die Unterseite weiß mehlig bereift.",
                 "Exobasidiose de l'airelle. Feuilles et jeunes pousses gonflent et s'épaississent ; face supérieure rose-rouge vif, face inférieure couverte d'une pruine blanche farineuse.",
                 "Esobasidio del mirtillo. Foglie e giovani germogli si gonfiano e si ispessiscono; pagina superiore rosso-rosata vivace, inferiore coperta da una patina bianca farinosa.",
                 "Exobasidio del arándano. Hojas y brotes jóvenes se hinchan y engrosan; el haz se vuelve rojo rosado brillante y el envés se cubre de una capa blanca harinosa.",
                 "越桔外担菌。叶片和嫩梢肿胀增厚，叶面呈鲜艳粉红色，叶背覆白色粉层。",
                 "Экзобазидиоз брусники. Листья и молодые побеги вздуваются и утолщаются; верх становится ярко-розово-красным, низ покрыт белым мучнистым налётом.",
                 "Płaskosz borówkowy. Liście i młode pędy nabrzmiewają i grubieją; wierzch staje się jaskrawo różowoczerwony, spód pokryty białym, mączystym nalotem.",
                 "Екзобазидіоз брусниці. Листки й молоді пагони здуваються й товщають; верх стає яскраво рожево-червоним, низ укритий білим борошнистим нальотом."),
}

# ---------------------------------------------------------------- korunma notları (note)
NOT = {
    "kul": L("Bitki hastalığı etkenidir, yenmez. Korunma: Bitkileri sık dikmeyin ve havalanmayı sağlayın; aşırı azotlu gübrelemeden kaçının; hastalıklı sürgün ve yaprakları toplayıp imha edin. Gerekirse kükürt ya da önerilen külleme ilaçları, Tarım ve Orman Bakanlığı ruhsatlı ürünler ve etiket dozunda kullanılmalıdır.",
             "A plant pathogen, not edible. Prevention: avoid dense planting and keep air moving; avoid excess nitrogen; remove and destroy infected shoots and leaves. If needed, use sulphur or approved mildew products at label rates.",
             "Pflanzenkrankheitserreger, nicht essbar. Vorbeugung: nicht zu dicht pflanzen, für Luftbewegung sorgen; Stickstoffüberdüngung vermeiden; befallene Triebe und Blätter entfernen und vernichten. Bei Bedarf Schwefel oder zugelassene Mehltaumittel nach Gebrauchsanweisung.",
             "Agent pathogène des plantes, non comestible. Prévention : éviter les plantations denses et aérer ; éviter l'excès d'azote ; supprimer et détruire pousses et feuilles atteintes. Si nécessaire, soufre ou produits anti-oïdium homologués, aux doses de l'étiquette.",
             "Patogeno delle piante, non commestibile. Prevenzione: evitare impianti fitti e favorire l'aerazione; evitare eccessi di azoto; rimuovere e distruggere germogli e foglie colpiti. Se necessario, zolfo o prodotti antioidici autorizzati alle dosi in etichetta.",
             "Patógeno de plantas, no comestible. Prevención: evitar plantaciones densas y favorecer la ventilación; evitar el exceso de nitrógeno; retirar y destruir brotes y hojas afectados. Si hace falta, azufre o productos antioídio autorizados a la dosis de la etiqueta.",
             "植物病原菌，不可食用。防治：避免密植，保持通风；避免偏施氮肥；摘除并销毁病梢病叶。必要时按标签剂量使用硫制剂或登记的白粉病药剂。",
             "Возбудитель болезни растений, несъедобен. Профилактика: не загущать посадки, обеспечивать проветривание; избегать избытка азота; удалять и уничтожать поражённые побеги и листья. При необходимости — сера или разрешённые препараты против мучнистой росы по инструкции.",
             "Patogen roślin, niejadalny. Zapobieganie: unikać zbyt gęstego sadzenia i zapewnić przewiewność; unikać nadmiaru azotu; usuwać i niszczyć porażone pędy i liście. W razie potrzeby siarka lub zarejestrowane środki przeciw mączniakowi wg etykiety.",
             "Збудник хвороби рослин, неїстівний. Профілактика: не загущувати насадження, забезпечувати провітрювання; уникати надлишку азоту; видаляти й знищувати уражені пагони й листки. За потреби — сірка або дозволені препарати проти борошнистої роси за етикеткою."),
    "pas": L("Bitki hastalığı etkenidir, yenmez. Korunma: Hastalıklı yaprakları ve bitki artıklarını toplayıp imha edin; yaprakları ıslatan sulamadan kaçının; varsa dayanıklı çeşitleri tercih edin. İki konukçulu türlerde yakındaki ara konukçuyu (ör. ardıç, kavak, söğüt, ladin) uzak tutmak bulaşmayı azaltır. Gerekirse ruhsatlı pas ilaçları etiket dozunda kullanılmalıdır.",
             "A plant pathogen, not edible. Prevention: collect and destroy infected leaves and plant debris; avoid wetting the foliage when watering; prefer resistant varieties where available. For rusts with two hosts, keeping the alternate host (e.g. juniper, poplar, willow, spruce) away reduces infection. If needed, use approved rust products at label rates.",
             "Pflanzenkrankheitserreger, nicht essbar. Vorbeugung: befallene Blätter und Pflanzenreste entfernen und vernichten; Blätter beim Gießen nicht benetzen; resistente Sorten bevorzugen. Bei wirtswechselnden Rosten den Zwischenwirt (z. B. Wacholder, Pappel, Weide, Fichte) fernhalten. Bei Bedarf zugelassene Rostmittel nach Gebrauchsanweisung.",
             "Agent pathogène des plantes, non comestible. Prévention : ramasser et détruire feuilles atteintes et débris ; éviter de mouiller le feuillage ; préférer les variétés résistantes. Pour les rouilles à deux hôtes, éloigner l'hôte alternant (genévrier, peuplier, saule, épicéa…) réduit l'infection. Si nécessaire, produits anti-rouille homologués aux doses de l'étiquette.",
             "Patogeno delle piante, non commestibile. Prevenzione: raccogliere e distruggere foglie colpite e residui; evitare di bagnare il fogliame; preferire varietà resistenti. Per le ruggini a due ospiti, tenere lontano l'ospite alternativo (ginepro, pioppo, salice, abete rosso…) riduce l'infezione. Se necessario, prodotti antiruggine autorizzati alle dosi in etichetta.",
             "Patógeno de plantas, no comestible. Prevención: recoger y destruir hojas afectadas y restos; no mojar el follaje al regar; preferir variedades resistentes. En royas con dos hospedantes, alejar el hospedante alterno (enebro, chopo, sauce, pícea…) reduce la infección. Si hace falta, productos antirroya autorizados a la dosis de la etiqueta.",
             "植物病原菌，不可食用。防治：收集并销毁病叶和病残体；浇水时避免淋湿叶片；尽量选用抗病品种。对转主寄生锈菌，使转主寄主（如刺柏、杨、柳、云杉）远离可减少侵染。必要时按标签剂量使用登记的锈病药剂。",
             "Возбудитель болезни растений, несъедобен. Профилактика: собирать и уничтожать поражённые листья и растительные остатки; не смачивать листву при поливе; выбирать устойчивые сорта. Для разнохозяйных ржавчин помогает удаление промежуточного хозяина (можжевельник, тополь, ива, ель). При необходимости — разрешённые фунгициды по инструкции.",
             "Patogen roślin, niejadalny. Zapobieganie: zbierać i niszczyć porażone liście i resztki roślin; nie moczyć liści podczas podlewania; wybierać odmiany odporne. U rdzy dwudomowych odsunięcie żywiciela pośredniego (jałowiec, topola, wierzba, świerk) ogranicza porażenie. W razie potrzeby zarejestrowane środki wg etykiety.",
             "Збудник хвороби рослин, неїстівний. Профілактика: збирати й знищувати уражені листки та рослинні рештки; не змочувати листя під час поливу; обирати стійкі сорти. Для різнохазяйних іржастих грибів допомагає віддалення проміжного живителя (ялівець, тополя, верба, ялина). За потреби — дозволені фунгіциди за етикеткою."),
    "rast": L("Bitki hastalığı etkenidir, yenmez. Korunma: Bulaşık bitkileri spor tozu dağılmadan söküp imha edin; aynı yere aynı konukçuyu üst üste dikmeyin (ekim nöbeti); sertifikalı, temiz tohum ya da yumru kullanın.",
              "A plant pathogen, not edible. Prevention: pull up and destroy infected plants before the spore powder spreads; do not plant the same host in the same place year after year (rotate); use certified, clean seed or tubers.",
              "Pflanzenkrankheitserreger, nicht essbar. Vorbeugung: befallene Pflanzen vor dem Stäuben entfernen und vernichten; Wirtspflanze nicht jahrelang am selben Ort anbauen (Fruchtwechsel); zertifiziertes, gesundes Saat- oder Pflanzgut verwenden.",
              "Agent pathogène des plantes, non comestible. Prévention : arracher et détruire les plantes atteintes avant la dispersion de la poudre de spores ; ne pas replanter le même hôte au même endroit (rotation) ; utiliser des semences ou bulbes certifiés et sains.",
              "Patogeno delle piante, non commestibile. Prevenzione: estirpare e distruggere le piante infette prima che la polvere di spore si disperda; non ripiantare lo stesso ospite nello stesso luogo (rotazione); usare seme o bulbi certificati e sani.",
              "Patógeno de plantas, no comestible. Prevención: arrancar y destruir las plantas infectadas antes de que se disperse el polvo de esporas; no repetir el mismo hospedante en el mismo lugar (rotación); usar semilla o bulbos certificados y sanos.",
              "植物病原菌，不可食用。防治：在孢子粉散出前拔除并销毁病株；同一地块不连作同一寄主（轮作）；使用经认证的无病种子或块茎。",
              "Возбудитель болезни растений, несъедобен. Профилактика: удалять и уничтожать больные растения до распыления спор; не выращивать хозяина на одном месте несколько лет подряд (севооборот); использовать сертифицированный здоровый семенной материал.",
              "Patogen roślin, niejadalny. Zapobieganie: usuwać i niszczyć porażone rośliny, zanim pył zarodników się rozprzestrzeni; nie uprawiać żywiciela w tym samym miejscu rok po roku (zmianowanie); stosować kwalifikowany, zdrowy materiał siewny.",
              "Збудник хвороби рослин, неїстівний. Профілактика: видаляти й знищувати хворі рослини до розпилення спор; не вирощувати живителя на тому самому місці кілька років поспіль (сівозміна); використовувати сертифікований здоровий посівний матеріал."),
    "taph": L("Bitki hastalığı etkenidir, yenmez. Korunma: Hastalıklı yaprak, meyve ve sürgünleri toplayıp imha edin. Etken kışı tomurcuk pullarında geçirdiği için meyve ağaçlarında ilaçlama, yaprak dökümünden sonra ya da tomurcuklar kabarmadan önce (ör. bakırlı preparatlarla), ruhsatlı ürünler ve etiket dozunda yapılmalıdır.",
              "A plant pathogen, not edible. Prevention: collect and destroy infected leaves, fruits and shoots. Because the fungus overwinters on bud scales, fruit trees should be sprayed after leaf fall or before bud swell (e.g. with copper products), using approved products at label rates.",
              "Pflanzenkrankheitserreger, nicht essbar. Vorbeugung: befallene Blätter, Früchte und Triebe entfernen und vernichten. Da der Pilz an den Knospenschuppen überwintert, Obstbäume nach dem Laubfall oder vor dem Knospenschwellen behandeln (z. B. Kupferpräparate), mit zugelassenen Mitteln nach Gebrauchsanweisung.",
              "Agent pathogène des plantes, non comestible. Prévention : ramasser et détruire feuilles, fruits et pousses atteints. Le champignon hivernant sur les écailles des bourgeons, traiter les arbres fruitiers après la chute des feuilles ou avant le gonflement des bourgeons (ex. cuivre), avec des produits homologués aux doses de l'étiquette.",
              "Patogeno delle piante, non commestibile. Prevenzione: raccogliere e distruggere foglie, frutti e germogli colpiti. Poiché il fungo sverna sulle perule delle gemme, trattare i fruttiferi dopo la caduta delle foglie o prima del rigonfiamento delle gemme (es. rameici), con prodotti autorizzati alle dosi in etichetta.",
              "Patógeno de plantas, no comestible. Prevención: recoger y destruir hojas, frutos y brotes afectados. Como el hongo inverna en las escamas de las yemas, tratar los frutales tras la caída de la hoja o antes del hinchado de yemas (p. ej. con cobre), con productos autorizados a la dosis de la etiqueta.",
              "植物病原菌，不可食用。防治：收集并销毁病叶、病果和病梢。病菌在芽鳞上越冬，果树应在落叶后或芽萌动前喷药（如铜制剂），按标签剂量使用登记产品。",
              "Возбудитель болезни растений, несъедобен. Профилактика: собирать и уничтожать поражённые листья, плоды и побеги. Гриб зимует на почечных чешуях, поэтому плодовые деревья обрабатывают после листопада или до набухания почек (например, медьсодержащими препаратами) разрешёнными средствами по инструкции.",
              "Patogen roślin, niejadalny. Zapobieganie: zbierać i niszczyć porażone liście, owoce i pędy. Grzyb zimuje na łuskach pąków, dlatego drzewa owocowe opryskuje się po opadnięciu liści lub przed nabrzmiewaniem pąków (np. środkami miedziowymi), zarejestrowanymi wg etykiety.",
              "Збудник хвороби рослин, неїстівний. Профілактика: збирати й знищувати уражені листки, плоди й пагони. Гриб зимує на брунькових лусках, тож плодові дерева обробляють після листопаду або до набухання бруньок (наприклад, мідьвмісними препаратами) дозволеними засобами за етикеткою."),
    "katran": L("Bitki hastalığı etkenidir, yenmez. Ağaca ciddi zarar vermez; daha çok görüntüyü bozar. Korunma: Etken kışı yere düşen yapraklarda geçirdiği için sonbaharda dökülen yaprakları toplayıp kompost yapmadan imha etmek yeterlidir.",
                "A plant pathogen, not edible. It does little real harm to the tree and is mainly cosmetic. Prevention: the fungus overwinters on fallen leaves, so raking and destroying them in autumn (not composting) is usually enough.",
                "Pflanzenkrankheitserreger, nicht essbar. Schadet dem Baum kaum, eher ein Schönheitsfehler. Vorbeugung: Der Pilz überwintert im Falllaub; Laub im Herbst zusammenrechen und vernichten (nicht kompostieren) genügt meist.",
                "Agent pathogène des plantes, non comestible. Peu nuisible à l'arbre, surtout esthétique. Prévention : le champignon hiverne dans les feuilles tombées ; les ramasser et les détruire à l'automne (sans compostage) suffit généralement.",
                "Patogeno delle piante, non commestibile. Danneggia poco l'albero, è soprattutto estetico. Prevenzione: il fungo sverna nelle foglie cadute; raccoglierle e distruggerle in autunno (senza compostarle) di solito basta.",
                "Patógeno de plantas, no comestible. Apenas daña al árbol; es sobre todo estético. Prevención: el hongo inverna en la hojarasca; rastrillar y destruir las hojas en otoño (sin compostarlas) suele bastar.",
                "植物病原菌，不可食用。对树木危害不大，主要影响观赏。防治：病菌在落叶上越冬，秋季清扫并销毁落叶（勿堆肥）通常即可。",
                "Возбудитель болезни растений, несъедобен. Дереву вредит мало, в основном портит вид. Профилактика: гриб зимует в опавших листьях, поэтому обычно достаточно осенью сгребать и уничтожать листву (не компостировать).",
                "Patogen roślin, niejadalny. Drzewu szkodzi niewiele, głównie szpeci. Zapobieganie: grzyb zimuje w opadłych liściach, więc zwykle wystarczy jesienią je zgrabić i zniszczyć (nie kompostować).",
                "Збудник хвороби рослин, неїстівний. Дереву шкодить мало, переважно псує вигляд. Профілактика: гриб зимує в опалому листі, тож зазвичай досить восени згрібати й знищувати листя (не компостувати)."),
    "igne": L("Bitki hastalığı etkenidir, yenmez. Çoğunlukla ölü ya da zayıf iğne yapraklarda yaşar; sağlıklı ağaçlarda zararı azdır. Korunma: Fidanlıklarda sık dikimden kaçının, dökülen iğne yaprakları temizleyin ve fidanları dengeli besleyin.",
              "A plant pathogen, not edible. It lives mostly on dead or weakened needles and does little harm to healthy trees. Prevention: in nurseries avoid dense planting, clear fallen needles and keep seedlings well nourished.",
              "Pflanzenkrankheitserreger, nicht essbar. Lebt meist auf abgestorbenen oder geschwächten Nadeln; gesunden Bäumen schadet er wenig. Vorbeugung: in Baumschulen nicht zu dicht pflanzen, abgefallene Nadeln entfernen, Jungpflanzen ausgewogen ernähren.",
              "Agent pathogène des plantes, non comestible. Vit surtout sur des aiguilles mortes ou affaiblies ; peu nuisible aux arbres sains. Prévention : en pépinière, éviter les plantations denses, enlever les aiguilles tombées et bien nourrir les plants.",
              "Patogeno delle piante, non commestibile. Vive soprattutto su aghi morti o deperiti; poco dannoso per alberi sani. Prevenzione: nei vivai evitare impianti fitti, rimuovere gli aghi caduti e nutrire bene le piantine.",
              "Patógeno de plantas, no comestible. Vive sobre todo en acículas muertas o debilitadas; poco dañino en árboles sanos. Prevención: en viveros evitar plantaciones densas, retirar las acículas caídas y nutrir bien las plantas.",
              "植物病原菌，不可食用。多生于枯死或衰弱针叶上，对健康树木危害小。防治：苗圃避免密植，清除落针，合理施肥。",
              "Возбудитель болезни растений, несъедобен. Живёт в основном на отмершей или ослабленной хвое; здоровым деревьям вредит мало. Профилактика: в питомниках не загущать посадки, убирать опавшую хвою, сбалансированно подкармливать сеянцы.",
              "Patogen roślin, niejadalny. Żyje głównie na martwych lub osłabionych igłach; zdrowym drzewom szkodzi niewiele. Zapobieganie: w szkółkach unikać gęstego sadzenia, usuwać opadłe igły, zrównoważenie nawozić siewki.",
              "Збудник хвороби рослин, неїстівний. Живе переважно на відмерлій або ослабленій хвої; здоровим деревам шкодить мало. Профілактика: у розсадниках не загущувати посадки, прибирати опалу хвою, збалансовано підживлювати сіянці."),
    "epi": L("Bitki hastalığı etkenidir, yenmez. Çayır ve tohumluk ot tarlalarında tohum verimini düşürür. Korunma: Bulaşık sapları erken biçin, temiz tohum kullanın.",
             "A plant pathogen, not edible. It reduces seed yield in meadows and grass seed crops. Prevention: cut infected stems early and use clean seed.",
             "Pflanzenkrankheitserreger, nicht essbar. Mindert den Samenertrag auf Wiesen und in Grassamenbeständen. Vorbeugung: befallene Halme früh mähen, gesundes Saatgut verwenden.",
             "Agent pathogène des plantes, non comestible. Réduit la production de graines dans les prairies et cultures porte-graines. Prévention : faucher tôt les tiges atteintes, utiliser des semences saines.",
             "Patogeno delle piante, non commestibile. Riduce la produzione di seme in prati e colture da seme. Prevenzione: falciare presto i culmi colpiti, usare seme sano.",
             "Patógeno de plantas, no comestible. Reduce la producción de semilla en prados y cultivos de gramíneas para semilla. Prevención: segar pronto los tallos afectados y usar semilla sana.",
             "植物病原菌，不可食用。降低草地和牧草种子田的种子产量。防治：及早刈割病茎，使用无病种子。",
             "Возбудитель болезни растений, несъедобен. Снижает урожай семян на лугах и семенных посевах трав. Профилактика: рано скашивать поражённые стебли, использовать здоровые семена.",
             "Patogen roślin, niejadalny. Obniża plon nasion na łąkach i plantacjach nasiennych traw. Zapobieganie: wcześnie kosić porażone źdźbła, stosować zdrowy materiał siewny.",
             "Збудник хвороби рослин, неїстівний. Знижує врожай насіння на луках і насінницьких посівах трав. Профілактика: рано скошувати уражені стебла, використовувати здорове насіння."),
    "exo": L("Bitki hastalığı etkenidir, yenmez. Genellikle süs değeri dışında ciddi zarar vermez. Korunma: Urlar beyaz tabakayla kaplanmadan (spor saçmadan) koparıp imha edin; bitkiler arasında havalanmayı sağlayın.",
             "A plant pathogen, not edible. Usually harmless apart from spoiling the plant's look. Prevention: pick off and destroy galls before they turn white (before spores are released) and keep air moving between plants.",
             "Pflanzenkrankheitserreger, nicht essbar. Meist nur ein Schönheitsfehler. Vorbeugung: Gallen vor dem Weißwerden (vor der Sporenbildung) abpflücken und vernichten, für Luftbewegung sorgen.",
             "Agent pathogène des plantes, non comestible. Généralement surtout esthétique. Prévention : cueillir et détruire les galles avant qu'elles blanchissent (avant la sporulation) et aérer les plantations.",
             "Patogeno delle piante, non commestibile. Di solito solo estetico. Prevenzione: staccare e distruggere le galle prima che imbianchiscano (prima della sporulazione) e favorire l'aerazione.",
             "Patógeno de plantas, no comestible. Suele ser solo estético. Prevención: arrancar y destruir las agallas antes de que blanqueen (antes de esporular) y favorecer la ventilación.",
             "植物病原菌，不可食用。通常只影响观赏。防治：在瘿变白（产孢）前摘除并销毁，保持植株间通风。",
             "Возбудитель болезни растений, несъедобен. Обычно лишь портит вид. Профилактика: обрывать и уничтожать галлы до побеления (до спороношения), обеспечивать проветривание.",
             "Patogen roślin, niejadalny. Zwykle tylko szpeci roślinę. Zapobieganie: zrywać i niszczyć galasy, zanim pobieleją (przed zarodnikowaniem), zapewnić przewiewność.",
             "Збудник хвороби рослин, неїстівний. Зазвичай лише псує вигляд. Профілактика: зривати й знищувати гали до побіління (до спороношення), забезпечувати провітрювання."),
}
GRUP_NOT = {"kul": "kul", "pas": "pas", "rast": "rast", "taph": "taph", "katran": "katran", "igne": "igne", "epi": "epi", "exo": "exo"}

KONUKCU = L("Konukçu", "Host", "Wirt", "Hôte", "Ospite", "Hospedante", "寄主", "Хозяин", "Żywiciel", "Живитель")
ARA = L("ara konukçu", "alternate host", "Zwischenwirt", "hôte alternant", "ospite alternativo", "hospedante alterno", "转主寄主", "промежуточный хозяин", "żywiciel pośredni", "проміжний живитель")

# ---------------------------------------------------------------- türler
# (taksonomik ad, grup, belirti, TR adı, mevsim, konukçu Latince, konukçu TR, konukçu EN, ara konukçu Latince, benzerleri)
T = [
    # Pas mantarları
    ("Aecidium clematidis", "pas", "pas_kadeh", "Akasma kadeh pası", "IY", "Clematis", "akasma", "clematis", "", "Puccinia recondita"),
    ("Aecidium euphorbiae", "pas", "pas_kadeh", "Sütleğen kadeh pası", "IY", "Euphorbia", "sütleğen", "spurge", "", "Melampsora euphorbiae"),
    ("Aecidium ficariae", "pas", "pas_kadeh", "Basurotu kadeh pası", "I", "Ficaria verna", "basurotu", "lesser celandine", "", "Uromyces ficariae"),
    ("Coleosporium campanulae", "pas", "pas_tur", "Çançiçeği pası", "YS", "Campanula", "çançiçeği", "bellflower", "Pinus", "Coleosporium tussilaginis"),
    ("Coleosporium tussilaginis", "pas", "pas_tur", "Öksürükotu pası", "YS", "Tussilago farfara", "öksürükotu", "coltsfoot", "Pinus", "Puccinia poarum"),
    ("Cumminsiella mirabilissima", "pas", "pas_kah", "Mahonya pası", "YB", "Mahonia", "mahonya", "Oregon grape", "", ""),
    ("Gymnosporangium clavariiforme", "pas", "pas_ardic", "Ardıç–alıç pası", "IS", "Juniperus communis", "adi ardıç", "common juniper", "Crataegus", "Gymnosporangium sabinae; Gymnosporangium cornutum"),
    ("Gymnosporangium cornutum", "pas", "pas_ardic", "Ardıç–üvez pası", "IS", "Juniperus communis", "adi ardıç", "common juniper", "Sorbus aucuparia", "Gymnosporangium clavariiforme"),
    ("Gymnosporangium sabinae", "pas", "pas_ardic", "Armut pası (ardıç–armut pası)", "IS", "Juniperus sabina", "sabin ardıcı", "savin juniper", "Pyrus", "Gymnosporangium clavariiforme"),
    ("Kuehneola uredinis", "pas", "pas_tur", "Böğürtlen soluk pası", "YS", "Rubus fruticosus", "böğürtlen", "bramble", "", "Phragmidium violaceum"),
    ("Melampsora androsaemi", "pas", "pas_tur", "Kantaron pası", "YS", "Hypericum", "kantaron", "St John's wort", "", ""),
    ("Melampsora euonymi-caprearum", "pas", "pas_tur", "İğ ağacı–söğüt pası", "IS", "Salix caprea", "keçi söğüdü", "goat willow", "Euonymus europaeus", "Erysiphe capreae"),
    ("Melampsora euphorbiae", "pas", "pas_tur", "Sütleğen pası", "YS", "Euphorbia", "sütleğen", "spurge", "", "Aecidium euphorbiae"),
    ("Melampsora pulcherrima", "pas", "pas_tur", "Cıvaotu–akkavak pası", "IS", "Mercurialis annua", "cıvaotu", "annual mercury", "Populus alba", "Melampsora rostrupii"),
    ("Melampsora rostrupii", "pas", "pas_tur", "Cıvaotu–titrek kavak pası", "IS", "Mercurialis perennis", "çok yıllık cıvaotu", "dog's mercury", "Populus tremula", "Melampsora pulcherrima"),
    ("Milesia scolopendrii", "pas", "pas_tur", "Dil eğreltisi pası", "YS", "Asplenium scolopendrium", "dil eğreltisi", "hart's-tongue fern", "Abies", ""),
    ("Ochropsora anemones", "pas", "pas_tur", "Anemon–üvez pası", "I", "Anemone nemorosa", "orman anemonu", "wood anemone", "Sorbus", "Tranzschelia anemones; Urocystis anemones"),
    ("Phragmidium potentillae", "pas", "pas_tur", "Beşparmakotu pası", "YS", "Potentilla", "beşparmakotu", "cinquefoil", "", ""),
    ("Phragmidium rubi-idaei", "pas", "pas_tur", "Ahududu pası", "YS", "Rubus idaeus", "ahududu", "raspberry", "", "Kuehneola uredinis"),
    ("Phragmidium sanguisorbae", "pas", "pas_tur", "Çayırdüğmesi pası", "YS", "Sanguisorba minor", "küçük çayırdüğmesi", "salad burnet", "", ""),
    ("Phragmidium violaceum", "pas", "pas_mor", "Böğürtlen mor pası", "YS", "Rubus fruticosus", "böğürtlen", "bramble", "", "Kuehneola uredinis"),
    ("Puccinia aegopodii", "pas", "pas_kah", "Keçiayağı pası", "IY", "Aegopodium podagraria", "keçiayağı", "ground elder", "", "Erysiphe heraclei"),
    ("Puccinia arenariae", "pas", "pas_kabarik", "Karanfilgiller pası", "YS", "Caryophyllaceae", "karanfilgiller (yıldızotu, kumotu)", "pink family (chickweeds, sandworts)", "", ""),
    ("Puccinia asarina", "pas", "pas_kah", "Asarum pası", "IS", "Asarum europaeum", "Avrupa asarumu", "asarabacca", "", ""),
    ("Puccinia circaeae", "pas", "pas_kabarik", "Büyücüotu pası", "YS", "Circaea", "büyücüotu", "enchanter's nightshade", "", "Erysiphe circaeae"),
    ("Puccinia convolvuli", "pas", "pas_kah", "Çit sarmaşığı pası", "YS", "Calystegia sepium", "çit sarmaşığı", "hedge bindweed", "", "Erysiphe convolvuli"),
    ("Puccinia coronata", "pas", "pas_tur", "Taç pası (yulaf taç pası)", "IS", "Poaceae (Avena, Lolium)", "buğdaygiller (yulaf, çim)", "grasses (oats, ryegrass)", "Rhamnus, Frangula", "Puccinia poarum"),
    ("Puccinia glechomatis", "pas", "pas_kabarik", "Yer sarmaşığı pası", "YS", "Glechoma hederacea", "yer sarmaşığı", "ground ivy", "", ""),
    ("Puccinia komarovii", "pas", "pas_kah", "Kınaçiçeği pası", "YS", "Impatiens parviflora", "küçük çiçekli kınaçiçeği", "small balsam", "", ""),
    ("Puccinia lagenophorae", "pas", "pas_kadeh", "Kanaryaotu pası", "IS", "Senecio vulgaris", "kanaryaotu", "groundsel", "", ""),
    ("Puccinia lapsanae", "pas", "pas_kah", "Lapsana pası", "IY", "Lapsana communis", "lapsana", "nipplewort", "", "Puccinia taraxaci"),
    ("Puccinia malvacearum", "pas", "pas_kabarik", "Hatmi pası (ebegümeci pası)", "YB", "Malvaceae (Alcea, Malva)", "hatmi, ebegümeci", "hollyhock, mallow", "", ""),
    ("Puccinia oxalidis", "pas", "pas_tur", "Ekşiyonca pası", "YS", "Oxalis", "ekşiyonca", "wood sorrel", "Berberis, Mahonia", ""),
    ("Puccinia phragmitis", "pas", "pas_kah", "Kamış pası", "IS", "Phragmites australis", "kamış", "common reed", "Rumex, Rheum", "Erysiphe rumicicola"),
    ("Puccinia poarum", "pas", "pas_kadeh", "Öksürükotu–salkımotu pası", "IS", "Tussilago farfara", "öksürükotu", "coltsfoot", "Poa", "Coleosporium tussilaginis"),
    ("Puccinia sessilis", "pas", "pas_kadeh", "Yılanyastığı–ayı sarımsağı pası", "I", "Arum, Allium ursinum", "yılanyastığı, ayı sarımsağı", "lords-and-ladies, ramsons", "Phalaris arundinacea", ""),
    ("Puccinia sii-falcariae", "pas", "pas_kadeh", "Orakotu pası", "I", "Falcaria vulgaris", "orakotu", "longleaf", "", ""),
    ("Puccinia smyrnii", "pas", "pas_kadeh", "Smyrnium pası", "KI", "Smyrnium", "smyrnium (karakereviz)", "alexanders", "", ""),
    ("Puccinia suaveolens", "pas", "pas_sistem", "Kangal pası", "IY", "Cirsium arvense", "tarla kangalı", "creeping thistle", "", ""),
    ("Puccinia taraxaci", "pas", "pas_kah", "Karahindiba pası", "YS", "Taraxacum", "karahindiba", "dandelion", "", "Podosphaera taraxacorum"),
    ("Puccinia urticata", "pas", "pas_kadeh", "Isırgan kadeh pası", "IY", "Urtica dioica", "ısırgan", "stinging nettle", "Carex", "Erysiphe urticae"),
    ("Puccinia violae", "pas", "pas_kadeh", "Menekşe pası", "IS", "Viola", "menekşe", "violet", "", ""),
    ("Thekopsora areolata", "pas", "pas_tur", "Kuşkirazı–ladin pası", "YS", "Prunus padus", "kuşkirazı", "bird cherry", "Picea", "Taphrina padi"),
    ("Trachyspora alchemillae", "pas", "pas_sistem", "Aslanpençesi pası", "IY", "Alchemilla", "aslanpençesi", "lady's mantle", "", ""),
    ("Tranzschelia anemones", "pas", "pas_sistem", "Anemon sistemik pası", "I", "Anemone nemorosa", "orman anemonu", "wood anemone", "", "Ochropsora anemones; Urocystis anemones"),
    ("Triphragmium ulmariae", "pas", "pas_tur", "Erkeçsakalı pası", "IY", "Filipendula ulmaria", "erkeçsakalı", "meadowsweet", "", "Podosphaera filipendulae"),
    ("Uromyces ficariae", "pas", "pas_kah", "Basurotu pası", "I", "Ficaria verna", "basurotu", "lesser celandine", "", "Aecidium ficariae"),
    ("Uromyces hyacinthi", "pas", "pas_kah", "Yaban sümbülü pası", "I", "Hyacinthoides non-scripta", "yaban sümbülü", "bluebell", "", ""),
    # Külleme
    ("Blumeria graminicola", "kul", "kul", "Çayır otu küllemesi", "IS", "Poaceae (Poa)", "çayır otları (salkımotu)", "grasses (meadow-grass)", "", ""),
    ("Erysiphe alliariicola", "kul", "kul", "Sarımsakotu küllemesi", "YS", "Alliaria petiolata", "sarımsakotu", "garlic mustard", "", "Erysiphe radulescui"),
    ("Erysiphe aquilegiae", "kul", "kul", "Hasekiküpesi küllemesi", "YS", "Aquilegia, Ranunculaceae", "hasekiküpesi ve düğünçiçeğigiller", "columbine and buttercup family", "", ""),
    ("Erysiphe berberidis", "kul", "kul", "Kadıntuzluğu küllemesi", "YS", "Berberis", "kadıntuzluğu", "barberry", "", ""),
    ("Erysiphe capreae", "kul", "kul", "Söğüt küllemesi", "YS", "Salix", "söğüt", "willow", "", "Melampsora euonymi-caprearum"),
    ("Erysiphe circaeae", "kul", "kul", "Büyücüotu küllemesi", "YS", "Circaea", "büyücüotu", "enchanter's nightshade", "", "Puccinia circaeae"),
    ("Erysiphe convolvuli", "kul", "kul", "Tarla sarmaşığı küllemesi", "YS", "Convolvulus, Calystegia", "tarla sarmaşığı, çit sarmaşığı", "bindweeds", "", "Puccinia convolvuli"),
    ("Erysiphe corylacearum", "kul", "kul", "Fındık küllemesi (yeni tip)", "YS", "Corylus avellana", "fındık", "hazel", "", "Phyllactinia guttata"),
    ("Erysiphe euonymi", "kul", "kul", "İğ ağacı küllemesi", "YS", "Euonymus europaeus", "Avrupa iğ ağacı", "spindle", "", "Erysiphe euonymicola"),
    ("Erysiphe euonymicola", "kul", "kul", "Japon iğ ağacı küllemesi", "YB", "Euonymus japonicus", "Japon iğ ağacı (taflan)", "Japanese spindle", "", "Erysiphe euonymi"),
    ("Erysiphe heraclei", "kul", "kul", "Maydanozgiller küllemesi", "YS", "Apiaceae (Heracleum, Daucus)", "maydanozgiller (ayıpençesi, havuç)", "carrot family (hogweed, carrot)", "", "Puccinia aegopodii"),
    ("Erysiphe macleayae", "kul", "kul", "Kırlangıçotu küllemesi", "YS", "Chelidonium majus, Macleaya", "kırlangıçotu", "greater celandine, plume poppy", "", ""),
    ("Erysiphe necator", "kul", "kul", "Asma küllemesi (bağ küllemesi)", "IS", "Vitis vinifera", "asma", "grapevine", "", ""),
    ("Erysiphe platani", "kul", "kul", "Çınar küllemesi", "YS", "Platanus", "çınar", "plane tree", "", ""),
    ("Erysiphe polygoni", "kul", "kul", "Çobandeğneği küllemesi", "YS", "Polygonum aviculare", "çobandeğneği", "knotgrass", "", "Erysiphe rumicicola"),
    ("Erysiphe radulescui", "kul", "kul", "Turpgiller küllemesi", "YS", "Brassicaceae, Papaver", "turpgiller (lahana, hardal), gelincik", "cabbage family, poppies", "", "Erysiphe alliariicola"),
    ("Erysiphe rumicicola", "kul", "kul", "Labada küllemesi", "YS", "Rumex", "labada", "dock", "", "Erysiphe polygoni"),
    ("Erysiphe sambucina", "kul", "kul", "Mürver küllemesi", "YS", "Sambucus", "mürver", "elder", "", ""),
    ("Erysiphe trifoliorum", "kul", "kul", "Üçgül küllemesi", "YS", "Trifolium, Fabaceae", "üçgül ve baklagiller", "clover and other legumes", "", ""),
    ("Erysiphe urticae", "kul", "kul", "Isırgan küllemesi", "YS", "Urtica", "ısırgan", "nettle", "", "Puccinia urticata"),
    ("Golovinomyces asperifolii", "kul", "kul", "Unutmabeni küllemesi", "YS", "Myosotis, Echium", "unutmabeni, engerekotu", "forget-me-not, viper's bugloss", "", "Golovinomyces asperifoliorum"),
    ("Golovinomyces asperifoliorum", "kul", "kul", "Karakafesotu küllemesi", "YS", "Symphytum, Pulmonaria", "karakafesotu, ciğerotu", "comfrey, lungwort", "", "Golovinomyces asperifolii"),
    ("Golovinomyces asterum", "kul", "kul", "Yıldızçiçeği küllemesi", "YS", "Aster, Symphyotrichum", "yıldızçiçeği", "asters", "", ""),
    ("Golovinomyces bolayi", "kul", "kul", "Marul–hindiba küllemesi", "YS", "Lactuca, Cichorium", "marul, hindiba", "lettuce, chicory", "", "Golovinomyces sonchicola"),
    ("Golovinomyces depressus", "kul", "kul", "Dulavratotu küllemesi", "YS", "Arctium", "dulavratotu", "burdock", "", ""),
    ("Golovinomyces sonchicola", "kul", "kul", "Eşekgevreği küllemesi", "YS", "Sonchus", "eşekgevreği", "sowthistle", "", "Golovinomyces bolayi"),
    ("Golovinomyces sordidus", "kul", "kul", "Sinirotu küllemesi", "YS", "Plantago", "sinirotu", "plantain", "", ""),
    ("Neoerysiphe galeopsidis", "kul", "kul", "Ballıbabagiller küllemesi", "YS", "Galeopsis, Lamium, Stachys", "ballıbabagiller", "dead-nettle family", "", ""),
    ("Phyllactinia fraxini", "kul", "kul_alt", "Dişbudak küllemesi", "YS", "Fraxinus", "dişbudak", "ash", "", ""),
    ("Phyllactinia guttata", "kul", "kul_alt", "Fındık–gürgen iğneli küllemesi", "YS", "Corylus, Carpinus, Betula", "fındık, gürgen, huş", "hazel, hornbeam, birch", "", "Erysiphe corylacearum"),
    ("Podosphaera aphanis", "kul", "kul", "Çilek küllemesi", "IS", "Fragaria", "çilek", "strawberry", "", ""),
    ("Podosphaera clandestina", "kul", "kul", "Alıç küllemesi", "IS", "Crataegus, Prunus", "alıç, kiraz", "hawthorn, cherry", "", ""),
    ("Podosphaera epilobii", "kul", "kul", "Yakıotu küllemesi", "YS", "Epilobium", "yakıotu", "willowherb", "", ""),
    ("Podosphaera erigerontis-canadensis", "kul", "kul", "Şifaotu küllemesi", "YS", "Erigeron canadensis, Asteraceae", "şifaotu ve papatyagiller", "Canadian fleabane and other daisies", "", "Podosphaera taraxacorum"),
    ("Podosphaera filipendulae", "kul", "kul", "Erkeçsakalı küllemesi", "YS", "Filipendula ulmaria", "erkeçsakalı", "meadowsweet", "", "Triphragmium ulmariae"),
    ("Podosphaera macularis", "kul", "kul", "Şerbetçiotu küllemesi", "IS", "Humulus lupulus", "şerbetçiotu", "hop", "", ""),
    ("Podosphaera pannosa", "kul", "kul", "Gül küllemesi", "IS", "Rosa", "gül", "rose", "", ""),
    ("Podosphaera taraxacorum", "kul", "kul", "Karahindiba küllemesi", "YS", "Taraxacum", "karahindiba", "dandelion", "", "Puccinia taraxaci"),
    ("Sawadaea bicornis", "kul", "kul", "Akçaağaç küllemesi", "YS", "Acer campestre, A. pseudoplatanus", "ova akçaağacı, dağ akçaağacı", "field maple, sycamore", "", "Sawadaea tulasnei; Rhytisma acerinum"),
    ("Sawadaea tulasnei", "kul", "kul", "Çınar yapraklı akçaağaç küllemesi", "YS", "Acer platanoides", "çınar yapraklı akçaağaç", "Norway maple", "", "Sawadaea bicornis"),
    # Rastık
    ("Urocystis anemones", "rast", "rast_yap", "Anemon rastığı", "I", "Anemone, Ranunculaceae", "anemon ve düğünçiçeğigiller", "anemones and buttercup family", "", "Tranzschelia anemones"),
    ("Ustilago cynodontis", "rast", "rast_cicek", "Köpekdişi ayrığı rastığı", "YS", "Cynodon dactylon", "köpekdişi ayrığı", "Bermuda grass", "", ""),
    # Taphrina
    ("Taphrina alni", "taph", "taph_dil", "Kızılağaç kozalak dil uru", "YS", "Alnus incana, A. glutinosa", "kızılağaç", "alder", "", ""),
    ("Taphrina betulina", "taph", "taph_sup", "Huş cadı süpürgesi", "YB", "Betula", "huş", "birch", "", ""),
    ("Taphrina deformans", "taph", "taph_kiv", "Şeftali yaprak kıvırcıklığı", "I", "Prunus persica", "şeftali, nektarin, badem", "peach, nectarine, almond", "", ""),
    ("Taphrina padi", "taph", "taph_cep", "Kuşkirazı cep hastalığı", "IY", "Prunus padus", "kuşkirazı", "bird cherry", "", "Thekopsora areolata"),
    ("Taphrina pruni", "taph", "taph_cep", "Erik cep hastalığı", "IY", "Prunus domestica, P. spinosa", "erik, çakal eriği", "plum, blackthorn", "", ""),
    # Diğerleri
    ("Rhytisma acerinum", "katran", "katran", "Akçaağaç katran lekesi", "YS", "Acer", "akçaağaç", "maple", "", "Sawadaea bicornis"),
    ("Rhytisma salicinum", "katran", "katran", "Söğüt katran lekesi", "YS", "Salix", "söğüt", "willow", "", ""),
    ("Lophodermium pinastri", "igne", "igne", "Çam iğne yaprak dökümü etkeni", "YB", "Pinus", "çam", "pine", "", ""),
    ("Epichloe typhina", "epi", "epi", "Çayır otu kın hastalığı", "IY", "Poaceae (Dactylis, Phleum)", "çayır otları (domuz ayrığı, çayır kuyruğu)", "grasses (cock's-foot, timothy)", "", ""),
    ("Exobasidium rhododendri", "exo", "exo_ur", "Orman gülü uru", "YS", "Rhododendron ferrugineum, R. hirsutum", "dağ orman gülü", "alpine rose", "", ""),
    ("Exobasidium vaccinii", "exo", "exo_vac", "Kırmızı yabanmersini yaprak uru", "IY", "Vaccinium vitis-idaea", "kırmızı yabanmersini", "lingonberry", "", ""),
]
# Katalogda olanlar (kayıtları korunur)
ESKI = [("Claviceps purpurea", "ergot", "Secale, Poaceae"), ("Mycosarcoma maydis", "rast", "Zea mays")]

SINIF = {"Pucciniales": ("Basidiomycota", "Pucciniomycetes"), "Helotiales": ("Ascomycota", "Leotiomycetes"),
         "Erysiphales": ("Ascomycota", "Leotiomycetes"), "Rhytismatales": ("Ascomycota", "Leotiomycetes"),
         "Taphrinales": ("Ascomycota", "Taphrinomycetes"), "Exobasidiales": ("Basidiomycota", "Exobasidiomycetes"),
         "Ustilaginales": ("Basidiomycota", "Ustilaginomycetes"), "Urocystidales": ("Basidiomycota", "Ustilaginomycetes"),
         "Hypocreales": ("Ascomycota", "Sordariomycetes")}
EL_TAX = {"Erysiphe alliariicola": ("Helotiales", "Erysiphaceae"), "Erysiphe rumicicola": ("Helotiales", "Erysiphaceae"),
          "Erysiphe sambucina": ("Helotiales", "Erysiphaceae"), "Podosphaera taraxacorum": ("Helotiales", "Erysiphaceae"),
          "Melampsora androsaemi": ("Pucciniales", "Melampsoraceae")}
MEVSIM_KOD = {"S", "YS", "Y", "I", "IY", "IS", "SK", "KI", "YB"}


def tsv(p):
    with open(p, encoding="utf-8", newline="") as f:
        txt = f.read()
    return [l.split("\t") for l in txt.replace("\r\n", "\n").split("\n") if l.strip()]


def yaz(p, rows):
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write("\n".join("\t".join(r) for r in rows) + "\n")


def main():
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from yeni_kayit_sozluk import MEVSIM
    idler = {r[1]: r[0] for r in tsv(os.path.join(ROOT, "training/e14_turler.tsv"))[1:]}
    tax = {x["tur"]: (x["takim"], x["familya"]) for x in json.load(open(os.path.join(ROOT, "training/e14_aday.json"), encoding="utf-8"))}
    tax.update(EL_TAX)
    adlar = {x["tur"]: x["ingilizce_ad"] for x in json.load(open(os.path.join(ROOT, "training/e14_aday.json"), encoding="utf-8"))}
    assert len(T) + len(ESKI) == len(idler) == 103, (len(T), len(idler))
    K = []
    for (lat, grup, bel, ad, m, kon, kon_tr, kon_en, ara, benz) in T:
        sid = idler[lat]
        assert sid not in MEVCUT and bel in TANIM and m in MEVSIM_KOD, lat
        hab = []
        for i in range(10):
            yerel = kon_tr if i == 0 else kon_en if i == 1 else ""
            s = f"{KONUKCU[i]}: {kon}" + (f" ({yerel})" if yerel else "")
            if ara:
                s += f"; {ARA[i]}: {ara}"
            hab.append(s)
        K.append(dict(id=sid, lat=lat, grup=grup, ad=ad, d=TANIM[bel], n=NOT[GRUP_NOT[grup]], m=m, hab=hab, b=benz, kon=kon, ara=ara))
    ids = {k["id"] for k in K}

    # species.tsv
    sp = tsv(f"{A}/species.tsv")
    head, body = sp[0], [r for r in sp[1:] if r[0] not in ids]
    for k in K:
        body.append([k["id"], k["lat"], k["ad"], "INEDIBLE", k["d"][0], k["b"], MEVSIM[k["m"]][0], k["hab"][0], "—", k["n"][0], ""])
    yaz(f"{A}/species.tsv", [head] + body)
    order = [r[0] for r in body]

    # i18n/*/species.tsv
    for lang in L10 + L17:
        i = L10.index(lang) + 1 if lang in L10 else 1  # 17 yeni dilde İngilizce metin; mevsim yeni_dil_alanlar ile çevrilir
        rows = tsv(f"{A}/i18n/{lang}/species.tsv")
        h, old = rows[0], {r[0]: r for r in rows[1:] if r[0] not in ids}
        for k in K:
            old[k["id"]] = [k["id"], k["d"][i], k["b"], MEVSIM[k["m"]][i], k["hab"][i], "—", k["n"][i]]
        missing = [o for o in order if o not in old]
        assert not missing, (lang, missing[:5])
        yaz(f"{A}/i18n/{lang}/species.tsv", [h] + [old[o] for o in order])

    # taxonomy.tsv
    tx = tsv(f"{A}/taxonomy.tsv")
    th = tx[0]
    tum = K + [dict(id=idler[lat], lat=lat) for lat, _, _ in ESKI]
    tid = {k["id"] for k in tum}
    tb = [r for r in tx[1:] if r[0] not in tid]
    for k in tum:
        o, fam = tax[k["lat"]]
        ph, cl = SINIF[o]
        tb.append([k["id"], "Fungi", ph, cl, o, fam])
    yaz(f"{A}/taxonomy.tsv", [th] + tb)

    # patojen.tsv: uygulamadaki "Bitki Patojeni Mantarlar" bölümünün tür listesi
    pt = [["id", "grup", "konukcu", "ara_konukcu"]]
    for k in K:
        pt.append([k["id"], k["grup"], k["kon"], k["ara"]])
    for lat, grup, kon in ESKI:
        pt.append([idler[lat], grup, kon, ""])
    yaz(f"{A}/patojen.tsv", pt)

    # names.tsv: İngilizce yaygın ad
    nm = tsv(f"{A}/i18n/names.tsv")
    nh, nb = nm[0], [r for r in nm[1:] if r[0] not in ids]
    for k in K:
        en = adlar.get(k["lat"], "")
        if en:
            en = en[0].upper() + en[1:]
            nb.append([k["id"], en] + [""] * (len(nh) - 2))
    yaz(f"{A}/i18n/names.tsv", [nh] + nb)
    print(f"{len(K)} yeni kayıt, {len(pt) - 1} patojen satırı")


if __name__ == "__main__":
    main()
