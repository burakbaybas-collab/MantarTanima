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
    )
    fun of(id: String?): String? = id?.let { map[it] }
}
