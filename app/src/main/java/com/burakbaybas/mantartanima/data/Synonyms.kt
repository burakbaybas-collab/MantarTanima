package com.burakbaybas.mantartanima.data

/**
 * Bilimsel ad değişiklikleri: model ve iNaturalist güncel adı kullanır, birçok kaynak ve kitap eski adı.
 * Örn. Cortinarius cinsi 2022'de bölündü (Phlegmacium, Calonarius, Thaxterogaster...).
 */
object Synonyms {
    private val map = mapOf(
        "phlegmacium_olidum" to "Cortinarius olidus",
        "phlegmacium_triumphans" to "Cortinarius triumphans",
        "calonarius_elegantior" to "Cortinarius elegantior",
        "calonarius_rufo_olivaceus" to "Cortinarius rufoolivaceus",
        "thaxterogaster_barbatus" to "Cortinarius barbatus",
        "thaxterogaster_purpurascens" to "Cortinarius purpurascens",
        "thaxterogaster_scaurus" to "Cortinarius scaurus",
        "cyclocybe_aegerita" to "Cyclocybe aegerita",
        "lepista_nuda" to "Lepista nuda",
        "lepista_saeva" to "Lepista saeva",
        "clitocybe_dealbata" to "Clitocybe dealbata",
        "leucoagaricus_leucothites" to "Leucoagaricus leucothites",
        "clavulina_cristata" to "Clavulina cristata",
        "leucopaxillus_giganteus" to "Leucopaxillus giganteus",
        "lepista_sordida" to "Lepista sordida",
        "psathyrella_candolleana" to "Psathyrella candolleana",
        "panaeolina_foenisecii" to "Panaeolina foenisecii",
        "mucidula_mucida" to "Mucidula mucida",
        "hymenopellis_radicata" to "Hymenopellis radicata",
        "daedalea_quercina" to "Daedalea quercina",
        "gyromitra_infula" to "Gyromitra infula",
        "psilocybe_coronilla" to "Psilocybe coronilla",
        "phlebia_tremellosa" to "Phlebia tremellosa",
        "lenzites_betulinus" to "Lenzites betulinus",
        "daedalea_xantha" to "Daedalea xantha",
        "bovistella_utriformis" to "Bovistella utriformis",
        "plicaturopsis_crispa" to "Plicaturopsis crispa",
        "schizopora_paradoxa" to "Schizopora paradoxa",
        "gloeophyllum_odoratum" to "Gloeophyllum odoratum",
        "geastrum_nanum" to "Geastrum nanum",
        "cantharellus_cinereus" to "Cantharellus cinereus",
        "cantharellus_melanoxeros" to "Cantharellus melanoxeros",
        "cortinarius_anserinus" to "Cortinarius anserinus",
        "cortinarius_glaucopus" to "Cortinarius glaucopus",
        "cortinarius_praestans" to "Cortinarius praestans",
        "cortinarius_renidens" to "Cortinarius renidens",
        "inocybe_whitei" to "Inocybe whitei",
        "entoloma_sordidulum" to "Entoloma sordidulum",
        "clitopilus_geminus" to "Clitopilus geminus",
        "clitocella_mundula" to "Clitocella mundula",
        "leucoagaricus_nympharum" to "Leucoagaricus nympharum",
        "conocybe_aporos" to "Conocybe aporos",
        "pholiota_carbonaria" to "Pholiota carbonaria",
        "clitocybe_metachroa" to "Clitocybe metachroa",
        "clitocybe_phyllophila" to "Clitocybe phyllophila",
        "laccaria_macrocystidiata" to "Laccaria macrocystidiata",
        "lichenomphalia_umbellifera" to "Lichenomphalia umbellifera",
        "marasmiellus_luxurians" to "Marasmiellus luxurians",
        "gyromitra_gigas" to "Gyromitra gigas",
        "discina_brunnea" to "Discina brunnea",
        "pholiota_populnea" to "Pholiota populnea",
        "amanita_vittadinii" to "Amanita vittadinii",
        "psathyrella_uliginicola" to "Psathyrella uliginicola",
        "panus_neostrigosus" to "Panus neostrigosus",
        "podofomes_mollis" to "Podofomes mollis",
        "neoantrodia_serialis" to "Neoantrodia serialis",
        "cortinarius_caerulescens" to "Cortinarius caerulescens",
        "clitocybe_mediterranea" to "Clitocybe mediterranea",
        "trametes_trogii" to "Trametes trogii",
        "conocybe_arrhenii" to "Conocybe arrhenii",
        "fomitopsis_officinalis" to "Fomitopsis officinalis",
        "leucoagaricus_badhamii" to "Leucoagaricus badhamii",
        "vitreoporus_dichrous" to "Vitreoporus dichrous",
        "cortinarius_largus" to "Cortinarius largus",
        "oxyporus_corticola" to "Oxyporus corticola",
        "xanthoporia_radiata" to "Xanthoporia radiata",
        "oxyporus_populinus" to "Oxyporus populinus",
        "conocybe_rugosa" to "Conocybe rugosa",
        "hygrophorus_latitabundus" to "Hygrophorus latitabundus",
        "phaeolepiota_aurea" to "Phaeolepiota aurea",
        "psathyrella_longipes" to "Psathyrella longipes",
        "neolentinus_cyathiformis" to "Neolentinus cyathiformis",
        "albatrellus_confluens" to "Albatrellus confluens",
        "postia_stiptica" to "Postia stiptica",
        "lepista_irina" to "Lepista irina",
        "cheimonophyllum_candidissimum" to "Cheimonophyllum candidissimum",
        "cortinarius_varius" to "Cortinarius varius",
        "clitocybe_rivulosa" to "Clitocybe rivulosa",
    )
    /** Eski bilimsel ad (uygulama güncel iNaturalist adını kullanır; Ara 2026, training/isim_inat.tsv). */
    fun of(id: String?): String? = id?.let { map[it] }
    /** Eski olmayan ama yaygın kullanılan diğer bilimsel adlar (eş anlamlılar). */
    private val alt = mapOf(
        "hapalopilus_rutilans" to "Hapalopilus nidulans",
        "tricholoma_batschii" to "Tricholoma fracticum (Avrupa kaynaklarında)",
    )
    fun currentOf(id: String?): String? = null
    /** Gösterim: ("Eski adı" | "Diğer adı", ad) */
    fun label(id: String?): Pair<String, String>? =
        of(id)?.let { "Eski adı" to it } ?: id?.let { alt[it] }?.let { "Diğer adı" to it }
}
