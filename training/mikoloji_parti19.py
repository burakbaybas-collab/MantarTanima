"""Mikolojik kartlar, 19. parti: küçük saprotrof lamelliler – Mycena, Marasmius, Gymnopus, Collybiopsis, Hemimycena, Atheniella, Roridomyces.
Tür tablosundaki tanım, yer ve mevsim alanları cins düzeyindeki biçim bilgisiyle birleştirilir. TASLAK; spor ölçüsü yazılmamıştır."""
import csv
import os

from mikoloji_parti10 import k, YOK, SAP

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

AUTH = {
    "mycena_galericulata": "(Scop.) Gray", "mycena_haematopus": "(Pers.) P. Kumm.", "mycena_seynii": "Quél.", "mycena_renati": "Quél.",
    "mycena_leptocephala": "(Pers.) Gillet", "mycena_epipterygia": "(Scop.) Gray", "mycena_sanguinolenta": "(Alb. & Schwein.) P. Kumm.",
    "mycena_pseudocorticola": "Kühner", "mycena_meliigena": "(Berk. & Cooke) Sacc.", "mycena_amicta": "(Fr.) Quél.", "mycena_aetites": "(Fr.) Quél.",
    "mycena_vitilis": "(Fr.) Quél.", "mycena_crocata": "(Schrad.) P. Kumm.", "mycena_tenerrima": "(Berk.) Quél.", "mycena_purpureofusca": "(Peck) Sacc.",
    "mycena_filopes": "(Bull.) P. Kumm.", "mycena_galopus": "(Pers.) P. Kumm.", "mycena_zephirus": "(Fr.) P. Kumm.", "mycena_rosella": "(Fr.) P. Kumm.",
    "mycena_aurantiomarginata": "(Fr.) Quél.", "mycena_abramsii": "(Murrill) Murrill", "mycena_metata": "(Secr. ex Fr.) P. Kumm.",
    "mycena_plumipes": "(Kalchbr.) P.-A. Moreau", "mycena_capillaripes": "Peck", "mycena_silvaenigrae": "Maas Geest. & Schwöbel",
    "mycena_inclinata": "(Fr.) Quél.", "mycena_polygramma": "(Bull.) Gray", "mycena_corticola": "(Pers.) Gray", "mycena_vulgaris": "(Pers.) P. Kumm.",
    "mycena_stipata": "Maas Geest. & Schwöbel", "mycena_olivaceomarginata": "(Massee) Massee", "mycena_acicula": "(Schaeff.) P. Kumm.",
    "mycena_arcangeliana": "Bres.", "mycena_capillaris": "(Schumach.) P. Kumm.", "mycena_citrinomarginata": "Gillet", "mycena_clavicularis": "(Fr.) Gillet",
    "mycena_laevigata": "(Lasch) Gillet", "mycena_megaspora": "Kauffman", "mycena_pterigena": "(Fr.) P. Kumm.", "mycena_rubromarginata": "(Fr.) P. Kumm.",
    "mycena_stylobates": "(Pers.) P. Kumm.", "mycena_tintinnabulum": "(Paulet) Quél.", "mycena_viridimarginata": "P. Karst.", "mycena_belliae": "(Johnst.) P.D. Orton",
    "mycena_chlorantha": "(Fr.) P. Kumm.", "mycena_clavularis": "(Batsch) Sacc.", "mycena_crocea": "Maas Geest.", "mycena_erubescens": "Höhn.",
    "mycena_interrupta": "(Berk.) Sacc.", "mycena_juniperina": "Aronsen", "mycena_maculata": "P. Karst.", "mycena_niveipes": "(Murrill) Murrill",
    "mycena_overholtsii": "A.H. Sm. & Solheim", "mycena_subcaerulea": "(Peck) Sacc.",
    "gymnopus_brassicolens": "(Romagn.) Antonín & Noordel.", "gymnopus_androsaceus": "(L.) Della Magg. & Trassin.", "gymnopus_fusipes": "(Bull.) Gray",
    "gymnopus_aquosus": "(Bull.) Antonín & Noordel.", "gymnopus_erythropus": "(Pers.) Antonín, Halling & Noordel.", "gymnopus_foetidus": "(Sowerby) P.M. Kirk",
    "gymnopus_ocior": "(Pers.) Antonín & Noordel.", "gymnopus_iocephalus": "(Berk. & M.A. Curtis) Halling", "gymnopus_montagnei": "(Berk.) Redhead",
    "gymnopus_semihirtipes": "(Peck) Halling", "gymnopus_subsulphureus": "(Peck) Murrill",
    "collybiopsis_ramealis": "(Bull.) Millsp.", "collybiopsis_peronata": "(Bolton) R.H. Petersen", "collybiopsis_confluens": "(Pers.) R.H. Petersen",
    "collybiopsis_quercophila": "(Pouzar) R.H. Petersen", "collybiopsis_vaillantii": "(Pers.) R.H. Petersen", "collybiopsis_biformis": "(Peck) R.H. Petersen",
    "collybiopsis_dichroa": "(Berk. & M.A. Curtis) R.H. Petersen",
    "marasmius_hudsonii": "(Pers.) Fr.", "marasmius_rotula": "(Scop.) Fr.", "marasmius_wynneae": "Berk. & Broome", "marasmius_bulliardii": "Quél.",
    "marasmius_siccus": "(Schwein.) Fr.", "marasmius_epiphyllus": "(Pers.) Fr.", "marasmius_cohaerens": "(Pers.) Cooke & Quél.", "marasmius_curreyi": "Berk. & Broome",
    "marasmius_epiphylloides": "(Rea) Sacc. & Trotter", "marasmius_torquescens": "Quél.", "marasmius_wettsteinii": "Sacc. & P. Syd.", "marasmius_capillaris": "Morgan",
    "marasmius_haematocephalus": "(Mont.) Fr.", "marasmius_plicatulus": "Peck", "marasmius_strictipes": "(Peck) Singer",
    "hemimycena_lactea": "(Pers.) Singer", "hemimycena_candida": "(Bres.) Singer", "roridomyces_roridus": "(Fr.) Rexer",
    "atheniella_adonis": "(Bull.) Redhead, Moncalvo, Vilgalys, Desjardin & B.A. Perry",
    "atheniella_flavoalba": "(Fr.) Redhead, Moncalvo, Vilgalys, Desjardin & B.A. Perry",
}
CINS = {
    "mycena": ("0,5–4 cm; çan ya da konik, kenarı çizgili.", "Sapa bağlı; beyaz – gri ya da pembemsi.", "İnce, kırılgan, içi boş; tabanı çoğu zaman beyaz tüylü.",
               "Spor izi beyaz. Sporlar çoğu türde amiloid.", "Yenmez; çok küçük ve az etlidir. Mycena cinsinde muskarin içeren türler (M. pura grubu) vardır."),
    "marasmius": ("0,3–4 cm; şemsiye ya da paraşüt biçimli, çoğu zaman oluklu.", "Seyrek; bazı türlerde sapı saran bir halkaya (kollaryum) bağlı.",
                  "Kıl gibi ince ve sert, çoğu zaman koyu ve parlak.", "Spor izi beyaz.", "Yenmez; küçük ve sert yapılıdır. Kuruyunca büzülür, nemlenince yeniden açılır."),
    "gymnopus": ("2–6 cm; dışbükey-düz, kuruyunca açılır.", "Sapa bağlı ya da serbest; krem, sık.", "Sert, lifli, çoğu zaman koyu tabanlı.",
                 "Spor izi beyaz-krem.", "Yenmez sayılır; az etlidir."),
    "collybiopsis": ("1–4 cm; dışbükey, kuruyunca açılır.", "Sapa bağlı; krem.", "İnce, sert, çoğu zaman tüylü ya da koyu.", "Spor izi beyaz.",
                     "Yenmez sayılır; küçük ve sert yapılıdır."),
    "hemimycena": ("0,3–1 cm; beyaz, çan biçimli.", "Seyrek, beyaz.", "Çok ince, beyaz.", "Spor izi beyaz.", "Yenmez; çok küçüktür."),
    "atheniella": ("0,5–2 cm; çan biçimli, kenarı çizgili.", "Sapa bağlı; beyaz-krem.", "İnce, beyaz ya da açık renkli.", "Spor izi beyaz.", "Yenmez; çok küçüktür."),
    "roridomyces": ("0,5–1,5 cm; krem.", "Seyrek, beyaz.", "Kalın, jelatinimsi kılıfla kaplı, yapışkan.", "Spor izi beyaz.", "Yenmez; çok küçüktür."),
}
OZEL = {
    "collybiopsis_peronata": "Yenmez; yakıcı tadı vardır, özellikle çiğken mide-bağırsak zehirlenmesi yapar (BfR 2005).",
    "gymnopus_fusipes": "DGfM (2026) zehirli mantarlar listesindedir: mide-bağırsak zehirlenmesi yapar.",
    "gymnopus_brassicolens": "Yenmez; çürük lahana kokusu vardır.",
    "gymnopus_foetidus": "Yenmez; kötü kokuludur.",
}


def ekle(kart):
    rows = {r["id"]: r for r in csv.DictReader(open(os.path.join(ROOT, "app/src/main/assets/species.tsv"), encoding="utf-8"), delimiter="\t")}
    for sid, a in AUTH.items():
        r = rows.get(sid)
        if not r:
            continue
        cap, gills, stem, spores, note = CINS[sid.split("_")[0]]
        tox = "Mide-bağırsak tahriş edici maddeler" if sid in ("gymnopus_fusipes", "collybiopsis_peronata") else YOK
        k(kart, sid, a, cap + " " + r["description"], gills, stem, YOK, YOK, "İnce.", spores, SAP,
          r["habitat"], r["season"] or "Yaz–sonbahar", OZEL.get(sid, note), toxins=tox)
