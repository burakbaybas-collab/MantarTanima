"""Madrid (RD 30/2009) ve NAMA 2018–2020 kaynaklarına göre düzeltmeler (2026-12-09, kullanıcı onayıyla):
Pholiota squarrosa ve Clitocybe nebularis zehirli (GI); üç 'dikkatle yenir' türe NAMA uyarı notu. Notlar 23 dilde mevcut notun sonuna eklenir."""
A = "app/src/main/assets"
ZEHIR = {"tr": "İspanya'da satışı yasak türlerdendir (RD 30/2009); mide-bağırsak zehirlenmesi yapabilir, yenmemelidir.",
"en": "Banned from sale in Spain (RD 30/2009); can cause gastrointestinal poisoning. Do not eat.",
"de": "In Spanien nicht verkehrsfähig (RD 30/2009); kann Magen-Darm-Vergiftungen verursachen. Nicht essen.",
"fr": "Interdit à la vente en Espagne (RD 30/2009) ; peut provoquer des troubles gastro-intestinaux. Ne pas consommer.",
"it": "Vietato alla vendita in Spagna (RD 30/2009); può provocare disturbi gastrointestinali. Non consumare.",
"es": "No comercializable en España (RD 30/2009); puede causar intoxicación gastrointestinal. No consumir.",
"zh": "在西班牙禁止销售（RD 30/2009）；可引起胃肠道中毒，不可食用。",
"ru": "В Испании запрещён к продаже (RD 30/2009); может вызывать желудочно-кишечное отравление. Не употреблять.",
"pl": "W Hiszpanii zakazany w sprzedaży (RD 30/2009); może powodować zatrucie żołądkowo-jelitowe. Nie jeść.",
"uk": "В Іспанії заборонений до продажу (RD 30/2009); може спричиняти шлунково-кишкове отруєння. Не вживати.",
"ja": "スペインでは販売が禁止されています（RD 30/2009）。胃腸中毒を起こすことがあります。食べないでください。",
"pt": "Proibido de venda em Espanha (RD 30/2009); pode causar intoxicação gastrointestinal. Não consumir.",
"cs": "Ve Španělsku se nesmí prodávat (RD 30/2009); může způsobit otravu trávicího ústrojí. Nejezte.",
"ko": "스페인에서는 판매가 금지되어 있습니다(RD 30/2009). 위장 중독을 일으킬 수 있습니다. 먹지 마세요.",
"nl": "In Spanje verboden voor verkoop (RD 30/2009); kan maag-darmvergiftiging veroorzaken. Niet eten.",
"sv": "Får inte säljas i Spanien (RD 30/2009); kan orsaka mag-tarmförgiftning. Ät inte.",
"fi": "Myynti on kielletty Espanjassa (RD 30/2009); voi aiheuttaa ruoansulatuskanavan myrkytyksen. Älä syö.",
"hu": "Spanyolországban nem forgalmazható (RD 30/2009); gyomor-bél mérgezést okozhat. Ne egye meg.",
"ro": "Interzisă la vânzare în Spania (RD 30/2009); poate provoca intoxicație gastrointestinală. Nu consumați.",
"bg": "В Испания продажбата ѝ е забранена (RD 30/2009); може да причини стомашно-чревно отравяне. Не яжте.",
"el": "Απαγορεύεται η πώλησή του στην Ισπανία (RD 30/2009)· μπορεί να προκαλέσει γαστρεντερική δηλητηρίαση. Μην το φάτε.",
"az": "İspaniyada satışı qadağandır (RD 30/2009); mədə-bağırsaq zəhərlənməsi törədə bilər. Yeməyin.",
"ka": "ესპანეთში მისი გაყიდვა აკრძალულია (RD 30/2009); შეიძლება კუჭ-ნაწლავის მოწამვლა გამოიწვიოს. არ ჭამოთ."}
UYARI = {"tr": "Kuzey Amerika zehirlenme kayıtlarında (NAMA 2018–2020) bu türle şikâyet bildirilmiştir: iyi pişirin, ilk seferde az yiyin, alkolle birlikte tüketmeyin.",
"en": "Complaints after eating this species are recorded in the North American poisoning registry (NAMA 2018–2020): cook thoroughly, eat only a little the first time and avoid alcohol with it.",
"de": "Im nordamerikanischen Vergiftungsregister (NAMA 2018–2020) sind Beschwerden nach dem Verzehr verzeichnet: gut durchgaren, beim ersten Mal nur wenig essen, nicht mit Alkohol.",
"fr": "Des troubles après consommation figurent dans le registre nord-américain des intoxications (NAMA 2018–2020) : bien cuire, en manger peu la première fois, éviter l'alcool.",
"it": "Il registro nordamericano delle intossicazioni (NAMA 2018–2020) riporta disturbi dopo il consumo: cuocere bene, mangiarne poco la prima volta, evitare l'alcol.",
"es": "El registro norteamericano de intoxicaciones (NAMA 2018–2020) recoge molestias tras su consumo: cocinar bien, comer poco la primera vez y evitar el alcohol.",
"zh": "北美中毒登记（NAMA 2018–2020）中有食用本种后不适的记录：应充分煮熟，初次少量食用，不要与酒同食。",
"ru": "В североамериканском реестре отравлений (NAMA 2018–2020) отмечены жалобы после употребления: хорошо проваривать, в первый раз есть немного, не сочетать с алкоголем.",
"pl": "W północnoamerykańskim rejestrze zatruć (NAMA 2018–2020) odnotowano dolegliwości po spożyciu: dobrze ugotować, za pierwszym razem zjeść niewiele, nie łączyć z alkoholem.",
"uk": "У північноамериканському реєстрі отруєнь (NAMA 2018–2020) зафіксовано скарги після вживання: добре проварювати, першого разу їсти небагато, не поєднувати з алкоголем.",
"ja": "北米の中毒登録（NAMA 2018–2020）に、この種を食べた後の不調が記録されています。十分に加熱し、初回は少量にとどめ、アルコールと一緒に食べないでください。",
"pt": "O registo norte-americano de intoxicações (NAMA 2018–2020) inclui queixas após o consumo: cozinhar bem, comer pouco da primeira vez e evitar álcool.",
"cs": "V severoamerickém registru otrav (NAMA 2018–2020) jsou po požití zaznamenány potíže: dobře tepelně upravte, poprvé snězte jen málo a nekombinujte s alkoholem.",
"ko": "북미 중독 등록부(NAMA 2018–2020)에 이 종을 먹은 뒤의 이상 증상이 기록되어 있습니다. 충분히 익히고, 처음에는 조금만 먹으며, 술과 함께 먹지 마세요.",
"nl": "In het Noord-Amerikaanse vergiftigingsregister (NAMA 2018–2020) zijn klachten na het eten gemeld: goed verhitten, de eerste keer weinig eten en niet met alcohol combineren.",
"sv": "I det nordamerikanska förgiftningsregistret (NAMA 2018–2020) finns besvär efter förtäring rapporterade: tillaga väl, ät lite första gången och undvik alkohol.",
"fi": "Pohjois-Amerikan myrkytysrekisterissä (NAMA 2018–2020) on ilmoitettu oireita syömisen jälkeen: kypsennä hyvin, syö ensimmäisellä kerralla vain vähän äläkä nauti alkoholin kanssa.",
"hu": "Az észak-amerikai mérgezési nyilvántartásban (NAMA 2018–2020) fogyasztás utáni panaszokat rögzítettek: alaposan főzze meg, első alkalommal keveset egyen, alkohollal ne fogyassza.",
"ro": "Registrul nord-american al intoxicațiilor (NAMA 2018–2020) consemnează neplăceri după consum: gătiți bine, mâncați puțin prima dată și evitați alcoolul.",
"bg": "В северноамериканския регистър на отравянията (NAMA 2018–2020) има оплаквания след консумация: гответе добре, първия път яжте малко и избягвайте алкохол.",
"el": "Στο βορειοαμερικανικό μητρώο δηλητηριάσεων (NAMA 2018–2020) έχουν καταγραφεί ενοχλήσεις μετά την κατανάλωση: μαγειρέψτε καλά, φάτε λίγο την πρώτη φορά και αποφύγετε το αλκοόλ.",
"az": "Şimali Amerika zəhərlənmə reyestrində (NAMA 2018–2020) bu növü yedikdən sonra şikayətlər qeydə alınıb: yaxşı bişirin, ilk dəfə az yeyin, spirtli içki ilə birlikdə yeməyin.",
"ka": "ჩრდილოეთ ამერიკის მოწამვლების რეესტრში (NAMA 2018–2020) ამ სახეობის ჭამის შემდეგ ჩივილებია აღრიცხული: კარგად მოხარშეთ, პირველად ცოტა მიირთვით და ალკოჰოლთან ერთად ნუ მიიღებთ."}
IS = {"pholiota_squarrosa": (ZEHIR, True), "clitocybe_nebularis": (ZEHIR, True),
      "tricholoma_populinum": (UYARI, False), "gyroporus_castaneus": (UYARI, False), "hypomyces_lactifluorum": (UYARI, False)}


