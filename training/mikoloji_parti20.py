"""Mikolojik kartlar, 20. parti: ayrıntılı kartı yazılmamış kalan türler için KALIP kartlar (durum: 'kalip').
Biçim (lamelli, bolet, raf, kabuk, jelatinimsi, mercan, keseli kadeh, kara keseli, puf, kokarca, miksomiset...) cinsten belirlenir;
tür tablosundaki tanım, yer, mevsim, spor izi ve not alanlarıyla birleştirilir. Yazar adları training/yazarlar.tsv'den (GBIF).
Türe özgü ölçüler kaynak geldikçe ayrıntılı partilerde eklenir."""
import csv
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "app/src/main/assets")


def S(s):
    return set(s.split())


BICIM = {
    "yanlamel": S("crepidotus panellus hohenbuehelia phyllotopsis resupinatus schizophyllum tapinella lentinellus panus pleurotus pleurocybella "
                  "ossicaulis tectella simocybe cruentomycena lentinus neolentinus anthracophyllum"),
    "bolet": S("aureoboletus austroboletus boletellus buchwaldoboletus caloboletus chalciporus hemileccinum leccinellum leccinum phlebopus "
               "porphyrellus pseudoboletus pulveroboletus retiboletus sutorius tylopilus xerocomellus xerocomus boletus suillus gyroporus "
               "rubroboletus suillellus imleria"),
    "saplipolipor": S("albatrellus coltricia polyporus picipes cerioporus neofavolus microporus boletopsis laeticutis onnia "
                      "abortiporus favolus lentinus"),
    "raf": S("adustoporia amylocystis antrodia antrodiella aurantiporus bjerkandera calcipostia cerrena cinereomyces climacocystis coriolopsis "
             "cryptoporus cyanosporus daedalea daedaleopsis diplomitoporus earliella flavodon fomes fomitiporia fomitopsis fulvifomes fuscoporia "
             "fuscopostia ganoderma gloeophyllum heterobasidion hexagonia inocutis inonotus irpex irpiciporus ischnoderma lenzites leptoporus "
             "mensularia neoantrodia oxyporus perenniporia phellinidium phellinopsis phellinus phellopilus physisporinus podofomes porodaedalea "
             "postia pseudoinonotus pycnoporellus rhodonia rigidoporus resiniporus sanguinoderma skeletocutis spongiporus szczepkamyces trametes "
             "trametopsis trichaptum truncospora tyromyces vanderbylia vitreoporus xanthoporia osteina poriella porodisculus laetiporus "
             "phylloporia fistulina hapalopilus piptoporus"),
    "kabuk": S("aleurodiscus asterodon basidioradulum botryobasidium brevicellicium byssocorticium byssomerulius chondrostereum coniophora "
               "corticium cylindrobasidium dacryobolus dendrothele dentocorticium etheirodon gloiothele hydnophlebia hymenochaete hyphoderma "
               "laxitextum leucogyrophana lyomyces meruliopsis peniophora phanerochaete phlebia phlebiodontia phlebiopsis plicatura plicaturopsis "
               "porostereum radulomyces resinicium rhizochaete schizopora scytinostroma serpula sidera stereum terana vuilleminia xenasmatella "
               "xylobolus xylodon hydnoporia cytidia porotheleum pseudomerulius"),
    "dikenli": S("gloiodon sarcodontia steccherinum mycorrhaphium climacodon auriscalpium mucronella phellodon hydnellum sarcodon"),
    "jel": S("tremella exidia dacrymyces calocera guepiniopsis naematelia phaeotremella ditiola femsjonia dacryopinax exidiopsis myxarium "
             "sebacina ascotremella ascocoryne bulgaria neobulgaria tulasnella"),
    "mercan": S("clavaria clavulinopsis ramaria ramariopsis alloclavaria clavariadelphus clavulina macrotyphula typhula pterula multiclavula "
                "artomyces phaeoclavulina tremellodendropsis"),
    "dil": S("geoglossum trichoglossum glutinoglossum sabuloglossum microglossum leotia spathularia spathulariopsis mitrula vibrissea heyderia holwaya"),
    "kadeh": S("aleuria peziza otidea scutellinia cheilymenia geopora geopyxis geoscypha humaria tarzetta sarcoscypha sarcosoma plectania "
               "pseudoplectania urnula microstoma galiella pithya melastiza paragalactinia pachyella pyronema rhizina caloscypha "
               "ascobolus anthracobia byssonectria neottiella pseudombrophila phylloscypha cookeina legaliana"),
    "semer": S("helvella dissingia"),
    "yuksuk": S("verpa"),
    "kucukkadeh": S("arachnopeziza calycina chlorociboria ciboria cyathicula dumontinia encoelia eriopezia hymenoscyphus lachnum mollisia "
                    "neodasyscypha polydesmia rutstroemia sclerencoelia roseodiscus capitotricha mniaecia orbilia durella angelina diplocarpa "
                    "tatraea cudoniella lachnella"),
    "sifel": S("calyptella chromocyphella henningsomyces merismodes cellulariella"),
    "kara": S("annulohypoxylon biscogniauxia camarops camillea daldinia diatrype diatrypella eutypa eutypella hypoxylon jackrogersella "
              "kretzschmaria nemania rosellinia xylaria poronia peroneutypa whalleya calosphaeria bertia lasiosphaeria helminthosphaeria "
              "melogramma endothia nectria neonectria dialonectria cosmospora hydropisphaera hypocreopsis nectriopsis fusicolla "
              "nodulisporium bactridium dendrostilbella"),
    "mantarust": S("hypomyces mycogone sporophagomyces asterophora"),
    "bocek": S("cordyceps ophiocordyceps tolypocladium polycephalomyces"),
    "puf": S("bovista lycoperdon mycenastrum calvatia bovistella apioperdon"),
    "yumru": S("elaphomyces rhizopogon hydnangium"),
    "sertpuf": S("pisolithus scleroderma"),
    "yildiz": S("astraeus geastrum myriostoma"),
    "saplipuf": S("battarrea phellorinia tulostoma calostoma"),
    "sekotioid": S("podaxis montagnea"),
    "kokarca": S("phallus mutinus satyrus"),
    "rozet": S("thelephora podoscypha cymatoderma cotylidia"),
    "iplik": S("anthina"),
    "kafes": S("clathrus colus aseroe pseudocolus ileodictyon"),
    "yuva": S("crucibulum cyathus nidularia sphaerobolus"),
    "mikso": S("arcyria badhamia brefeldia ceratiomyxa comatricha craterium dictydiaethalium didymium fuligo hemitrichia leocarpus lycogala "
               "metatrichia physarum reticularia stemonitis stemonitopsis trichia tubifera"),
    "liken": S("cora lichenomphalia"),
}
# E-11 küresel türleriyle gelen cinsler (2026-12): lamelli olmayanlar doğru biçime bağlandı
for _b, _g in {
    "kadeh": "adelphella aleurina chorioactis donadinia phillipsia sowerbyella wynnea",
    "saplipolipor": "albatrellopsis bondarzewia flabellophora jahnoporus neoalbatrellus phaeolus",
    "jel": "auricularia heterotextus",
    "bolet": "baorangia boletinellus cyanoboletus exsudoporus fistulinella harrya paragyrodon pulchroboletus xanthoconium",
    "puf": "calbovista",
    "kabuk": "ceriporia fibroporia peniophorella punctularia",
    "kucukkadeh": "chlorencoelia chlorosplenium dicephalospora hymenotorrendiella lachnellula phaeohelotium",
    "mercan": "clavicorona",
    "sekotioid": "clavogaster gastroboletus",
    "dikenli": "donkia echinodontium",
    "kokarca": "itajahya staheliomyces",
    "kafes": "laternea lysurus",
    "raf": "loweomyces nigroporus phaeotrametes pyrofomes ryvardenia",
    "yuva": "nidula",
    "yumru": "paurocotylis rossbeevera truncocolumella",
    "mantarust": "syzygospora",
    "yanlamel": "conchomyces scytinotus",
    "kantarel": "cantharellus turbinellus",
    "sarkit": "hericium",
    "saplidiken": "hydnum",
    "kuzugobegi": "morchella",
    "beyin": "gyromitra neogyromitra",
    "karnabahar": "sparassis",
    # Biçimi kalıba sığmayan ya da emin olunamayan cinsler: biçim cümlesi yazılmaz
    "belirsiz": "berkcurtia chromelosporiopsis cyttaria entonaema favolaschia gloeosoma helvellosebacina physalacria podoserpula "
                "propolis rimbachia sphaerosporium campanella",
}.items():
    BICIM.setdefault(_b, set()).update(_g.split())
