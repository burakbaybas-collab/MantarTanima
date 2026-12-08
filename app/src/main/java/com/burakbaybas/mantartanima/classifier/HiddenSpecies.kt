package com.burakbaybas.mantartanima.classifier

import android.content.Context

/**
 * Modelde bulunan ama uygulamada gösterilmeyen türler (assets/gizli_turler.txt): mantar toplayıcıyı
 * ilgilendirmeyen bitki ve liken patojenleri. Sonuç listesinden çıkarılırlar; olasılıklar yeniden
 * dağıtılmaz, böylece kalan türlerin güven değeri olduğundan yüksek görünmez.
 */
object HiddenSpecies {
    @Volatile private var ids: Set<String>? = null

    fun ids(context: Context): Set<String> = ids ?: runCatching {
        context.assets.open("gizli_turler.txt").bufferedReader().readLines().map { it.trim() }.filter { it.isNotEmpty() }.toSet()
    }.getOrDefault(emptySet()).also { ids = it }
}
