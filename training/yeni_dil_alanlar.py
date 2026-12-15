"""Yeni dillerde tür kartlarının kısa, tekrar eden alanları: mevsim (19 ifade) ve spor izi (22 renk).
Serbest metin (tanım, habitat, not) bu betiğin kapsamında değil; İngilizce kalır."""
import csv, os
A = "app/src/main/assets/i18n"
S = ["Summer–autumn", "Autumn", "All year", "Autumn–winter", "Spring", "Rainy season (tropics)", "Spring–autumn", "Spring–summer",
     "Summer", "All year (perennial)", "Late summer–autumn", "Winter–spring", "Autumn–spring", "Late winter–spring", "Autumn–early winter",
     "Spring–early summer", "Late spring–summer", "Winter", "Early spring"]
P = ["White", "Brown", "No spore print (sac fungus)", "Cream", "Rusty brown", "Pink", "Olive brown", "Black", "Purple-brown", "Yellowish",
     "Spores as internal powder", "Dark brown", "Pinkish", "Yellow", "Ochre", "Pinkish cream", "Dark chocolate brown", "Chocolate brown",
     "White–cream", "Brown powder", "Cream-ochre", "Blackish"]
ESDEG = {"Rust-brown": "Rusty brown", "Olive-brown": "Olive brown", "White-cream": "White–cream"}
T = {
"ja": (["夏〜秋", "秋", "通年", "秋〜冬", "春", "雨季（熱帯）", "春〜秋", "春〜夏", "夏", "通年（多年生）", "晩夏〜秋", "冬〜春", "秋〜春", "晩冬〜春", "秋〜初冬", "春〜初夏", "晩春〜夏", "冬", "早春"],
       ["白色", "褐色", "胞子紋なし（子嚢菌）", "クリーム色", "さび褐色", "ピンク色", "オリーブ褐色", "黒色", "紫褐色", "黄色がかった色", "内部が粉状の胞子", "暗褐色", "淡ピンク色", "黄色", "黄土色", "ピンクがかったクリーム色", "濃いチョコレート褐色", "チョコレート褐色", "白色〜クリーム色", "褐色の粉", "クリーム色〜黄土色", "黒っぽい色"]),
"pt": (["Verão–outono", "Outono", "Todo o ano", "Outono–inverno", "Primavera", "Estação chuvosa (trópicos)", "Primavera–outono", "Primavera–verão", "Verão", "Todo o ano (perene)", "Fim do verão–outono", "Inverno–primavera", "Outono–primavera", "Fim do inverno–primavera", "Outono–início do inverno", "Primavera–início do verão", "Fim da primavera–verão", "Inverno", "Início da primavera"],
       ["Branca", "Castanha", "Sem esporada (ascomiceto)", "Creme", "Castanho-ferrugem", "Rosa", "Castanho-oliváceo", "Preta", "Castanho-arroxeado", "Amarelada", "Esporos em pó no interior", "Castanho-escura", "Rosada", "Amarela", "Ocre", "Creme rosada", "Castanho-chocolate escuro", "Castanho-chocolate", "Branca–creme", "Pó castanho", "Creme-ocre", "Enegrecida"]),
"cs": (["Léto–podzim", "Podzim", "Celoročně", "Podzim–zima", "Jaro", "Období dešťů (tropy)", "Jaro–podzim", "Jaro–léto", "Léto", "Celoročně (vytrvalá)", "Pozdní léto–podzim", "Zima–jaro", "Podzim–jaro", "Konec zimy–jaro", "Podzim–začátek zimy", "Jaro–začátek léta", "Pozdní jaro–léto", "Zima", "Časné jaro"],
       ["Bílý", "Hnědý", "Bez výtrusného prachu (vřeckovýtrusná houba)", "Krémový", "Rezavě hnědý", "Růžový", "Olivově hnědý", "Černý", "Purpurově hnědý", "Nažloutlý", "Výtrusy jako prach uvnitř plodnice", "Tmavě hnědý", "Narůžovělý", "Žlutý", "Okrový", "Narůžověle krémový", "Tmavě čokoládově hnědý", "Čokoládově hnědý", "Bílý–krémový", "Hnědý prach", "Krémově okrový", "Načernalý"]),
"ko": (["여름–가을", "가을", "연중", "가을–겨울", "봄", "우기(열대)", "봄–가을", "봄–여름", "여름", "연중(다년생)", "늦여름–가을", "겨울–봄", "가을–봄", "늦겨울–봄", "가을–초겨울", "봄–초여름", "늦봄–여름", "겨울", "이른 봄"],
       ["흰색", "갈색", "포자문 없음(자낭균)", "크림색", "녹갈색", "분홍색", "올리브갈색", "검은색", "자갈색", "누르스름한 색", "내부의 가루 포자", "암갈색", "연분홍색", "노란색", "황토색", "분홍빛 크림색", "짙은 초콜릿 갈색", "초콜릿 갈색", "흰색–크림색", "갈색 가루", "크림–황토색", "거무스름한 색"]),
"nl": (["Zomer–herfst", "Herfst", "Het hele jaar", "Herfst–winter", "Voorjaar", "Regenseizoen (tropen)", "Voorjaar–herfst", "Voorjaar–zomer", "Zomer", "Het hele jaar (meerjarig)", "Nazomer–herfst", "Winter–voorjaar", "Herfst–voorjaar", "Eind winter–voorjaar", "Herfst–begin winter", "Voorjaar–begin zomer", "Laat voorjaar–zomer", "Winter", "Vroeg voorjaar"],
       ["Wit", "Bruin", "Geen sporenprint (zakjeszwam)", "Crème", "Roestbruin", "Roze", "Olijfbruin", "Zwart", "Paarsbruin", "Geelachtig", "Sporen als poeder binnenin", "Donkerbruin", "Roze-achtig", "Geel", "Oker", "Roze-crème", "Donker chocoladebruin", "Chocoladebruin", "Wit–crème", "Bruin poeder", "Crème-oker", "Zwartachtig"]),
"sv": (["Sommar–höst", "Höst", "Hela året", "Höst–vinter", "Vår", "Regnperiod (tropikerna)", "Vår–höst", "Vår–sommar", "Sommar", "Hela året (flerårig)", "Sensommar–höst", "Vinter–vår", "Höst–vår", "Senvinter–vår", "Höst–tidig vinter", "Vår–försommar", "Senvår–sommar", "Vinter", "Tidig vår"],
       ["Vitt", "Brunt", "Inget sporavtryck (sporsäcksvamp)", "Krämfärgat", "Rostbrunt", "Rosa", "Olivbrunt", "Svart", "Purpurbrunt", "Gulaktigt", "Sporer som pulver inuti", "Mörkbrunt", "Rosaaktigt", "Gult", "Ockra", "Rosaaktigt krämfärgat", "Mörkt chokladbrunt", "Chokladbrunt", "Vitt–krämfärgat", "Brunt pulver", "Krämfärgat–ockra", "Svartaktigt"]),
"fi": (["Kesä–syksy", "Syksy", "Ympäri vuoden", "Syksy–talvi", "Kevät", "Sadekausi (tropiikki)", "Kevät–syksy", "Kevät–kesä", "Kesä", "Ympäri vuoden (monivuotinen)", "Loppukesä–syksy", "Talvi–kevät", "Syksy–kevät", "Lopputalvi–kevät", "Syksy–alkutalvi", "Kevät–alkukesä", "Loppukevät–kesä", "Talvi", "Alkukevät"],
       ["Valkoinen", "Ruskea", "Ei itiöjälkeä (kotelosieni)", "Kerma", "Ruosteenruskea", "Vaaleanpunainen", "Oliivinruskea", "Musta", "Purppuranruskea", "Kellertävä", "Itiöt jauheena sisällä", "Tummanruskea", "Punertava", "Keltainen", "Okra", "Punertavan kerma", "Tumma suklaanruskea", "Suklaanruskea", "Valkoinen–kerma", "Ruskea jauhe", "Kerma–okra", "Mustahko"]),
"hu": (["Nyár–ősz", "Ősz", "Egész évben", "Ősz–tél", "Tavasz", "Esős évszak (trópusok)", "Tavasz–ősz", "Tavasz–nyár", "Nyár", "Egész évben (évelő)", "Késő nyár–ősz", "Tél–tavasz", "Ősz–tavasz", "Késő tél–tavasz", "Ősz–kora tél", "Tavasz–kora nyár", "Késő tavasz–nyár", "Tél", "Kora tavasz"],
       ["Fehér", "Barna", "Nincs spórapor (tömlősgomba)", "Krémszínű", "Rozsdabarna", "Rózsaszín", "Olívbarna", "Fekete", "Bíborbarna", "Sárgás", "A spórák belül por alakúak", "Sötétbarna", "Rózsaszínes", "Sárga", "Okker", "Rózsaszínes krém", "Sötét csokoládébarna", "Csokoládébarna", "Fehér–krém", "Barna por", "Krém–okker", "Feketés"]),
"ro": (["Vară–toamnă", "Toamnă", "Tot anul", "Toamnă–iarnă", "Primăvară", "Sezonul ploios (tropice)", "Primăvară–toamnă", "Primăvară–vară", "Vară", "Tot anul (peren)", "Sfârșitul verii–toamnă", "Iarnă–primăvară", "Toamnă–primăvară", "Sfârșitul iernii–primăvară", "Toamnă–începutul iernii", "Primăvară–începutul verii", "Sfârșitul primăverii–vară", "Iarnă", "Începutul primăverii"],
       ["Alb", "Brun", "Fără amprentă de spori (ascomicet)", "Crem", "Brun-ruginiu", "Roz", "Brun-măsliniu", "Negru", "Brun-purpuriu", "Gălbui", "Spori sub formă de pulbere în interior", "Brun închis", "Rozaliu", "Galben", "Ocru", "Crem-rozaliu", "Brun-ciocolatiu închis", "Brun-ciocolatiu", "Alb–crem", "Pulbere brună", "Crem-ocru", "Negricios"]),
"bg": (["Лято–есен", "Есен", "През цялата година", "Есен–зима", "Пролет", "Дъждовен сезон (тропици)", "Пролет–есен", "Пролет–лято", "Лято", "През цялата година (многогодишна)", "Късно лято–есен", "Зима–пролет", "Есен–пролет", "Късна зима–пролет", "Есен–ранна зима", "Пролет–ранно лято", "Късна пролет–лято", "Зима", "Ранна пролет"],
       ["Бял", "Кафяв", "Без споров отпечатък (торбести гъби)", "Кремав", "Ръждивокафяв", "Розов", "Маслиненокафяв", "Черен", "Пурпурнокафяв", "Жълтеникав", "Спори като прах във вътрешността", "Тъмнокафяв", "Розовеещ", "Жълт", "Охра", "Розовокремав", "Тъмен шоколадовокафяв", "Шоколадовокафяв", "Бял–кремав", "Кафяв прах", "Кремав–охра", "Черникав"]),
"el": (["Καλοκαίρι–φθινόπωρο", "Φθινόπωρο", "Όλο τον χρόνο", "Φθινόπωρο–χειμώνας", "Άνοιξη", "Περίοδος βροχών (τροπικά)", "Άνοιξη–φθινόπωρο", "Άνοιξη–καλοκαίρι", "Καλοκαίρι", "Όλο τον χρόνο (πολυετές)", "Τέλη καλοκαιριού–φθινόπωρο", "Χειμώνας–άνοιξη", "Φθινόπωρο–άνοιξη", "Τέλη χειμώνα–άνοιξη", "Φθινόπωρο–αρχές χειμώνα", "Άνοιξη–αρχές καλοκαιριού", "Τέλη άνοιξης–καλοκαίρι", "Χειμώνας", "Αρχές άνοιξης"],
       ["Λευκό", "Καφέ", "Χωρίς αποτύπωμα σπορίων (ασκομύκητας)", "Κρεμ", "Σκουριόχρωμο καφέ", "Ροζ", "Λαδί καφέ", "Μαύρο", "Πορφυρό καφέ", "Υποκίτρινο", "Σπόρια σε μορφή σκόνης στο εσωτερικό", "Σκούρο καφέ", "Ροζέ", "Κίτρινο", "Ώχρα", "Ροζέ κρεμ", "Σκούρο σοκολατί καφέ", "Σοκολατί καφέ", "Λευκό–κρεμ", "Καφέ σκόνη", "Κρεμ–ώχρα", "Μαυριδερό"]),
"az": (["Yay–payız", "Payız", "Bütün il", "Payız–qış", "Yaz", "Yağış mövsümü (tropiklər)", "Yaz–payız", "Yaz–yay", "Yay", "Bütün il (çoxillik)", "Yayın sonu–payız", "Qış–yaz", "Payız–yaz", "Qışın sonu–yaz", "Payız–qışın əvvəli", "Yaz–yayın əvvəli", "Yazın sonu–yay", "Qış", "Erkən yaz"],
       ["Ağ", "Qəhvəyi", "Spor izi yoxdur (kisəli göbələk)", "Krem", "Pas-qəhvəyi", "Çəhrayı", "Zeytuni-qəhvəyi", "Qara", "Bənövşəyi-qəhvəyi", "Saralan", "Sporlar daxildə toz şəklində", "Tünd qəhvəyi", "Çəhrayımtıl", "Sarı", "Oxra", "Çəhrayımtıl krem", "Tünd şokolad-qəhvəyi", "Şokolad-qəhvəyi", "Ağ–krem", "Qəhvəyi toz", "Krem–oxra", "Qaramtıl"]),
"ka": (["ზაფხული–შემოდგომა", "შემოდგომა", "მთელი წელი", "შემოდგომა–ზამთარი", "გაზაფხული", "წვიმების სეზონი (ტროპიკები)", "გაზაფხული–შემოდგომა", "გაზაფხული–ზაფხული", "ზაფხული", "მთელი წელი (მრავალწლიანი)", "გვიანი ზაფხული–შემოდგომა", "ზამთარი–გაზაფხული", "შემოდგომა–გაზაფხული", "გვიანი ზამთარი–გაზაფხული", "შემოდგომა–ადრეული ზამთარი", "გაზაფხული–ადრეული ზაფხული", "გვიანი გაზაფხული–ზაფხული", "ზამთარი", "ადრეული გაზაფხული"],
       ["თეთრი", "ყავისფერი", "სპორის ანაბეჭდი არ აქვს (ჩანთოსანი სოკო)", "კრემისფერი", "ჟანგისფერ-ყავისფერი", "ვარდისფერი", "ზეთისხილისფერ-ყავისფერი", "შავი", "იისფერ-ყავისფერი", "მოყვითალო", "სპორები შიგნით ფხვნილის სახით", "მუქი ყავისფერი", "მოვარდისფრო", "ყვითელი", "ოხრა", "მოვარდისფრო კრემისფერი", "მუქი შოკოლადისფერ-ყავისფერი", "შოკოლადისფერ-ყავისფერი", "თეთრი–კრემისფერი", "ყავისფერი ფხვნილი", "კრემისფერი–ოხრა", "მოშავო"]),
"uz": (["Yoz–kuz", "Kuz", "Yil boʻyi", "Kuz–qish", "Bahor", "Yomgʻirli mavsum (tropiklar)", "Bahor–kuz", "Bahor–yoz", "Yoz", "Yil boʻyi (koʻp yillik)", "Yoz oxiri–kuz", "Qish–bahor", "Kuz–bahor", "Qish oxiri–bahor", "Kuz–qish boshi", "Bahor–yoz boshi", "Bahor oxiri–yoz", "Qish", "Erta bahor"],
       ["Oq", "Jigarrang", "Spora izi yoʻq (xaltali zamburugʻ)", "Krem", "Zang-jigarrang", "Pushti", "Zaytun-jigarrang", "Qora", "Binafsha-jigarrang", "Sargʻish", "Sporalar ichida kukun holida", "Toʻq jigarrang", "Pushtirang", "Sariq", "Oxra", "Pushtirang krem", "Toʻq shokolad-jigarrang", "Shokolad-jigarrang", "Oq–krem", "Jigarrang kukun", "Krem–oxra", "Qoramtir"]),
"kk": (["Жаз–күз", "Күз", "Жыл бойы", "Күз–қыс", "Көктем", "Жаңбыр маусымы (тропиктер)", "Көктем–күз", "Көктем–жаз", "Жаз", "Жыл бойы (көпжылдық)", "Жаздың соңы–күз", "Қыс–көктем", "Күз–көктем", "Қыстың соңы–көктем", "Күз–қыстың басы", "Көктем–жаздың басы", "Көктемнің соңы–жаз", "Қыс", "Ерте көктем"],
       ["Ақ", "Қоңыр", "Спора ізі жоқ (қапшықты саңырауқұлақ)", "Кремді", "Тот-қоңыр", "Қызғылт", "Зәйтүн-қоңыр", "Қара", "Күлгін-қоңыр", "Сарғыш", "Споралар ішінде ұнтақ түрінде", "Қою қоңыр", "Қызғылттау", "Сары", "Охра", "Қызғылт кремді", "Қою шоколад-қоңыр", "Шоколад-қоңыр", "Ақ–кремді", "Қоңыр ұнтақ", "Кремді–охра", "Қарамтыл"]),
"ky": (["Жай–күз", "Күз", "Жыл бою", "Күз–кыш", "Жаз", "Жамгыр мезгили (тропиктер)", "Жаз–күз", "Жаз–жай", "Жай", "Жыл бою (көп жылдык)", "Жайдын аягы–күз", "Кыш–жаз", "Күз–жаз", "Кыштын аягы–жаз", "Күз–кыштын башы", "Жаз–жайдын башы", "Жаздын аягы–жай", "Кыш", "Эрте жаз"],
       ["Ак", "Күрөң", "Спора изи жок (капчыктуу козу карын)", "Крем түстүү", "Дат-күрөң", "Кызгылт", "Зайтун-күрөң", "Кара", "Кызгылт көк-күрөң", "Саргыч", "Споралар ичинде күкүм түрүндө", "Кочкул күрөң", "Кызгылтым", "Сары", "Охра", "Кызгылт крем", "Кочкул шоколад-күрөң", "Шоколад-күрөң", "Ак–крем", "Күрөң күкүм", "Крем–охра", "Карамтык"]),
"tk": (["Tomus–güýz", "Güýz", "Ýyl boýy", "Güýz–gyş", "Ýaz", "Ýagyş möwsümi (tropikler)", "Ýaz–güýz", "Ýaz–tomus", "Tomus", "Ýyl boýy (köpýyllyk)", "Tomsuň ahyry–güýz", "Gyş–ýaz", "Güýz–ýaz", "Gyşyň ahyry–ýaz", "Güýz–gyşyň başy", "Ýaz–tomsuň başy", "Ýazyň ahyry–tomus", "Gyş", "Irki ýaz"],
       ["Ak", "Goňur", "Spora yzy ýok (haltaly kömelek)", "Krem", "Pas-goňur", "Gülgüne", "Zeýtun-goňur", "Gara", "Benewşe-goňur", "Saryjymtyl", "Sporalar içinde tozan görnüşinde", "Goýy goňur", "Gülgünräk", "Sary", "Ohra", "Gülgüne krem", "Goýy şokolad-goňur", "Şokolad-goňur", "Ak–krem", "Goňur tozan", "Krem–ohra", "Garamtyl"]),
}
tot = 0
for lang, (ss, pp) in T.items():
    assert len(ss) == len(S) and len(pp) == len(P), lang
    ms, mp = dict(zip(S, ss)), dict(zip(P, pp))
    p = f"{A}/{lang}/species.tsv"
    rows = list(csv.reader(open(p, encoding="utf-8"), delimiter="\t"))
    h = rows[0]; si, pi = h.index("season"), h.index("spore_print")
    n = 0
    for r in rows[1:]:
        if r[si] in ms: r[si] = ms[r[si]]; n += 1
        v = ESDEG.get(r[pi], r[pi])
        if v in mp: r[pi] = mp[v]; n += 1
    with open(p, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_NONE, escapechar=None)
        for r in rows: f.write("\t".join(r) + "\n")
    tot += n
    print(lang, n)
print("toplam", tot)
