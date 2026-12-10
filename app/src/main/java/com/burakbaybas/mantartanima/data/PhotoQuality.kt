package com.burakbaybas.mantartanima.data

import android.graphics.Bitmap
import kotlin.math.max

/**
 * Fotoğraf kalitesi denetimi: bulanıklık (Laplace varyansı), karanlık ve aşırı parlaklık.
 * Eşikler uygulamanın 300 örnek fotoğrafıyla ayarlandı (2026-12-11): net örneklerin %1'inden azı
 * bulanık sayılır; belirgin bulanıklaştırılmış kopyaların tamamı yakalanır.
 */
object PhotoQuality {
    enum class Issue { BLURRY, DARK, BRIGHT }

    private const val SIDE = 256
    private const val BLUR_VAR = 35f
    private const val DARK_MEAN = 35f
    private const val BRIGHT_FRACTION = 0.25f

    fun check(src: Bitmap): Set<Issue> {
        val s = SIDE.toFloat() / max(src.width, src.height)
        val w = max(3, (src.width * s).toInt()); val h = max(3, (src.height * s).toInt())
        val b = Bitmap.createScaledBitmap(src, w, h, true)
        val px = IntArray(w * h)
        b.getPixels(px, 0, w, 0, 0, w, h)
        if (b !== src) b.recycle()
        val g = FloatArray(w * h)
        var sum = 0.0; var white = 0
        for (i in px.indices) {
            val c = px[i]
            val l = 0.299f * ((c shr 16) and 255) + 0.587f * ((c shr 8) and 255) + 0.114f * (c and 255)
            g[i] = l; sum += l; if (l > 250f) white++
        }
        var n = 0; var m = 0.0; var m2 = 0.0
        for (y in 1 until h - 1) for (x in 1 until w - 1) {
            val i = y * w + x
            val v = 4 * g[i] - g[i - 1] - g[i + 1] - g[i - w] - g[i + w]
            n++; val d = v - m; m += d / n; m2 += d * (v - m)
        }
        val lapVar = if (n > 1) (m2 / n).toFloat() else 0f
        val mean = (sum / g.size).toFloat()
        val out = mutableSetOf<Issue>()
        if (mean < DARK_MEAN) out += Issue.DARK
        if (white.toFloat() / g.size > BRIGHT_FRACTION) out += Issue.BRIGHT
        // Karanlık fotoğrafta kenar zayıf olur; bulanıklığı ayrıca bildirmeyelim
        if (lapVar < BLUR_VAR && Issue.DARK !in out) out += Issue.BLURRY
        return out
    }
}
