"""e11_sozluk şablonlu tanımları ("<biçim>. Renk: …. Belirgin özellikler: ….") 11 ek dile taşır.
Dil sırası: pt, cs, nl, sv, fi, hu, ro, bg, el, ja, ko."""
DILLER = ["pt", "cs", "nl", "sv", "fi", "hu", "ro", "bg", "el", "ja", "ko"]

def _d(s):
    v = s.split("|"); assert len(v) == 11, s; return v

BICIM = {k: _d(v) for k, v in {
 "lamel": "Cogumelo com lamelas|Lupenitá houba|Plaatjeszwam|Skivling|Helttasieni|Lemezes gomba|Ciupercă cu lamele|Пластинчата гъба|Μανιτάρι με ελάσματα|ひだのあるきのこ|주름버섯류",
 "bolet": "Boleto com poros|Hřibovitá houba s rourkami|Boleet met buisjes|Sopp med rör|Tatti (pillistöpintainen)|Tinórus gomba|Burete cu tuburi|Тръбеста гъба (манатарка)|Βωλίτης με πόρους|管孔のあるイグチ|관공이 있는 그물버섯류",
 "raf": "Políporo em forma de prateleira sobre madeira|Konzolovitý choroš na dřevě|Konsolvormige houtzwam|Hyllformig ticka på ved|Kantomainen kääpä puulla|Konzolos tapló fán|Poliporacee în formă de consolă pe lemn|Праханова гъба във форма на конзола върху дърво|Πολυπόρος σε σχήμα ραφιού πάνω σε ξύλο|木に生える棚状のサルノコシカケ類|나무에 붙는 선반 모양의 구멍장이버섯류",
 "saplipolipor": "Políporo com pé|Choroš s třeněm|Gesteelde houtzwam|Fotad ticka|Jalallinen kääpä|Tönkös tapló|Poliporacee cu picior|Праханова гъба с пънче|Πολυπόρος με στύπο|柄のある多孔菌|자루가 있는 구멍장이버섯류",
 "kabuk": "Fungo crostoso que se espalha sobre madeira|Rozlitá kornatá houba na dřevě|Korstzwam uitgespreid op hout|Skinnsvamp utbredd på ved|Puulla leviävä orvakka|Fán szétterülő kéreggomba|Ciupercă crustoasă întinsă pe lemn|Кориеста гъба, разстлана по дървото|Κρουστώδης μύκητας απλωμένος σε ξύλο|木の上に広がる背着性の菌|나무 위에 퍼지는 껍질 모양 버섯",
 "mercan": "Fungo coraliforme ou em forma de clava|Kuřátkovitá nebo kyjovitá houba|Koraal- of knotszwam|Fingersvamp eller klubbsvamp|Koralli- tai nuijasieni|Korall- vagy buzogánygomba|Ciupercă coraloidă sau în formă de măciucă|Коралова или боздуганеста гъба|Κοραλλοειδής ή ροπαλοειδής μύκητας|サンゴ状またはこん棒状のきのこ|산호 모양 또는 곤봉 모양 버섯",
 "puf": "Bufa-de-lobo (massa de esporos em pó no interior)|Pýchavka (uvnitř prášková masa výtrusů)|Stuifzwam (poedervormige sporenmassa binnenin)|Röksvamp (pulverformig spormassa inuti)|Tuhkelo (sisällä pölymäinen itiömassa)|Pöfeteg (belül porszerű spóratömeg)|Pufăi (masă de spori pulverulentă în interior)|Пърхутка (прахообразна маса спори отвътре)|Λυκόπορδο (σκονώδης μάζα σπορίων στο εσωτερικό)|ホコリタケ類（内部が粉状の胞子塊）|말불버섯류 (내부가 가루 모양의 포자 덩어리)",
 "saplipuf": "Bufa-de-lobo com pé|Pýchavka s třeněm|Gesteelde stuifzwam|Skaftad röksvamp|Jalallinen tuhkelo|Tönkös pöfeteg|Pufăi cu picior|Пърхутка с пънче|Λυκόπορδο με στύπο|柄のあるホコリタケ類|자루가 있는 말불버섯류",
 "yildiz": "Estrela-da-terra|Hvězdovka|Aardster|Jordstjärna|Maatähti|Csillaggomba|Steluța pământului|Земна звезда|Γεάστρο|ツチグリ・ヒメツチグリ類|방귀버섯류",
 "kadeh": "Fungo em forma de taça|Miskovitá houba|Bekerzwam|Skålsvamp|Maljasieni|Csészegomba|Ciupercă în formă de cupă|Чашковидна гъба|Κυπελλοειδής μύκητας|チャワンタケ類|접시 모양 버섯",
 "kucukkadeh": "Pequeno fungo em forma de disco ou taça|Drobná terčovitá nebo miskovitá houba|Klein schijf- of bekerzwammetje|Liten disk- eller skålsvamp|Pieni kiekko- tai maljasieni|Apró korong- vagy csészegomba|Ciupercă mică în formă de disc sau cupă|Малка дисковидна или чашковидна гъба|Μικρός δισκοειδής ή κυπελλοειδής μύκητας|小さな円盤状または椀状のきのこ|작은 원반 또는 접시 모양 버섯",
 "kuzu": "Morchela com chapéu alveolado|Smrž s voštinovým kloboukem|Morielje met honingraathoed|Murkla med bikakeformad hatt|Huhtasieni, jonka lakki on hunajakennomainen|Kucsmagomba méhsejszerű süveggel|Zbârciog cu pălărie alveolată|Смръчкула с пчелна пита на шапката|Μορχέλλη με κηρήθρα στο καπέλο|網目状のかさをもつアミガサタケ|벌집 모양 갓을 가진 곰보버섯",
 "beyin": "Falsa morchela com chapéu em forma de cérebro|Ucháč s mozkovitým kloboukem|Voorjaarskluifzwam met hersenvormige hoed|Stenmurkla med hjärnlik hatt|Korvasieni, jonka lakki on aivomainen|Álkucsmagomba agyszerű süveggel|Zbârciog fals cu pălărie ca un creier|Лъжесмръчкула с мозъковидна шапка|Ψευδομορχέλλη με καπέλο σαν εγκέφαλο|脳のようなかさをもつシャグマアミガサタケ類|뇌 모양 갓을 가진 마귀곰보버섯류",
 "semer": "Fungo em forma de sela|Chřapáč se sedlovitým kloboukem|Zadelvormige kluifzwam|Sadelformad hattmurkla|Satulamainen piispanhiippa|Nyereg alakú papsapkagomba|Ciupercă în formă de șa|Седловидна гъба|Σελοειδής μύκητας|鞍の形のノボリリュウ類|안장 모양 버섯",
 "jel": "Fungo gelatinoso|Rosolovitá houba|Trilzwam|Gelésvamp|Hyytelösieni|Kocsonyás gomba|Ciupercă gelatinoasă|Желеобразна гъба|Ζελατινώδης μύκητας|ゼリー状のきのこ|젤리 모양 버섯",
 "kulak": "Fungo gelatinoso em forma de orelha|Ušatá rosolovitá houba|Oorvormige trilzwam|Öronformad gelésvamp|Korvanmuotoinen hyytelösieni|Fül alakú kocsonyás gomba|Ciupercă gelatinoasă în formă de ureche|Ухообразна желеобразна гъба|Ζελατινώδης μύκητας σε σχήμα αυτιού|耳の形のゼリー状のきのこ|귀 모양 젤리 버섯",
 "kokarca": "Falo (massa de esporos viscosa e malcheirosa)|Hadovka (páchnoucí slizká výtrusná hmota)|Stinkzwam (stinkende slijmerige sporenmassa)|Stinksvamp (illaluktande slemmig spormassa)|Haisusieni (pahanhajuinen limainen itiömassa)|Szömörcsög (bűzös, nyálkás spóratömeg)|Ciupercă puturoasă (masă de spori vâscoasă, rău mirositoare)|Смрадлика (миризлива слузеста маса спори)|Φαλλός (δύσοσμη γλοιώδης μάζα σπορίων)|スッポンタケ類（悪臭のある粘液状の胞子塊）|말뚝버섯류 (악취 나는 끈적한 포자 덩어리)",
 "kafes": "Falo em forma de gaiola ou com braços|Mřížovka nebo květnatec|Kooi- of inktviszwam|Burstinksvamp eller armad stinksvamp|Häkki- tai tursohaisusieni|Rácsos vagy karos szömörcsög|Ciupercă puturoasă în formă de cușcă sau cu brațe|Решетъчеста или пипаловидна смрадлика|Κλωβοειδής ή πλοκαμοειδής φαλλός|かご状または腕状のスッポンタケ類|바구니 모양 또는 팔이 있는 말뚝버섯류",
 "yuva": "Fungo ninho-de-pássaro|Hnízdovka|Nestzwam|Bägarsvamp (fågelbo)|Pesäsieni|Madárfészekgomba|Ciupercă cuib de pasăre|Гъба птиче гнездо|Μύκητας φωλιά πουλιού|チャダイゴケ類|새둥지버섯류",
 "yumru": "Fungo subterrâneo semelhante a trufa|Podzemní houba podobná lanýži|Truffelachtige ondergrondse zwam|Tryffelliknande underjordisk svamp|Tryffelimäinen maanalainen sieni|Szarvasgombaszerű föld alatti gomba|Ciupercă subterană asemănătoare trufei|Подземна гъба, подобна на трюфел|Υπόγειος μύκητας που μοιάζει με τρούφα|トリュフに似た地下生のきのこ|송로버섯 같은 땅속 버섯",
 "dikenli": "Fungo com espinhos|Lošákovitá houba s ostny|Stekelzwam|Taggsvamp|Orakas|Tüskés termőrétegű gomba|Ciupercă cu țepi|Таралежова гъба|Μύκητας με αγκάθια|針のあるきのこ（ハリタケ類）|침 모양 돌기가 있는 버섯",
 "huni": "Cogumelo em forma de funil com pregas|Nálevkovitá houba s lištami|Trechtervormige paddenstoel met plooien|Trattformad svamp med åsar|Suppilomainen sieni, jossa on harjuja|Tölcsér alakú, erezett gomba|Ciupercă în formă de pâlnie cu cute|Фуниевидна гъба с гънки|Χωνοειδές μανιτάρι με πτυχές|しわ状のひだがあるロート形のきのこ|주름진 융기가 있는 깔때기 모양 버섯",
 "bocek": "Fungo em forma de clava ou haste sobre insetos|Kyjovitá nebo stopkatá houba na hmyzu|Knots- of steelvormige zwam op insecten|Klubb- eller skaftformad svamp på insekter|Nuija- tai varsimainen sieni hyönteisissä|Buzogány vagy nyél alakú gomba rovarokon|Ciupercă în formă de măciucă sau tulpină pe insecte|Боздуганеста или стъблевидна гъба върху насекоми|Ροπαλοειδής ή μισχοειδής μύκητας πάνω σε έντομα|昆虫に生えるこん棒状または柄状の菌（冬虫夏草類）|곤충에서 자라는 곤봉 또는 자루 모양 균 (동충하초류)",
 "kara": "Fungo duro e escuro em forma de frasco sobre madeira|Tvrdá tmavá houba (tvrdohub) na dřevě|Harde, donkere kernzwam op hout|Hård, mörk kärnsvamp på ved|Kova, tumma kotelosieni puulla|Kemény, sötét magházas gomba fán|Ciupercă tare, închisă la culoare, pe lemn|Твърда тъмна гъба върху дърво|Σκληρός σκουρόχρωμος μύκητας πάνω σε ξύλο|木に生える硬く黒っぽい核菌類|나무에 붙는 단단하고 검은 자낭균류",
 "liken": "Pequeno cogumelo lamelado liquenizado|Drobná lišejníkotvorná lupenitá houba|Klein gelicheniseerd plaatjeszwammetje|Liten lavbildande skivling|Pieni jäkälöitynyt helttasieni|Apró, zuzmót alkotó lemezes gomba|Ciupercă mică cu lamele, lichenizată|Малка лишеизирана пластинчата гъба|Μικρό λειχηνοποιημένο μανιτάρι με ελάσματα|地衣化した小さなひだのあるきのこ|지의류화된 작은 주름버섯",
 "sekotioid": "Cogumelo secotioide que permanece fechado|Sekotioidní houba, která zůstává uzavřená|Secotioïde paddenstoel die gesloten blijft|Sekotioid svamp som förblir sluten|Sekotioidinen sieni, joka pysyy suljettuna|Zárva maradó szekotioid gomba|Ciupercă secotioidă care rămâne închisă|Секотиоидна гъба, която остава затворена|Σεκοτιοειδές μανιτάρι που παραμένει κλειστό|開かずに閉じたままのセコティオイド型きのこ|닫힌 채로 있는 세코티오이드형 버섯",
}.items()}

