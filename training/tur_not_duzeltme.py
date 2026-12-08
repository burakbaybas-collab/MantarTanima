"""Mevcut türlerin notlarına kaynak karşılaştırmasından gelen düzeltmeler (species.tsv ve i18n/*/species.tsv 'note').
Dil sırası: tr, en, de, fr, it, es, zh, ru, pl, uk."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from yeni_kayit_uygula import tsv, yaz, A
from yeni_kayit_sozluk import LANGS

NOT = {
    "astraeus_hygrometricus": [
        "Avrupa'daki örnekler sert ve yenmez. Güneydoğu Asya'da genç, içi beyaz akrabaları (A. odoratus, A. asiaticus) sevilerek yenir (Mortimer vd. 2014); ayrımı zordur.",
        "European specimens are tough and inedible. Young, white-fleshed Asian relatives (A. odoratus, A. asiaticus) are popular edibles in Southeast Asia (Mortimer et al. 2014); they are hard to tell apart.",
        "Europäische Fruchtkörper sind zäh und ungenießbar. Junge, innen weiße asiatische Verwandte (A. odoratus, A. asiaticus) werden in Südostasien gern gegessen; schwer zu unterscheiden.",
        "Les exemplaires européens sont coriaces et non comestibles. De jeunes parents asiatiques à chair blanche (A. odoratus, A. asiaticus) sont prisés en Asie du Sud-Est ; difficiles à distinguer.",
        "Gli esemplari europei sono coriacei e non commestibili. Parenti asiatici giovani a carne bianca (A. odoratus, A. asiaticus) sono apprezzati nel Sud-est asiatico; difficili da distinguere.",
        "Los ejemplares europeos son correosos y no comestibles. Parientes asiáticos jóvenes de carne blanca (A. odoratus, A. asiaticus) se comen en el Sudeste Asiático; difíciles de distinguir.",
        "欧洲标本坚韧不可食。东南亚的幼嫩白肉近缘种（A. odoratus、A. asiaticus）是受欢迎的食用菌，二者难以区分。",
        "Европейские экземпляры жёсткие и несъедобны. Молодые белые внутри азиатские родственники (A. odoratus, A. asiaticus) популярны в Юго-Восточной Азии; различить трудно.",
        "Okazy europejskie są łykowate i niejadalne. Młode, białe w środku azjatyckie krewniaki (A. odoratus, A. asiaticus) są cenione w Azji Płd.-Wsch.; trudno je odróżnić.",
        "Європейські екземпляри жорсткі й неїстівні. Молоді білі всередині азійські родичі (A. odoratus, A. asiaticus) популярні в Південно-Східній Азії; розрізнити важко."],
    "volvariella_volvacea": [
        "Yumurta evresinde ölümcül Amanita'lara benzer; doğada toplanmamalıdır. Spor izi pembedir (ölümcül Amanita'larda beyaz); Güneydoğu Asya'da bu karışma çok zehirlenmeye yol açmıştır (Mortimer vd. 2014).",
        "At the egg stage it resembles deadly Amanitas; do not collect in the wild. Its spore print is pink (white in deadly Amanitas); this confusion has caused many poisonings in Southeast Asia (Mortimer et al. 2014).",
        "Im Eistadium tödlichen Wulstlingen ähnlich; nicht wild sammeln. Sporenpulver rosa (bei tödlichen Amanita weiß); in Südostasien häufige Vergiftungsursache.",
        "Au stade œuf, ressemble aux amanites mortelles ; ne pas récolter dans la nature. Sporée rose (blanche chez les amanites mortelles) ; confusion fréquente en Asie du Sud-Est.",
        "Allo stadio di uovo somiglia alle amanite mortali; non raccogliere in natura. Sporata rosa (bianca nelle amanite mortali); confusione frequente nel Sud-est asiatico.",
        "En fase de huevo se parece a las amanitas mortales; no recolectar en la naturaleza. Esporada rosa (blanca en las amanitas mortales); confusión frecuente en el Sudeste Asiático.",
        "菌蕾期似致命鹅膏，勿野外采集。其孢子印为粉色（致命鹅膏为白色）；在东南亚此混淆曾导致大量中毒。",
        "В стадии «яйца» похож на смертельные мухоморы; в природе не собирать. Споровый порошок розовый (у смертельных мухоморов белый); в Юго-Восточной Азии частая причина отравлений.",
        "W stadium jaja przypomina śmiertelne muchomory; nie zbierać w naturze. Wysyp zarodników różowy (u śmiertelnych muchomorów biały); częsta przyczyna zatruć w Azji Płd.-Wsch.",
        "У стадії «яйця» схожий на смертельні мухомори; у природі не збирати. Споровий порошок рожевий (у смертельних мухоморів білий); у Південно-Східній Азії часта причина отруєнь."],
}


def main():
    p = f"{A}/species.tsv"
    rows = tsv(p)
    col = rows[0].index("note")
    for r in rows[1:]:
        if r[0] in NOT:
            r[col] = NOT[r[0]][0]
    yaz(p, rows)
    for i, lang in enumerate(LANGS, start=1):
        p = f"{A}/i18n/{lang}/species.tsv"
        rows = tsv(p)
        col = rows[0].index("note")
        for r in rows[1:]:
            if r[0] in NOT:
                while len(r) <= col:
                    r.append("")
                r[col] = NOT[r[0]][i]
        yaz(p, rows)
    print(f"{len(NOT)} türün notu güncellendi")


if __name__ == "__main__":
    main()
