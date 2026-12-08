"""E-11 kayıtları için ortak yardımcı: tür satırı kurar, ortak notlar (10 dil) ve aday listesinden çıkarılanlar."""
from e11_sozluk import tanim, taksonomi

TAX = taksonomi()

# Makromantar olmayanlar (küf, maya benzeri anamorf), bitki patojenleri ve likenikol türler: E-11'e alınmaz
HARIC = {
    "Illosporiopsis christiansenii": "likenikol küf", "Trichoderma viride": "küf", "Trichoderma sulphureum": "küf",
    "Trichoderma pulvinatum": "küf", "Trichoderma citrinum": "küf", "Trichoderma aureoviride": "küf", "Trichoderma europaeum": "küf",
    "Trichoderma peltatum": "küf", "Trichoderma gelatinosum": "küf", "Trichoderma leucopus": "küf", "Trichoderma alutaceum": "küf",
    "Beauveria bassiana": "böcek küfü (anamorf)", "Trichothecium roseum": "küf", "Engyodontium aranearum": "örümcek küfü (anamorf)",
    "Bispora pallescens": "küf", "Tilachlidium brachiatum": "küf", "Akanthomyces aculeatus": "böcek küfü (anamorf)",
    "Purpureocillium atypicola": "örümcek küfü (anamorf)", "Aegerita candida": "anamorf", "Epichloe typhina": "bitki patojeni",
    "Calloria urticae": "bitki üzerinde mikrofungus", "Trochila ilicina": "yaprak mikrofungusu", "Trabutia quercina": "yaprak lekesi",
    "Ophiodothella angustissima": "yaprak lekesi", "Hymenoscyphus epiphyllus": "yaprak mikrofungusu",
    "Chaetosphaerella phaeostroma": "mikrofungus", "Lasiosphaeris hirsuta": "mikrofungus", "Ruzenia spermoides": "mikrofungus",
    "Melogramma campylosporum": "mikrofungus", "Protocrea pallida": "mantar üstü küf", "Sistotrema brinkmannii": "mikroskobik kabuk",
    "Drechmeria gunnii": "böcek mantarı (anamorf ağırlıklı)", "Tolypocladium longisegmentatum": "mantar üstü parazit (az kayıt)",
    # Uygulamadaki türlerin eş anlamlıları ya da tür adı belirsiz kayıtlar
    "Lactarius necator": "= Lactarius turpis", "Typhula juncea": "= Macrotyphula juncea", "Gymnopilus spectabilis": "= Gymnopilus junonius",
    "Lepista personata": "= Lepista saeva", "Lepista panaeolus": "= Lepista luscina", "Melanoleuca polioleuca": "= Melanoleuca melaleuca",
    "Armillaria solidipes": "= Armillaria ostoyae", "Polyporus fagicola": "GBIF'te kabul edilen ad yok, sayı şişkin",
    "Polyporus decurrens": "GBIF'te kabul edilen ad yok, sayı şişkin", "Auricularia polytricha": "= Auricularia nigricans (listede ayrıca var)",
}


def L(*a):
    assert len(a) == 10
    return list(a)


MOR_NOT = L("Yenir ama çiğ ya da az pişmiş yenirse zehirlidir; iyi pişirilmelidir. İçi tek boşluklu olmalıdır; Gyromitra ile karıştırılmamalıdır.",
            "Edible but poisonous raw or undercooked; cook thoroughly. Must be hollow inside; do not confuse with Gyromitra.",
            "Essbar, roh oder ungenügend gegart aber giftig; gut durchgaren. Innen hohl; nicht mit Lorcheln verwechseln.",
            "Comestible mais toxique cru ou mal cuit ; bien cuire. Creuse à l'intérieur ; ne pas confondre avec les gyromitres.",
            "Commestibile ma tossica cruda o poco cotta; cuocere bene. Cava all'interno; non confondere con Gyromitra.",
            "Comestible pero tóxica cruda o poco cocinada; cocinar bien. Hueca por dentro; no confundir con Gyromitra.",
            "可食，但生食或未熟透有毒，须彻底煮熟。内部应为单一空腔，勿与鹿花菌混淆。",
            "Съедобен, но ядовит в сыром или недоваренном виде; тщательно проваривать. Внутри полый; не путать со строчками.",
            "Jadalny, ale trujący na surowo lub niedogotowany; dobrze gotować. Wewnątrz pusty; nie mylić z piestrzenicą.",
            "Їстівний, але отруйний сирим або недовареним; добре проварювати. Усередині порожнистий; не плутати зі строчками.")
GYRO_NOT = L("Giromitrin içerdiği kabul edilir; yenmemelidir. Kuzugöbeğiyle karıştırılabilir.",
             "Considered to contain gyromitrin; do not eat. Can be mistaken for morels.",
             "Gilt als gyromitrinhaltig; nicht essen. Mit Morcheln verwechselbar.",
             "Considérée comme contenant de la gyromitrine ; ne pas consommer. Confusion possible avec les morilles.",
             "Ritenuta contenere giromitrina; non consumare. Confondibile con le spugnole.",
             "Se considera que contiene giromitrina; no consumir. Puede confundirse con colmenillas.",
             "被认为含鹿花菌素，不可食用；易与羊肚菌混淆。",
             "Считается содержащим гиромитрин; не употреблять. Можно спутать со сморчками.",
             "Uważana za zawierającą gyromitrynę; nie jeść. Można pomylić ze smardzami.",
             "Вважається таким, що містить гіромітрин; не вживати. Можна сплутати зі зморшками.")
