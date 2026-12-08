"""Yeni tür kayıtları için ortak sözlük: mevsim, yetişme yeri, spor izi kodları ve 10 dildeki karşılıkları.
Dil sırası: tr, en, de, fr, it, es, zh, ru, pl, uk
"""
LANGS = ["en", "de", "fr", "it", "es", "zh", "ru", "pl", "uk"]

YENEBILIRLIK = {"E": "EDIBLE", "C": "EDIBLE_WITH_CAUTION", "I": "INEDIBLE", "P": "POISONOUS", "D": "DEADLY"}

MEVSIM = {
    "S": ["Sonbahar", "Autumn", "Herbst", "Automne", "Autunno", "Otoño", "秋季", "Осень", "Jesień", "Осінь"],
    "YS": ["Yaz–sonbahar", "Summer–autumn", "Sommer–Herbst", "Été–automne", "Estate–autunno", "Verano–otoño", "夏季至秋季", "Лето–осень", "Lato–jesień", "Літо–осінь"],
    "Y": ["Yaz", "Summer", "Sommer", "Été", "Estate", "Verano", "夏季", "Лето", "Lato", "Літо"],
    "I": ["İlkbahar", "Spring", "Frühling", "Printemps", "Primavera", "Primavera", "春季", "Весна", "Wiosna", "Весна"],
    "IY": ["İlkbahar–yaz", "Spring–summer", "Frühling–Sommer", "Printemps–été", "Primavera–estate", "Primavera–verano", "春季至夏季", "Весна–лето", "Wiosna–lato", "Весна–літо"],
    "IS": ["İlkbahar–sonbahar", "Spring–autumn", "Frühling–Herbst", "Printemps–automne", "Primavera–autunno", "Primavera–otoño", "春季至秋季", "Весна–осень", "Wiosna–jesień", "Весна–осінь"],
    "SK": ["Sonbahar–kış", "Autumn–winter", "Herbst–Winter", "Automne–hiver", "Autunno–inverno", "Otoño–invierno", "秋季至冬季", "Осень–зима", "Jesień–zima", "Осінь–зима"],
    "KI": ["Kış–ilkbahar", "Winter–spring", "Winter–Frühling", "Hiver–printemps", "Inverno–primavera", "Invierno–primavera", "冬季至春季", "Зима–весна", "Zima–wiosna", "Зима–весна"],
    "YB": ["Yıl boyu", "All year", "Ganzjährig", "Toute l'année", "Tutto l'anno", "Todo el año", "全年", "Круглый год", "Cały rok", "Цілий рік"],
    "YG": ["Yağışlı dönem (tropik)", "Rainy season (tropics)", "Regenzeit (Tropen)", "Saison des pluies (tropiques)", "Stagione delle piogge (tropici)", "Temporada de lluvias (trópicos)", "雨季（热带）", "Сезон дождей (тропики)", "Pora deszczowa (tropiki)", "Сезон дощів (тропіки)"],
}