def duz(p, f):
    raw = open(p, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    L = raw.split(nl)
    h = L[0].split("\t")
    n = 0
    for k, l in enumerate(L):
        c = l.split("\t")
        if c[0] in IS:
            c += [""] * (len(h) - len(c))
            f(h, c)
            L[k] = "\t".join(c)
            n += 1
    assert n == len(IS), (p, n)
    open(p, "w", encoding="utf-8", newline="").write(nl.join(L))


def ekle(lang):
    def f(h, c):
        metin, zehir = IS[c[0]]
        i = h.index("note")
        if metin[lang] not in c[i]:
            c[i] = (c[i].rstrip() + " " + metin[lang]).strip()
        if lang == "tr" and zehir:
            c[h.index("edibility")] = "POISONOUS"
    return f


duz(f"{A}/species.tsv", ekle("tr"))
for lang in ZEHIR:
    if lang != "tr":
        duz(f"{A}/i18n/{lang}/species.tsv", ekle(lang))
p = f"{A}/details.tsv"
raw = open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
L = raw.rstrip("\r\n").split(nl)
sp = {l.split("\t")[0]: l.split("\t") for l in open(f"{A}/species.tsv", encoding="utf-8")}
for sid, (_, zehir) in IS.items():
    if zehir and not any(x.startswith(sid + "\t") for x in L):
        L.append("\t".join([sid, sp[sid][4], "", "", "", "", "GI"]))
open(p, "w", encoding="utf-8", newline="").write(nl.join(L) + nl)
print("tamam")
