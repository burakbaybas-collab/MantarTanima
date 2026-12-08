"""E-11 küresel genişleme kayıtları, 3. parti (aday listesi 185–276). Temkinli: emin olunmayan yenebilirlik = yenmez."""
from e11_kayit import yap, YENIR_NOT, KIRBOL_NOT
from yeni_kayit_1 import GI_NOT, AMANITA_NOT, CORT_NOT
from yeni_kayit_2 import PUF_NOT, CANTH_NOT
from yeni_kayit_3 import ENT_NOT, PSI_NOT, HEL_NOT
from yeni_kayit_4 import LECC_NOT
from yeni_kayit_6 import SUIL_NOT

T = []
KNA, BKA, DKA = "kn_amerika", "bati_kn_amerika", "dogu_kn_amerika"
AU, NZ, AS, TR, GA, OA = "avustralya", "yeni_zelanda", "asya", "tropik", "guney_amerika", "orta_amerika"


def ekle_hepsi():
    def y(*a, **kw):
        yap(T, *a, **kw)
    y("Pleurotus djamor", "C", "lamel", ["pembe"], ["lamelinen", "kume", "odunda"], ["tropik_odun", TR], "YG", "beyaz", "Pleurotus ostreatus",
      n=YENIR_NOT)
    y("Pisolithus arenarius", "I", "puf", ["kahve", "sari"], ["toz"], ["okaliptus", "kum", AU], "SK", "toz", "Scleroderma")
    y("Amanita magniverrucata", "P", "lamel", ["beyaz"], ["pul", "iri", "sogan"], ["mese", BKA], "IY", "beyaz", "", "GI", AMANITA_NOT)
    y("Mycena lazulina", "I", "lamel", ["mavi"], ["kucuk"], ["odun", AS], "YG", "beyaz")
    y("Trametes menziesii", "I", "raf", ["kahve", "krem"], ["bantli", "sert"], ["odun", AS, AU, TR], "YB", "beyaz")
    y("Aurantiporus pulcherrimus", "I", "raf", ["pembe", "turuncu"], ["gozenek"], ["odun", AU, NZ], "SK", "beyaz")
    y("Phillipsia domingensis", "I", "kadeh", ["kirmizi", "mor"], ["odunda"], ["tropik_odun", OA, GA], "YG", "keseli")
    y("Mycena clarkeana", "I", "lamel", ["gri", "kahve"], ["kucuk", "kume"], ["odun", AU], "SK", "beyaz")
    y("Lentinus flexipes", "I", "lamel", ["kahve", "krem"], ["kaba", "sert"], ["odun", AU], "SK", "beyaz")
    y("Loweomyces fractipes", "I", "saplipolipor", ["beyaz", "krem"], ["gozenek", "kucuk"], ["odun", DKA], "YS", "beyaz")
    y("Tricholoma dryophilum", "I", "lamel", ["kizilkahve"], [], ["mese", BKA], "SK", "beyaz")
    y("Phylloporus arenicola", "C", "lamel", ["kahve", "sari"], ["mavilesir"], ["cam", BKA], "S", "zeytin", n=YENIR_NOT)
    y("Calostoma ravenelii", "I", "saplipuf", ["sari", "kahve"], ["kucuk"], ["yaprak", DKA], "YS", "toz")
    y("Xylaria magnoliae", "I", "kara", ["siyah"], ["kucuk"], ["kozalak", DKA], "YB", "siyah")
    y("Oudemansiella cubensis", "I", "lamel", ["beyaz", "kahve"], ["yapiskan", "halka", "odunda"], ["tropik_odun", TR], "YG", "beyaz")
    y("Psathyrella echinata", "I", "lamel", ["kahve"], ["pul", "kucuk"], ["yaprak_cop", TR, KNA], "YS", "morkahve")
    y("Atheniella aurantiidisca", "I", "lamel", ["turuncu", "sari"], ["kucuk"], ["igne", BKA], "SK", "beyaz")
    y("Neofavolus americanus", "I", "saplipolipor", ["krem", "sarikahve"], ["gozenek"], ["odun_yaprak", KNA], "IY", "beyaz")
    y("Macrocybe titans", "C", "lamel", ["krem", "bej"], ["iri", "kume"], [TR, OA, DKA], "YG", "beyaz", n=YENIR_NOT)
    y("Amanita pekeoides", "P", "lamel", ["kahve"], ["pul", "volva"], [NZ], "SK", "beyaz", "", "GI", AMANITA_NOT)
    y("Amanita roseotincta", "P", "lamel", ["pembe", "krem"], ["pul"], ["okaliptus", AU], "SK", "beyaz", "", "GI", AMANITA_NOT)
    y("Calvatia sculpta", "C", "puf", ["beyaz"], ["pul"], ["igne", BKA], "IY", "toz", "Calbovista subsculpta", n=PUF_NOT)
    y("Cantharellus enelensis", "C", "huni", ["sari", "turuncu"], ["damar"], ["igne", KNA], "YS", "krem", "Hygrophoropsis aurantiaca", n=CANTH_NOT)
    y("Gymnopilus ferruginosus", "I", "lamel", ["turuncu", "kahve"], ["odunda"], ["odun", AU, NZ], "SK", "pas")
    y("Amanita ochrophylla", "P", "lamel", ["krem", "bej"], ["halka", "pul"], ["okaliptus", AU], "SK", "beyaz", "", "GI", AMANITA_NOT)
    y("Hygrophorus flavodiscus", "C", "lamel", ["beyaz", "sari"], ["yapiskan"], ["igne", KNA], "S", "beyaz", n=YENIR_NOT)
    y("Aureoboletus flaviporus", "C", "bolet", ["kizilkahve"], ["yapiskan"], ["mese", BKA], "SK", "zeytin", n=YENIR_NOT)
    y("Lactarius vinaceorufescens", "P", "lamel", ["pembe", "kizilkahve"], ["sut", "sararir"], ["cam", KNA], "S", "krem", "Lactarius chrysorrheus",
      "GI", GI_NOT)
    y("Hygrocybe laetissima", "I", "lamel", ["kirmizi", "turuncu"], ["yapiskan", "kucuk"], ["cayir", "yosun", "toprak"], "SK", "beyaz")
    y("Collybiopsis subnuda", "I", "lamel", ["kahve"], ["kucuk"], ["yaprak_cop", DKA], "YS", "beyaz")
    y("Gliophorus graminicolor", "I", "lamel", ["yesil", "zeytin"], ["yapiskan", "kucuk"], ["toprak", AU, NZ], "SK", "beyaz")
    y("Chromelosporiopsis coerulescens", "I", "kadeh", ["mavi", "yesil"], ["kucuk"], ["odun", AU], "SK", "keseli")
    y("Rosellinia subiculata", "I", "kara", ["siyah", "sari"], ["odunda"], ["odun_yaprak", KNA], "YB", "siyah")
    y("Pulveroboletus curtisii", "I", "bolet", ["sari"], ["yapiskan"], ["cam", DKA], "S", "zeytin")
    y("Humidicutis mavis", "I", "lamel", ["beyaz", "krem"], ["kucuk"], ["toprak", AU, NZ], "SK", "beyaz")
    y("Ramaria lorithamnus", "I", "mercan", ["turuncu", "kahve"], [], ["okaliptus", AU], "SK", "sari")
    y("Auricularia nigricans", "C", "kulak", ["kahve", "gri"], ["kaba", "jelatin"], ["tropik_odun", TR, AS], "YG", "beyaz", n=YENIR_NOT)
    y("Mycena oregonensis", "I", "lamel", ["sari", "turuncu"], ["kucuk"], ["igne", BKA], "SK", "beyaz")
    y("Boletellus ananas", "I", "bolet", ["pembe", "kirmizi"], ["pul", "mavilesir"], ["cam", DKA, TR], "YS", "kahve")
    y("Mycena nargan", "I", "lamel", ["kahve", "beyaz"], ["kucuk"], ["odun", AU], "SK", "beyaz")
    y("Suillus ampliporus", "C", "bolet", ["kizilkahve", "sari"], ["halka"], ["igne", KNA], "YS", "kahve", n=SUIL_NOT)
    y("Perenniporia ohiensis", "I", "raf", ["krem", "kahve"], ["sert"], ["odun_yaprak", DKA], "YB", "beyaz")
    y("Rubroboletus eastwoodiae", "P", "bolet", ["kirmizi", "kahve"], ["kirmizigoz", "mavilesir", "iri"], ["mese", BKA], "SK", "zeytin",
      "Rubroboletus pulcherrimus", "GI", KIRBOL_NOT)
    y("Cyttaria hariotii", "C", "yumru", ["turuncu", "beyaz"], ["odunda"], ["nothofagus", GA], "IY", "keseli", n=YENIR_NOT)
    y("Amanita constricta", "P", "lamel", ["gri", "kahve"], ["cizgili", "volva"], ["igne", BKA], "SK", "beyaz", "Amanita vaginata", "GI", AMANITA_NOT)
    y("Albatrellopsis flettii", "C", "saplipolipor", ["mavi", "turuncu"], ["gozenek", "iri"], ["igne", BKA], "S", "beyaz", n=YENIR_NOT)
    y("Laccaria trullisata", "C", "lamel", ["mor", "kahve"], ["kucuk"], ["kum", KNA], "S", "beyaz", n=YENIR_NOT)
    y("Panellus luxfilamentus", "I", "lamel", ["beyaz"], ["isik", "kucuk"], ["odun", AS], "YG", "beyaz")
    y("Hygrocybe astatogala", "I", "lamel", ["turuncu", "kirmizi"], ["kucuk"], ["toprak", AU, NZ], "SK", "beyaz")
    y("Helvella compressa", "P", "semer", ["gri", "kahve"], [], ["igne", BKA], "S", "keseli", "Helvella", "CIG_ZEHIRLI", HEL_NOT)
    y("Collybiopsis villosipes", "I", "lamel", ["kahve"], ["kucuk"], ["yaprak_cop", AU], "SK", "beyaz")
    y("Psilocybe weraroa", "P", "sekotioid", ["mavi", "beyaz"], ["mavilesir"], ["odun", NZ], "SK", "morkahve", "", "PSIKOAKTIF", PSI_NOT)
    y("Amanita rhacopus", "P", "lamel", ["kahve"], ["cizgili", "volva"], ["igne", KNA], "YS", "beyaz", "Amanita fulva", "GI", AMANITA_NOT)
    y("Helvellosebacina concrescens", "I", "jel", ["beyaz", "gri"], ["jelatin"], ["toprak", KNA], "S", "beyaz")
    y("Psilocybe azurescens", "P", "lamel", ["kahve", "krem"], ["mavilesir"], ["odun", BKA], "SK", "morkahve", "Galerina", "PSIKOAKTIF", PSI_NOT)
    y("Hypholoma australianum", "P", "lamel", ["sari", "turuncu"], ["kume"], ["odun", AU], "SK", "morkahve", "Hypholoma fasciculare", "GI", GI_NOT)
    y("Lactarius fallax", "I", "lamel", ["kahve", "siyah"], ["sut", "kadife"], ["igne", BKA], "S", "krem")
    y("Suillus salmonicolor", "C", "bolet", ["sari", "turuncu"], ["yapiskan", "halka"], ["cam", KNA], "S", "kahve", n=SUIL_NOT)
    y("Amanita daucipes", "P", "lamel", ["beyaz", "pembe"], ["pul", "sogan", "iri"], ["yaprak", DKA], "YS", "beyaz", "", "GI", AMANITA_NOT)
    y("Gloeosoma vitellinum", "I", "kabuk", ["sari"], ["odunda"], ["odun", AU, NZ], "SK", "beyaz")
    y("Tubaria rufofulva", "I", "lamel", ["kizilkahve"], ["kucuk"], ["yaprak_cop", AU, NZ], "SK", "kahve")
    y("Agaricus placomyces", "P", "lamel", ["beyaz", "kahve"], ["halka", "sararir", "kotukoku"], ["yaprak", DKA], "YS", "cikolata",
      "Agaricus xanthodermus", "GI", GI_NOT)
    y("Amanita nothofagi", "P", "lamel", ["kahve"], ["pul"], ["nothofagus", NZ], "SK", "beyaz", "", "GI", AMANITA_NOT)
    y("Suillus fuscotomentosus", "C", "bolet", ["sari", "kahve"], ["pullusap"], ["cam", BKA], "S", "kahve", n=SUIL_NOT)
    y("Russula crustosa", "C", "lamel", ["yesil", "krem"], [], ["mese", DKA], "YS", "krem", "Amanita phalloides", n=YENIR_NOT)
    y("Hypholoma acutum", "I", "lamel", ["sari", "kahve"], ["kucuk"], ["yaprak_cop", AU, NZ], "SK", "morkahve")
    y("Irpex latemarginatus", "I", "kabuk", ["beyaz", "krem"], ["odunda"], ["odun", TR, KNA], "YB", "beyaz")
    y("Austrocortinarius australiensis", "P", "lamel", ["beyaz", "krem"], ["iri", "halka"], ["okaliptus", AU], "SK", "pas", "",
      "CORTINARIUS_SUPHE", CORT_NOT)
    y("Saproamanita thiersii", "P", "lamel", ["beyaz"], ["pul", "halka"], ["cayir", KNA], "Y", "beyaz", "", "GI", AMANITA_NOT)
    y("Annulohypoxylon annulatum", "I", "kara", ["siyah"], ["kucuk", "odunda"], ["odun_yaprak", KNA], "YB", "siyah")
    y("Entoloma ferruginans", "P", "lamel", ["kahve"], ["kucuk"], ["toprak", AU], "SK", "pembe", "", "GI", ENT_NOT)
    y("Leucopholiota decorosa", "I", "lamel", ["kahve", "beyaz"], ["pul", "odunda"], ["odun_yaprak", DKA], "S", "beyaz")
    y("Leccinellum rugosiceps", "C", "bolet", ["sari", "kahve"], ["pullusap"], ["mese", DKA], "YS", "kahve", n=LECC_NOT)
    y("Heterotextus peziziformis", "I", "jel", ["sari", "turuncu"], ["jelatin", "kucuk"], ["odun", AU, NZ], "SK", "beyaz")
    y("Clavulinopsis corallinorosacea", "I", "mercan", ["pembe", "kirmizi"], ["kucuk"], ["yaprak_cop", AU, NZ], "SK", "beyaz")
    y("Caloboletus rubripes", "I", "bolet", ["bej", "gri"], ["aci", "kirmizisap", "mavilesir"], ["igne", BKA], "S", "zeytin")
    y("Agaricus deardorffensis", "P", "lamel", ["kahve", "beyaz"], ["halka", "sararir"], ["igne", BKA], "S", "cikolata",
      "Agaricus xanthodermus", "GI", GI_NOT)
    y("Amanita cokeri", "P", "lamel", ["beyaz"], ["pul", "sogan", "halka"], ["karisik", DKA], "YS", "beyaz", "", "GI", AMANITA_NOT)
    y("Coprinus calyptratus", "I", "lamel", ["beyaz", "kahve"], ["pul"], ["cayir", BKA], "S", "siyah", "Coprinus comatus")
    y("Spongiporus leucospongia", "I", "raf", ["beyaz"], ["gozenek"], ["odun_igne", BKA], "S", "beyaz")
    y("Agaricus deserticola", "I", "sekotioid", ["beyaz", "krem"], ["kucuk"], ["kum", BKA], "YB", "cikolata")
    y("Thaxterogaster magellanicus", "P", "lamel", ["mor", "leylak"], ["yapiskan"], ["nothofagus", GA, NZ], "SK", "pas", "",
      "CORTINARIUS_SUPHE", CORT_NOT)
    y("Tectella patellaris", "I", "lamel", ["kahve"], ["kucuk", "sapsiz"], ["odun", KNA, AS], "YS", "beyaz")
    y("Phaeoclavulina flaccida", "I", "mercan", ["sari", "kahve"], ["kucuk"], ["igne", "yaprak_cop"], "S", "sari")
    y("Pholiota glutinosa", "I", "lamel", ["sarikahve"], ["yapiskan"], ["odun", AU, NZ], "SK", "kahve")
    y("Favolaschia pustulosa", "I", "lamel", ["turuncu", "sari"], ["gozenek", "kucuk"], ["odun", AU, NZ], "SK", "beyaz")
    y("Gymnopilus subspectabilis", "I", "lamel", ["turuncu"], ["iri", "kume"], ["odun_yaprak", KNA], "YS", "pas", "Gymnopilus junonius")
    y("Hymenotorrendiella eucalypti", "I", "kucukkadeh", ["kahve"], ["kucuk"], ["okaliptus", AU], "SK", "keseli")
    y("Catathelasma ventricosum", "C", "lamel", ["beyaz", "gri"], ["iri", "halka"], ["igne", BKA], "S", "beyaz", "Tricholoma murrillianum",
      n=YENIR_NOT)
    y("Chlorencoelia versiformis", "I", "kucukkadeh", ["zeytin", "kahve"], ["kucuk"], ["odun", KNA], "YS", "keseli")
    y("Mycena cyanocephala", "I", "lamel", ["mavi"], ["kucuk"], ["odun", AU, NZ], "SK", "beyaz")
    y("Boletus auripes", "C", "bolet", ["sarikahve"], ["sarisap", "ag"], ["mese", DKA], "Y", "zeytin", n=YENIR_NOT)
