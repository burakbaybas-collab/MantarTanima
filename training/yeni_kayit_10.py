"""E-11 küresel genişleme kayıtları, 4. parti (aday listesi 277–368). Temkinli: emin olunmayan yenebilirlik = yenmez."""
from e11_kayit import yap, YENIR_NOT, GYRO_NOT, BOCEK_NOT
from yeni_kayit_1 import AMANITA_NOT, CORT_NOT, PANTER_NOT
from yeni_kayit_2 import PUF_NOT, CANTH_NOT
from yeni_kayit_3 import ENT_NOT, GAL_NOT, PSI_NOT
from yeni_kayit_4 import INO_NOT, LEPI_NOT
from yeni_kayit_6 import SUIL_NOT

T = []
KNA, BKA, DKA = "kn_amerika", "bati_kn_amerika", "dogu_kn_amerika"
AU, NZ, AS, TR, GA, OA = "avustralya", "yeni_zelanda", "asya", "tropik", "guney_amerika", "orta_amerika"


def ekle_hepsi():
    def y(*a, **kw):
        yap(T, *a, **kw)
    y("Lactarius peckii", "I", "lamel", ["kizilkahve", "turuncu"], ["sut", "bantli", "yakici"], ["mese", DKA], "YS", "beyaz")
    y("Lentinus berteroi", "I", "lamel", ["kahve", "krem"], ["kaba"], ["tropik_odun", TR], "YG", "beyaz")
    y("Suillus spectabilis", "C", "bolet", ["kirmizi", "sari"], ["pul", "yapiskan", "halka"], ["igne", KNA], "S", "kahve", n=SUIL_NOT)
    y("Cantharellus coccolobae", "C", "huni", ["sari", "pembe"], ["damar"], ["kum", TR, OA], "YG", "krem", n=CANTH_NOT)
    y("Oudemansiella australis", "I", "lamel", ["beyaz", "gri"], ["yapiskan", "halka", "odunda"], ["odun", AU, NZ], "SK", "beyaz")
    y("Postia pelliculosa", "I", "raf", ["kahve", "beyaz"], ["gozenek"], ["okaliptus", AU], "SK", "beyaz")
    y("Amanita canescens", "P", "lamel", ["gri", "beyaz"], ["pul", "sogan"], ["yaprak", DKA], "YS", "beyaz", "", "GI", AMANITA_NOT)
    y("Hymenochaete microcycla", "I", "kabuk", ["kahve", "turuncu"], ["odunda"], ["odun", AU, NZ], "YB", "beyaz")
    y("Phallus merulinus", "I", "kokarca", ["beyaz"], ["kotukoku"], ["odun", TR], "YG", "yok")
    y("Amanita basii", "C", "lamel", ["turuncu", "kirmizi"], ["volva", "halka", "cizgili"], ["mese", "cam", OA], "YG", "beyaz",
      "Amanita muscaria; Amanita caesarea", n=AMANITA_NOT)
    y("Amanita farinacea", "P", "lamel", ["gri", "kahve"], ["toz", "kucuk"], ["karisik", DKA], "YS", "beyaz", "", "GI", AMANITA_NOT)
    y("Calbovista subsculpta", "C", "puf", ["beyaz"], ["pul"], ["igne", BKA], "IY", "toz", "Calvatia sculpta", n=PUF_NOT)
    y("Mycena chlorophos", "I", "lamel", ["gri", "beyaz"], ["isik", "kucuk"], ["tropik_odun", AS, TR], "YG", "beyaz")
    y("Phlebia subceracea", "I", "kabuk", ["turuncu", "pembe"], ["odunda"], ["odun", NZ, AU], "SK", "beyaz")
    y("Paurocotylis pila", "I", "yumru", ["kirmizi"], ["kucuk"], ["toprak", NZ], "SK", "keseli")
    y("Cudoniella clavus", "I", "kucukkadeh", ["beyaz", "gri"], ["kucuk"], ["odun", "kamis"], "I", "keseli")
    y("Marasmius crinis-equi", "I", "lamel", ["kahve"], ["kucuk"], ["yaprak_cop", TR, AS], "YG", "beyaz")
    y("Austropaxillus infundibuliformis", "I", "lamel", ["kahve"], ["lamelinen"], ["okaliptus", AU], "SK", "kahve")
    y("Dicephalospora rufocornea", "I", "kucukkadeh", ["turuncu", "sari"], ["kucuk"], ["odun", AS, AU], "YG", "keseli")
    y("Flammulina populicola", "C", "lamel", ["turuncu", "kahve"], ["yapiskan", "kume"], ["odun_yaprak", KNA], "SK", "beyaz", "Galerina marginata",
      n=YENIR_NOT)
    y("Pleurotus purpureo-olivaceus", "I", "lamel", ["mor", "zeytin"], ["lamelinen", "sapsiz"], ["nothofagus", NZ, AU], "SK", "beyaz")
    y("Marasmius calhouniae", "I", "lamel", ["kirmizi", "kahve"], ["kucuk"], ["yaprak_cop", AU], "SK", "beyaz")
    y("Gymnopus spongiosus", "I", "lamel", ["kizilkahve"], ["kucuk"], ["yaprak_cop", DKA], "YS", "beyaz")
    y("Coltricia montagnei", "I", "saplipolipor", ["kahve"], ["bantli", "kadife"], ["toprak", KNA], "YS", "kahve")
    y("Mycena mulawaestris", "I", "lamel", ["kahve", "gri"], ["kucuk"], ["odun", AU], "SK", "beyaz")
    y("Bondarzewia occidentalis", "C", "raf", ["kahve", "krem"], ["iri", "gozenek"], ["igne", BKA], "S", "beyaz", n=YENIR_NOT)
    y("Flabellophora obovata", "I", "raf", ["beyaz", "krem"], ["sapsiz"], ["tropik_odun", TR], "YG", "beyaz")
    y("Exsudoporus floridanus", "I", "bolet", ["kirmizi"], ["kirmizigoz", "mavilesir", "ag"], ["mese", DKA], "YS", "zeytin")
    y("Piptoporus australiensis", "I", "raf", ["turuncu", "pembe"], ["gozenek"], ["okaliptus", AU], "SK", "beyaz")
    y("Sowerbyella rhenana", "I", "kadeh", ["turuncu"], [], ["igne", "toprak"], "S", "keseli")
    y("Flammulaster erinaceellus", "I", "lamel", ["kahve"], ["pul", "kucuk"], ["odun_yaprak"], "YS", "kahve")
    y("Boletus regineus", "C", "bolet", ["kahve"], ["iri", "ag"], ["mese", BKA], "SK", "zeytin", "Boletus edulis", n=YENIR_NOT)
    y("Xerocomellus mendocinensis", "C", "bolet", ["kahve", "zeytin"], ["mavilesir"], ["mese", BKA], "SK", "zeytin", n=YENIR_NOT)
    y("Cantharellus wellingtonensis", "C", "huni", ["sari", "turuncu"], ["damar"], ["nothofagus", NZ], "SK", "krem", n=CANTH_NOT)
    y("Cortinarius smithii", "P", "lamel", ["kirmizi", "kahve"], [], ["igne", KNA], "S", "pas", "", "CORTINARIUS_SUPHE", CORT_NOT)
    y("Aureoboletus auriflammeus", "I", "bolet", ["altin", "turuncu"], ["kucuk"], ["mese", DKA], "YS", "zeytin")
    y("Galerina semilanceata", "P", "lamel", ["sarikahve"], ["kucuk"], ["cayir", "yosun"], "SK", "pas", "Psilocybe semilanceata",
      "AMATOKSIN_SUPHE", GAL_NOT)
    y("Merismodes fasciculata", "I", "kadeh", ["kahve"], ["kucuk", "kume", "odunda"], ["odun", KNA], "YB", "kahve")
    y("Singerocybe clitocyboides", "I", "lamel", ["krem", "gri"], ["lamelinen"], ["toprak", AU, AS], "SK", "beyaz")
    y("Cortinarius kioloensis", "P", "lamel", ["kahve", "zeytin"], ["yapiskan"], ["okaliptus", AU], "SK", "pas", "", "CORTINARIUS_SUPHE", CORT_NOT)
    y("Russula lenkunya", "I", "lamel", ["kirmizi", "pembe"], ["yakici"], ["okaliptus", AU], "SK", "krem")
    y("Fistulina antarctica", "C", "raf", ["kirmizi"], ["gozenek"], ["nothofagus", GA], "SK", "kahve", "Fistulina hepatica", n=YENIR_NOT)
    y("Amanita flavella", "P", "lamel", ["sari"], ["pul", "kucuk"], ["yaprak", DKA], "YS", "beyaz", "", "GI", AMANITA_NOT)
    y("Armillaria limonea", "C", "lamel", ["sari"], ["halka", "kume", "pul"], ["odun", NZ], "SK", "beyaz", "Galerina", n=YENIR_NOT)
    y("Hydnum oregonense", "C", "dikenli", ["turuncu", "krem"], ["dikenler"], ["igne", BKA], "SK", "beyaz", "Hydnum repandum", n=YENIR_NOT)
    y("Phallus lutescens", "I", "kokarca", ["sari"], ["kotukoku"], ["toprak", AS], "YG", "yok")
    y("Hexagonia vesparia", "I", "raf", ["kahve"], ["gozenek", "sert"], ["tropik_odun", AU, AS], "YB", "beyaz")
    y("Boletus chippewaensis", "C", "bolet", ["sarikahve"], ["ag"], ["karisik", KNA], "YS", "zeytin", "Boletus edulis", n=YENIR_NOT)
    y("Hydnellum cyanopodium", "I", "dikenli", ["mavi", "gri"], ["dikenler", "sert"], ["igne", BKA], "S", "kahve")
    y("Tarzetta cupularis", "I", "kadeh", ["krem", "bej"], ["kucuk"], ["toprak"], "IS", "keseli")
    y("Biscogniauxia mediterranea", "I", "kara", ["siyah"], ["odunda"], ["mese"], "YB", "siyah")
    y("Collybiopsis subpruinosa", "I", "lamel", ["beyaz", "kahve"], ["kucuk"], ["yaprak_cop", DKA], "YS", "beyaz")
    y("Cortinarius glutinosoarmillatus", "P", "lamel", ["turuncu", "kahve"], ["yapiskan", "halka"], ["igne", KNA], "S", "pas", "",
      "CORTINARIUS_SUPHE", CORT_NOT)
    y("Lactarius pseudomucidus", "I", "lamel", ["gri", "kahve"], ["yapiskan", "sut"], ["igne", BKA], "S", "beyaz")
    y("Callistosporium purpureomarginatum", "I", "lamel", ["kahve", "mor"], ["kucuk"], ["odun"], "YS", "beyaz")
    y("Panus strigellus", "I", "lamel", ["kahve"], ["kaba", "sert"], ["tropik_odun", TR], "YG", "beyaz")
    y("Macrolepiota capelariae", "C", "lamel", ["bej", "kahve"], ["pul", "halka", "iri"], ["cayir", GA], "YG", "beyaz",
      "Chlorophyllum molybdites", n=LEPI_NOT)
    y("Marasmius sullivantii", "I", "lamel", ["kizilkahve"], ["kucuk"], ["yaprak_cop", DKA], "YS", "beyaz")
    y("Fistulinella mollis", "I", "bolet", ["krem", "pembe"], ["yapiskan"], ["okaliptus", AU], "SK", "pembe")
    y("Adelphella babingtonii", "I", "kucukkadeh", ["krem"], ["kucuk"], ["toprak"], "YS", "keseli")
    y("Gymnopilus purpuratus", "P", "lamel", ["mor", "sari"], ["mavilesir"], ["odun", GA, AU], "SK", "pas", "", "PSIKOAKTIF", PSI_NOT)
    y("Phallus luteus", "I", "kokarca", ["sari"], ["etek", "kotukoku"], ["toprak", AS, DKA], "YS", "yok")
    y("Annulohypoxylon bovei", "I", "kara", ["siyah"], ["odunda"], ["odun", AU, GA], "YB", "siyah")
    y("Mallocybe unicolor", "P", "lamel", ["sarikahve"], ["kucuk"], ["yaprak", KNA], "YS", "kahve", "", "MUSKARIN", INO_NOT)
    y("Ophiocordyceps humbertii", "I", "bocek", ["turuncu", "kahve"], ["bocek"], [TR], "YG", "beyaz", n=BOCEK_NOT)
    y("Ceriporia purpurea", "I", "kabuk", ["mor", "pembe"], ["gozenek", "odunda"], ["odun"], "YB", "beyaz")
    y("Phylloporus leucomycelinus", "C", "lamel", ["kizilkahve", "sari"], [], ["yaprak", DKA], "YS", "zeytin", n=YENIR_NOT)
    y("Paragyrodon sphaerosporus", "I", "bolet", ["sari", "kahve"], ["halka"], ["mese", DKA], "YS", "kahve")
    y("Ophiocordyceps variabilis", "I", "bocek", ["turuncu"], ["bocek", "kucuk"], ["odun", KNA], "YS", "beyaz", n=BOCEK_NOT)
    y("Phaeolus tabulaeformis", "I", "saplipolipor", ["kahve", "sari"], ["kadife"], ["toprak", AS, AU], "YG", "beyaz")
    y("Lachnellula arida", "I", "kucukkadeh", ["turuncu", "beyaz"], ["kucuk", "kaba"], ["odun_igne"], "YB", "keseli")
    y("Syzygospora mycetophila", "I", "jel", ["krem", "beyaz"], ["jelatin"], ["mantar_ust", KNA], "YS", "beyaz")
    y("Hygrophorus gliocyclus", "C", "lamel", ["beyaz", "krem"], ["yapiskan", "halka"], ["cam"], "S", "beyaz", n=YENIR_NOT)
    y("Amanita velatipes", "P", "lamel", ["sari", "kahve"], ["pul", "halka", "volva"], ["karisik", DKA], "YS", "beyaz", "Amanita pantherina",
      "PANTERIN", PANTER_NOT)
    y("Clavariadelphus occidentalis", "I", "mercan", ["turuncu", "sarikahve"], ["iri"], ["igne", BKA], "S", "beyaz")
    y("Austroboletus niveus", "I", "bolet", ["beyaz"], ["aci"], ["okaliptus", AU, NZ], "SK", "pembe")
    y("Clavicorona taxophila", "I", "mercan", ["beyaz"], ["kucuk"], ["yaprak_cop"], "S", "beyaz")
    y("Amanita xylinivolva", "P", "lamel", ["beyaz"], ["volva", "sogan"], ["okaliptus", AU], "SK", "beyaz", "", "GI", AMANITA_NOT)
    y("Gyromitra tasmanica", "P", "beyin", ["kahve", "kizilkahve"], ["kivrim"], ["okaliptus", AU, NZ], "KI", "keseli", "Morchella",
      "GIROMITRIN", GYRO_NOT)
    y("Ophiocordyceps kimflemingiae", "I", "bocek", ["kahve", "siyah"], ["bocek", "kucuk"], ["odun", DKA], "YS", "beyaz", n=BOCEK_NOT)
    y("Amanita egregia", "P", "lamel", ["beyaz", "gri"], ["volva"], ["okaliptus", AU], "SK", "beyaz", "", "GI", AMANITA_NOT)
    y("Inocybe pallidicremea", "P", "lamel", ["krem", "beyaz"], ["kucuk"], ["igne", KNA], "YS", "kahve", "", "MUSKARIN", INO_NOT)
    y("Hydnellum scrobiculatum", "I", "dikenli", ["kahve"], ["dikenler", "sert"], ["igne", "cam"], "S", "kahve")
    y("Pleurotus australis", "C", "lamel", ["kahve", "krem"], ["lamelinen"], ["odun", AU, NZ], "SK", "beyaz", n=YENIR_NOT)
    y("Cotylidia aurantiaca", "I", "huni", ["turuncu"], ["kucuk"], ["toprak", TR, DKA], "YS", "beyaz")
    y("Lactarius subplinthogalus", "I", "lamel", ["krem", "kahve"], ["sut", "kizarir"], ["yaprak", DKA], "YS", "krem")
    y("Gyroporus borealis", "C", "bolet", ["krem", "sari"], ["mavilesir"], ["karisik", KNA], "YS", "sari", n=YENIR_NOT)
    y("Cortinarius persplendidus", "P", "lamel", ["turuncu", "kirmizi"], ["yapiskan"], ["okaliptus", AU], "SK", "pas", "",
      "CORTINARIUS_SUPHE", CORT_NOT)
    y("Urnula padeniana", "I", "kadeh", ["siyah", "kahve"], ["iri"], ["odun", BKA], "I", "keseli")
    y("Entoloma canoconicum", "P", "lamel", ["kahve"], ["kucuk"], ["toprak", NZ], "SK", "pembe", "", "GI", ENT_NOT)
    y("Xanthoconium purpureum", "C", "bolet", ["mor", "kizilkahve"], [], ["mese", DKA], "YS", "sari", n=YENIR_NOT)
    y("Cantharellus phasmatis", "C", "huni", ["sari", "turuncu"], ["damar"], ["mese", DKA], "Y", "krem", n=CANTH_NOT)
