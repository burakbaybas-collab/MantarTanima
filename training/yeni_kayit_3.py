"""Yeni tür kayıtları, 3. parti (101–150). Alan açıklamaları için bkz. yeni_kayit_1.py."""
from yeni_kayit_1 import GI_NOT

T = []


def t(id, ad, y, yer, m, s, b, takim, familya, d, n=None, sendrom=""):
    T.append(dict(id=id, ad=ad, y=y, yer=yer, m=m, s=s, b=b, takim=takim, familya=familya, d=d, n=n, sendrom=sendrom))


def L(*a):
    assert len(a) == 10
    return list(a)


ENT_NOT = L("Pembe spor izli Entoloma'ların hiçbiri yenmemelidir; mide-bağırsak zehirlenmesi yapar.",
            "No pink-spored Entoloma should be eaten; they cause gastrointestinal poisoning.",
            "Keine rosasporigen Rötlinge essen; sie verursachen Magen-Darm-Vergiftungen.",
            "Aucun entolome à spores roses ne doit être consommé ; troubles digestifs.",
            "Nessun entoloma a spore rosa va mangiato; provoca disturbi gastrointestinali.",
            "No debe comerse ningún Entoloma de esporas rosas; causan trastornos digestivos.",
            "粉褶菌属均不宜食用，可引起胃肠道中毒。",
            "Ни одну розовоспоровую энтолому есть нельзя; вызывают желудочно-кишечные отравления.",
            "Żadnego dzwonkówki o różowych zarodnikach nie należy jeść; powodują zatrucia.",
            "Жодну рожевоспорову ентолому їсти не можна; спричиняють шлунково-кишкові отруєння.")
GAL_NOT = L("Galerina cinsinde ölümcül amatoksinli türler (G. marginata) bulunur; küçük kahverengi mantarların hiçbiri yenmemelidir.",
            "Galerina includes deadly amatoxin species (G. marginata); never eat little brown mushrooms.",
            "Häublinge enthalten tödliche Amatoxin-Arten (G. marginata); kleine braune Pilze nie essen.",
            "Le genre Galerina compte des espèces mortelles (G. marginata) ; ne jamais manger de petits champignons bruns.",
            "Il genere Galerina comprende specie mortali (G. marginata); mai mangiare piccoli funghi bruni.",
            "Galerina incluye especies mortales (G. marginata); nunca comer pequeños hongos pardos.",
            "盔孢伞属含致命的鹅膏毒肽种类（如纹缘盔孢伞），切勿食用小型褐色蘑菇。",
            "В роде галерина есть смертельные виды (G. marginata); мелкие бурые грибы не есть.",
            "W rodzaju hełmówka są śmiertelne gatunki (G. marginata); nigdy nie jeść małych brązowych grzybów.",
            "У роді галерина є смертельні види (G. marginata); дрібних бурих грибів не їсти.")
PSI_NOT = L("Psilosibin içerdiği bildirilir; halüsinasyon ve bilinç bozukluğu yapar, yasal düzenlemeye tabidir.",
            "Reported to contain psilocybin; causes hallucinations and confusion; legally controlled.",
            "Soll Psilocybin enthalten; verursacht Halluzinationen und Verwirrtheit; gesetzlich geregelt.",
            "Contiendrait de la psilocybine ; hallucinations et confusion ; substance réglementée.",
            "Contiene psilocibina secondo le segnalazioni; allucinazioni e confusione; sostanza controllata.",
            "Se ha descrito que contiene psilocibina; alucinaciones y confusión; sustancia controlada.",
            "据报道含裸盖菇素，可致幻觉和意识混乱，受法律管制。",
            "Сообщается о содержании псилоцибина; вызывает галлюцинации и спутанность; запрещён законом.",
            "Podobno zawiera psylocybinę; wywołuje halucynacje i splątanie; substancja kontrolowana.",
            "Повідомляється про вміст псилоцибіну; спричиняє галюцинації та сплутаність; заборонений законом.")
HEL_NOT = L("Çiğken zehirlidir; Helvella türlerinin pişmiş hâlde bile yenmesi önerilmez.",
            "Poisonous raw; eating Helvella species is not advised even cooked.",
            "Roh giftig; auch gegart wird vom Verzehr von Lorcheln abgeraten.",
            "Toxique cru ; même cuites, les helvelles sont déconseillées.",
            "Velenosa cruda; anche cotte le elvelle sono sconsigliate.",
            "Tóxica en crudo; incluso cocinadas, no se recomiendan las helvelas.",
            "生食有毒，即使煮熟也不建议食用马鞍菌。",
            "Ядовита в сыром виде; лопастники не рекомендуется есть даже после варки.",
            "Trująca na surowo; piestrzyc nie zaleca się jeść nawet po ugotowaniu.",
            "Отруйна в сирому вигляді; лопатенці не радять їсти навіть після варіння.")
GOMP_NOT = L("Yenir; yapışkan şapka derisi soyulmalıdır. Kuzey Amerika türüdür, yalnızca iyi tanınırsa toplanmalıdır.",
             "Edible; peel off the slimy cap skin. A North American species, collect only if well known.",
             "Essbar; schleimige Huthaut abziehen. Nordamerikanische Art, nur bei sicherer Kenntnis sammeln.",
             "Comestible ; peler la cuticule visqueuse. Espèce nord-américaine, ne récolter que si bien connue.",
             "Commestibile; togliere la cuticola viscida. Specie nordamericana, raccogliere solo se ben nota.",
             "Comestible; pelar la cutícula viscosa. Especie norteamericana, recolectar solo si se conoce bien.",
             "可食，须剥去黏滑表皮。北美种，仅在熟识时采集。",
             "Съедобен; слизистую кожицу снимать. Североамериканский вид, собирать только при уверенном знании.",
             "Jadalny; śluzowatą skórkę zdjąć. Gatunek północnoamerykański, zbierać tylko przy pewnej znajomości.",
             "Їстівний; слизьку шкірку знімати. Північноамериканський вид, збирати лише за впевненого знання.")