OMPH_NOT = L("Şiddetli kusma yapar; kütükte öbek hâlinde çıkan turuncu türler cantharellus ile karıştırılmamalıdır.",
             "Causes severe vomiting; do not confuse these clustered wood-growing species with chanterelles.",
             "Verursacht heftiges Erbrechen; nicht mit Pfifferlingen verwechseln.",
             "Provoque de forts vomissements ; ne pas confondre avec les chanterelles.",
             "Provoca vomito intenso; non confondere con i finferli.",
             "Provoca vómitos intensos; no confundir con rebozuelos.",
             "可引起剧烈呕吐；勿与鸡油菌混淆。",
             "Вызывает сильную рвоту; не путать с лисичками.",
             "Powoduje silne wymioty; nie mylić z kurkami.",
             "Спричиняє сильне блювання; не плутати з лисичками.")
KIRBOL_NOT = L("Kırmızı gözenekli ve maviye dönen boletler yenmemelidir; mide-bağırsak zehirlenmesi yapabilir.",
               "Red-pored, blue-staining boletes should not be eaten; may cause gastrointestinal poisoning.",
               "Rotporige, blauende Röhrlinge nicht essen; können Magen-Darm-Vergiftungen verursachen.",
               "Les bolets à pores rouges bleuissants ne doivent pas être consommés ; troubles digestifs possibles.",
               "I boleti a pori rossi che virano al blu non vanno consumati; possibili disturbi gastrointestinali.",
               "Los boletos de poros rojos que azulean no deben comerse; pueden causar trastornos digestivos.",
               "红孔且变蓝的牛肝菌不应食用，可致胃肠道中毒。",
               "Болеты с красными порами, синеющие на срезе, не употреблять; возможно отравление.",
               "Borowików o czerwonych porach, siniejących, nie należy jeść; możliwe zatrucie.",
               "Болети з червоними порами, що синіють, не вживати; можливе отруєння.")
YENIR_NOT = L("Yenir olarak bilinir; yalnızca kesin tanınırsa toplanmalı ve iyi pişirilmelidir.",
              "Reported as edible; collect only when identified with certainty and cook well.",
              "Gilt als essbar; nur sicher bestimmt sammeln und gut garen.",
              "Réputé comestible ; ne récolter que s'il est identifié avec certitude et bien cuire.",
              "Ritenuto commestibile; raccogliere solo se identificato con certezza e cuocere bene.",
              "Considerado comestible; recolectar solo con identificación segura y cocinar bien.",
              "据报道可食；仅在确定鉴定后采集，并须煮熟。",
              "Считается съедобным; собирать только при уверенном определении и хорошо проваривать.",
              "Uważany za jadalny; zbierać tylko przy pewnym oznaczeniu i dobrze gotować.",
              "Вважається їстівним; збирати лише за впевненого визначення й добре проварювати.")
AMAT_NOT = L("Amatoksin içerir; ölümcüldür. Belirtiler 6–24 saat sonra başlar, karaciğer ve böbrek yetmezliği yapar.",
             "Contains amatoxins; deadly. Symptoms begin after 6–24 hours, causing liver and kidney failure.",
             "Enthält Amatoxine; tödlich. Symptome nach 6–24 Stunden, Leber- und Nierenversagen.",
             "Contient des amatoxines ; mortel. Symptômes après 6 à 24 heures, insuffisance hépatique et rénale.",
             "Contiene amatossine; mortale. Sintomi dopo 6–24 ore, insufficienza epatica e renale.",
             "Contiene amatoxinas; mortal. Síntomas tras 6–24 horas, insuficiencia hepática y renal.",
             "含鹅膏毒素，致命。6–24小时后出现症状，导致肝肾衰竭。",
             "Содержит аматоксины; смертельно ядовит. Симптомы через 6–24 ч, печёночная и почечная недостаточность.",
             "Zawiera amatoksyny; śmiertelnie trujący. Objawy po 6–24 h, niewydolność wątroby i nerek.",
             "Містить аматоксини; смертельно отруйний. Симптоми через 6–24 год, печінкова й ниркова недостатність.")
BOCEK_NOT = L("Böceklerde parazittir; besin olarak kullanılmaz.", "Parasitic on insects; not used as food.",
              "Parasit auf Insekten; kein Speisepilz.", "Parasite d'insectes ; non comestible.", "Parassita di insetti; non commestibile.",
              "Parásito de insectos; no comestible.", "寄生于昆虫，不作食用。", "Паразит насекомых; не используется в пищу.",
              "Pasożyt owadów; niejadalny.", "Паразит комах; не вживається в їжу.")


def yap(T, ad_lat, y, bicim, renk, oz, yer, m, s, b="", sendrom="", n=None, ad=""):
    """Bir E-11 kaydı ekler. ad_lat aday listesindeki adla aynı olmalı (takım/familya oradan)."""
    assert ad_lat in TAX, ad_lat
    assert ad_lat not in HARIC, ad_lat
    takim, familya = TAX[ad_lat]
    sid = ad_lat.lower().replace(" ", "_")
    T.append(dict(id=sid, ad=ad, y=y, yer=yer, m=m, s=s, b=b, takim=takim, familya=familya,
                  d=tanim(bicim, renk, oz), n=n, sendrom=sendrom))