YER = {
    "igne": ["İğne yapraklı orman", "Coniferous forest", "Nadelwald", "Forêt de conifères", "Bosco di conifere", "Bosque de coníferas", "针叶林", "Хвойный лес", "Las iglasty", "Хвойний ліс"],
    "yaprak": ["Yapraklı orman", "Broadleaf forest", "Laubwald", "Forêt de feuillus", "Bosco di latifoglie", "Bosque de frondosas", "阔叶林", "Лиственный лес", "Las liściasty", "Листяний ліс"],
    "karisik": ["Karışık orman", "Mixed forest", "Mischwald", "Forêt mixte", "Bosco misto", "Bosque mixto", "混交林", "Смешанный лес", "Las mieszany", "Мішаний ліс"],
    "mese": ["Meşe altında", "Under oak", "Unter Eichen", "Sous les chênes", "Sotto le querce", "Bajo robles", "栎树下", "Под дубами", "Pod dębami", "Під дубами"],
    "cam": ["Çam altında", "Under pine", "Unter Kiefern", "Sous les pins", "Sotto i pini", "Bajo pinos", "松树下", "Под соснами", "Pod sosnami", "Під соснами"],
    "kayin": ["Kayın altında", "Under beech", "Unter Buchen", "Sous les hêtres", "Sotto i faggi", "Bajo hayas", "山毛榉下", "Под буками", "Pod bukami", "Під буками"],
    "hus": ["Huş altında", "Under birch", "Unter Birken", "Sous les bouleaux", "Sotto le betulle", "Bajo abedules", "桦树下", "Под берёзами", "Pod brzozami", "Під березами"],
    "okaliptus": ["Okaliptüs altında (Avustralya)", "Under eucalyptus (Australia)", "Unter Eukalyptus (Australien)", "Sous les eucalyptus (Australie)", "Sotto gli eucalipti (Australia)", "Bajo eucaliptos (Australia)", "桉树下（澳大利亚）", "Под эвкалиптами (Австралия)", "Pod eukaliptusami (Australia)", "Під евкаліптами (Австралія)"],
    "odun_yaprak": ["Yapraklı ağaçların ölü odunu", "Dead hardwood", "Totes Laubholz", "Bois mort de feuillus", "Legno morto di latifoglie", "Madera muerta de frondosas", "阔叶树枯木", "Мёртвая древесина лиственных", "Martwe drewno liściaste", "Мертва деревина листяних"],
    "odun_igne": ["İğne yapraklı ağaçların ölü odunu", "Dead conifer wood", "Totes Nadelholz", "Bois mort de conifères", "Legno morto di conifere", "Madera muerta de coníferas", "针叶树枯木", "Мёртвая древесина хвойных", "Martwe drewno iglaste", "Мертва деревина хвойних"],
    "odun": ["Çürük odun", "Rotting wood", "Morsches Holz", "Bois pourrissant", "Legno marcescente", "Madera en descomposición", "腐木", "Гниющая древесина", "Butwiejące drewno", "Гнила деревина"],
    "canli_agac": ["Canlı ağaç gövdesi", "Trunks of living trees", "Stämme lebender Bäume", "Troncs d'arbres vivants", "Tronchi di alberi vivi", "Troncos de árboles vivos", "活树树干", "Стволы живых деревьев", "Pnie żywych drzew", "Стовбури живих дерев"],
    "dal": ["Ölü dallar ve çubuklar", "Dead twigs and branches", "Tote Zweige und Äste", "Brindilles et branches mortes", "Rametti e rami morti", "Ramitas y ramas muertas", "枯枝", "Мёртвые ветки", "Martwe gałązki", "Мертві гілки"],
    "tropik_odun": ["Tropik ormanlarda çürük odun", "Rotting wood in tropical forests", "Morsches Holz in tropischen Wäldern", "Bois pourrissant en forêt tropicale", "Legno marcescente nelle foreste tropicali", "Madera podrida en bosques tropicales", "热带森林中的腐木", "Гниющая древесина в тропических лесах", "Butwiejące drewno w lasach tropikalnych", "Гнила деревина в тропічних лісах"],
    "yaprak_cop": ["Yaprak ve iğne yaprak çöpü", "Leaf and needle litter", "Laub- und Nadelstreu", "Litière de feuilles et d'aiguilles", "Lettiera di foglie e aghi", "Hojarasca y acículas", "落叶和针叶层", "Листовая и хвойная подстилка", "Ściółka liściowa i igliwie", "Листова та хвойна підстилка"],
    "kozalak": ["Gömülü kozalaklar", "Buried cones", "Vergrabene Zapfen", "Cônes enterrés", "Pigne interrate", "Piñas enterradas", "埋藏的球果", "Погребённые шишки", "Zakopane szyszki", "Заглиблені шишки"],
    "cayir": ["Çayır ve otlak", "Grassland and pasture", "Wiesen und Weiden", "Prairies et pâturages", "Prati e pascoli", "Prados y pastizales", "草地和牧场", "Луга и пастбища", "Łąki i pastwiska", "Луки та пасовища"],
    "park": ["Park, bahçe, malç", "Parks, gardens, mulch", "Parks, Gärten, Mulch", "Parcs, jardins, paillis", "Parchi, giardini, pacciame", "Parques, jardines, mantillo", "公园、花园、覆盖物", "Парки, сады, мульча", "Parki, ogrody, ściółka", "Парки, сади, мульча"],
    "sera": ["Sera ve saksı toprağı", "Greenhouses and potting soil", "Gewächshäuser und Blumenerde", "Serres et terreau", "Serre e terriccio", "Invernaderos y tierra de macetas", "温室和盆土", "Теплицы и цветочная земля", "Szklarnie i ziemia doniczkowa", "Теплиці та ґрунт у горщиках"],
    "gubre": ["Gübre ve gübreli toprak", "Dung and manured soil", "Dung und gedüngter Boden", "Fumier et sol fumé", "Letame e suolo concimato", "Estiércol y suelo abonado", "粪便和施肥土壤", "Навоз и удобренная почва", "Łajno i nawożona gleba", "Гній та удобрений ґрунт"],
    "yosun": ["Yosun arasında", "Among mosses", "Zwischen Moosen", "Parmi les mousses", "Tra i muschi", "Entre musgos", "苔藓中", "Среди мхов", "Wśród mchów", "Серед мохів"],
    "kum": ["Kumlu toprak ve kumul", "Sandy soil and dunes", "Sandböden und Dünen", "Sols sableux et dunes", "Suoli sabbiosi e dune", "Suelos arenosos y dunas", "沙质土壤和沙丘", "Песчаная почва и дюны", "Gleby piaszczyste i wydmy", "Піщаний ґрунт і дюни"],
    "yanik": ["Yanık alanlar", "Burnt ground", "Brandstellen", "Places de feu", "Terreno bruciato", "Suelo quemado", "火烧地", "Гари и кострища", "Pogorzeliska", "Згарища"],
    "mantar_ust": ["Başka mantarların üzerinde", "On other fungi", "Auf anderen Pilzen", "Sur d'autres champignons", "Su altri funghi", "Sobre otros hongos", "生于其他真菌上", "На других грибах", "Na innych grzybach", "На інших грибах"],
    "bocek": ["Böcek larvaları ve pupaları üzerinde", "On insect larvae and pupae", "Auf Insektenlarven und -puppen", "Sur larves et nymphes d'insectes", "Su larve e pupe di insetti", "Sobre larvas y pupas de insectos", "生于昆虫幼虫和蛹上", "На личинках и куколках насекомых", "Na larwach i poczwarkach owadów", "На личинках і лялечках комах"],
    "liken": ["Liken ve yosun üzerinde", "On lichens and mosses", "Auf Flechten und Moosen", "Sur lichens et mousses", "Su licheni e muschi", "Sobre líquenes y musgos", "生于地衣和苔藓上", "На лишайниках и мхах", "Na porostach i mchach", "На лишайниках і мохах"],
    "yaprak_canli": ["Canlı ya da ölü yaprak üzerinde", "On living or dead leaves", "Auf lebenden oder toten Blättern", "Sur feuilles vivantes ou mortes", "Su foglie vive o morte", "Sobre hojas vivas o muertas", "生于活叶或枯叶上", "На живых или мёртвых листьях", "Na żywych lub martwych liściach", "На живому чи мертвому листі"],
    "kabuk": ["Ağaç kabuğu üzerinde", "On bark", "Auf Rinde", "Sur l'écorce", "Sulla corteccia", "Sobre corteza", "生于树皮上", "На коре", "Na korze", "На корі"],
    "tropik": ["Tropik ve subtropik ormanlar", "Tropical and subtropical forests", "Tropische und subtropische Wälder", "Forêts tropicales et subtropicales", "Foreste tropicali e subtropicali", "Bosques tropicales y subtropicales", "热带和亚热带森林", "Тропические и субтропические леса", "Lasy tropikalne i subtropikalne", "Тропічні та субтропічні ліси"],
    "kamis": ["Islak yerlerde saz ve kamış saplarında", "On reed and sedge stems in wet places", "An Schilf- und Seggenstängeln an nassen Stellen", "Sur tiges de roseaux et laîches en milieu humide", "Su steli di canne e carici in luoghi umidi", "En tallos de juncos y carrizos en lugares húmedos", "湿地芦苇和莎草茎上", "На стеблях тростника и осок во влажных местах", "Na łodygach trzciny i turzyc w miejscach wilgotnych", "На стеблах очерету й осок у вологих місцях"],
    "bitki_sap": ["Otsu bitkilerin ölü sapları", "Dead stems of herbaceous plants", "Tote Stängel krautiger Pflanzen", "Tiges mortes de plantes herbacées", "Steli morti di piante erbacee", "Tallos muertos de plantas herbáceas", "草本植物的枯茎", "Мёртвые стебли травянистых растений", "Martwe łodygi roślin zielnych", "Мертві стебла трав'янистих рослин"],
    "toprak": ["Orman toprağı", "Forest soil", "Waldboden", "Sol forestier", "Suolo forestale", "Suelo forestal", "林地土壤", "Лесная почва", "Gleba leśna", "Лісовий ґрунт"],
    "kn_amerika": ["Kuzey Amerika", "North America", "Nordamerika", "Amérique du Nord", "Nord America", "Norteamérica", "北美洲", "Северная Америка", "Ameryka Północna", "Північна Америка"],
    "bati_kn_amerika": ["Kuzey Amerika'nın batısı", "Western North America", "Westliches Nordamerika", "Ouest de l'Amérique du Nord", "Nord America occidentale", "Oeste de Norteamérica", "北美洲西部", "Запад Северной Америки", "Zachodnia Ameryka Północna", "Захід Північної Америки"],
    "dogu_kn_amerika": ["Kuzey Amerika'nın doğusu", "Eastern North America", "Östliches Nordamerika", "Est de l'Amérique du Nord", "Nord America orientale", "Este de Norteamérica", "北美洲东部", "Восток Северной Америки", "Wschodnia Ameryka Północna", "Схід Північної Америки"],
    "avustralya": ["Avustralya ve Yeni Zelanda", "Australia and New Zealand", "Australien und Neuseeland", "Australie et Nouvelle-Zélande", "Australia e Nuova Zelanda", "Australia y Nueva Zelanda", "澳大利亚和新西兰", "Австралия и Новая Зеландия", "Australia i Nowa Zelandia", "Австралія та Нова Зеландія"],
    "asya": ["Doğu ve Güney Asya", "East and South Asia", "Ost- und Südasien", "Asie de l'Est et du Sud", "Asia orientale e meridionale", "Asia oriental y meridional", "东亚和南亚", "Восточная и Южная Азия", "Azja Wschodnia i Południowa", "Східна та Південна Азія"],
}

