package com.burakbaybas.mantartanima

import com.burakbaybas.mantartanima.data.ScreenshotTrim
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test

/** Ekran görüntüsünde fotoğraf kuşağının bulunması (ScreenshotTrim.kt). */
class ScreenshotTrimTest {
    private val w = 60
    private val h = 140

    /** Koyu arayüz (üst 30, alt 40 satır, birkaç yazı pikseli) arasında renkli, gürültülü bir fotoğraf. */
    private fun screenshot(): IntArray {
        val rnd = java.util.Random(1)
        return IntArray(w * h) { i ->
            val y = i / w; val x = i % w
            if (y < 30 || y >= 100) {
                if (x % 13 == 0 && y % 7 == 3) 0xFFFFFFFF.toInt() else 0xFF101218.toInt()
            } else {
                val g = 80 + rnd.nextInt(120); 0xFF000000.toInt() or ((g / 2) shl 16) or (g shl 8) or (g / 3)
            }
        }
    }

    @Test fun findsPhotoBetweenDarkBars() {
        val b = ScreenshotTrim.findPhotoBand(screenshot(), w, h)!!
        assertTrue("başlangıç ${b.first}", b.first in 28..32)
        assertTrue("bitiş ${b.last}", b.last in 97..101)
    }

    @Test fun ignoresNormalPhotoAspect() {
        assertNull(ScreenshotTrim.findPhotoBand(IntArray(w * 80), w, 80))
    }

    @Test fun keepsFullPhotoWithoutBars() {
        val rnd = java.util.Random(2)
        val px = IntArray(w * h) { 0xFF000000.toInt() or (rnd.nextInt(0xFFFFFF)) }
        assertNull(ScreenshotTrim.findPhotoBand(px, w, h))
    }

    @Test fun bandLengthMatches() {
        val b = ScreenshotTrim.findPhotoBand(screenshot(), w, h)!!
        assertTrue(kotlin.math.abs(b.last - b.first + 1 - 70) <= 3)
    }
}