def ekle_hepsi():
    t("diaporthopsis_urticae", "", "I", ["bitki_sap"], "IY", "keseli", "", "Diaporthales", "Diaporthaceae",
      L("Ölü ısırgan saplarında siyah noktacıklar hâlinde çıkan küçük keseli mantar.", "Small sac fungus forming black dots on dead nettle stems.",
        "Kleiner Schlauchpilz, schwarze Punkte auf toten Brennnesselstängeln.", "Petit ascomycète en points noirs sur tiges mortes d'ortie.",
        "Piccolo ascomicete a puntini neri su steli morti di ortica.", "Pequeño ascomiceto en puntos negros sobre tallos muertos de ortiga.",
        "枯死荨麻茎上呈黑点状的小型子囊菌。", "Мелкий сумчатый гриб в виде чёрных точек на мёртвых стеблях крапивы.",
        "Mały workowiec tworzący czarne kropki na martwych łodygach pokrzywy.", "Дрібний сумчастий гриб у вигляді чорних цяток на мертвих стеблах кропиви."))
    t("diatrype_virescens", "", "I", ["kabuk", "odun_yaprak"], "YB", "keseli", "Diatrype stigma", "Xylariales", "Diatrypaceae",
      L("Ölü dallarda kabuğu yırtarak çıkan yeşilimsi-siyah yastıkçıklar.", "Greenish-black cushions breaking through the bark of dead branches.",
        "Grünlich-schwarze Polster, die die Rinde toter Äste durchbrechen.", "Coussinets noir verdâtre perçant l'écorce des branches mortes.",
        "Cuscinetti nero-verdastri che rompono la corteccia di rami morti.", "Cojines negro verdosos que rompen la corteza de ramas muertas.",
        "突破枯枝树皮的绿黑色小垫。", "Зеленовато-чёрные подушечки, прорывающие кору мёртвых веток.",
        "Zielonkawoczarne poduszeczki przebijające korę martwych gałęzi.", "Зеленувато-чорні подушечки, що проривають кору мертвих гілок."))
    t("diplocarpa_irregularis", "", "I", ["cayir", "yosun"], "S", "keseli", "Geoglossum spp.", "Helotiales", "",
      L("Çayırda siyah, düzensiz loblu dil biçimli küçük mantar.", "Small black, irregularly lobed tongue-like fungus in grassland.",
        "Kleiner schwarzer, unregelmäßig gelappter zungenförmiger Pilz in Wiesen.", "Petit champignon noir en langue irrégulièrement lobée, en prairie.",
        "Piccolo fungo nero a lingua irregolarmente lobata, nei prati.", "Pequeño hongo negro en forma de lengua irregularmente lobulada, en prados.",
        "草地上不规则分裂的黑色舌状小真菌。", "Маленький чёрный неправильно-лопастной языковидный гриб на лугах.",
        "Mały czarny, nieregularnie płatowaty, językowaty grzyb na łąkach.", "Маленький чорний неправильно-лопатевий язикоподібний гриб на луках."))
    t("durella_connivens", "", "I", ["odun_yaprak"], "YB", "keseli", "", "Helotiales", "Helotiaceae",
      L("Ölü odunda siyah, kenarı içe kıvrık küçük disk mantarları.", "Small black discs with inrolled margins on dead wood.",
        "Kleine schwarze Scheiben mit eingerolltem Rand auf totem Holz.", "Petits disques noirs à marge enroulée sur bois mort.",
        "Piccoli dischi neri con margine involuto su legno morto.", "Pequeños discos negros con margen enrollado sobre madera muerta.",
        "枯木上边缘内卷的黑色小盘菌。", "Мелкие чёрные диски с подвёрнутым краем на мёртвой древесине.",
        "Małe czarne krążki z podwiniętym brzegiem na martwym drewnie.", "Дрібні чорні диски з підгорнутим краєм на мертвій деревині."))
    t("endothia_gyrosa", "", "I", ["kabuk", "odun_yaprak", "dogu_kn_amerika"], "YB", "keseli", "Nectria cinnabarina", "Diaporthales", "Cryphonectriaceae",
      L("Meşe ve kayın köklerinde parlak turuncu, kıvrımlı yastıkçıklar.", "Bright orange, convoluted cushions on oak and beech roots.",
        "Leuchtend orange, gewundene Polster an Eichen- und Buchenwurzeln.", "Coussinets orange vif, contournés, sur racines de chêne et hêtre.",
        "Cuscinetti arancio vivo, contorti, su radici di quercia e faggio.", "Cojines naranja vivo, contorneados, sobre raíces de roble y haya.",
        "栎和山毛榉根上亮橙色、回旋状的小垫。", "Ярко-оранжевые извилистые подушечки на корнях дуба и бука.",
        "Jaskrawopomarańczowe, kręte poduszeczki na korzeniach dębu i buka.", "Яскраво-помаранчеві звивисті подушечки на коренях дуба й бука."))
    for sid, d10 in [
        ("entoloma_incarnatofuscescens", L("Lacivert-siyah küçük şapka, mavi sap, pembe lameller; çayırda.", "Small navy-black cap, blue stem, pink gills; in grassland.",
                                           "Kleiner marineblau-schwarzer Hut, blauer Stiel, rosa Lamellen; in Wiesen.", "Petit chapeau bleu marine-noir, pied bleu, lames roses ; prairies.",
                                           "Piccolo cappello blu-nero, gambo blu, lamelle rosa; nei prati.", "Sombrero pequeño azul marino-negro, pie azul, láminas rosas; en prados.",
                                           "小型藏青至黑色菌盖，蓝色菌柄，粉色菌褶，生于草地。", "Маленькая тёмно-синяя шляпка, синяя ножка, розовые пластинки; на лугах.",
                                           "Mały granatowoczarny kapelusz, niebieski trzon, różowe blaszki; na łąkach.", "Маленька темно-синя шапинка, синя ніжка, рожеві пластинки; на луках.")),
        ("entoloma_murrayi", L("Sivri konik, tamamen sarı, ipeksi küçük mantar; pembe spor izi.", "Small, entirely yellow, silky mushroom with a pointed conical cap; pink spores.",
                               "Kleiner, ganz gelber, seidiger Pilz mit spitzem Kegelhut; rosa Sporen.", "Petit champignon tout jaune, soyeux, chapeau conique pointu ; spores roses.",
                               "Piccolo fungo tutto giallo, sericeo, cappello conico appuntito; spore rosa.", "Hongo pequeño, todo amarillo, sedoso, sombrero cónico puntiagudo; esporas rosas.",
                               "全体黄色、丝光的小蘑菇，菌盖尖锥形，孢子印粉色。", "Маленький целиком жёлтый шелковистый гриб с острой конической шляпкой; споры розовые.",
                               "Mały, cały żółty, jedwabisty grzyb o spiczastym stożkowatym kapeluszu; zarodniki różowe.", "Маленький цілком жовтий шовковистий гриб із гострою конічною шапинкою; спори рожеві.")),
        ("entoloma_quadratum", L("Sivri konik, somon-turuncu küçük mantar; pembe spor izi.", "Small salmon-orange mushroom with a pointed conical cap; pink spores.",
                                 "Kleiner lachsoranger Pilz mit spitzem Kegelhut; rosa Sporen.", "Petit champignon orange saumon, chapeau conique pointu ; spores roses.",
                                 "Piccolo fungo arancio salmone, cappello conico appuntito; spore rosa.", "Hongo pequeño naranja salmón, sombrero cónico puntiagudo; esporas rosas.",
                                 "鲑橙色小蘑菇，菌盖尖锥形，孢子印粉色。", "Маленький лососево-оранжевый гриб с острой конической шляпкой; споры розовые.",
                                 "Mały łososiowopomarańczowy grzyb o spiczastym kapeluszu; zarodniki różowe.", "Маленький лососево-помаранчевий гриб із гострою шапинкою; спори рожеві."))]:
        yer = ["cayir", "yosun"] if sid == "entoloma_incarnatofuscescens" else ["yaprak", "yosun", "kn_amerika"]
        t(sid, "", "P", yer, "YS", "pembe", "Entoloma spp.; Hygrocybe spp.", "Agaricales", "Entolomataceae", d10, ENT_NOT, "GI")
    t("eriopezia_caesia", "", "I", ["kabuk", "mese"], "YB", "keseli", "", "Helotiales", "",
      L("Eski meşe kabuğunda pamuksu mavi-gri altlık üzerinde minik diskler.", "Tiny discs on a cottony blue-grey subiculum on old oak bark.",
        "Winzige Scheiben auf wattigem blaugrauem Subikulum an alter Eichenrinde.", "Minuscules disques sur subiculum cotonneux gris-bleu, vieille écorce de chêne.",
        "Minuscoli dischi su subicolo cotonoso grigio-blu, su vecchia corteccia di quercia.", "Diminutos discos sobre subículo algodonoso gris azulado, en corteza vieja de roble.",
        "老栎树皮上蓝灰色棉絮状基垫上的微小盘体。", "Крошечные диски на ватном сизом субикулуме на старой коре дуба.",
        "Drobne krążki na watowatym niebieskoszarym subikulum na starej korze dębu.", "Крихітні диски на ватному сизому субікулумі на старій корі дуба."))
    t("eutypella_prunastri", "", "I", ["kabuk"], "YB", "keseli", "", "Xylariales", "Diatrypaceae",
      L("Erik ve kiraz dallarında kabuğu yırtan siyah boyunlu gruplar.", "Groups of black necks breaking through bark of plum and cherry branches.",
        "Gruppen schwarzer Hälse, die die Rinde von Pflaumen- und Kirschzweigen durchbrechen.", "Groupes de cols noirs perçant l'écorce de prunier et cerisier.",
        "Gruppi di colli neri che rompono la corteccia di susino e ciliegio.", "Grupos de cuellos negros que rompen la corteza de ciruelo y cerezo.",
        "突破李和樱桃枝树皮的黑色颈部群。", "Группы чёрных шеек, прорывающих кору сливы и вишни.",
        "Grupy czarnych szyjek przebijających korę śliw i wiśni.", "Групи чорних шийок, що проривають кору сливи й вишні."))
    t("femsjonia_peziziformis", "", "I", ["odun_yaprak"], "SK", "sari", "Dacrymyces spp.", "Dacrymycetales", "Dacrymycetaceae",
      L("Ölü dallarda tüylü kenarlı, parlak sarı jelatinimsi diskler.", "Bright yellow gelatinous discs with a hairy rim on dead branches.",
        "Leuchtend gelbe gallertige Scheiben mit behaartem Rand an toten Ästen.", "Disques gélatineux jaune vif à bord velu sur branches mortes.",
        "Dischi gelatinosi giallo vivo con orlo peloso su rami morti.", "Discos gelatinosos amarillo vivo con borde piloso sobre ramas muertas.",
        "枯枝上边缘有毛的亮黄色胶质盘。", "Ярко-жёлтые студенистые диски с опушённым краем на мёртвых ветках.",
        "Jaskrawożółte galaretowate krążki z owłosionym brzegiem na martwych gałęziach.", "Яскраво-жовті драглисті диски з опушеним краєм на мертвих гілках."))
    t("flammulaster_muricatus", "", "I", ["odun_yaprak"], "YS", "pas", "Pholiota spp.", "Agaricales", "Tubariaceae",
      L("Pas-kahve, sivri pulcuklu küçük şapka; kenarda saçak; ölü kayın odununda.", "Small rusty-brown cap with pointed scales and fringed margin; on dead beech.",
        "Kleiner rostbrauner Hut mit spitzen Schüppchen und gefranstem Rand; auf totem Buchenholz.", "Petit chapeau brun rouille à écailles pointues et marge frangée ; hêtre mort.",
        "Piccolo cappello bruno ruggine con squame appuntite e margine frangiato; faggio morto.", "Sombrero pequeño pardo óxido con escamas puntiagudas y margen con flecos; haya muerta.",
        "小型锈褐色菌盖具尖鳞片，边缘有流苏，生于山毛榉枯木。", "Маленькая ржаво-бурая шляпка с острыми чешуйками и бахромчатым краем; на мёртвом буке.",
        "Mały rdzawobrązowy kapelusz z ostrymi łuskami i frędzlastym brzegiem; na martwym buku.", "Маленька іржаво-бура шапинка з гострими лусками й бахромчастим краєм; на мертвому буку."))
    t("flavodon_flavus", "", "I", ["tropik_odun", "asya"], "YB", "beyaz", "Irpex lacteus", "Polyporales", "Irpicaceae",
      L("Ölü dallarda parlak sarı, dişli alt yüzlü raf ya da kabuk mantarı; tropik Asya.", "Bright yellow bracket or crust with a toothed underside on dead branches; tropical Asia.",
        "Leuchtend gelber Konsolen- oder Krustenpilz mit zahniger Unterseite; tropisches Asien.", "Croûte ou console jaune vif à face inférieure dentée ; Asie tropicale.",
        "Mensola o crosta giallo vivo con pagina inferiore dentata; Asia tropicale.", "Ménsula o costra amarillo vivo con cara inferior dentada; Asia tropical.",
        "枯枝上下表面有齿的亮黄色檐状或平伏真菌，分布于热带亚洲。", "Ярко-жёлтый полка- или коркообразный гриб с зубчатой нижней стороной; тропическая Азия.",
        "Jaskrawożółty owocnik półkowaty lub rozpostarty z ząbkowanym spodem; tropikalna Azja.", "Яскраво-жовтий полицеподібний або кірковий гриб із зубчастою нижньою стороною; тропічна Азія."))
    t("floccularia_albolanaripes", "", "I", ["igne", "bati_kn_amerika"], "YS", "beyaz", "Tricholoma spp.; Armillaria spp.", "Agaricales", "Agaricaceae",
      L("Sarı-kahve şapka, sarı lameller; halkanın altında sap beyaz yünlü pullu.", "Yellow-brown cap, yellow gills; stem woolly-scaly white below the ring.",
        "Gelbbrauner Hut, gelbe Lamellen; Stiel unter dem Ring weiß wollig-schuppig.", "Chapeau brun jaune, lames jaunes ; pied laineux blanc sous l'anneau.",
        "Cappello bruno-giallo, lamelle gialle; gambo lanoso bianco sotto l'anello.", "Sombrero pardo amarillento, láminas amarillas; pie lanoso blanco bajo el anillo.",
        "黄褐色菌盖，黄色菌褶，菌环下菌柄有白色绒毛鳞片。", "Жёлто-бурая шляпка, жёлтые пластинки; ножка под кольцом белая шерстисто-чешуйчатая.",
        "Żółtobrązowy kapelusz, żółte blaszki; trzon pod pierścieniem biały, wełnisto-łuskowaty.", "Жовто-бура шапинка, жовті пластинки; ніжка під кільцем біла, вовнисто-луската."))
    for sid, d10, yer, fam, takim in [
        ("fomes_graveolens", L("Yapraklı ağaçlarda küçük, toynak biçimli, gri-kahve, hoş kokulu odunsu mantar.", "Small hoof-shaped, grey-brown, sweet-smelling woody bracket on hardwoods.",
                               "Kleiner hufförmiger, graubrauner, duftender holziger Porling an Laubbäumen.", "Petit polypore ligneux en sabot, gris-brun, odorant, sur feuillus.",
                               "Piccolo poliporo legnoso a zoccolo, grigio-bruno, profumato, su latifoglie.", "Pequeño políporo leñoso en casco, gris pardo, fragante, sobre frondosas.",
                               "阔叶树上小型蹄形、灰褐色、有香气的木质多孔菌。", "Маленький копытообразный серо-бурый душистый древесный трутовик на лиственных.",
                               "Mała kopytowata, szarobrązowa, pachnąca zdrewniała huba na liściastych.", "Маленький копитоподібний сіро-бурий запашний дерев'янистий трутовик на листяних."),
         ["canli_agac", "dogu_kn_amerika"], "Polyporaceae", "Polyporales"),
        ("fomitiporia_hartigii", L("Köknar gövdelerinde kalın, kahve, çok yıllık odunsu raf mantarı.", "Thick, brown, perennial woody bracket on fir trunks.",
                                   "Dicker, brauner, mehrjähriger holziger Porling an Tannenstämmen.", "Épais polypore ligneux pérenne brun sur troncs de sapin.",
                                   "Spesso poliporo legnoso perenne bruno su tronchi di abete.", "Grueso políporo leñoso perenne pardo sobre troncos de abeto.",
                                   "冷杉树干上厚的褐色多年生木质多孔菌。", "Толстый бурый многолетний древесный трутовик на стволах пихты.",
                                   "Gruba, brązowa, wieloletnia zdrewniała huba na pniach jodły.", "Товстий бурий багаторічний дерев'янистий трутовик на стовбурах ялиці."),
         ["canli_agac", "igne"], "Hymenochaetaceae", "Hymenochaetales"),
        ("fomitopsis_lilacinogilva", L("Ölü okaliptüs odununda leylak-gri gözenekli, kahve raf mantarı; Avustralya.", "Brown bracket with lilac-grey pores on dead eucalyptus wood; Australia.",
                                       "Brauner Porling mit lila-grauen Poren auf totem Eukalyptusholz; Australien.", "Polypore brun à pores gris lilas sur eucalyptus mort ; Australie.",
                                       "Poliporo bruno con pori grigio-lilla su eucalipto morto; Australia.", "Políporo pardo con poros gris lila sobre eucalipto muerto; Australia.",
                                       "枯桉木上具淡紫灰色菌孔的褐色多孔菌，澳大利亚。", "Бурый трутовик с сиренево-серыми порами на мёртвом эвкалипте; Австралия.",
                                       "Brązowa huba o liliowoszarych porach na martwym eukaliptusie; Australia.", "Бурий трутовик із бузково-сірими порами на мертвому евкаліпті; Австралія."),
         ["okaliptus", "avustralya"], "Fomitopsidaceae", "Polyporales"),
        ("fomitopsis_ochracea", L("İğne yapraklı ağaçlarda okr-kahve, bantlı, odunsu raf mantarı.", "Ochre-brown, zoned, woody bracket on conifers.",
                                  "Ockerbrauner, gezonter, holziger Porling an Nadelbäumen.", "Polypore ligneux brun ocre, zoné, sur conifères.",
                                  "Poliporo legnoso bruno ocra, zonato, su conifere.", "Políporo leñoso pardo ocre, zonado, sobre coníferas.",
                                  "针叶树上赭褐色、具环带的木质多孔菌。", "Охристо-бурый зональный древесный трутовик на хвойных.",
                                  "Ochrowobrązowa, strefowana, zdrewniała huba na iglastych.", "Вохристо-бурий зональний дерев'янистий трутовик на хвойних."),
         ["odun_igne", "kn_amerika"], "Fomitopsidaceae", "Polyporales"),
        ("fulvifomes_robiniae", L("Yalancı akasya gövdelerinde kalın, çatlak üst yüzlü, kahve odunsu raf mantarı.", "Thick, brown woody bracket with a cracked top on black locust trunks.",
                                  "Dicker brauner holziger Porling mit rissiger Oberseite an Robinien.", "Épais polypore ligneux brun à surface craquelée sur robiniers.",
                                  "Spesso poliporo legnoso bruno con superficie screpolata su robinie.", "Grueso políporo leñoso pardo con superficie agrietada sobre robinias.",
                                  "刺槐树干上表面龟裂的厚褐色木质多孔菌。", "Толстый бурый древесный трутовик с растрескавшейся поверхностью на робинии.",
                                  "Gruba brązowa zdrewniała huba o spękanej powierzchni na robinii.", "Товстий бурий дерев'янистий трутовик із потрісканою поверхнею на робінії."),
         ["canli_agac", "kn_amerika"], "Hymenochaetaceae", "Hymenochaetales")]:
        t(sid, "", "I", yer, "YB", "kahve" if takim == "Hymenochaetales" else "beyaz", "Phellinus spp.; Fomes fomentarius", takim, fam, d10)
    t("fusicolla_merismoides", "", "I", ["odun"], "YB", "yok", "", "Hypocreales", "Nectriaceae",
      L("Islak odun üzerinde turuncu-pembe, jelimsi küçük lekeler (eşeysiz evre).", "Orange-pink slimy spots on wet wood (an asexual stage).",
        "Orangerosa schleimige Flecken auf nassem Holz (Nebenfruchtform).", "Taches visqueuses rose orangé sur bois humide (forme asexuée).",
        "Macchie viscide rosa-arancio su legno bagnato (forma asessuata).", "Manchas viscosas rosa anaranjado sobre madera húmeda (fase asexual).",
        "湿木上的橙粉色黏液状小斑（无性阶段）。", "Оранжево-розовые слизистые пятна на мокрой древесине (бесполая стадия).",
        "Pomarańczoworóżowe śluzowate plamy na mokrym drewnie (stadium bezpłciowe).", "Помаранчево-рожеві слизисті плями на мокрій деревині (безстатева стадія)."))
    for sid, d10 in [
        ("galerina_mniophila", L("Yosunda küçük bal sarısı çan şapka, ince uzun sap.", "Small honey-yellow bell-shaped cap with a long thin stem, in moss.",
                                 "Kleiner honiggelber glockiger Hut mit langem dünnem Stiel, im Moos.", "Petit chapeau campanulé jaune miel, pied long et fin, dans la mousse.",
                                 "Piccolo cappello campanulato giallo miele, gambo lungo e sottile, nel muschio.", "Pequeño sombrero campanulado amarillo miel, pie largo y fino, en musgo.",
                                 "苔藓中的小型蜜黄色钟形菌盖，菌柄细长。", "Маленькая медово-жёлтая колокольчатая шляпка, длинная тонкая ножка; во мху.",
                                 "Mały miodowożółty dzwonkowaty kapelusz, długi cienki trzon; w mchu.", "Маленька медово-жовта дзвоникоподібна шапинка, довга тонка ніжка; у моху.")),
        ("galerina_triscopa", L("Çürük iğne yapraklı odunda küçük turuncu-kahve konik şapka.", "Small orange-brown conical cap on rotting conifer wood.",
                                "Kleiner orangebrauner kegeliger Hut auf morschem Nadelholz.", "Petit chapeau conique brun orangé sur bois pourri de conifère.",
                                "Piccolo cappello conico bruno-arancio su legno marcio di conifera.", "Pequeño sombrero cónico pardo anaranjado sobre madera podrida de conífera.",
                                "腐朽针叶木上的小型橙褐色锥形菌盖。", "Маленькая оранжево-бурая коническая шляпка на гнилой хвойной древесине.",
                                "Mały pomarańczowobrązowy stożkowaty kapelusz na butwiejącym drewnie iglastym.", "Маленька помаранчево-бура конічна шапинка на гнилій хвойній деревині."))]:
        t(sid, "", "P", ["yosun"] if sid == "galerina_mniophila" else ["odun_igne"], "YS", "pas", "Galerina marginata; Psilocybe spp.", "Agaricales", "Hymenogastraceae",
          d10, GAL_NOT, "AMATOKSIN_SUPHE")
    t("gamundia_xerophila", "", "I", ["cayir", "yosun"], "S", "beyaz", "Clitocybe spp.", "Agaricales", "Tricholomataceae",
      L("Kuru çayırda küçük gri-kahve şapka, sapa hafif inen lameller.", "Small grey-brown cap with slightly decurrent gills, in dry grassland.",
        "Kleiner graubrauner Hut mit leicht herablaufenden Lamellen, in Trockenrasen.", "Petit chapeau gris-brun, lames légèrement décurrentes, pelouses sèches.",
        "Piccolo cappello grigio-bruno, lamelle leggermente decorrenti, prati aridi.", "Sombrero pequeño gris pardo, láminas algo decurrentes, pastizales secos.",
        "干草地中的小型灰褐色菌盖，菌褶略下延。", "Маленькая серо-бурая шляпка со слегка низбегающими пластинками; на сухих лугах.",
        "Mały szarobrązowy kapelusz z lekko zbiegającymi blaszkami; na suchych murawach.", "Маленька сіро-бура шапинка з трохи збіжними пластинками; на сухих луках."))
    for sid, d10 in [
        ("ganoderma_lobatum", L("Yapraklı ağaç diplerinde mat kahve üst yüzlü, beyaz gözenekli raf mantarı.", "Bracket with a dull brown upper surface and white pores at the base of hardwoods.",
                                "Konsole mit matt brauner Oberseite und weißen Poren am Fuß von Laubbäumen.", "Console à face supérieure brun mat et pores blancs au pied des feuillus.",
                                "Mensola con superficie superiore bruno opaca e pori bianchi alla base di latifoglie.", "Ménsula con cara superior parda mate y poros blancos en la base de frondosas.",
                                "阔叶树基部的檐状菌，上表面暗褐色，菌孔白色。", "Трутовик с матовой бурой верхней стороной и белыми порами у основания лиственных.",
                                "Huba o matowej brązowej górnej powierzchni i białych porach u nasady liściastych.", "Трутовик із матовою бурою верхньою стороною й білими порами біля основи листяних.")),
        ("ganoderma_zonatum", L("Palmiye gövdelerinde cilalı kızıl-kahve, bantlı raf mantarı; sıcak bölgeler.", "Varnished reddish-brown zoned bracket on palm trunks; warm regions.",
                                "Lackiert rotbrauner gezonter Porling an Palmenstämmen; warme Regionen.", "Polypore laqué brun rougeâtre zoné sur stipes de palmiers ; régions chaudes.",
                                "Poliporo laccato bruno-rossastro zonato su stipiti di palme; regioni calde.", "Políporo lacado pardo rojizo zonado sobre troncos de palmeras; regiones cálidas.",
                                "棕榈树干上漆亮红褐色环带多孔菌，分布于温暖地区。", "Лакированный красновато-бурый зональный трутовик на стволах пальм; тёплые регионы.",
                                "Lakierowana czerwonobrązowa strefowana huba na pniach palm; ciepłe regiony.", "Лакований червонувато-бурий зональний трутовик на стовбурах пальм; теплі регіони."))]:
        t(sid, "", "I", ["canli_agac", "kn_amerika"], "YB", "kahve", "Ganoderma applanatum; Ganoderma lucidum", "Polyporales", "Polyporaceae", d10)
    t("geoglossum_cookeanum", "", "I", ["kum", "cayir"], "S", "keseli", "Geoglossum fallax; Trichoglossum hirsutum", "Geoglossales", "Geoglossaceae",
      L("Kumul ve çayırda siyah, yassı başlı, dil biçimli mantar.", "Black tongue-shaped fungus with a flattened head, in dunes and grassland.",
        "Schwarze zungenförmige Erdzunge mit abgeflachtem Kopf, in Dünen und Wiesen.", "Langue de terre noire à tête aplatie, dunes et prairies.",
        "Lingua di terra nera con testa appiattita, dune e prati.", "Lengua de tierra negra con cabeza aplanada, dunas y prados.",
        "沙丘和草地上头部扁平的黑色舌状真菌。", "Чёрная языковидная земляная язычница с уплощённой головкой; дюны и луга.",
        "Czarny jęzorowaty grzyb ze spłaszczoną główką; wydmy i łąki.", "Чорний язикоподібний гриб зі сплощеною голівкою; дюни та луки."))
    t("gerronema_strombodes", "", "I", ["odun_yaprak", "dogu_kn_amerika"], "YS", "beyaz", "Omphalina spp.", "Agaricales", "Porotheleaceae",
      L("Ölü odunda kahve, ışınsal çizgili huni şapka, sapa inen beyaz lameller.", "Brown radially streaked funnel cap with white decurrent gills, on dead wood.",
        "Brauner radial gestreifter Trichterhut mit weißen herablaufenden Lamellen, auf totem Holz.", "Chapeau en entonnoir brun strié radialement, lames blanches décurrentes ; bois mort.",
        "Cappello imbutiforme bruno striato radialmente, lamelle bianche decorrenti; legno morto.", "Sombrero en embudo pardo estriado radialmente, láminas blancas decurrentes; madera muerta.",
        "枯木上辐射条纹的褐色漏斗状菌盖，白色下延菌褶。", "Бурая радиально-штриховатая воронковидная шляпка, белые низбегающие пластинки; на мёртвой древесине.",
        "Brązowy promieniście prążkowany lejkowaty kapelusz, białe zbiegające blaszki; na martwym drewnie.", "Бура радіально-штрихувата лійкоподібна шапинка, білі збіжні пластинки; на мертвій деревині."))
    t("gloiodon_strigosus", "", "I", ["odun_yaprak"], "YS", "beyaz", "Hericium spp.", "Russulales", "Auriscalpiaceae",
      L("Ölü odunda kahve, kıllı üst yüzlü, alt yüzü kısa dişli raf mantarı.", "Brown bracket with a bristly top and short teeth below, on dead wood.",
        "Brauner Konsolenpilz mit borstiger Oberseite und kurzen Stacheln unten, auf totem Holz.", "Console brune à dessus hirsute et courtes dents dessous, sur bois mort.",
        "Mensola bruna con superficie irsuta e brevi aculei sotto, su legno morto.", "Ménsula parda con superficie hirsuta y dientes cortos debajo, sobre madera muerta.",
        "枯木上的褐色檐状菌，上表面有刚毛，下表面有短齿。", "Бурый полкообразный гриб с щетинистым верхом и короткими шипами снизу; на мёртвой древесине.",
        "Brązowy owocnik półkowaty o szczecinkowatej górze i krótkich kolcach od spodu; na martwym drewnie.", "Бурий полицеподібний гриб зі щетинистим верхом і короткими шипами знизу; на мертвій деревині."))
    for sid, d10 in [
        ("gloioxanthomyces_nitidus", L("Parlak sarı, yapışkan, küçük huni şapka; sapa inen soluk sarı lameller; yosunda.", "Small, bright yellow, sticky funnel cap with pale yellow decurrent gills; in moss.",
                                       "Kleiner leuchtend gelber klebriger Trichterhut mit blassgelben herablaufenden Lamellen; im Moos.", "Petit chapeau en entonnoir jaune vif visqueux, lames jaune pâle décurrentes ; mousse.",
                                       "Piccolo cappello imbutiforme giallo vivo viscido, lamelle giallo pallido decorrenti; muschio.", "Sombrero pequeño en embudo amarillo vivo viscoso, láminas amarillo pálido decurrentes; musgo.",
                                       "苔藓中的亮黄色黏滑小型漏斗状菌盖，淡黄色下延菌褶。", "Маленькая ярко-жёлтая липкая воронковидная шляпка с бледно-жёлтыми низбегающими пластинками; во мху.",
                                       "Mały jaskrawożółty lepki lejkowaty kapelusz z bladożółtymi zbiegającymi blaszkami; w mchu.", "Маленька яскраво-жовта липка лійкоподібна шапинка з блідо-жовтими збіжними пластинками; у моху.")),
        ("gloioxanthomyces_vitellinus", L("Yumurta sarısı, çok yapışkan, küçük, kenarı çizgili şapka; yosunda.", "Small egg-yellow, very slimy cap with a striate margin; in moss.",
                                          "Kleiner dottergelber, sehr schleimiger Hut mit gerieftem Rand; im Moos.", "Petit chapeau jaune d'œuf très visqueux, marge striée ; dans la mousse.",
                                          "Piccolo cappello giallo tuorlo molto viscido, margine striato; nel muschio.", "Sombrero pequeño amarillo yema muy viscoso, margen estriado; en musgo.",
                                          "苔藓中的蛋黄色、极黏滑、边缘有条纹的小菌盖。", "Маленькая желтковая очень слизистая шляпка с рубчатым краем; во мху.",
                                          "Mały żółtkowy, bardzo śluzowaty kapelusz z prążkowanym brzegiem; w mchu.", "Маленька жовткова дуже слизька шапинка з рубчастим краєм; у моху."))]:
        t(sid, "", "I", ["yosun", "cayir"], "S", "beyaz", "Hygrocybe spp.", "Agaricales", "Hygrophoraceae", d10)
    for sid, d10 in [
        ("gomphidius_oregonensis", L("Öbek hâlinde, çok yapışkan, somon-kahve şapka; sapa inen gri lameller.", "Clustered, very slimy salmon-brown caps with grey decurrent gills.",
                                     "Büschelige, sehr schleimige lachsbraune Hüte mit grauen herablaufenden Lamellen.", "Chapeaux en touffes très visqueux brun saumon, lames grises décurrentes.",
                                     "Cappelli cespitosi molto viscidi bruno salmone, lamelle grigie decorrenti.", "Sombreros en grupos muy viscosos pardo salmón, láminas grises decurrentes.",
                                     "簇生、极黏滑的鲑褐色菌盖，灰色下延菌褶。", "Пучки очень слизистых лососево-бурых шляпок с серыми низбегающими пластинками.",
                                     "Kępy bardzo śluzowatych łososiowobrązowych kapeluszy z szarymi zbiegającymi blaszkami.", "Пучки дуже слизьких лососево-бурих шапинок із сірими збіжними пластинками.")),
        ("gomphidius_subroseus", L("Pembe-kırmızı yapışkan şapka, sapa inen beyaz-gri lameller, sap tabanı sarı.", "Pinkish-red slimy cap, white to grey decurrent gills, yellow stem base.",
                                   "Rosaroter schleimiger Hut, weiße bis graue herablaufende Lamellen, gelbe Stielbasis.", "Chapeau visqueux rose-rouge, lames décurrentes blanches à grises, base jaune.",
                                   "Cappello viscido rosso-rosato, lamelle decorrenti bianco-grigie, base gialla.", "Sombrero viscoso rojo rosado, láminas decurrentes blancas a grises, base amarilla.",
                                   "粉红色黏滑菌盖，白至灰色下延菌褶，柄基黄色。", "Розово-красная слизистая шляпка, бело-серые низбегающие пластинки, жёлтое основание ножки.",
                                   "Różowoczerwony śluzowaty kapelusz, białe do szarych zbiegające blaszki, żółta podstawa.", "Рожево-червона слизька шапинка, біло-сірі збіжні пластинки, жовта основа ніжки."))]:
        t(sid, "", "C", ["igne", "bati_kn_amerika"], "S", "siyah", "Gomphidius glutinosus; Suillus spp.", "Boletales", "Gomphidiaceae", d10, GOMP_NOT)
    t("guepiniopsis_buccina", "", "I", ["dal"], "IY", "beyaz", "Dacrymyces spp.", "Dacrymycetales", "Dacrymycetaceae",
      L("Ölü dallarda turuncu, küçük boru ya da kadeh biçimli jelatinimsi mantar.", "Small orange, trumpet- or goblet-shaped gelatinous fungus on dead twigs.",
        "Kleiner oranger, trompeten- oder becherförmiger Gallertpilz an toten Zweigen.", "Petit champignon gélatineux orange en trompette ou coupe sur brindilles mortes.",
        "Piccolo fungo gelatinoso arancio a trombetta o calice su rametti morti.", "Pequeño hongo gelatinoso naranja en trompeta o copa sobre ramitas muertas.",
        "枯枝上橙色小喇叭状或杯状胶质真菌。", "Маленький оранжевый трубко- или кубковидный студенистый гриб на мёртвых веточках.",
        "Mały pomarańczowy trąbkowaty lub kielichowaty galaretowaty grzyb na martwych gałązkach.", "Маленький помаранчевий трубко- або келихоподібний драглистий гриб на мертвих гілочках."))
    for sid, d10 in [
        ("gymnopilus_dilepis", L("Mor-kahve pullu şapka, sarı lameller; odun ve malç üzerinde; tropik.", "Purplish-brown scaly cap, yellow gills; on wood and mulch; tropical.",
                                 "Purpurbrauner schuppiger Hut, gelbe Lamellen; auf Holz und Mulch; tropisch.", "Chapeau écailleux brun pourpre, lames jaunes ; bois et paillis ; tropical.",
                                 "Cappello squamoso bruno-porpora, lamelle gialle; legno e pacciame; tropicale.", "Sombrero escamoso pardo púrpura, láminas amarillas; madera y mantillo; tropical.",
                                 "紫褐色鳞片菌盖，黄色菌褶，生于木材和覆盖物上，热带分布。", "Пурпурно-бурая чешуйчатая шляпка, жёлтые пластинки; на древесине и мульче; тропики.",
                                 "Purpurowobrązowy łuskowaty kapelusz, żółte blaszki; na drewnie i ściółce; tropiki.", "Пурпурово-бура луската шапинка, жовті пластинки; на деревині й мульчі; тропіки.")),
        ("gymnopilus_luteus", L("Sarı-turuncu ipeksi şapka, pas kahvesi lameller, ince halka; yapraklı ağaç odununda.", "Yellow-orange silky cap, rusty gills, thin ring; on hardwood.",
                                "Gelboranger seidiger Hut, rostfarbene Lamellen, dünner Ring; auf Laubholz.", "Chapeau soyeux jaune orangé, lames rouille, anneau fin ; sur feuillus.",
                                "Cappello sericeo giallo-arancio, lamelle ruggine, anello sottile; su latifoglie.", "Sombrero sedoso amarillo anaranjado, láminas óxido, anillo fino; sobre frondosas.",
                                "黄橙色丝光菌盖，锈色菌褶，有薄菌环，生于阔叶树木上。", "Жёлто-оранжевая шелковистая шляпка, ржавые пластинки, тонкое кольцо; на лиственных.",
                                "Żółtopomarańczowy jedwabisty kapelusz, rdzawe blaszki, cienki pierścień; na liściastych.", "Жовто-помаранчева шовковиста шапинка, іржаві пластинки, тонке кільце; на листяних."))]:
        t(sid, "", "P", ["odun_yaprak", "park"], "YS", "pas", "Gymnopilus junonius; Armillaria spp.", "Agaricales", "Hymenogastraceae", d10, PSI_NOT, "PSIKOAKTIF")
    for sid, d10 in [
        ("gymnopus_iocephalus", L("Küçük mor-menekşe şapka, seyrek lameller; ezilince sarımsak-kükürt kokar.", "Small purple-violet cap with distant gills; smells of garlic or sulphur when crushed.",
                                  "Kleiner purpurvioletter Hut mit entfernten Lamellen; riecht zerdrückt nach Knoblauch.", "Petit chapeau violet pourpre, lames espacées ; odeur d'ail froissé.",
                                  "Piccolo cappello viola-porpora, lamelle rade; odore d'aglio se schiacciato.", "Sombrero pequeño violeta púrpura, láminas espaciadas; olor a ajo al aplastarlo.",
                                  "小型紫罗兰色菌盖，菌褶稀疏，压碎后有蒜或硫磺味。", "Маленькая пурпурно-фиолетовая шляпка, редкие пластинки; при растирании пахнет чесноком.",
                                  "Mały purpurowofioletowy kapelusz, rzadkie blaszki; roztarty pachnie czosnkiem.", "Маленька пурпурово-фіолетова шапинка, рідкі пластинки; розтерта пахне часником.")),
        ("gymnopus_montagnei", L("Tropik ormanda yaprak çöpünde krem-kahve küçük şapka, seyrek lameller.", "Small cream-brown cap with distant gills in leaf litter of tropical forests.",
                                 "Kleiner cremebrauner Hut mit entfernten Lamellen in der Laubstreu tropischer Wälder.", "Petit chapeau brun crème, lames espacées, litière des forêts tropicales.",
                                 "Piccolo cappello bruno-crema, lamelle rade, lettiera delle foreste tropicali.", "Sombrero pequeño pardo crema, láminas espaciadas, hojarasca de bosques tropicales.",
                                 "热带森林落叶层中的小型奶油褐色菌盖，菌褶稀疏。", "Маленькая кремово-бурая шляпка с редкими пластинками в подстилке тропических лесов.",
                                 "Mały kremowobrązowy kapelusz z rzadkimi blaszkami w ściółce lasów tropikalnych.", "Маленька кремово-бура шапинка з рідкими пластинками в підстилці тропічних лісів.")),
        ("gymnopus_semihirtipes", L("Kızıl-kahve, nemliyken çizgili şapka; sapın alt yarısı tüylü.", "Reddish-brown cap, striate when moist; lower half of stem hairy.",
                                    "Rotbrauner, feucht gerieften Hut; untere Stielhälfte behaart.", "Chapeau brun rougeâtre, strié humide ; moitié inférieure du pied velue.",
                                    "Cappello bruno-rossastro, striato da umido; metà inferiore del gambo pelosa.", "Sombrero pardo rojizo, estriado en húmedo; mitad inferior del pie pilosa.",
                                    "红褐色菌盖，湿时有条纹，菌柄下半部有毛。", "Красновато-бурая шляпка, рубчатая во влажном виде; нижняя половина ножки опушена.",
                                    "Czerwonobrązowy kapelusz, prążkowany na wilgotno; dolna połowa trzonu owłosiona.", "Червонувато-бура шапинка, рубчаста у вологому стані; нижня половина ніжки опушена.")),
        ("gymnopus_subsulphureus", L("Sarımsı küçük şapka, krem lameller; sap tabanında pembe miselyum kordonları.", "Small yellowish cap, cream gills; pink cords at the stem base.",
                                     "Kleiner gelblicher Hut, cremefarbene Lamellen; rosa Myzelstränge an der Stielbasis.", "Petit chapeau jaunâtre, lames crème ; cordons roses à la base du pied.",
                                     "Piccolo cappello giallastro, lamelle crema; cordoni rosa alla base del gambo.", "Sombrero pequeño amarillento, láminas crema; cordones rosas en la base del pie.",
                                     "小型淡黄色菌盖，奶油色菌褶，柄基有粉色菌索。", "Маленькая желтоватая шляпка, кремовые пластинки; розовые тяжи у основания ножки.",
                                     "Mały żółtawy kapelusz, kremowe blaszki; różowe sznury u podstawy trzonu.", "Маленька жовтувата шапинка, кремові пластинки; рожеві тяжі біля основи ніжки."))]:
        t(sid, "", "I", ["yaprak_cop", "tropik"] if sid == "gymnopus_montagnei" else ["yaprak_cop", "dogu_kn_amerika"], "YS", "beyaz", "Gymnopus dryophilus; Marasmius spp.",
          "Agaricales", "Omphalotaceae", d10)
    t("helvella_vespertina", "", "P", ["igne", "bati_kn_amerika"], "S", "keseli", "Helvella crispa; Gyromitra spp.", "Pezizales", "Helvellaceae",
      L("Gri-siyah, düzensiz loblu eyer şapka; derin oluklu beyaz-gri sap; iğne yapraklılar altında.", "Grey-black irregularly lobed saddle cap; deeply ribbed white-grey stem; under conifers.",
        "Grauschwarzer unregelmäßig gelappter Sattelhut; tief gerippter weißgrauer Stiel; unter Nadelbäumen.", "Chapeau en selle gris-noir irrégulièrement lobé ; pied côtelé blanc gris ; sous conifères.",
        "Cappello a sella grigio-nero irregolarmente lobato; gambo costolato bianco-grigio; sotto conifere.", "Sombrero en silla gris negruzco irregularmente lobulado; pie acostillado blanco grisáceo; bajo coníferas.",
        "灰黑色不规则分裂的马鞍状菌盖，菌柄白灰色具深沟棱，生于针叶树下。", "Серо-чёрная неправильно-лопастная седловидная шляпка; глубоко-ребристая бело-серая ножка; под хвойными.",
        "Szaroczarny, nieregularnie płatowaty, siodłowaty kapelusz; głęboko żebrowany biało-szary trzon; pod iglastymi.", "Сіро-чорна неправильно-лопатева сідлоподібна шапинка; глибоко ребриста біло-сіра ніжка; під хвойними."),
      HEL_NOT, "CIG_ZEHIRLI")
    t("hemileccinum_hortonii", "", "I", ["mese", "dogu_kn_amerika"], "YS", "zeytin", "Hemileccinum impolitum", "Boletales", "Boletaceae",
      L("Kahve, belirgin çukurlu-buruşuk şapka; sarı gözenekler; renk değiştirmez.", "Brown, strongly pitted and wrinkled cap; yellow pores; no colour change.",
        "Brauner, stark grubig-runzeliger Hut; gelbe Poren; keine Verfärbung.", "Chapeau brun fortement alvéolé-ridé ; pores jaunes ; pas de virage.",
        "Cappello bruno fortemente alveolato-rugoso; pori gialli; nessun viraggio.", "Sombrero pardo fuertemente alveolado-arrugado; poros amarillos; sin viraje.",
        "褐色菌盖有明显凹坑和皱纹，黄色菌孔，不变色。", "Бурая сильно ямчато-морщинистая шляпка; жёлтые поры; не меняет цвет.",
        "Brązowy, silnie dołkowato-pomarszczony kapelusz; żółte pory; nie zmienia barwy.", "Бура сильно ямчасто-зморшкувата шапинка; жовті пори; не змінює кольору."))
    t("hemistropharia_albocrenulata", "", "I", ["canli_agac", "odun_yaprak"], "YS", "morkahve", "Pholiota squarrosa", "Agaricales", "Hymenogastraceae",
      L("Kahve pullu şapka, kenarda beyaz pul saçakları; lamel kenarları beyaz damlacıklı; akçaağaçta.", "Brown scaly cap with white fringe; gill edges with white droplets; on maple.",
        "Brauner schuppiger Hut mit weißem Saum; Lamellenschneiden mit weißen Tröpfchen; an Ahorn.", "Chapeau brun écailleux à frange blanche ; arêtes à gouttelettes blanches ; sur érable.",
        "Cappello bruno squamoso con frangia bianca; filo lamellare con goccioline bianche; su acero.", "Sombrero pardo escamoso con flecos blancos; aristas con gotitas blancas; sobre arce.",
        "褐色鳞片菌盖边缘有白色流苏，菌褶边缘有白色液滴，生于槭树。", "Бурая чешуйчатая шляпка с белой бахромой; края пластинок с белыми капельками; на клёне.",
        "Brązowy łuskowaty kapelusz z białymi frędzlami; ostrza blaszek z białymi kropelkami; na klonie.", "Бура луската шапинка з білою бахромою; краї пластинок з білими крапельками; на клені."))
    t("henningsomyces_candidus", "", "I", ["odun"], "YB", "beyaz", "", "Agaricales", "Niaceae",
      L("Çürük odunun alt yüzünde sık dizilmiş beyaz minik borucuklar.", "Dense white tiny tubes on the underside of rotting wood.",
        "Dichte weiße winzige Röhrchen an der Unterseite morschen Holzes.", "Minuscules tubes blancs serrés sous le bois pourri.",
        "Minuscoli tubetti bianchi fitti sotto il legno marcio.", "Diminutos tubitos blancos apretados bajo la madera podrida.",
        "腐木下面密集的白色微小管状体。", "Густые белые крошечные трубочки на нижней стороне гнилой древесины.",
        "Gęste białe drobne rureczki na spodzie butwiejącego drewna.", "Густі білі крихітні трубочки на нижній стороні гнилої деревини."))
    t("hericium_americanum", "Amerikan Aslan Yelesi Mantarı", "E", ["odun_yaprak", "canli_agac", "dogu_kn_amerika"], "YS", "beyaz", "Hericium coralloides; Hericium erinaceus", "Russulales", "Hericiaceae",
      L("Beyaz, dallanan gövdeden sarkan uzun diken demetleri; yapraklı ağaç odununda.", "White branched body with clusters of long hanging spines; on hardwood.",
        "Weißer verzweigter Fruchtkörper mit Büscheln langer hängender Stacheln; an Laubholz.", "Corps blanc ramifié portant des touffes de longs aiguillons pendants ; sur feuillus.",
        "Corpo bianco ramificato con ciuffi di lunghi aculei pendenti; su latifoglie.", "Cuerpo blanco ramificado con mechones de largas púas colgantes; sobre frondosas.",
        "白色分枝子实体，悬垂成簇长刺，生于阔叶树木上。", "Белое ветвистое плодовое тело с пучками длинных свисающих шипов; на лиственных.",
        "Biały rozgałęziony owocnik z pękami długich zwisających kolców; na liściastych.", "Біле розгалужене плодове тіло з пучками довгих звисаючих шипів; на листяних."))
    t("heyderia_abietis", "", "I", ["yaprak_cop", "igne"], "S", "keseli", "Mitrula spp.", "Helotiales", "",
      L("Köknar iğne yaprakları arasında soluk kahve başlı, ince saplı minik mantar.", "Tiny fungus with a pale brown head and thin stalk among fir needles.",
        "Winziger Pilz mit blassbraunem Köpfchen und dünnem Stiel zwischen Tannennadeln.", "Minuscule champignon à tête brun pâle et stipe fin parmi les aiguilles de sapin.",
        "Minuscolo fungo con testa bruno pallido e gambo sottile tra gli aghi di abete.", "Diminuto hongo de cabeza parda pálida y pie fino entre acículas de abeto.",
        "冷杉针叶间头部淡褐色、柄细的微小真菌。", "Крошечный гриб с бледно-бурой головкой и тонкой ножкой среди пихтовой хвои.",
        "Drobny grzyb o bladobrązowej główce i cienkim trzonku wśród igieł jodły.", "Крихітний гриб із блідо-бурою голівкою й тонкою ніжкою серед хвої ялиці."))
    for sid, d10 in [
        ("hohenbuehelia_angustata", L("Ölü odunda beyaz-krem, kaşık biçimli, sapsız küçük istiridye benzeri mantar.", "Small white to cream, spoon-shaped, stalkless oyster-like fungus on dead wood.",
                                      "Kleiner weißer bis cremefarbener, löffelförmiger, stielloser Seitling auf totem Holz.", "Petit champignon blanc à crème en cuillère, sans pied, sur bois mort.",
                                      "Piccolo fungo bianco-crema a cucchiaio, sessile, su legno morto.", "Pequeño hongo blanco a crema en forma de cuchara, sin pie, sobre madera muerta.",
                                      "枯木上白至奶油色、匙形、无柄的小型侧耳状真菌。", "Маленький бело-кремовый ложковидный сидячий вешенкоподобный гриб на мёртвой древесине.",
                                      "Mały biały do kremowego, łyżeczkowaty, siedzący grzyb na martwym drewnie.", "Маленький біло-кремовий ложкоподібний сидячий гриб на мертвій деревині.")),
        ("hohenbuehelia_fluxilis", L("Islak odunda gri-kahve, jelatinimsi, yelpaze biçimli küçük mantar.", "Small grey-brown gelatinous fan-shaped fungus on wet wood.",
                                     "Kleiner graubrauner gallertiger fächerförmiger Pilz auf nassem Holz.", "Petit champignon gélatineux gris-brun en éventail sur bois humide.",
                                     "Piccolo fungo gelatinoso grigio-bruno a ventaglio su legno bagnato.", "Pequeño hongo gelatinoso gris pardo en abanico sobre madera húmeda.",
                                     "湿木上灰褐色胶质扇形小真菌。", "Маленький серо-бурый студенистый веерообразный гриб на мокрой древесине.",
                                     "Mały szarobrązowy galaretowaty wachlarzowaty grzyb na mokrym drewnie.", "Маленький сіро-бурий драглистий віялоподібний гриб на мокрій деревині.")),
        ("hohenbuehelia_mastrucata", L("Ölü odunda gri, üst yüzü jelatinimsi dikenli, yelpaze biçimli mantar.", "Grey fan-shaped fungus with gelatinous spines on top, on dead wood.",
                                       "Grauer fächerförmiger Pilz mit gallertigen Stacheln oben, auf totem Holz.", "Champignon gris en éventail à aiguillons gélatineux dessus, sur bois mort.",
                                       "Fungo grigio a ventaglio con aculei gelatinosi sopra, su legno morto.", "Hongo gris en abanico con púas gelatinosas encima, sobre madera muerta.",
                                       "枯木上灰色扇形真菌，上表面有胶质刺。", "Серый веерообразный гриб со студенистыми шипиками сверху; на мёртвой древесине.",
                                       "Szary wachlarzowaty grzyb z galaretowatymi kolcami na górze; na martwym drewnie.", "Сірий віялоподібний гриб із драглистими шипиками зверху; на мертвій деревині."))]:
        t(sid, "", "I", ["odun_yaprak"], "S", "beyaz", "Pleurotus spp.", "Agaricales", "Pleurotaceae", d10)
    t("hydnangium_carneum", "", "I", ["okaliptus", "park"], "YS", "toz", "Rhizopogon spp.", "Agaricales", "Hydnangiaceae",
      L("Okaliptüs altında toprağa yarı gömülü, pembe-kızıl, düzensiz yumru.", "Pink to reddish irregular tuber, half buried under eucalyptus.",
        "Rosa bis rötliche unregelmäßige Knolle, halb vergraben unter Eukalyptus.", "Tubercule irrégulier rose à rougeâtre, à demi enterré sous eucalyptus.",
        "Tubero irregolare rosa-rossastro, semi-interrato sotto eucalipti.", "Tubérculo irregular rosa a rojizo, semienterrado bajo eucaliptos.",
        "桉树下半埋于土中的粉至红色不规则块状体。", "Розовый до красноватого неправильный клубень, полузарытый под эвкалиптами.",
        "Różowa do czerwonawej nieregularna bulwa, wpół zakopana pod eukaliptusami.", "Рожева до червонуватої неправильна бульба, напівзакопана під евкаліптами."))
    t("hydnophlebia_chrysorhiza", "", "I", ["odun_yaprak", "dogu_kn_amerika"], "YS", "beyaz", "", "Polyporales", "Meruliaceae",
      L("Çürük odun altında parlak turuncu, kenarında turuncu iplikçikler olan dişli kabuk.", "Bright orange toothed crust with orange cords at the margin, under rotting wood.",
        "Leuchtend orange stachelige Kruste mit orangen Strängen am Rand, unter morschem Holz.", "Croûte dentée orange vif à cordons orange en marge, sous bois pourri.",
        "Crosta dentata arancio vivo con cordoni arancio al margine, sotto legno marcio.", "Costra dentada naranja vivo con cordones naranja en el margen, bajo madera podrida.",
        "腐木下方亮橙色有齿平伏菌，边缘有橙色菌索。", "Ярко-оранжевая шиповатая корка с оранжевыми тяжами по краю; под гнилой древесиной.",
        "Jaskrawopomarańczowa kolczasta skorupa z pomarańczowymi sznurami na brzegu; pod butwiejącym drewnem.", "Яскраво-помаранчева шипувата кірка з помаранчевими тяжами по краю; під гнилою деревиною."))