# Lamelli cinslerin açılmayan (sekotioid) türleri
TUR_BICIM = {"pholiota_nubigena": "sekotioid", "thaxterogaster_magellanicus": "belirsiz", "psilocybe_weraroa": "sekotioid", "leratiomyces_erythrocephalus": "sekotioid", "agaricus_deserticola": "sekotioid"}

# biçim: (genel önek, lamel/spor yüzeyi, sap, et)
KALIP = {
    "kantarel": ("Huni ya da trompet biçimli, alt yüzü kıvrımlı mantar.", "Sapa inen kıvrımlar ya da damarlar (gerçek lamel değil).", "Merkezi sap.", ""),
    "sarkit": ("Odunda büyüyen, sarkan dikenlerden oluşan mantar.", "Spor tabakası sarkan dikenlerin yüzeyinde.", "Yok ya da kısa.", "Yumuşak, etli."),
    "saplidiken": ("Şapkalı, alt yüzü dikenli mantar.", "Dikenli spor yüzeyi.", "Merkezi ya da hafif yanal sap.", "Etli, kırılgan."),
    "kuzugobegi": ("Bal peteği gibi gözlü başlıklı keseli mantar.", "Spor tabakası gözlerin iç yüzünde.", "İçi boş sap.", "İnce, kırılgan."),
    "beyin": ("Beyin ya da eyer biçimli kıvrımlı başlıklı keseli mantar.", "Spor tabakası başlığın dış yüzünde.", "Saplı.", "İnce, kırılgan."),
    "karnabahar": ("Karnabahar ya da marul gibi kıvrımlı loblardan oluşan mantar.", "Spor tabakası lobların yüzeyinde.", "Kısa, köksü taban.", "Esnek, kırılgan."),
    "belirsiz": ("", "", "", ""),
    "lamel": ("Şapkalı, lamelli mantar.", "Lamelli.", "Merkezi sap.", ""),
    "yanlamel": ("Odunda yan ya da sapsız tutunan lamelli mantar.", "Lamelli.", "Yok ya da kısa, yanal.", ""),
    "bolet": ("Şapkalı, etli bolet.", "Gözenekli (borucuklu) spor tabakası.", "Etli, merkezi sap.", ""),
    "saplipolipor": ("Saplı gözenekli mantar ya da rozet.", "Gözenekli ya da sapa inen damarlı alt yüz.", "Merkezi ya da yanal sap.", "Lifli, sert."),
    "raf": ("Odunda raf, konsol ya da yayılan gözenekli mantar.", "Alt yüz gözenekli.", "Yok ya da kısa.", "Sert, mantarımsı ya da odunsu."),
    "kabuk": ("Odun yüzeyine yayılan kabuk mantarı; kenarı bazen kalkık raf oluşturur.", "Düz, buruşuk, dişli ya da gözenekli spor yüzeyi.", "Yok.",
              "İnce, deri ya da zar gibi."),
    "dikenli": ("Alt yüzü dikenli mantar.", "Dikenli spor yüzeyi.", "Kısa ya da yok.", "Lifli, sert."),
    "jel": ("Jelatinimsi mantar.", "Spor tabakası dış yüzeyde.", "Yok ya da kısa.", "Jelatinimsi, kuruyunca sertleşir, ıslanınca yeniden şişer."),
    "mercan": ("Mercan, topuz ya da iplik biçimli mantar.", "Spor tabakası dal ya da topuz yüzeyinde.", "Kısa ortak taban.", "Kırılgan ya da lastiksi."),
    "dil": ("Topraktan çıkan dil, topuz ya da başlıklı keseli mantar.", "Spor tabakası başlık yüzeyinde.", "Saplı.", ""),
    "kadeh": ("Kadeh, kase ya da disk biçimli keseli mantar.", "Spor tabakası kasenin iç yüzünde.", "Yok ya da kısa.", "İnce, kırılgan."),
    "semer": ("Eyer biçimli başlıklı keseli mantar.", "Spor tabakası başlığın üst yüzünde.", "Oluklu ya da düz sap.", "İnce, kırılgan."),
    "yuksuk": ("Yüksük gibi başlıklı, başlığı sapın tepesinde serbest duran keseli mantar.", "Spor tabakası başlık yüzeyinde.", "İçi pamuksu ya da boş sap.", ""),
    "kucukkadeh": ("Küçük disk ya da kadeh biçimli keseli mantar (çoğu birkaç mm).", "Spor tabakası diskin üst yüzünde.", "Yok ya da çok kısa.", ""),
    "sifel": ("Çok küçük kadeh ya da tüp biçimli bazidiyomiset.", "Spor tabakası içte, düz.", "Yok.", ""),
    "kara": ("Odun ya da kabuk üzerinde sert, çoğu koyu renkli keseli mantar (çıkıntı, kabuk ya da topuz).", "Spor keseleri gömülü peritesyumlarda.", "Yok ya da topuz sapı.",
             "Sert, kömürleşmiş görünümlü olabilir."),
    "mantarust": ("Başka mantarların üzerinde gelişen parazit mantar.", "Konak yüzeyini kaplayan spor tabakası.", "Yok.", ""),
    "bocek": ("Böcek larvası ya da başka mantarlardan çıkan saplı topuz.", "Spor keseleri topuzda.", "Saplı.", ""),
    "puf": ("Puf mantarı; içte toz hâlinde spor kütlesi.", "Yok; sporlar içte.", "Yok ya da kısır taban.", "Gençken beyaz ve sıkı, olgunlukta toz."),
    "yumru": ("Toprak altında ya da yarı gömülü yumru biçimli mantar.", "Yok; sporlar iç dokuda.", "Yok.", ""),
    "sertpuf": ("Sert kabuklu puf benzeri mantar.", "Yok; sporlar içte.", "Yok ya da kök gibi taban.", "İç kısım koyulaşır."),
    "yildiz": ("Toprak yıldızı; dış kabuk yıldız gibi açılır.", "Yok; sporlar spor topunun içinde.", "Yok.", ""),
    "saplipuf": ("Saplı puf mantarı; spor topu sapın tepesinde.", "Yok; sporlar içte.", "Belirgin sap.", ""),
    "sekotioid": ("Açılmayan, yumru gibi kalan şapkalı mantar.", "Kıvrık spor odacıkları.", "Merkezi sap.", ""),
    "kokarca": ("Kokarca mantarı; yumurtadan çıkan, pis kokulu yapışkan spor kütleli.", "Yok; spor kütlesi başlıkta.", "Süngerimsi sap.", ""),
    "kafes": ("Kafes ya da kollu kokarca mantarı.", "Yok; spor kütlesi kolların iç yüzünde.", "Yok ya da kısa.", ""),
    "yuva": ("Kuş yuvası mantarı; içinde yumurta gibi tanecikler.", "Yok.", "Yok.", ""),
    "mikso": ("Cıvık mantar (miksomiset): gerçek mantar değildir; sürünen plazmodyum evresinden spor kesecikleri oluşur.", "Yok.", "Bazı türlerde ince sapçık.", ""),
    "liken": ("Likenle birlikte yaşayan küçük mantar.", "Lamelli ya da düz.", "Kısa.", ""),
    "rozet": ("Yelpaze, huni ya da rozet biçimli, deri gibi mantar.", "Spor yüzeyi alt tarafta, düz, buruşuk ya da siğilli.", "Kısa ya da yok.",
              "Lifli, deri gibi."),
    "iplik": ("Ölü yapraklar üzerinde ipliksi tutamlar oluşturan küçük mantar.", "Yok.", "Yok.", ""),
}
YENMEZ = {"kara": "Yenmez.", "kabuk": "Yenmez; ince ve serttir.", "raf": "Yenmez; sert ya da odunsudur.", "mikso": "Yenmez; gerçek mantar değildir.",
          "kucukkadeh": "Yenmez; çok küçüktür.", "sifel": "Yenmez; çok küçüktür.", "mantarust": "Yenmez.", "bocek": "Yenmez."}


