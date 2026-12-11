package com.burakbaybas.mantartanima.data

import android.graphics.Bitmap

/**
 * Ekran görüntüsünden eklenen fotoğraflarda (Instagram, tarayıcı, galeri) uygulama arayüzünü kırpar.
 * Yalnızca telefon ekranı oranındaki uzun görüntülere (yükseklik/genişlik ≥ 1,9) uygulanır.
 * Arayüz satırları büyük ölçüde tek renkli (gri, siyah, beyaz ya da durum/gezinme çubuğu rengi) satırlardır;
 * bunların dışında kalan en uzun satır kuşağı fotoğraf alanı sayılır.
 */
object ScreenshotTrim {
    private const val MIN_ASPECT = 1.9f
    private const val UI_ROW = 0.6f        // satırın bu kadarı zemin rengindeyse arayüz satırı
    private const val MIN_BAND = 0.2f      // fotoğraf kuşağı en az görüntünün bu kadarı
    private const val MIN_CUT = 0.1f       // en az bu kadar kırpılacaksa uygula
    private const val GAP = 0.01f          // fotoğraf içinde bu kadar kısa arayüz benzeri boşluklar yok sayılır

    fun trim(b: Bitmap): Bitmap {
        if (b.height < b.width * MIN_ASPECT) return b
        // Hızlı inceleme için küçük kopya
        val sw = 120
        val sh = (b.height.toLong() * sw / b.width).toInt().coerceAtLeast(1)
        val small = Bitmap.createScaledBitmap(b, sw, sh, true)
        val px = IntArray(sw * sh).also { small.getPixels(it, 0, sw, 0, 0, sw, sh) }
        val band = findPhotoBand(px, sw, sh) ?: return b
        val top = (band.first.toLong() * b.height / sh).toInt()
        val bottom = ((band.last + 1).toLong() * b.height / sh).toInt().coerceAtMost(b.height)
        return Bitmap.createBitmap(b, 0, top, b.width, (bottom - top).coerceAtLeast(1))
    }

    /** Fotoğraf kuşağının satır aralığı (kırpılacak bir şey yoksa null). [px] ARGB, satır satır. */
    fun findPhotoBand(px: IntArray, w: Int, h: Int): IntRange? {
        if (w <= 0 || h < w * MIN_ASPECT) return null
        val borders = borderColors(px, w, h)
        val ui = BooleanArray(h) { y -> isUiRow(px, w, y, borders) }
        // Kısa arayüz benzeri boşlukları (fotoğraftaki düz şeritler) fotoğrafa kat
        val gap = (h * GAP).toInt().coerceAtLeast(1)
        var y = 0
        while (y < h) {
            if (ui[y]) {
                var e = y; while (e < h && ui[e]) e++
                if (y > 0 && e < h && e - y <= gap) for (k in y until e) ui[k] = false
                y = e
            } else y++
        }
        var best: IntRange? = null
        y = 0
        while (y < h) {
            if (!ui[y]) {
                var e = y; while (e < h && !ui[e]) e++
                if (best == null || e - y > best.last - best.first + 1) best = y until e
                y = e
            } else y++
        }
        val b = best ?: return null
        val len = b.last - b.first + 1
        if (len < MIN_BAND * h || h - len < MIN_CUT * h) return null
        return b
    }

    /** 16 düzeyli nicemlenmiş renk (r, g, b her biri 0–15). */
    private fun quant(c: Int): Int = ((c shr 16 and 0xFF) / 16 shl 8) or ((c shr 8 and 0xFF) / 16 shl 4) or ((c and 0xFF) / 16)

    /** Durum çubuğu ve en alt şeritteki en sık iki renk. */
    private fun borderColors(px: IntArray, w: Int, h: Int): List<Int> {
        val rows = (h * 0.02f).toInt().coerceAtLeast(1)
        val count = HashMap<Int, Int>()
        for (y in (0 until rows) + ((h - rows) until h)) for (x in 0 until w) {
            val q = quant(px[y * w + x]); count[q] = (count[q] ?: 0) + 1
        }
        return count.entries.sortedByDescending { it.value }.take(2).map { it.key }
    }

    /** Satırın %60'ı tek renkse ve bu renk gri/siyah/beyaz ya da kenar rengiyse arayüz satırıdır.
     *  (Fotoğraftaki bulanık renkli arka planlar arayüz sayılmaz.) */
    private fun isUiRow(px: IntArray, w: Int, y: Int, borders: List<Int>): Boolean {
        val count = HashMap<Int, Int>()
        for (x in 0 until w) { val q = quant(px[y * w + x]); count[q] = (count[q] ?: 0) + 1 }
        val top = count.maxByOrNull { it.value } ?: return false
        if (top.value < UI_ROW * w) return false
        val q = top.key
        val r = q shr 8 and 0xF; val g = q shr 4 and 0xF; val b = q and 0xF
        if (maxOf(r, g, b) - minOf(r, g, b) <= 2) return true
        return borders.any { bq ->
            kotlin.math.abs(r - (bq shr 8 and 0xF)) <= 1 && kotlin.math.abs(g - (bq shr 4 and 0xF)) <= 1 && kotlin.math.abs(b - (bq and 0xF)) <= 1
        }
    }
}