RENK = {k: _d(v) for k, v in {
 "beyaz": "branco|bílá|wit|vit|valkoinen|fehér|alb|бял|λευκό|白|흰색",
 "krem": "creme|krémová|crème|krämvit|kermanvärinen|krémszínű|crem|кремав|κρεμ|クリーム色|크림색",
 "sari": "amarelo|žlutá|geel|gul|keltainen|sárga|galben|жълт|κίτρινο|黄色|노란색",
 "altin": "dourado|zlatavá|goudkleurig|guldgul|kullankeltainen|aranysárga|auriu|златист|χρυσαφί|金色|황금색",
 "turuncu": "laranja|oranžová|oranje|orange|oranssi|narancssárga|portocaliu|оранжев|πορτοκαλί|橙色|주황색",
 "kirmizi": "vermelho|červená|rood|röd|punainen|piros|roșu|червен|κόκκινο|赤|빨간색",
 "pembe": "rosa|růžová|roze|rosa|vaaleanpunainen|rózsaszín|roz|розов|ροζ|ピンク|분홍색",
 "mor": "roxo|fialová|paars|lila|purppura|bíbor|violet|лилав|μωβ|紫|보라색",
 "leylak": "lilás|lila|lila|syrénlila|liila|lila|liliachiu|люляков|λιλά|薄紫|연보라색",
 "mavi": "azul|modrá|blauw|blå|sininen|kék|albastru|син|μπλε|青|파란색",
 "yesil": "verde|zelená|groen|grön|vihreä|zöld|verde|зелен|πράσινο|緑|녹색",
 "zeytin": "oliva|olivová|olijfgroen|olivgrön|oliivinvihreä|olívzöld|oliv|маслинен|λαδί|オリーブ色|올리브색",
 "kahve": "castanho|hnědá|bruin|brun|ruskea|barna|maro|кафяв|καφέ|茶色|갈색",
 "kizilkahve": "castanho-avermelhado|červenohnědá|roodbruin|rödbrun|punaruskea|vörösbarna|maro-roșcat|червеникавокафяв|κοκκινοκαφέ|赤褐色|적갈색",
 "sarikahve": "castanho-amarelado|žlutohnědá|geelbruin|gulbrun|kellanruskea|sárgásbarna|maro-gălbui|жълтеникавокафяв|κιτρινοκαφέ|黄褐色|황갈색",
 "bej": "bege|béžová|beige|beige|beige|drapp|bej|бежов|μπεζ|淡黄褐色|담황갈색",
 "gri": "cinzento|šedá|grijs|grå|harmaa|szürke|gri|сив|γκρι|灰色|회색",
 "siyah": "preto|černá|zwart|svart|musta|fekete|negru|черен|μαύρο|黒|검은색",
 "somon": "salmão|lososová|zalmroze|laxrosa|lohenpunainen|lazacszínű|somon|сьомгов|σομόν|サーモンピンク|연어색",
}.items()}

