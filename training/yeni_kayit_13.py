"""E-13 kayıtları (aday listesi ≥250 fotoğraf, 129 yeni tür). Temkinli: emin olunmayan yenebilirlik = yenmez;
tehlikeli cinslerde (Amanita, Cortinarius, Entoloma, Hebeloma, Inocybe, Leucocoprinus) bilinmeyen = zehirli."""
import json, os
from e11_kayit import yap, TAX, YENIR_NOT, KIRBOL_NOT, AMAT_NOT, GYRO_NOT, MOR_NOT
from yeni_kayit_1 import GI_NOT, AMANITA_NOT, CORT_NOT
from yeni_kayit_2 import PUF_NOT, CANTH_NOT
from yeni_kayit_3 import ENT_NOT, PSI_NOT, GOMP_NOT
from yeni_kayit_4 import INO_NOT, LEPI_NOT
from yeni_kayit_6 import SUIL_NOT

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Takım/familya: E-13 aday listesinden; listede boş olanlar elle
for x in json.load(open(os.path.join(ROOT, "training/e13_aday.json"), encoding="utf-8")):
    TAX.setdefault(x["tur"], (x["takim"], x["familya"]))
EL = {
    "Cantharellus concinnus": ("Cantharellales", "Hydnaceae"), "Chlorophyllum lilaceum": ("Agaricales", "Agaricaceae"),
    "Chromosera lilacifolia": ("Agaricales", "Hygrophoraceae"), "Chromosera loreleiae": ("Agaricales", "Hygrophoraceae"),
    "Clathrus crispus": ("Phallales", "Phallaceae"), "Collybia brunneocephala": ("Agaricales", "Tricholomataceae"),
    "Coprinopsis longipes": ("Agaricales", "Psathyrellaceae"), "Cortinarius distans": ("Agaricales", "Cortinariaceae"),
    "Cuphophyllus cheelii": ("Agaricales", "Hygrophoraceae"), "Ephemerocybe impatiens": ("Agaricales", "Psathyrellaceae"),
    "Fomitopsis dickinsii": ("Polyporales", "Fomitopsidaceae"), "Fomitopsis juniperina": ("Polyporales", "Fomitopsidaceae"),
    "Fomitopsis madronae": ("Polyporales", "Fomitopsidaceae"), "Gloioxanthomyces chromolimoneus": ("Agaricales", "Hygrophoraceae"),
    "Hericium carolinense": ("Russulales", "Hericiaceae"), "Lactifluus deceptivus": ("Russulales", "Russulaceae"),
    "Lanmaoa rubissima": ("Boletales", "Boletaceae"), "Leucocoprinus atrodiscus": ("Agaricales", "Agaricaceae"),
    "Macrolepiota macilenta": ("Agaricales", "Agaricaceae"), "Macropsalliota americana": ("Agaricales", "Agaricaceae"),
    "Marasmius hymenogloeus": ("Agaricales", "Marasmiaceae"), "Maublancomyces korfii": ("Pezizales", "Discinaceae"),
    "Maublancomyces montanus": ("Pezizales", "Discinaceae"), "Meripilus crocatus": ("Polyporales", "Meripilaceae"),
    "Meripilus lineatus": ("Polyporales", "Meripilaceae"), "Mycena californiensis": ("Agaricales", "Mycenaceae"),
    "Mycena leana": ("Agaricales", "Mycenaceae"), "Neoboletus subvelutipes": ("Boletales", "Boletaceae"),
    "Neocotylidia diaphana": ("Hymenochaetales", "Rickenellaceae"), "Neofomitella hemitephra": ("Polyporales", "Fomitopsidaceae"),
    "Neoporphyrellus alboater": ("Boletales", "Boletaceae"), "Paraeutypella decorticata": ("Xylariales", "Diatrypaceae"),
    "Podaxis inyoensis": ("Agaricales", "Agaricaceae"), "Protohydnum album": ("Auriculariales", "Auriculariaceae"),
    "Pseudohydnum tasmanicum": ("Auriculariales", "Exidiaceae"), "Rhizocybe albirhiza": ("Agaricales", "Tricholomataceae"),
    "Rhodocollybia eucalyptorum": ("Agaricales", "Omphalotaceae"),
}
for k, v in EL.items():
    if not TAX.get(k, ("", ""))[0]:
        TAX[k] = v

T = []
KNA, BKA, DKA = "kn_amerika", "bati_kn_amerika", "dogu_kn_amerika"
AU, NZ, AS, TR, GA, OA, AF = "avustralya", "yeni_zelanda", "asya", "tropik", "guney_amerika", "orta_amerika", "afrika"


