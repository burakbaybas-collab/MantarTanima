package com.burakbaybas.mantartanima.data

import android.content.Context
import com.burakbaybas.mantartanima.classifier.Prediction

/**
 * Aynı türü gösteren iki model etiketi (assets/birlesik_turler.tsv: takma -> asıl). Takma etiketin olasılığı
 * asıl etikete eklenir, takma etiket sonuçlardan ve atlastan çıkar. Model yeniden eğitilene kadar geçerlidir.
 */
object Merged {
    private var map: Map<String, String>? = null

    fun aliases(c: Context): Map<String, String> = map ?: synchronized(this) {
        map ?: runCatching {
            c.assets.open("birlesik_turler.tsv").bufferedReader(Charsets.UTF_8).useLines { lines ->
                lines.drop(1).mapNotNull { l -> l.split('\t').takeIf { it.size >= 2 }?.let { it[0].trim() to it[1].trim() } }.toMap()
            }
        }.getOrDefault(emptyMap()).also { map = it }
    }

    fun merge(c: Context, preds: List<Prediction>): List<Prediction> {
        val a = aliases(c)
        if (a.isEmpty()) return preds
        val add = mutableMapOf<String, Float>()
        preds.forEach { p -> a[p.label]?.let { add[it] = (add[it] ?: 0f) + p.confidence } }
        return preds.filter { it.label !in a }.map { p -> add[p.label]?.let { p.copy(confidence = p.confidence + it) } ?: p }
            .sortedByDescending { it.confidence }
    }
}