OZ = {k: _d(v) for k, v in {
 "halka": "anel no pé|prsten na třeni|ring aan de steel|ring på foten|rengas jalassa|gallér a tönkön|inel pe picior|пръстен на пънчето|δακτύλιος στον στύπο|柄につば|대에 턱받이",
 "volva": "volva (saco) na base|pochva (vulva) na bázi|beurs (volva) aan de voet|strumpa (volva) vid basen|tuppi (volva) tyvellä|bocskor (volva) a tövön|volvă (sac) la bază|волва (торбичка) в основата|βόλβα (σάκος) στη βάση|根元につぼ（袋状）|대 밑동에 대주머니",
 "sogan": "base do pé bulbosa|hlízovitá báze třeně|knolvormige steelvoet|knölformig fotbas|mukulamainen jalan tyvi|gumós tönkalap|bază bulboasă a piciorului|грудесто подуване в основата на пънчето|βολβώδης βάση του στύπου|柄の根元が球根状|대 밑동이 부풀어 있음",
 "pul": "verrugas ou escamas no chapéu|bradavice nebo šupiny na klobouku|wratten of schubben op de hoed|vårtor eller fjäll på hatten|syyliä tai suomuja lakissa|szemölcsök vagy pikkelyek a kalapon|negi sau solzi pe pălărie|брадавици или люспи на шапката|κονδυλώματα ή λέπια στο καπέλο|かさにいぼまたは鱗片|갓에 사마귀 또는 비늘",
 "yapiskan": "chapéu pegajoso ou viscoso|lepkavý nebo slizký klobouk|kleverige of slijmerige hoed|klibbig eller slemmig hatt|tahmea tai limainen lakki|ragacsos vagy nyálkás kalap|pălărie lipicioasă sau vâscoasă|лепкава или слузеста шапка|κολλώδες ή γλοιώδες καπέλο|かさに粘性またはぬめり|끈적이거나 미끈거리는 갓",
 "kadife": "chapéu aveludado|sametový klobouk|fluweelachtige hoed|sammetslen hatt|samettinen lakki|bársonyos kalap|pălărie catifelată|кадифена шапка|βελούδινο καπέλο|ビロード状のかさ|벨벳 같은 갓",
 "cizgili": "margem do chapéu estriada|rýhovaný okraj klobouku|gestreepte hoedrand|strimmig hattkant|uurteinen lakin reuna|bordázott kalapszél|margine striată a pălăriei|набраздени краища на шапката|ραβδωτό χείλος καπέλου|かさの縁に条線|갓 가장자리에 줄무늬",
 "bantli": "superfície superior com zonas|pásovaný povrch|gezoneerd bovenvlak|zonerad ovansida|vyöhykkeinen yläpinta|zónázott felszín|suprafață superioară zonată|зонирана горна повърхност|ζωνώδης άνω επιφάνεια|上面に環紋|윗면에 동심원 띠",
 "mavilesir": "carne ou poros azulam ao toque|dužnina nebo rourky modrají|vlees of poriën verkleuren blauw|kött eller porer blånar|malto tai pillit sinistyvät|hús vagy pórusok kékülnek|carnea sau porii se albăstresc|месото или порите посиняват|η σάρκα ή οι πόροι γίνονται μπλε|肉または管孔が青変|살이나 관공이 파랗게 변함",
 "kizarir": "fica avermelhado ao toque ou corte|na řezu nebo pomačkání červená|verkleurt roodachtig bij kneuzen of snijden|rodnar vid tryck eller snitt|punertuu painettaessa tai leikattaessa|nyomásra vagy vágásra vörösödik|se înroșește la atingere sau tăiere|почервенява при натиск или разрязване|κοκκινίζει όταν πιεστεί ή κοπεί|傷や切り口が赤みを帯びる|상처나 자른 면이 붉게 변함",
 "sararir": "mancha de amarelo|žloutne|verkleurt geel|gulnar|kellastuu|sárgul|se îngălbenește|пожълтява|κιτρινίζει|黄変する|노랗게 변함",
 "sut": "exsuda leite (látex) ao corte|po rozlomení roní mléko|scheidt melksap af bij beschadiging|utsöndrar mjölksaft vid skada|erittää maitiaisnestettä rikottaessa|sérüléskor tejnedvet ereszt|elimină lapte (latex) la tăiere|при разрязване отделя млечен сок|εκκρίνει γαλακτώδη χυμό όταν κοπεί|傷つけると乳液を出す|자르면 유액이 나옴",
 "aci": "sabor amargo|hořká chuť|bittere smaak|bitter smak|kitkerä maku|keserű íz|gust amar|горчив вкус|πικρή γεύση|苦味|쓴맛",
 "yakici": "sabor acre e apimentado|ostrá pálivá chuť|scherpe, peperige smaak|skarp, pepprig smak|kirpeä, pippurinen maku|csípős, borsos íz|gust iute, piperat|лютив, пиперлив вкус|καυστική πιπεράτη γεύση|辛味|맵고 얼얼한 맛",
 "koku": "cheiro característico|výrazná vůně|kenmerkende geur|karakteristisk lukt|tunnusomainen haju|jellegzetes illat|miros caracteristic|характерна миризма|χαρακτηριστική οσμή|特有のにおい|특유의 냄새",
 "kotukoku": "cheiro desagradável|nepříjemný zápach|onaangename geur|obehaglig lukt|epämiellyttävä haju|kellemetlen szag|miros neplăcut|неприятна миризма|δυσάρεστη οσμή|不快なにおい|불쾌한 냄새",
 "sarimsak": "cheiro a alho|česneková vůně|knoflookgeur|vitlökslukt|valkosipulin haju|fokhagymaszag|miros de usturoi|миризма на чесън|οσμή σκόρδου|ニンニク臭|마늘 냄새",
 "meyve": "cheiro frutado ou doce|ovocná nebo nasládlá vůně|fruitige of zoete geur|fruktig eller söt lukt|hedelmäinen tai makea haju|gyümölcsös vagy édes illat|miros fructat sau dulce|плодова или сладка миризма|φρουτώδης ή γλυκιά οσμή|果実のような甘いにおい|과일 향 또는 단 냄새",
 "isik": "brilha no escuro|ve tmě světélkuje|licht op in het donker|lyser i mörker|hohtaa pimeässä|sötétben világít|strălucește în întuneric|свети в тъмното|λάμπει στο σκοτάδι|暗所で発光する|어둠 속에서 빛남",
 "kucuk": "pequeno e delicado|drobná a křehká|klein en teer|liten och späd|pieni ja hento|kicsi és törékeny|mic și delicat|малка и нежна|μικρό και λεπτό|小型で繊細|작고 연약함",
 "iri": "grande e carnudo|velká a masitá|groot en vlezig|stor och köttig|suuri ja lihaisa|nagy és húsos|mare și cărnos|голяма и месеста|μεγάλο και σαρκώδες|大型で肉厚|크고 살이 두꺼움",
 "kume": "cresce em grupos|roste v trsech|groeit in bundels|växer i tuvor|kasvaa kimpuissa|csoportosan nő|crește în tufe|расте на туфи|φυτρώνει σε συστάδες|束生する|다발로 자람",
 "odunda": "sobre madeira|na dřevě|op hout|på ved|puulla|fán|pe lemn|върху дърво|πάνω σε ξύλο|材上に生える|나무 위에서 자람",
 "kirmizigoz": "poros vermelhos a laranja|červené až oranžové póry|rode tot oranje poriën|röda till orange porer|punaiset tai oranssit pillit|piros-narancs pórusok|pori roșii până la portocalii|червени до оранжеви пори|κόκκινοι έως πορτοκαλί πόροι|赤〜橙色の管孔|빨간색에서 주황색의 관공",
 "ag": "retículo no pé|síťka na třeni|netwerk op de steel|nätmönster på foten|verkkokuvio jalassa|hálózat a tönkön|rețea pe picior|мрежеста шарка на пънчето|δικτυωτό σχέδιο στον στύπο|柄に網目模様|대에 그물 무늬",
 "pullusap": "escamas escuras no pé|tmavé šupinky na třeni|donkere schubjes op de steel|mörka fjäll på foten|tummia suomuja jalassa|sötét pikkelyek a tönkön|solzi întunecați pe picior|тъмни люспици по пънчето|σκούρα λεπιδάκια στον στύπο|柄に黒っぽい鱗片|대에 검은 비늘",
 "sapsiz": "sem pé ou com pé lateral|bez třeně nebo s bočním třeněm|zonder steel of met zijdelingse steel|utan fot eller med sidoställd fot|jalaton tai sivuttaisjalkainen|tönk nélküli vagy oldalt álló tönkkel|fără picior sau cu picior lateral|без пънче или със странично пънче|χωρίς στύπο ή με πλάγιο στύπο|柄がないか側生する|대가 없거나 옆으로 붙음",
 "petek": "chapéu alveolado|voštinovitě jamkatý klobouk|honingraatvormig geputte hoed|bikakeformigt gropig hatt|hunajakennomaisesti kuoppainen lakki|méhsejszerűen gödrös süveg|pălărie alveolată|шапка с килийки като пчелна пита|καπέλο με κυψέλες σαν κηρήθρα|網目状にくぼんだかさ|벌집처럼 움푹 팬 갓",
 "kivrim": "chapéu com dobras cerebriformes|mozkovitě zprohýbaný klobouk|hersenachtig geplooide hoed|hjärnlikt veckad hatt|aivomaisesti poimuttunut lakki|agyszerűen redőzött süveg|pălărie cu cute ca un creier|мозъковидно нагъната шапка|καπέλο με πτυχές σαν εγκέφαλος|脳のようにしわの寄ったかさ|뇌처럼 주름진 갓",
 "beyazsap": "pé branco e grosso|tlustý bílý třeň|dikke witte steel|tjock vit fot|paksu valkoinen jalka|vastag fehér tönk|picior alb și gros|дебело бяло пънче|παχύς λευκός στύπος|太く白い柄|굵고 흰 대",
 "dikenler": "espinhos na face inferior|ostny na spodní straně|stekels aan de onderzijde|taggar på undersidan|piikkejä alapinnalla|tüskék az alsó oldalon|țepi pe partea inferioară|бодлички от долната страна|αγκάθια στην κάτω πλευρά|裏面に針|아랫면에 침",
 "damar": "pregas grossas na face inferior|tlusté lišty na spodní straně|dikke plooien aan de onderzijde|tjocka åsar på undersidan|paksut harjut alapinnalla|vastag erek az alsó oldalon|cute groase pe partea inferioară|дебели гънки от долната страна|παχιές πτυχές στην κάτω πλευρά|裏面に太いしわ|아랫면에 두꺼운 주름",
 "sert": "textura dura e lenhosa|tuhá dřevnatá konzistence|taaie, houtige structuur|seg, vedartad konsistens|sitkeä, puumainen rakenne|kemény, fás állag|textură tare, lemnoasă|жилава, дървесна текстура|σκληρή ξυλώδης υφή|硬い木質|질기고 나무 같은 질감",
 "jelatin": "textura gelatinosa|rosolovitá konzistence|gelatineuze structuur|geléartad konsistens|hyytelömäinen rakenne|kocsonyás állag|textură gelatinoasă|желеобразна текстура|ζελατινώδης υφή|ゼラチン質|젤라틴 같은 질감",
 "kafes": "corpo em forma de rede ou treliça|mřížkovité nebo síťovité tělo|traliewerk- of netvormig lichaam|gallerliknande eller nätlik kropp|ristikko- tai verkkomainen itiöemä|rácsos vagy hálós termőtest|corp în formă de rețea sau grilaj|решетъчесто или мрежесто тяло|δικτυωτό ή κλωβοειδές σώμα|格子状または網状の子実体|격자 또는 그물 모양 몸체",
 "kol": "extensões em forma de braço|ramenovité výběžky|armvormige uitlopers|armliknande utskott|käsivarsimaiset ulokkeet|karszerű nyúlványok|prelungiri în formă de brațe|пипаловидни израстъци|προεκτάσεις σαν βραχίονες|腕状の突起|팔 모양의 돌기",
 "etek": "véu rendado (indúsio)|krajkový závoj (indusium)|kanten sluier (indusium)|spetsliknande slöja (indusium)|pitsimäinen huntu (indusium)|csipkés fátyol (indusium)|văl dantelat (indusium)|дантелено воалче (индузий)|δαντελωτό πέπλο (ινδούσιο)|レース状のマント（菌網）|레이스 같은 망사 (망토)",
 "higro": "raios que abrem e fecham com a humidade|cípy se otevírají a zavírají podle vlhkosti|slippen die openen en sluiten bij vocht|flikar som öppnas och sluts med fukt|liuskat aukeavat ja sulkeutuvat kosteuden mukaan|nedvességre nyíló és záródó karéjok|raze care se deschid și se închid cu umiditatea|лъчи, които се отварят и затварят според влагата|ακτίνες που ανοίγουν και κλείνουν με την υγρασία|湿度で開閉する外皮|습도에 따라 열리고 닫히는 껍질",
 "bocek": "cresce de larva ou pupa de inseto|vyrůstá z larvy nebo kukly hmyzu|groeit uit een insectenlarve of -pop|växer ur en insektslarv eller puppa|kasvaa hyönteisen toukasta tai kotelosta|rovarlárvából vagy bábból nő|crește din larva sau pupa unei insecte|расте от ларва или какавида на насекомо|φυτρώνει από προνύμφη ή νύμφη εντόμου|昆虫の幼虫やさなぎから生える|곤충의 애벌레나 번데기에서 자람",
 "parlak": "superfície brilhante, como envernizada|lesklý, jakoby lakovaný povrch|glanzend, gevernist oppervlak|glänsande, lackad yta|kiiltävä, lakattu pinta|fényes, lakkozott felszín|suprafață lucioasă, ca lăcuită|лъскава, като лакирана повърхност|γυαλιστερή, βερνικωμένη επιφάνεια|ニスを塗ったような光沢|니스를 칠한 듯한 광택",
 "gozenek": "poros na face inferior|póry na spodní straně|poriën aan de onderzijde|porer på undersidan|pillit alapinnalla|pórusok az alsó oldalon|pori pe partea inferioară|пори от долната страна|πόροι στην κάτω πλευρά|裏面に管孔|아랫면에 관공",
 "yumurta": "peridíolos em forma de ovo no interior|uvnitř vajíčkovité peridioly|eivormige peridiolen binnenin|äggliknande peridioler inuti|sisällä munamaisia peridioleja|belül tojásszerű peridiolumok|peridiole în formă de ou în interior|яйцевидни перидиоли отвътре|ωοειδή περιδιόλια στο εσωτερικό|内部に卵のような小塊（小皮子）|안에 알 모양의 소피자",
 "kirmizisap": "pé avermelhado|načervenalý třeň|roodachtige steel|rödaktig fot|punertava jalka|vöröses tönk|picior roșcat|червеникаво пънче|κοκκινωπός στύπος|赤みを帯びた柄|붉은 빛이 도는 대",
 "sarisap": "pé amarelo|žlutý třeň|gele steel|gul fot|keltainen jalka|sárga tönk|picior galben|жълто пънче|κίτρινος στύπος|黄色い柄|노란 대",
 "lamelinen": "lamelas decorrentes|sbíhavé lupeny|aflopende plaatjes|nedlöpande skivor|jalalle laskeutuvat heltat|lefutó lemezek|lamele decurente|низходящи пластинки|κατερχόμενα ελάσματα|垂生するひだ|내려붙은 주름살",
 "kaba": "superfície grosseiramente pilosa|hrubě chlupatý povrch|grof behaard oppervlak|grovt hårig yta|karkeakarvainen pinta|durván szőrös felszín|suprafață aspru păroasă|грубо космата повърхност|τραχιά τριχωτή επιφάνεια|粗い毛に覆われる|거친 털로 덮인 표면",
 "toz": "liberta esporos em pó quando madura|v dospělosti práší|stuift bij rijpheid|dammar när den är mogen|pölisee kypsänä|éretten porzik|eliberează spori pulverulenți la maturitate|при узряване праши|απελευθερώνει σκονώδη σπόρια όταν ωριμάσει|成熟すると胞子を粉状に放出|성숙하면 가루 포자를 내뿜음",
}.items()}

ETIKET = {"renk": _d("Cor|Barva|Kleur|Färg|Väri|Szín|Culoare|Цвят|Χρώμα|色|색"),
          "oz": _d("Características|Znaky|Kenmerken|Kännetecken|Tuntomerkit|Jellemzők|Caractere|Белези|Χαρακτηριστικά|特徴|특징")}

def tanim(lang, bicim, renkler, ozler):
    i = DILLER.index(lang)
    cjk = lang in ("ja",)
    sep = "、" if cjk else ", "
    end = "。" if cjk else "."
    col = "：" if cjk else ": "
    parts = [BICIM[bicim][i]] if bicim else []
    if renkler: parts.append(ETIKET["renk"][i] + col + sep.join(RENK[r][i] for r in renkler))
    if ozler: parts.append(ETIKET["oz"][i] + col + sep.join(OZ[o][i] for o in ozler))
    return (end if cjk else end + " ").join(parts) + end