def ekle_hepsi():
    def y(*a, **kw):
        yap(T, *a, **kw)
    # Tehlikeli cinsler
    y("Amanita toxica", "D", "lamel", ["kahve", "beyaz"], ["volva", "halka"], ["nothofagus", GA], "SK", "beyaz", "Amanita phalloides",
      "AMATOKSIN_SUPHE", AMAT_NOT)
    y("Amanita caesareoides", "C", "lamel", ["kirmizi", "turuncu"], ["volva", "halka", "cizgili"], ["karisik", AS], "Y", "beyaz",
      "Amanita muscaria", n=AMANITA_NOT)
    y("Amanita calyptratoides", "P", "lamel", ["kahve", "sari"], ["volva", "halka"], ["mese", BKA], "KI", "beyaz", "", "GI", AMANITA_NOT)
    y("Amanita mutabilis", "P", "lamel", ["beyaz", "pembe"], ["kizarir", "koku", "sogan"], ["karisik", DKA], "YS", "beyaz", "", "GI", AMANITA_NOT)
    y("Amanita ravenelii", "P", "lamel", ["beyaz", "krem"], ["pul", "sogan", "iri"], ["karisik", DKA], "YS", "beyaz", "", "GI", AMANITA_NOT)
    y("Amanita silvicola", "P", "lamel", ["beyaz"], ["pul", "sogan"], ["igne", BKA], "S", "beyaz", "", "GI", AMANITA_NOT)
    y("Amanita sinicoflava", "P", "lamel", ["sari", "kahve"], ["cizgili", "volva"], ["karisik", DKA], "YS", "beyaz", "Amanita vaginata",
      "GI", AMANITA_NOT)
    y("Amanita solaniolens", "P", "lamel", ["krem", "kahve"], ["koku", "sogan"], ["igne", DKA], "YS", "beyaz", "", "GI", AMANITA_NOT)
    y("Cortinarius distans", "P", "lamel", ["kahve"], [], ["karisik", KNA], "S", "pas", "", "CORTINARIUS_SUPHE", CORT_NOT)
    y("Cortinarius pinguis", "P", "lamel", ["sari", "kahve"], ["yapiskan"], ["karisik", KNA], "S", "pas", "", "CORTINARIUS_SUPHE", CORT_NOT)
    y("Cortinarius seidliae", "P", "lamel", ["beyaz", "mor"], ["yapiskan"], ["igne", BKA], "S", "pas", "", "CORTINARIUS_SUPHE", CORT_NOT)
    y("Entoloma indigoferum", "P", "lamel", ["mavi"], ["kucuk"], ["igne", KNA], "S", "pembe", "", "GI", ENT_NOT)
    y("Entoloma viridomarginatum", "P", "lamel", ["mavi", "yesil"], ["kucuk"], ["okaliptus", AU], "SK", "pembe", "", "GI", ENT_NOT)
    y("Hebeloma victoriense", "P", "lamel", ["krem", "kahve"], [], ["okaliptus", AU], "SK", "kahve", "", "GI", GI_NOT)
    y("Inocybe ionocephala", "P", "lamel", ["mor", "leylak"], ["kucuk"], ["karisik", KNA], "S", "kahve", "", "MUSKARIN", INO_NOT)
    y("Leucocoprinus atrodiscus", "P", "lamel", ["beyaz", "siyah"], ["cizgili", "kucuk"], ["yaprak_cop"], "YG", "beyaz", "", "GI", GI_NOT)
    y("Chlorophyllum lilaceum", "P", "lamel", ["leylak", "beyaz"], ["pul", "halka"], ["cayir", AU, AS], "YG", "beyaz",
      "Chlorophyllum molybdites", "GI", GI_NOT)
    y("Maublancomyces korfii", "P", "beyin", ["kahve"], ["kivrim"], ["odun", DKA], "I", "keseli", "Morchella", "GIROMITRIN", GYRO_NOT)
    y("Maublancomyces montanus", "P", "beyin", ["kahve"], ["kivrim", "iri"], ["igne", BKA], "I", "keseli", "Morchella", "GIROMITRIN", GYRO_NOT)
    y("Neoboletus subvelutipes", "P", "bolet", ["kahve", "kirmizi"], ["kirmizigoz", "mavilesir"], ["karisik", DKA], "YS", "zeytin", "",
      "GI", KIRBOL_NOT)
    y("Rubroboletus pulcherrimus", "P", "bolet", ["kirmizi", "kahve"], ["kirmizigoz", "mavilesir"], ["igne", BKA], "S", "zeytin", "",
      "GI_AGIR", KIRBOL_NOT)
    y("Psilocybe neoxalapensis", "P", "lamel", ["kahve"], ["mavilesir", "kucuk"], ["toprak", OA], "YG", "morkahve", "", "PSIKOAKTIF", PSI_NOT)
    y("Tricholoma viridiolivaceum", "P", "lamel", ["yesil", "zeytin"], [], ["igne", BKA], "S", "beyaz", "Tricholoma equestre", "GI", GI_NOT)
    # Yenir / dikkatle yenir
    y("Agaricus cupreobrunneus", "C", "lamel", ["kahve", "kizilkahve"], ["halka"], ["cayir"], "S", "cikolata", "Agaricus campestris",
      n=YENIR_NOT)
    y("Armillaria nabsnona", "C", "lamel", ["kahve", "turuncu"], ["kume", "odunda", "halka"], ["odun", BKA], "S", "beyaz",
      "Galerina marginata", n=YENIR_NOT)
    y("Butyriboletus abieticola", "C", "bolet", ["kirmizi", "sari"], ["mavilesir"], ["igne", BKA], "YS", "zeytin", n=YENIR_NOT)
    y("Cantharellus concinnus", "C", "huni", ["turuncu", "sari"], ["damar"], ["okaliptus", AU], "SK", "krem", n=CANTH_NOT)
    y("Gomphidius smithii", "C", "lamel", ["gri", "krem"], ["yapiskan", "lamelinen"], ["igne", BKA], "S", "siyah", n=GOMP_NOT)
    y("Hericium carolinense", "C", "dikenli", ["beyaz"], ["dikenler", "odunda"], ["odun_yaprak", DKA], "S", "beyaz", n=YENIR_NOT)
    y("Macropsalliota americana", "C", "lamel", ["beyaz", "kizilkahve"], ["kizarir", "halka", "pul"], ["odun", KNA], "YS", "beyaz",
      "Chlorophyllum molybdites", n=LEPI_NOT)
    y("Morchella brunnea", "C", "kuzu", ["kahve"], ["petek"], ["igne", BKA], "I", "keseli", "Gyromitra", n=MOR_NOT)
    y("Neoporphyrellus alboater", "C", "bolet", ["siyah", "gri"], ["kadife"], ["mese", DKA], "YS", "pembe", n=YENIR_NOT)
    y("Scutiger pes-caprae", "C", "saplipolipor", ["kahve"], ["pul", "gozenek"], ["igne"], "YS", "beyaz", n=YENIR_NOT)
    y("Suillus asiaticus", "C", "bolet", ["kirmizi", "mor"], ["kaba"], ["igne", AS], "S", "kahve", n=SUIL_NOT)
    y("Suillus ochraceoroseus", "C", "bolet", ["pembe", "sari"], ["kaba"], ["igne", BKA], "S", "kahve", n=SUIL_NOT)
    # Yenmez ya da bilinmeyen
    y("Agaricus trisulphuratus", "I", "lamel", ["turuncu"], ["pul", "kucuk"], ["yaprak_cop", TR, AF], "YG", "cikolata")
    y("Aleurodiscus berggrenii", "I", "kabuk", ["pembe", "turuncu"], ["odunda"], ["odun", NZ, AU], "YB", "beyaz")
    y("Artomyces austropiperatus", "I", "mercan", ["krem", "kahve"], ["odunda", "yakici"], ["odun", AU, NZ], "SK", "beyaz")
    y("Austeria citrea", "I", "kabuk", ["sari"], ["dikenler", "odunda"], ["odun", AU, NZ], "YB", "beyaz")
    y("Beenakia dacostae", "I", "dikenli", ["kahve"], ["kucuk"], ["yaprak_cop", AU, NZ], "SK", "krem")
    y("Boletus vermiculosoides", "I", "bolet", ["kahve"], ["mavilesir"], ["mese", DKA], "Y", "zeytin", "Boletus vermiculosus")
    y("Bondarzewia guaitecasensis", "I", "raf", ["kahve", "krem"], ["iri"], ["nothofagus", GA], "SK", "beyaz")
    y("Buchwaldoboletus sphaerocephalus", "I", "bolet", ["sari"], ["odunda", "mavilesir"], ["odun_igne"], "YS", "zeytin")
    y("Callistosporium pseudofelleum", "I", "lamel", ["sari", "kahve"], ["aci", "odunda"], ["odun"], "YS", "beyaz")
    y("Caloboletus firmus", "I", "bolet", ["beyaz", "gri"], ["kirmizigoz", "mavilesir", "aci"], ["mese", DKA], "Y", "zeytin", n=KIRBOL_NOT)
    y("Caloboletus marshii", "I", "bolet", ["krem", "kahve"], ["aci", "mavilesir"], ["mese", BKA], "S", "zeytin")
    y("Ceriporia excelsa", "I", "kabuk", ["pembe", "kirmizi"], ["gozenek", "odunda"], ["odun"], "YB", "beyaz")
    y("Chromosera lilacifolia", "I", "lamel", ["sari", "leylak"], ["yapiskan", "kucuk"], ["odun_igne", KNA], "IY", "beyaz")
    y("Chromosera loreleiae", "I", "lamel", ["sari", "leylak"], ["yapiskan", "kucuk"], ["odun_igne"], "IY", "beyaz")
    y("Clathrus crispus", "I", "kafes", ["kirmizi", "turuncu"], ["kafes", "kotukoku"], ["toprak", TR, OA], "YG", "yok")
    y("Collybia brunneocephala", "I", "lamel", ["kahve"], [], ["igne"], "S", "pembe")
    y("Coltricia australica", "I", "saplipolipor", ["kahve", "turuncu"], ["bantli", "kadife"], ["toprak", AU], "SK", "kahve")
    y("Cookeina insititia", "I", "kadeh", ["turuncu", "sari"], ["kucuk", "odunda"], ["tropik_odun", TR], "YG", "keseli")
    y("Cookeina venezuelae", "I", "kadeh", ["turuncu", "sari"], ["kucuk", "odunda"], ["tropik_odun", TR], "YG", "keseli")
    y("Coprinopsis longipes", "I", "lamel", ["kahve", "beyaz"], ["cizgili"], ["odun", BKA], "S", "siyah")
    y("Crassisporium funariophilum", "I", "lamel", ["kahve"], ["kucuk"], ["yanik", AU, NZ], "SK", "kahve")
    y("Crepidotus luteolus", "I", "lamel", ["krem", "sari"], ["sapsiz", "kucuk"], ["dal"], "YB", "kahve")
    y("Crepidotus malachius", "I", "lamel", ["beyaz"], ["sapsiz"], ["odun", KNA], "YS", "kahve")
    y("Cryptomarasmius corbariensis", "I", "lamel", ["krem"], ["kucuk"], ["yaprak_cop"], "YB", "beyaz")
    y("Cuphophyllus cheelii", "I", "lamel", ["gri", "kahve"], [], ["cayir", AU], "SK", "beyaz")
    y("Ephemerocybe impatiens", "I", "lamel", ["kahve", "krem"], ["cizgili", "kucuk"], ["odun"], "S", "siyah")
    y("Fomitopsis dickinsii", "I", "raf", ["krem", "kahve"], ["gozenek"], ["odun", AS], "YB", "beyaz")
    y("Fomitopsis juniperina", "I", "raf", ["beyaz", "krem"], ["gozenek"], ["odun_igne", KNA], "YB", "beyaz")
    y("Fomitopsis madronae", "I", "raf", ["beyaz", "krem"], ["gozenek"], ["odun_yaprak", BKA], "YB", "beyaz")
    y("Geoglossum cookeianum", "I", "mercan", ["siyah"], ["kucuk"], ["cayir"], "S", "keseli")
    y("Gloeoporus pannocinctus", "I", "kabuk", ["beyaz", "krem"], ["gozenek", "odunda"], ["odun"], "YB", "beyaz")
    y("Gloioxanthomyces chromolimoneus", "I", "lamel", ["sari"], ["yapiskan", "kucuk"], ["igne", KNA], "S", "beyaz")
    y("Grifola colensoi", "I", "raf", ["krem", "kahve"], ["kume"], ["nothofagus", NZ], "SK", "beyaz")
    y("Gymnopilus punctifolius", "I", "lamel", ["yesil", "mavi", "kahve"], ["odunda"], ["odun_igne", BKA], "S", "pas")
    y("Handkea fumosa", "I", "puf", ["kahve", "gri"], [], ["igne", BKA], "S", "toz")
    y("Hemileucoglossum elongatum", "I", "mercan", ["siyah"], ["kucuk"], ["cayir"], "S", "keseli")
    y("Hymenoscyphus serotinus", "I", "kucukkadeh", ["sari"], ["kucuk"], ["dal", "kayin"], "S", "keseli")
    y("Laccaria striatula", "I", "lamel", ["kahve", "pembe"], ["kucuk", "cizgili"], ["yosun"], "YS", "beyaz")
    y("Lachnellula occidentalis", "I", "kucukkadeh", ["turuncu", "beyaz"], ["kucuk", "kaba"], ["odun_igne"], "YB", "keseli")
    y("Lachnum impudicum", "I", "kucukkadeh", ["beyaz"], ["kucuk", "kaba"], ["dal"], "YB", "keseli")
    y("Lactarius aurantiosordidus", "I", "lamel", ["turuncu"], ["sut"], ["igne", BKA], "S", "krem")
    y("Lactarius subvernalis", "I", "lamel", ["beyaz", "krem"], ["sut", "kizarir"], ["yaprak", DKA], "YS", "krem")
    y("Lactarius subviscidus", "I", "lamel", ["kizilkahve"], ["sut", "yapiskan"], ["yaprak", DKA], "YS", "krem")
    y("Lactifluus deceptivus", "I", "lamel", ["beyaz"], ["sut", "iri", "yakici"], ["karisik", DKA], "YS", "beyaz")
    y("Lanmaoa pseudosensibilis", "I", "bolet", ["kirmizi", "sari"], ["mavilesir"], ["mese", DKA], "Y", "zeytin")
    y("Lanmaoa rubissima", "I", "bolet", ["kirmizi"], ["mavilesir"], ["mese", DKA], "Y", "zeytin")
    y("Lanzia lanaripes", "I", "kucukkadeh", ["kahve"], ["kucuk"], ["yaprak_cop"], "I", "keseli")
    y("Lentinus concavus", "I", "lamel", ["krem", "kahve"], ["odunda"], ["odun", AU, AS], "YG", "beyaz")
    y("Leucopaxillus eucalyptorum", "I", "lamel", ["beyaz", "krem"], ["iri"], ["okaliptus", AU], "SK", "beyaz")
    y("Lycoperdon fuligineum", "I", "puf", ["kahve"], ["kucuk"], ["igne"], "S", "toz")
    y("Macrolepiota macilenta", "I", "lamel", ["kahve", "beyaz"], ["pul", "halka"], ["cayir", AU], "SK", "beyaz", "Chlorophyllum molybdites")
    y("Marasmius berteroi", "I", "lamel", ["turuncu", "kirmizi"], ["kucuk"], ["yaprak_cop", TR, GA], "YG", "beyaz")
    y("Marasmius hymenogloeus", "I", "lamel", ["kahve"], ["kucuk"], ["yaprak_cop", TR], "YG", "beyaz")
    y("Meripilus crocatus", "I", "raf", ["krem", "kahve"], ["kume"], ["odun_yaprak"], "YS", "beyaz")
    y("Meripilus lineatus", "I", "raf", ["kahve"], ["kume"], ["odun_yaprak"], "YS", "beyaz")
    y("Mitrula elegans", "I", "mercan", ["turuncu", "beyaz"], ["kucuk"], ["yosun", "yaprak_cop"], "IY", "keseli")
    y("Mutinus argentinus", "I", "kokarca", ["turuncu", "kirmizi"], ["kotukoku"], ["yaprak_cop", GA], "YG", "yok")
    y("Mycena californiensis", "I", "lamel", ["kahve", "turuncu"], ["sut", "kucuk"], ["yaprak", BKA], "S", "beyaz")
    y("Mycena chusqueophila", "I", "lamel", ["beyaz"], ["kucuk"], ["bitki_sap", GA], "YG", "beyaz")
    y("Mycena kurramulla", "I", "lamel", ["mavi"], ["kucuk"], ["odun", AU], "SK", "beyaz")
    y("Mycena leana", "I", "lamel", ["turuncu"], ["kucuk", "kume"], ["odun", KNA], "YS", "beyaz")
    y("Neoalbatrellus subcaeruleoporus", "I", "saplipolipor", ["kahve", "mavi"], ["gozenek"], ["igne", KNA], "S", "beyaz")
    y("Neocotylidia diaphana", "I", "huni", ["beyaz"], ["kucuk"], ["toprak"], "YS", "beyaz")
    y("Neofomitella hemitephra", "I", "raf", ["kahve", "krem"], ["gozenek"], ["odun", NZ, AU], "YB", "beyaz")
    y("Onnia subtriquetra", "I", "saplipolipor", ["kahve"], ["kadife"], ["igne", KNA], "YB", "kahve")
    y("Oudemansiella exannulata", "I", "lamel", ["kahve", "beyaz"], ["yapiskan"], ["odun", AS], "YS", "beyaz")
    y("Oudemansiella incognita", "I", "lamel", ["beyaz", "gri"], ["yapiskan"], ["odun", NZ, AU], "SK", "beyaz")
    y("Paraeutypella decorticata", "I", "kara", ["siyah"], ["odunda"], ["dal"], "YB", "keseli")
    y("Penttilamyces olivascens", "I", "kabuk", ["zeytin", "kahve"], ["odunda"], ["odun", NZ], "YB", "kahve")
    y("Phaeoclavulina myceliosa", "I", "mercan", ["kahve", "sari"], [], ["igne", KNA], "S", "kahve")
    y("Phellinus arctostaphyli", "I", "raf", ["kahve", "gri"], ["sert"], ["canli_agac", BKA], "YB", "kahve")
    y("Phillipsia subpurpurea", "I", "kadeh", ["mor", "kirmizi"], ["odunda"], ["tropik_odun", AU, TR], "YG", "keseli")
    y("Phylloporia amplectens", "I", "raf", ["kahve", "sari"], ["kadife", "sert"], ["canli_agac", DKA], "YB", "kahve")
    y("Plectania chilensis", "I", "kadeh", ["siyah"], ["odunda"], ["odun", GA], "KI", "keseli")
    y("Plectania rhytidia", "I", "kadeh", ["siyah"], ["kucuk"], ["odun", AU, NZ], "KI", "keseli")
    y("Pleuroflammula subsulphurea", "I", "lamel", ["sari"], ["sapsiz", "odunda"], ["odun", KNA], "S", "kahve")
    y("Pluteus podospileus", "I", "lamel", ["kahve"], ["kucuk"], ["odun_yaprak"], "YS", "pembe")
    y("Podaxis inyoensis", "I", "sekotioid", ["beyaz", "kahve"], [], ["kum", BKA], "YB", "toz")
    y("Porphyrellus sordidus", "I", "bolet", ["kahve", "zeytin"], ["mavilesir"], ["karisik", DKA], "YS", "kahve")
    y("Protohydnum album", "I", "jel", ["beyaz"], ["jelatin"], ["odun"], "YB", "beyaz")
    y("Pseudohydnum tasmanicum", "I", "jel", ["beyaz", "gri"], ["jelatin", "dikenler"], ["odun", AU], "SK", "beyaz")
    y("Rhizocybe albirhiza", "I", "lamel", ["beyaz", "krem"], [], ["igne", BKA], "IY", "beyaz")
    y("Rhodocollybia eucalyptorum", "I", "lamel", ["kahve", "krem"], [], ["okaliptus", AU], "SK", "krem")
    y("Ripartites tricholoma", "I", "lamel", ["beyaz", "krem"], ["kaba"], ["igne", "yaprak_cop"], "S", "kahve")
    y("Russula amerorecondita", "I", "lamel", ["kahve", "sari"], ["koku"], ["mese", DKA], "YS", "krem")
    y("Russula mutabilis", "I", "lamel", ["turuncu"], ["aci"], ["karisik", DKA], "YS", "krem")
    y("Russula pseudointegra", "I", "lamel", ["kirmizi", "pembe"], ["aci"], ["mese"], "YS", "sari")
    y("Simocybe serrulata", "I", "lamel", ["kahve", "zeytin"], ["kucuk", "odunda"], ["odun"], "YS", "kahve")
    y("Singerocybe adirondackensis", "I", "lamel", ["beyaz"], ["lamelinen"], ["igne", DKA], "YS", "beyaz")
    y("Stereopsis hiscens", "I", "huni", ["krem", "kahve"], ["kucuk"], ["toprak", AU], "SK", "beyaz")
    y("Tricholomopsis ornaticeps", "I", "lamel", ["sari", "kizilkahve"], ["pul", "odunda"], ["odun", AU, NZ], "SK", "beyaz")
    y("Tubaria punicea", "I", "lamel", ["kirmizi", "kahve"], [], ["odun_yaprak", BKA], "KI", "kahve")
    y("Tympanella galanthina", "I", "lamel", ["beyaz"], ["pul"], ["toprak", NZ], "SK", "kahve")
    y("Xylaria poitei", "I", "mercan", ["siyah"], [], ["tropik_odun", TR], "YG", "keseli")