SPOR = {
    "beyaz": ["Beyaz", "White", "Weiß", "Blanche", "Bianca", "Blanca", "白色", "Белый", "Biały", "Білий"],
    "krem": ["Krem", "Cream", "Creme", "Crème", "Crema", "Crema", "奶油色", "Кремовый", "Kremowy", "Кремовий"],
    "sari": ["Sarımsı", "Yellowish", "Gelblich", "Jaunâtre", "Giallastra", "Amarillenta", "淡黄色", "Желтоватый", "Żółtawy", "Жовтуватий"],
    "pembe": ["Pembe", "Pink", "Rosa", "Rose", "Rosa", "Rosa", "粉红色", "Розовый", "Różowy", "Рожевий"],
    "kahve": ["Kahverengi", "Brown", "Braun", "Brune", "Bruna", "Marrón", "褐色", "Коричневый", "Brązowy", "Коричневий"],
    "pas": ["Pas kahvesi", "Rusty brown", "Rostbraun", "Brun rouille", "Bruno ruggine", "Marrón óxido", "锈褐色", "Ржаво-коричневый", "Rdzawobrązowy", "Іржаво-коричневий"],
    "zeytin": ["Zeytin kahvesi", "Olive brown", "Olivbraun", "Brun olive", "Bruno oliva", "Marrón oliva", "橄榄褐色", "Оливково-коричневый", "Oliwkowobrązowy", "Оливково-коричневий"],
    "morkahve": ["Mor-kahve", "Purple-brown", "Purpurbraun", "Brun pourpre", "Bruno porpora", "Marrón púrpura", "紫褐色", "Пурпурно-коричневый", "Purpurowobrązowy", "Пурпурово-коричневий"],
    "cikolata": ["Çikolata kahvesi", "Chocolate brown", "Schokoladenbraun", "Brun chocolat", "Bruno cioccolato", "Marrón chocolate", "巧克力褐色", "Шоколадно-коричневый", "Czekoladowobrązowy", "Шоколадно-коричневий"],
    "siyah": ["Siyah", "Black", "Schwarz", "Noire", "Nera", "Negra", "黑色", "Чёрный", "Czarny", "Чорний"],
    "yesil": ["Yeşilimsi", "Greenish", "Grünlich", "Verdâtre", "Verdastra", "Verdosa", "淡绿色", "Зеленоватый", "Zielonkawy", "Зеленуватий"],
    "keseli": ["Spor izi alınmaz (keseli mantar)", "No spore print (sac fungus)", "Kein Sporenabdruck (Schlauchpilz)", "Pas de sporée (ascomycète)", "Nessuna sporata (ascomicete)", "Sin esporada (ascomiceto)", "无孢子印（子囊菌）", "Отпечаток не снимают (сумчатый гриб)", "Brak wysypu (workowiec)", "Відбиток не знімають (сумчастий гриб)"],
    "toz": ["İçte toz hâlinde spor kütlesi", "Spores as internal powder", "Sporen als inneres Pulver", "Spores en poudre interne", "Spore come polvere interna", "Esporas como polvo interno", "内部孢子粉", "Споровый порошок внутри", "Zarodniki jako wewnętrzny pył", "Спори у вигляді внутрішнього порошку"],
    "yok": ["—", "—", "—", "—", "—", "—", "—", "—", "—", "—"],
}
