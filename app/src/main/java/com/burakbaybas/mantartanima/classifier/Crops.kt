package com.burakbaybas.mantartanima.classifier

import android.graphics.Bitmap

/** Otomatik kırpma adayları (training/kirpma_olc.py ile aynı düzen). İlk eleman tam görüntüdür. */
object Crops {
    private val SMALL_CENTERS = listOf(0.5f to 0.5f, 0.3f to 0.3f, 0.7f to 0.3f, 0.3f to 0.7f, 0.7f to 0.7f)

    fun candidates(b: Bitmap): List<Bitmap> {
        val out = mutableListOf(b)
        out += crop(b, 0.75f, 0.5f, 0.5f)
        for ((cx, cy) in SMALL_CENTERS) out += crop(b, 0.55f, cx, cy)
        return out
    }

    private fun crop(b: Bitmap, f: Float, cx: Float, cy: Float): Bitmap {
        val w = (b.width * f).toInt().coerceAtLeast(1)
        val h = (b.height * f).toInt().coerceAtLeast(1)
        val x0 = (cx * b.width - w / 2f).toInt().coerceIn(0, b.width - w)
        val y0 = (cy * b.height - h / 2f).toInt().coerceIn(0, b.height - h)
        return Bitmap.createBitmap(b, x0, y0, w, h)
    }
}
