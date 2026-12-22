package com.burakbaybas.mantartanima.data

import android.content.Context

/**
 * Bitki patojeni mantarlar (assets/patojen.tsv): Ekstralar > "Bitki Patojeni Mantarlar" bölümünün türleri.
 * Ana tanımlama ve ana Atlas bu türleri göstermez; bitki modu yalnızca bunlar arasından sonuç verir.
 */
object Pathogens {
    @Volatile private var groups: Map<String, String> = emptyMap()

    /** Tanıma modeli bu türleri biliyor mu (E-14 eğitimi gelene kadar hayır). */
    @Volatile var modelReady: Boolean = false
        private set

    fun load(context: Context) {
        if (groups.isNotEmpty()) return
        groups = runCatching {
            context.assets.open("patojen.tsv").bufferedReader(Charsets.UTF_8).readLines().drop(1)
                .filter { it.isNotBlank() }
                .associate { l -> l.split('\t').let { it[0] to it.getOrElse(1) { "" } } }
        }.getOrDefault(emptyMap())
        modelReady = runCatching {
            context.assets.open("labels.txt").bufferedReader().readLines().any { it.trim() in groups }
        }.getOrDefault(false)
    }

    fun isPathogen(id: String?): Boolean = id != null && id in groups

    val ids: Set<String> get() = groups.keys
}
