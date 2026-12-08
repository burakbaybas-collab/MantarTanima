"""E-11 küresel genişleme kayıtları, 1. parti (aday listesi 1–92). Temkinli: emin olunmayan yenebilirlik = yenmez.
Tanım metinleri e11_sozluk kodlarından 10 dilde kurulur (e11_kayit.yap)."""
from e11_kayit import yap, MOR_NOT, GYRO_NOT, OMPH_NOT, YENIR_NOT, BOCEK_NOT
from yeni_kayit_1 import GI_NOT, AMANITA_NOT, CORT_NOT, PANTER_NOT
from yeni_kayit_2 import CANTH_NOT
from yeni_kayit_3 import ENT_NOT, PSI_NOT, HEL_NOT
from yeni_kayit_4 import LECC_NOT
from yeni_kayit_6 import SUIL_NOT

T = []
KNA, BKA, DKA = "kn_amerika", "bati_kn_amerika", "dogu_kn_amerika"
AU, NZ, AS, TR, GA, OA = "avustralya", "yeni_zelanda", "asya", "tropik", "guney_amerika", "orta_amerika"


def ekle_hepsi():
    def y(*a, **kw):
        yap(T, *a, **kw)
    y("Neogyromitra caroliniana", "P", "beyin", ["kizilkahve", "turuncu"], ["kivrim", "beyazsap", "iri"], ["yaprak", DKA], "I", "keseli",
      "Gyromitra esculenta; Morchella americana", "GIROMITRIN", GYRO_NOT)
    y("Fomitopsis mounceae", "I", "raf", ["kizilkahve", "turuncu", "krem"], ["parlak", "bantli", "sert"], ["odun_igne", KNA], "YB", "beyaz",
      "Fomitopsis pinicola")
    y("Desarmillaria caespitosa", "C", "lamel", ["bej", "sarikahve"], ["kume", "lamelinen"], ["odun_yaprak", KNA], "YS", "beyaz",
      "Desarmillaria tabescens; Galerina marginata", n=YENIR_NOT)
    y("Trametes sanguinea", "I", "raf", ["turuncu", "kirmizi"], ["sert", "gozenek"], ["odun", TR], "YB", "beyaz", "Trametes coccinea")
    y("Omphalotus olivascens", "P", "lamel", ["turuncu", "zeytin"], ["kume", "lamelinen", "isik"], ["mese", "odun_yaprak", BKA], "SK", "krem",
      "Cantharellus californicus", "GI", OMPH_NOT)
    y("Tremella fuciformis", "C", "jel", ["beyaz"], ["jelatin", "odunda"], ["odun_yaprak", TR, AS], "YG", "beyaz", "Exidia", n=YENIR_NOT)
    y("Bondarzewia berkeleyi", "C", "raf", ["krem", "bej"], ["iri", "kume", "gozenek"], ["mese", DKA], "YS", "beyaz",
      "Meripilus sumstinei; Grifola frondosa", n=YENIR_NOT)
    y("Fuscoporia gilva", "I", "raf", ["sarikahve", "kahve"], ["sert", "odunda"], ["odun_yaprak", KNA, TR], "YB", "beyaz")
    y("Stropharia ambigua", "I", "lamel", ["sari", "krem"], ["halka", "yapiskan"], ["igne", BKA], "S", "morkahve", "Stropharia hornemannii")
    y("Omphalotus nidiformis", "P", "lamel", ["krem", "kahve"], ["isik", "kume", "lamelinen"], ["odun", "okaliptus", AU], "S", "beyaz",
      "Pleurotus", "GI", OMPH_NOT)
    y("Morchella americana", "C", "kuzu", ["krem", "sari"], ["petek"], ["yaprak", KNA], "I", "krem", "Morchella esculenta; Gyromitra", n=MOR_NOT)
    y("Pleurotus levis", "C", "lamel", ["krem", "bej"], ["kaba", "lamelinen"], ["odun_yaprak", KNA], "YS", "beyaz", "Pleurotus ostreatus",
      n=YENIR_NOT)
    y("Psilocybe subaeruginosa", "P", "lamel", ["kahve", "bej"], ["mavilesir", "kucuk"], ["odun", AU, NZ], "S", "morkahve", "Galerina",
      "PSIKOAKTIF", PSI_NOT)
    y("Favolus brasiliensis", "I", "saplipolipor", ["krem", "beyaz"], ["gozenek", "sapsiz"], ["tropik_odun", GA, OA], "YG", "beyaz")
    y("Cortinarius iodes", "P", "lamel", ["mor", "leylak"], ["yapiskan"], ["yaprak", DKA], "YS", "pas", "Cortinarius iodeoides",
      "CORTINARIUS_SUPHE", CORT_NOT)
    y("Annulohypoxylon thouarsianum", "I", "kara", ["siyah"], ["sert", "odunda"], ["odun_yaprak", KNA], "YB", "siyah")
    y("Calostoma cinnabarinum", "I", "saplipuf", ["kirmizi", "turuncu"], ["jelatin"], ["yaprak", DKA, OA], "YS", "toz")
    y("Ganoderma oregonense", "I", "raf", ["kizilkahve"], ["parlak", "iri"], ["odun_igne", BKA], "YB", "kahve", "Ganoderma tsugae")
    y("Exsudoporus frostii", "C", "bolet", ["kirmizi"], ["kirmizigoz", "mavilesir", "ag"], ["mese", DKA], "YS", "zeytin",
      "Rubroboletus; Suillellus", n=YENIR_NOT)
    y("Laccaria amethysteo-occidentalis", "C", "lamel", ["mor"], ["kucuk"], ["igne", BKA], "S", "beyaz", "Laccaria amethystina", n=YENIR_NOT)
    y("Cantharellus formosus", "C", "huni", ["turuncu", "sari"], ["damar"], ["igne", BKA], "SK", "krem",
      "Hygrophoropsis aurantiaca; Omphalotus olivascens", n=CANTH_NOT)
    y("Laetiporus conifericola", "C", "raf", ["turuncu", "sari"], ["kume", "odunda"], ["odun_igne", BKA], "YS", "beyaz", "Laetiporus sulphureus",
      n=YENIR_NOT)
    y("Trametes lactinea", "I", "raf", ["beyaz", "krem"], ["sert"], ["odun", TR, AS], "YB", "beyaz")
    y("Psilocybe cubensis", "P", "lamel", ["altin", "kahve"], ["halka", "mavilesir"], ["gubre", TR], "YG", "morkahve", "Panaeolus",
      "PSIKOAKTIF", PSI_NOT)
    y("Retiboletus ornatipes", "I", "bolet", ["sari", "gri"], ["ag", "sarisap", "aci"], ["mese", DKA], "YS", "zeytin")
    y("Leucocoprinus fragilissimus", "P", "lamel", ["sari"], ["kucuk", "cizgili"], ["yaprak_cop", TR, DKA], "YS", "beyaz", "Leucocoprinus birnbaumii",
      "GI", GI_NOT)
    y("Biscogniauxia atropunctata", "I", "kara", ["gri", "siyah"], ["sert", "odunda"], ["mese", KNA], "YB", "siyah")
    y("Cookeina tricholoma", "I", "kadeh", ["kirmizi", "turuncu"], ["kaba"], ["tropik_odun", OA, AS], "YG", "keseli")
    y("Lysurus mokusin", "I", "kafes", ["kirmizi", "pembe"], ["kotukoku"], ["park", AS, KNA], "YS", "yok")
    y("Lichenomphalia chromacea", "I", "liken", ["sari"], ["kucuk"], ["toprak", AU, NZ], "SK", "beyaz")
    y("Ileodictyon cibarium", "I", "kafes", ["beyaz"], ["kafes", "kotukoku"], ["park", NZ, AU], "YB", "yok", "Clathrus ruber")
    y("Laetiporus portentosus", "I", "raf", ["beyaz", "krem"], ["sert"], ["okaliptus", AU], "SK", "beyaz")
    y("Helvella dryophila", "P", "semer", ["siyah", "gri"], [], ["mese", BKA], "SK", "keseli", "Helvella lacunosa; Helvella vespertina",
      "CIG_ZEHIRLI", HEL_NOT)
    y("Boletinellus merulioides", "C", "bolet", ["sarikahve"], ["mavilesir", "sapsiz"], ["yaprak", DKA], "YS", "zeytin", n=YENIR_NOT)
    y("Cyptotrama asprata", "I", "lamel", ["turuncu", "altin"], ["pul", "kucuk"], ["tropik_odun", "odun_yaprak"], "YS", "beyaz")
    y("Amanita pantherinoides", "P", "lamel", ["kahve", "sarikahve"], ["pul", "halka", "volva"], ["igne", BKA], "IS", "beyaz", "Amanita pantherina",
      "PANTERIN", PANTER_NOT)
    y("Gymnopilus ventricosus", "I", "lamel", ["turuncu", "sarikahve"], ["iri", "kume", "halka", "aci"], ["odun_igne", BKA], "S", "pas",
      "Gymnopilus junonius")
    y("Cordyceps sinclairii", "I", "bocek", ["beyaz"], ["bocek"], ["toprak", NZ, AS], "YS", "beyaz", n=BOCEK_NOT)
    y("Oudemansiella furfuracea", "C", "lamel", ["kahve", "gri"], ["kadife"], ["odun_yaprak", DKA], "YS", "beyaz", "Hymenopellis radicata",
      n=YENIR_NOT)
    y("Cyclocybe parasitica", "I", "lamel", ["kahve", "bej"], ["halka", "kume"], ["canli_agac", NZ], "IS", "kahve")
    y("Humidicutis marginata", "I", "lamel", ["turuncu", "sari"], ["kucuk"], ["yosun", DKA], "YS", "beyaz")
    y("Ganoderma brownii", "I", "raf", ["kahve", "beyaz"], ["sert", "bantli"], ["odun_yaprak", BKA], "YB", "kahve", "Ganoderma applanatum")
    y("Cortinarius rotundisporus", "P", "lamel", ["mor", "leylak"], ["yapiskan"], ["okaliptus", AU], "SK", "pas", "",
      "CORTINARIUS_SUPHE", CORT_NOT)
    y("Lactifluus hygrophoroides", "C", "lamel", ["turuncu", "kizilkahve"], ["sut", "kadife"], ["mese", DKA], "YS", "beyaz",
      "Lactifluus volemus", n=YENIR_NOT)
    y("Lactarius rubidus", "C", "lamel", ["kizilkahve", "turuncu"], ["sut", "koku"], ["igne", "mese", BKA], "SK", "krem",
      "Lactarius rufus; Galerina", n=YENIR_NOT)
    y("Psilocybe ovoideocystidiata", "P", "lamel", ["kahve"], ["mavilesir", "halka"], ["odun", DKA], "IS", "morkahve", "Galerina",
      "PSIKOAKTIF", PSI_NOT)
    y("Nidula niveotomentosa", "I", "yuva", ["beyaz"], ["yumurta", "kucuk"], ["odun", BKA], "SK", "yok")
    y("Hygrocybe singeri", "I", "lamel", ["kirmizi", "turuncu"], ["yapiskan", "kucuk"], ["yosun", "igne", BKA], "SK", "beyaz")
    y("Neolentinus ponderosus", "I", "lamel", ["krem", "kahve"], ["iri", "sert"], ["odun_igne", BKA], "IY", "beyaz")
    y("Entoloma hochstetteri", "P", "lamel", ["mavi"], ["kucuk"], ["toprak", NZ], "SK", "pembe", "", "GI", ENT_NOT)
    y("Leratiomyces erythrocephalus", "I", "lamel", ["kirmizi"], ["kucuk"], ["odun", NZ, AU], "SK", "morkahve")
    y("Scytinotus longinquus", "I", "lamel", ["beyaz", "krem"], ["sapsiz", "kucuk"], ["odun", NZ, AU], "SK", "beyaz")
    y("Sparassis radicata", "C", "mercan", ["krem", "bej"], ["iri"], ["igne", BKA], "S", "beyaz", "Sparassis crispa", n=YENIR_NOT)
    y("Phallus indusiatus", "C", "kokarca", ["beyaz"], ["etek", "kotukoku"], [TR, AS, GA], "YG", "yok",
      n=YENIR_NOT)
    y("Morchella punctipes", "C", "kuzu", ["kahve", "krem"], ["petek"], ["yaprak", DKA], "I", "krem", "Morchella semilibera", n=MOR_NOT)
    y("Tylopilus rubrobrunneus", "I", "bolet", ["kizilkahve", "mor"], ["aci"], ["yaprak", DKA], "YS", "pembe", "Tylopilus felleus")
    y("Harrya chromipes", "C", "bolet", ["pembe", "kahve"], ["sarisap"], ["karisik", KNA, AS], "YS", "kahve", n=YENIR_NOT)
    y("Tylopilus plumbeoviolaceus", "I", "bolet", ["mor", "kahve"], ["aci"], ["yaprak", DKA], "YS", "pembe", "Tylopilus felleus")
    y("Lactarius eucalypti", "I", "lamel", ["kizilkahve", "turuncu"], ["sut", "kucuk"], ["okaliptus", AU], "S", "krem")
    y("Armillaria novae-zelandiae", "C", "lamel", ["sarikahve", "bej"], ["halka", "kume"], ["odun", NZ, AU], "SK", "beyaz", "Galerina",
      n=YENIR_NOT)
    y("Baorangia bicolor", "C", "bolet", ["kirmizi", "sari"], ["mavilesir"], ["mese", DKA], "YS", "zeytin", "Boletus sensibilis", n=YENIR_NOT)
    y("Calostoma lutescens", "I", "saplipuf", ["sari"], ["jelatin"], ["yaprak", DKA], "YS", "toz")
    y("Pleurotus populinus", "C", "lamel", ["beyaz", "krem"], ["lamelinen", "odunda"], ["odun_yaprak", KNA], "IS", "beyaz", "Pleurotus pulmonarius",
      n=YENIR_NOT)
    y("Nidula candida", "I", "yuva", ["krem", "kahve"], ["yumurta", "kucuk"], ["odun", BKA], "SK", "yok")
    y("Favolaschia manipularis", "I", "lamel", ["beyaz"], ["gozenek", "kucuk", "isik"], ["tropik_odun", AS, AU], "YG", "beyaz")
    y("Punctularia atropurpurascens", "I", "kabuk", ["mor", "kahve"], ["odunda"], ["odun_yaprak", KNA], "YB", "beyaz")
    y("Xylaria flabelliformis", "I", "kara", ["siyah", "beyaz"], ["odunda"], ["tropik_odun", TR], "YG", "siyah")
    y("Cantharellus lateritius", "C", "huni", ["turuncu"], ["damar"], ["mese", DKA], "Y", "pembe", "Omphalotus illudens", n=CANTH_NOT)
    y("Tetrapyrgos nigripes", "I", "lamel", ["beyaz"], ["kucuk"], ["yaprak_cop", DKA, TR], "YS", "beyaz")
    y("Auricularia americana", "C", "kulak", ["kahve"], ["jelatin", "odunda"], ["odun_igne", KNA], "IS", "beyaz", "Auricularia auricula-judae",
      n=YENIR_NOT)
    y("Cantharellus minor", "C", "huni", ["sari", "turuncu"], ["damar", "kucuk"], ["yaprak", DKA], "Y", "krem", n=CANTH_NOT)
    y("Microglossum rufum", "I", "mercan", ["turuncu", "sari"], ["kucuk"], ["odun", "yosun", DKA], "YS", "keseli")
    y("Leccinum insigne", "C", "bolet", ["turuncu", "kizilkahve"], ["pullusap"], ["hus", "karisik", KNA], "YS", "kahve",
      "Leccinum aurantiacum", n=LECC_NOT)
    y("Nigroporus vinosus", "I", "raf", ["mor", "kahve"], ["sert"], ["odun", TR, DKA], "YB", "beyaz")
    y("Tricholoma murrillianum", "C", "lamel", ["beyaz", "kahve"], ["halka", "koku", "iri"], ["igne", BKA], "S", "beyaz",
      "Amanita smithiana; Catathelasma ventricosum", n=YENIR_NOT)
    y("Mycena cystidiosa", "I", "lamel", ["kahve", "gri"], ["kucuk"], ["yaprak_cop", AU], "SK", "beyaz")
    y("Lysurus sphaerocephalus", "I", "kokarca", ["sari", "turuncu"], ["kotukoku"], ["park", GA, KNA], "YS", "yok")
    y("Clavulinopsis aurantiocinnabarina", "I", "mercan", ["turuncu"], ["kucuk"], ["cayir", "yaprak_cop"], "SK", "beyaz")
    y("Phallus multicolor", "I", "kokarca", ["sari", "turuncu"], ["etek", "kotukoku"], [TR, AU], "YG", "yok")
    y("Phaeohelotium baileyanum", "I", "kucukkadeh", ["sari"], ["kucuk"], ["odun", AU, NZ], "SK", "keseli")
    y("Amanita aprica", "P", "lamel", ["sari", "turuncu"], ["pul", "halka", "volva"], ["igne", BKA], "IY", "beyaz", "Amanita muscaria",
      "PANTERIN", PANTER_NOT)
    y("Omphalotus subilludens", "P", "lamel", ["turuncu"], ["kume", "lamelinen", "isik"], ["odun_yaprak", DKA, OA], "SK", "krem",
      "Cantharellus", "GI", OMPH_NOT)
    y("Morchella snyderi", "C", "kuzu", ["gri", "krem"], ["petek"], ["igne", BKA], "I", "krem", n=MOR_NOT)
    y("Boletus rubriceps", "C", "bolet", ["kizilkahve"], ["iri", "ag"], ["igne", BKA], "YS", "zeytin", "Boletus edulis", n=YENIR_NOT)
    y("Cantharellus flavolateritius", "C", "huni", ["sari", "turuncu"], ["damar"], ["mese", DKA], "Y", "krem", n=CANTH_NOT)
    y("Hemileccinum subglabripes", "C", "bolet", ["kahve", "sari"], ["sarisap"], ["yaprak", DKA], "YS", "zeytin", n=YENIR_NOT)
    y("Heimiomyces tenuipes", "I", "lamel", ["sari", "turuncu"], ["kucuk"], ["odun", AU, NZ], "SK", "beyaz")
    y("Xerocomellus dryophilus", "C", "bolet", ["kirmizi", "kahve"], ["mavilesir"], ["mese", BKA], "SK", "zeytin", "Xerocomellus chrysenteron",
      n=YENIR_NOT)
    y("Suillus weaverae", "C", "bolet", ["sari", "kahve"], ["yapiskan"], ["cam", DKA], "S", "kahve", "Suillus granulatus", n=SUIL_NOT)
    y("Hypholoma brunneum", "P", "lamel", ["kahve", "turuncu"], ["kume"], ["odun", AU, NZ], "SK", "morkahve", "Hypholoma fasciculare",
      "GI", GI_NOT)
    y("Russula rhodocephala", "I", "lamel", ["kirmizi"], ["yakici"], ["okaliptus", AU], "SK", "krem")
    y("Amanita lavendula", "P", "lamel", ["leylak", "sari"], ["pul", "halka", "sogan"], ["karisik", DKA], "YS", "beyaz", "Amanita citrina",
      "GI", AMANITA_NOT)