def _bicimsiz(tanim, onek):
    """Kodlu tanımların (e11_sozluk) ilk cümlesi de biçimi söyler; kalıp öneki varken yinelenmesin."""
    if not onek:
        return tanim
    from e11_sozluk import BICIM as B11
    ilk, _, kalan = tanim.partition(". ")
    return kalan if ilk in {v[0] for v in B11.values()} else tanim


def bicim(sid):
    if sid in TUR_BICIM:
        return TUR_BICIM[sid]
    g = sid.split("_")[0]
    for b, s in BICIM.items():
        if g in s:
            return b
    return "lamel"


def ekle_eksik(K):
    """K'de kartı olmayan (gizli olmayan) bütün etiketler için kalıp kart ekler. mikoloji_data.main içinden çağrılır."""
    sp = {r["id"]: r for r in csv.DictReader(open(f"{A}/species.tsv", encoding="utf-8"), delimiter="\t")}
    labels = [l.strip() for l in open(f"{A}/labels.txt", encoding="utf-8") if l.strip()]
    # Aday modelin yeni türleri: model ana sürüme geçmeden kartları hazır olsun
    ek = os.path.join(ROOT, "training/kart_ek_turler.txt")
    if os.path.exists(ek):
        labels += [l.strip() for l in open(ek, encoding="utf-8") if l.strip() and l.strip() not in set(labels)]
    gizli = {l.strip() for l in open(f"{A}/gizli_turler.txt", encoding="utf-8") if l.strip()}
    yaz = {}
    p = os.path.join(ROOT, "training/yazarlar.tsv")
    if os.path.exists(p):
        yaz = {r["id"]: r["yazar"] for r in csv.DictReader(open(p, encoding="utf-8"), delimiter="\t")}
    from mikoloji_otomatik import yasam
    det = {r["id"]: r["syndrome"] for r in csv.DictReader(open(f"{A}/details.tsv", encoding="utf-8"), delimiter="\t")}
    sb = {r["key"]: r["title"] for r in csv.DictReader(open(f"{A}/syndromes.tsv", encoding="utf-8"), delimiter="\t")}
    n = 0
    for sid in labels:
        if sid in K or sid in gizli or sid not in sp:
            continue
        r = sp[sid]
        b = bicim(sid)
        genel, yuzey, sap, et = KALIP[b]
        g = sid.split("_")[0]
        ring = "Çoğu türde halka bulunur." if g in ("amanita", "limacellopsis", "stropharia", "protostropharia", "pholiota", "cystoderma",
                                                       "cystodermella", "agrocybe", "cyclocybe", "hemistropharia", "leratiomyces") and b == "lamel" else ""
        volva = "Sap tabanında volva (kese) bulunur." if g in ("amanita", "volvariella", "volvopluteus") else ""
        spor = r["spore_print"].strip()
        spores = "" if not spor or spor == "—" else (spor if spor.startswith("Spor") else "Spor izi: " + spor[0].lower() + spor[1:] + ".")
        not_ = r["note"].strip()
        if r["edibility"] == "INEDIBLE" and not not_:
            not_ = YENMEZ.get(b, "Yenmez sayılır.")
        K[sid] = {k: v for k, v in {
            "author": yaz.get(sid, ""), "genel": (genel + " " + _bicimsiz(r["description"].strip(), genel)).strip(), "cap": "", "gills": yuzey, "stem": sap,
            "ring": ring, "volva": volva, "flesh": et, "spores": spores, "lifestyle": yasam(sid, r["habitat"]),
            "hosts": r["habitat"].strip(), "phenology": r["season"].strip(), "toxins": sb.get(det.get(sid, ""), ""), "tox_note": not_,
            "_durum": "kalip"}.items() if v}
        n += 1
    return n
