package com.burakbaybas.mantartanima.classifier

import kotlin.math.exp
import kotlin.math.ln

/**
 * Tanımanın Android'den bağımsız matematiği: kalibrasyon, üç fotoğrafın birleştirilmesi ve
 * "fotoğraflar farklı mantarlara ait" kontrolü. Telefon ve model olmadan birim testlerle denenebilsin
 * diye [TfliteClassifier]'dan ayrıldı (app/src/test/.../FusionTest.kt).
 */
object Fusion {
    /** Bir fotoğrafın kendi ailesinden "emin" sayılması için gereken olasılık. 0,5'te kararsız fotoğraflar
     *  (ör. bir foto %58 Amanitaceae, diğeri %57 Mycenaceae) "farklı mantar" sayılıyordu; artık
     *  yalnızca iki fotoğraf da ayrı ayrı belirgin şekilde emin olduğunda uyarı verilir. */
    const val SURE = 0.75f

    /** Fotoğrafların ortalamasında bir tür bu kadar öne çıkıyorsa çelişki uyarısı verilmez. */
    const val OVERALL_SURE = 0.5f

    /** Diğer fotoğrafın ailesine verilen olasılık bundan düşükse, iki fotoğraf birbiriyle çelişiyor sayılır. */
    const val CROSS = 0.05f

    data class Result(
        val predictions: List<Prediction>,
        val photoGuesses: List<Prediction>,
        val photosDisagree: Boolean,
    )

    fun looksLikeProbabilities(values: FloatArray): Boolean =
        values.all { it in 0f..1f } && values.sum() in 0.98f..1.02f

    fun softmax(values: FloatArray): FloatArray {
        val max = values.maxOrNull() ?: 0f
        val exps = values.map { exp((it - max).toDouble()) }
        val sum = exps.sum()
        return FloatArray(values.size) { (exps[it] / sum).toFloat() }
    }

    /** Model çıktısı -> sıcaklıkla kalibre edilmiş olasılık. Model olasılık veriyorsa log(p) logit yerine kullanılır. */
    fun calibrate(raw: FloatArray, temperature: Float): FloatArray {
        val logits = if (looksLikeProbabilities(raw)) FloatArray(raw.size) { ln(raw[it].coerceAtLeast(1e-12f)) } else raw
        return softmax(FloatArray(logits.size) { logits[it] / temperature })
    }

    /**
     * Fotoğraf başına olasılıkları birleştirir. Geometrik ortalama: üç fotoğrafın birlikte desteklediği tür
     * öne çıkar, bir fotoğraf "olamaz" diyorsa o tür geriler (fusion_test.py: eşit ortalamadan daha doğru,
     * zehirliyi yenir sanma hatası daha az). Çelişki kontrolü türler yerine aileler ([groupOf]) üzerinden yapılır.
     */
    fun fuse(each: List<FloatArray>, labels: List<String>, groupOf: (String) -> String, topK: Int): Result {
        if (each.isEmpty()) return Result(emptyList(), emptyList(), false)
        val logSum = DoubleArray(labels.size)
        for (p in each) {
            for (i in logSum.indices) logSum[i] += ln(p[i].toDouble().coerceAtLeast(1e-9)) / each.size
        }
        val maxLog = logSum.maxOrNull() ?: 0.0
        val probs = FloatArray(labels.size) { exp(logSum[it] - maxLog).toFloat() }
        val total = probs.sum()
        for (i in probs.indices) probs[i] /= total

        val tops = each.map { p -> p.indices.maxByOrNull { p[it] } ?: 0 }
        val photoGuesses = each.mapIndexed { k, p -> Prediction(labels[tops[k]], p[tops[k]]) }

        val groupProbs = each.map { p ->
            val m = HashMap<String, Float>()
            for (i in p.indices) {
                val g = groupOf(labels[i])
                m[g] = (m[g] ?: 0f) + p[i]
            }
            m
        }
        val topGroup = groupProbs.map { m -> m.maxByOrNull { it.value }!! }
        val averagedTop = probs.maxOrNull() ?: 0f
        val disagree = averagedTop < OVERALL_SURE && each.indices.any { a ->
            each.indices.any { b ->
                val ga = topGroup[a]
                val gb = topGroup[b]
                a < b && ga.key != gb.key &&
                    ga.value >= SURE && gb.value >= SURE &&
                    (groupProbs[a][gb.key] ?: 0f) < CROSS && (groupProbs[b][ga.key] ?: 0f) < CROSS
            }
        }
        val predictions = probs.indices.sortedByDescending { probs[it] }.take(topK).map { Prediction(labels[it], probs[it]) }
        return Result(predictions, photoGuesses, disagree)
    }
}
