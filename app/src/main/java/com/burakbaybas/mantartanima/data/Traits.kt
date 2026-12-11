package com.burakbaybas.mantartanima.data

import android.content.Context
import com.burakbaybas.mantartanima.classifier.Prediction

/**
 * Model emin değilken ilk adaylar arasında ayırt edici soru (assets/ozellikler.tsv: halka, volva, lamel, odun, sari).
 * Bir soru, adayların olasılık kütlesini en dengeli ikiye bölen özellikten seçilir. Cevap adayları yeniden
 * ağırlıklandırır; hiçbir aday silinmez ve zehirli / ölümcül adaylar yarıdan aşağı düşürülmez.
 */
object Traits {
    /** Türkçe soru metni (ui.tsv'de çevrili) */
    enum class Key(val question: String) {
        LAMEL("Şapkanın altında ince yapraklar (lameller) var mı?"),
        HALKA("Sapın üst kısmında zar ya da etek biçiminde bir halka var mı?"),
        VOLVA("Sapın dibinde, toprağın içinde torba biçiminde bir volva var mı?"),
        ODUN("Mantar odun, kütük ya da ağaç gövdesi üzerinde mi büyüyor?"),
        /** Yalnızca Agaricus adayları arasında: zehirli Xanthodermatei seksiyonunu yenen türlerden ayırır */
        SARI("Sapın dibini kesin: kesik yüzey hemen parlak sarıya dönüyor ve mürekkep gibi kokuyor mu?"),
    }

    private var table: Map<String, Map<Key, Boolean>> = emptyMap()
    private var loaded = false

    @Synchronized
    fun ensure(c: Context) {
        if (loaded) return
        loaded = true
        table = runCatching {
            c.assets.open("ozellikler.tsv").bufferedReader(Charsets.UTF_8).useLines { lines ->
                lines.drop(1).mapNotNull { l ->
                    val p = l.split('\t')
                    if (p.size < 5) return@mapNotNull null
                    val m = mutableMapOf<Key, Boolean>()
                    listOf(Key.HALKA to p[1], Key.VOLVA to p[2], Key.LAMEL to p[3], Key.ODUN to p[4], Key.SARI to p.getOrElse(5) { "" }).forEach { (k, v) ->
                        if (v == "1") m[k] = true else if (v == "0") m[k] = false
                    }
                    p[0] to m
                }.toMap()
            }
        }.getOrDefault(emptyMap())
    }

    const val UNSURE = 0.6f
    private const val MISMATCH = 0.15f
    private const val DANGER_FLOOR = 0.5f
    const val MAX_QUESTIONS = 2

    /** Sorulacak en iyi özellik; anlamlı bir ayrım yoksa null. */
    fun best(cands: List<Prediction>, asked: Set<Key>): Key? {
        val total = cands.sumOf { it.confidence.toDouble() }
        if (total <= 0) return null
        var bestKey: Key? = null
        var bestScore = 0.0
        for (k in Key.entries) {
            if (k in asked) continue
            var yes = 0.0; var no = 0.0
            cands.forEach { p -> when (table[p.label]?.get(k)) { true -> yes += p.confidence; false -> no += p.confidence; null -> {} } }
            // Özelliği bilinen kütle yeterli olmalı ve iki taraf da gerçekten temsil edilmeli
            if ((yes + no) / total < 0.7) continue
            val score = minOf(yes, no) / total
            if (score > bestScore) { bestScore = score; bestKey = k }
        }
        return if (bestScore >= 0.12) bestKey else null
    }

    fun apply(cands: List<Prediction>, k: Key, answerYes: Boolean): List<Prediction> {
        val w = cands.map { p ->
            val v = table[p.label]?.get(k)
            val mult = when {
                v == null || v == answerYes -> 1f
                SpeciesCatalog.find(p.label)?.edibility.let { it == Edibility.POISONOUS || it == Edibility.DEADLY } -> DANGER_FLOOR
                else -> MISMATCH
            }
            p.copy(confidence = p.confidence * mult)
        }
        val s = w.sumOf { it.confidence.toDouble() }.toFloat().takeIf { it > 0f } ?: 1f
        // Toplam olasılık soru öncesiyle aynı kalsın (diğer türlerin payı korunur)
        val before = cands.sumOf { it.confidence.toDouble() }.toFloat()
        return w.map { it.copy(confidence = it.confidence / s * before) }.sortedByDescending { it.confidence }
    }
}
