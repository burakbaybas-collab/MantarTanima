"""DGfM 2026 listeleri (Giftpilze nach Taxa, uneinheitlich bewertet, Positivliste) ve Liu vd. 2021 ile
karşılaştırma sonucu yenebilirlik düzeltmeleri. species.tsv, i18n notları ve details.tsv'yi günceller.
Kullanım: python training/dgfm_duzeltme.py"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from yeni_kayit_uygula import tsv, yaz
from yeni_kayit_sozluk import LANGS

A = "app/src/main/assets"
# id: (yeni yenebilirlik, sendrom ya da "", not kipi "yerine"/"once"/"sonra"/None, 10 dilde not)
D = {
    "chlorophyllum_brunneum": ("POISONOUS", "GI", "yerine", [
        "DGfM (2026) zehirli mantarlar listesindedir: mide-bağırsak zehirlenmesi yapar, yenmemelidir.",
        "Listed by the DGfM (2026) as poisonous: causes gastrointestinal poisoning; do not eat.",
        "Laut DGfM (2026) Giftpilz: verursacht Magen-Darm-Vergiftungen; nicht essen.",
        "Classé toxique par la DGfM (2026) : provoque des troubles gastro-intestinaux ; ne pas consommer.",
        "Indicato come velenoso dalla DGfM (2026): provoca disturbi gastrointestinali; non consumare.",
        "Considerado tóxico por la DGfM (2026): causa intoxicación gastrointestinal; no consumir.",
        "德国真菌学会（DGfM 2026）列为有毒：可引起胃肠道中毒，不可食用。",
        "По данным DGfM (2026) ядовит: вызывает желудочно-кишечное отравление; не употреблять.",
        "Według DGfM (2026) trujący: powoduje zatrucie żołądkowo-jelitowe; nie jeść.",
        "За даними DGfM (2026) отруйний: спричиняє шлунково-кишкове отруєння; не вживати."]),
    "amanita_citrina": ("POISONOUS", "GI", "yerine", [
        "Bufotenin içerir; özellikle çiğken mide-bağırsak zehirlenmesi yapar (DGfM 2026). Ölümcül köygöçürenle karıştırılabilir.",
        "Contains bufotenine; causes gastrointestinal poisoning, especially raw (DGfM 2026). Can be confused with the deadly death cap.",
        "Enthält Bufotenin; verursacht besonders roh Magen-Darm-Vergiftungen (DGfM 2026). Mit dem Grünen Knollenblätterpilz verwechselbar.",
        "Contient de la bufoténine ; toxique surtout cru (DGfM 2026). Confusion possible avec l'amanite phalloïde.",
        "Contiene bufotenina; tossica soprattutto cruda (DGfM 2026). Confondibile con l'Amanita phalloides.",
        "Contiene bufotenina; tóxica sobre todo cruda (DGfM 2026). Puede confundirse con la oronja verde.",
        "含蟾毒色胺，尤其生食可致胃肠道中毒（DGfM 2026）；易与致命的毒鹅膏混淆。",
        "Содержит буфотенин; вызывает отравление, особенно в сыром виде (DGfM 2026). Можно спутать с бледной поганкой.",
        "Zawiera bufoteninę; trujący zwłaszcza na surowo (DGfM 2026). Można pomylić z muchomorem zielonawym.",
        "Містить буфотенін; отруйний особливо сирим (DGfM 2026). Можна сплутати з блідою поганкою."]),
    "caloboletus_calopus": ("POISONOUS", "GI", "yerine", [
        "Çok acıdır ve mide-bağırsak zehirlenmesi yapar (DGfM 2026).",
        "Very bitter and causes gastrointestinal poisoning (DGfM 2026).",
        "Sehr bitter und verursacht Magen-Darm-Vergiftungen (DGfM 2026).",
        "Très amer et provoque des troubles gastro-intestinaux (DGfM 2026).",
        "Molto amaro e provoca disturbi gastrointestinali (DGfM 2026).",
        "Muy amargo y causa intoxicación gastrointestinal (DGfM 2026).",
        "味极苦，可引起胃肠道中毒（DGfM 2026）。",
        "Очень горький, вызывает желудочно-кишечное отравление (DGfM 2026).",
        "Bardzo gorzki, powoduje zatrucie żołądkowo-jelitowe (DGfM 2026).",
        "Дуже гіркий, спричиняє шлунково-кишкове отруєння (DGfM 2026)."]),
    "gymnopus_fusipes": ("POISONOUS", "GI", None, None),
    "psilocybe_coronilla": ("POISONOUS", "PSIKOAKTIF", "yerine", [
        "Sarhoşluk hâli yapabilir; psilosibin içeriği konusunda kaynaklar çelişkilidir (DGfM 2026).",
        "May cause intoxication; reports on its psilocybin content conflict (DGfM 2026).",
        "Kann Rauschzustände hervorrufen; widersprüchliche Angaben zum Psilocybingehalt (DGfM 2026).",
        "Peut provoquer une ivresse ; données contradictoires sur la psilocybine (DGfM 2026).",
        "Può provocare ebbrezza; dati contrastanti sulla psilocibina (DGfM 2026).",
        "Puede causar embriaguez; datos contradictorios sobre la psilocibina (DGfM 2026).",
        "可致类醉状态；关于其裸盖菇素含量的报道不一（DGfM 2026）。",
        "Может вызывать опьянение; данные о псилоцибине противоречивы (DGfM 2026).",
        "Może wywołać odurzenie; dane o psylocybinie są sprzeczne (DGfM 2026).",
        "Може спричиняти сп'яніння; дані про псилоцибін суперечливі (DGfM 2026)."]),
    "coprinellus_micaceus": ("EDIBLE_WITH_CAUTION", "", "yerine", [
        "Az miktarda koprin içerir: yemekten önceki ve sonraki günlerde alkol alınırsa kızarma ve çarpıntı yapabilir (DGfM 2026). Küçük ve çabuk bozulur; genç olanlar hemen pişirilmelidir.",
        "Contains small amounts of coprine: with alcohol in the days before or after the meal it may cause flushing and palpitations (DGfM 2026). Small and perishable; cook young ones at once.",
        "Enthält geringe Mengen Coprin: mit Alkohol vor oder nach der Mahlzeit sind Hautrötung und Herzklopfen möglich (DGfM 2026). Klein und leicht verderblich; jung sofort zubereiten.",
        "Contient un peu de coprine : avec de l'alcool avant ou après le repas, rougeurs et palpitations possibles (DGfM 2026). Petit et périssable ; cuire les jeunes aussitôt.",
        "Contiene poca coprina: con alcol prima o dopo il pasto possibili vampate e palpitazioni (DGfM 2026). Piccolo e deperibile; cuocere subito i giovani.",
        "Contiene poca coprina: con alcohol antes o después de la comida puede causar rubor y palpitaciones (DGfM 2026). Pequeño y perecedero; cocinar enseguida los jóvenes.",
        "含少量鬼伞素：进食前后数日饮酒可致面红、心悸（DGfM 2026）。个体小、易变质，幼菇应立即烹调。",
        "Содержит немного коприна: с алкоголем до или после еды возможны покраснение и сердцебиение (DGfM 2026). Мелкий и быстро портится; молодые сразу готовить.",
        "Zawiera niewiele kopryny: z alkoholem przed lub po posiłku możliwe zaczerwienienie i kołatanie serca (DGfM 2026). Drobny i nietrwały; młode od razu przyrządzić.",
        "Містить трохи коприну: з алкоголем до або після їжі можливі почервоніння й серцебиття (DGfM 2026). Дрібний і швидко псується; молоді одразу готувати."]),
    "agrocybe_praecox": ("EDIBLE_WITH_CAUTION", "", "once", [
        "Ara sıra mide-bağırsak rahatsızlığı yapar (DGfM 2026).",
        "Occasionally causes gastrointestinal upset (DGfM 2026).",
        "Gelegentlich Magen-Darm-Beschwerden (DGfM 2026).",
        "Provoque parfois des troubles digestifs (DGfM 2026).",
        "Occasionalmente provoca disturbi gastrointestinali (DGfM 2026).",
        "Ocasionalmente causa molestias digestivas (DGfM 2026).",
        "偶可引起胃肠不适（DGfM 2026）。",
        "Иногда вызывает расстройство пищеварения (DGfM 2026).",
        "Czasami powoduje dolegliwości żołądkowo-jelitowe (DGfM 2026).",
        "Іноді спричиняє розлади травлення (DGfM 2026)."]),
    "pholiota_squarrosoides": ("INEDIBLE", "", "yerine", [
        "Yenir diye bilinse de derlenen tüketim kayıtlarının bir kısmında zehirlenme bildirilmiştir (Liu vd. 2021); tüketilmesi önerilmez.",
        "Although reported as edible, some compiled consumption records report poisoning (Liu et al. 2021); not recommended for eating.",
        "Obwohl als essbar genannt, berichten manche Verzehrberichte von Vergiftungen (Liu et al. 2021); vom Verzehr wird abgeraten.",
        "Bien que dit comestible, certains rapports signalent des intoxications (Liu et al. 2021) ; déconseillé.",
        "Pur ritenuto commestibile, alcune segnalazioni riportano intossicazioni (Liu et al. 2021); sconsigliato.",
        "Aunque se cita como comestible, algunos registros señalan intoxicaciones (Liu et al. 2021); no recomendado.",
        "虽有可食记载，但部分食用记录报告中毒（Liu 等 2021），不建议食用。",
        "Хотя упоминается как съедобный, в части отчётов есть отравления (Liu et al. 2021); не рекомендуется.",
        "Choć podawany jako jadalny, część raportów opisuje zatrucia (Liu i in. 2021); nie zaleca się spożycia.",
        "Хоча згадується як їстівний, у частині звітів є отруєння (Liu та ін. 2021); не рекомендується."]),
    "clitocybe_nebularis": ("INEDIBLE", "", "sonra", [
        "Hücreye zararlı nebularin içerir; kanserojenlik şüphesi bulunur (DGfM 2026).",
        "Contains cytotoxic nebularine; suspected carcinogen (DGfM 2026).",
        "Enthält zytotoxisches Nebularin; Verdacht auf Kanzerogenität (DGfM 2026).",
        "Contient de la nébularine cytotoxique ; cancérogène suspecté (DGfM 2026).",
        "Contiene nebularina citotossica; sospetto cancerogeno (DGfM 2026).",
        "Contiene nebularina citotóxica; posible cancerígeno (DGfM 2026).",
        "含细胞毒性的水粉蕈素，疑有致癌性（DGfM 2026）。",
        "Содержит цитотоксичный небуларин; подозревается канцерогенность (DGfM 2026).",
        "Zawiera cytotoksyczną nebularynę; podejrzenie rakotwórczości (DGfM 2026).",
        "Містить цитотоксичний небуларин; підозра на канцерогенність (DGfM 2026)."]),
}


def birlestir(eski, yeni, kip):
    if kip == "yerine" or not eski:
        return yeni
    return (yeni + " " + eski) if kip == "once" else (eski + " " + yeni)


def main():
    rows = tsv(f"{A}/species.tsv")
    h = rows[0]
    ei, ni, di = h.index("edibility"), h.index("note"), h.index("description")
    desc = {}
    for r in rows[1:]:
        if r[0] in D:
            y, _, kip, n = D[r[0]]
            r[ei] = y
            if kip:
                r[ni] = birlestir(r[ni], n[0], kip)
            desc[r[0]] = r[di]
    yaz(f"{A}/species.tsv", rows)
    for i, lang in enumerate(LANGS, start=1):
        rr = tsv(f"{A}/i18n/{lang}/species.tsv")
        hi = rr[0].index("note")
        for r in rr[1:]:
            if r[0] in D and D[r[0]][2]:
                r[hi] = birlestir(r[hi], D[r[0]][3][i], D[r[0]][2])
        yaz(f"{A}/i18n/{lang}/species.tsv", rr)
    det = tsv(f"{A}/details.tsv")
    have = {r[0]: r for r in det[1:]}
    for sid, (y, s, _, _) in D.items():
        if y in ("POISONOUS", "DEADLY"):
            if sid in have:
                while len(have[sid]) < 7:
                    have[sid].append("")
                have[sid][6] = s
            else:
                det.append([sid, desc[sid], "", "", "", "", s])
    yaz(f"{A}/details.tsv", det)
    print(len(D), "tür güncellendi")


if __name__ == "__main__":
    main()
