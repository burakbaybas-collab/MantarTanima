package com.burakbaybas.mantartanima

import com.burakbaybas.mantartanima.classifier.Fusion
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

/** Üç fotoğrafın birleştirilmesi ve "farklı mantar" uyarısı (Fusion.kt). Model gerekmez. */
class FusionTest {
    private val labels = listOf("amanita_phalloides", "amanita_caesarea", "agaricus_campestris", "mycena_pura")
    private val family = mapOf(
        "amanita_phalloides" to "Amanitaceae", "amanita_caesarea" to "Amanitaceae",
        "agaricus_campestris" to "Agaricaceae", "mycena_pura" to "Mycenaceae",
    )
    private val groupOf: (String) -> String = { family.getValue(it) }
    private fun p(vararg v: Float) = floatArrayOf(*v)

    @Test fun softmaxSumsToOneAndKeepsOrder() {
        val s = Fusion.softmax(p(2f, 1f, 0f, -1f))
        assertEquals(1f, s.sum(), 1e-5f)
        assertTrue(s[0] > s[1] && s[1] > s[2] && s[2] > s[3])
    }

    @Test fun calibrateAcceptsProbabilitiesAndLogits() {
        val fromProbs = Fusion.calibrate(p(0.7f, 0.2f, 0.05f, 0.05f), 1f)
        assertEquals(0.7f, fromProbs[0], 1e-4f)
        val fromLogits = Fusion.calibrate(p(5f, 1f, 0f, 0f), 1f)
        assertEquals(1f, fromLogits.sum(), 1e-5f)
        assertTrue(fromLogits[0] > 0.9f)
    }

    @Test fun higherTemperatureLowersConfidenceButKeepsRanking() {
        val sharp = Fusion.calibrate(p(0.8f, 0.1f, 0.05f, 0.05f), 1f)
        val soft = Fusion.calibrate(p(0.8f, 0.1f, 0.05f, 0.05f), 2f)
        assertTrue(soft[0] < sharp[0])
        assertEquals(0, soft.indices.maxByOrNull { soft[it] })
    }

    @Test fun fusedResultIsNormalisedAndSorted() {
        val r = Fusion.fuse(listOf(p(0.6f, 0.2f, 0.1f, 0.1f), p(0.5f, 0.3f, 0.1f, 0.1f)), labels, groupOf, 3)
        assertEquals(3, r.predictions.size)
        assertEquals("amanita_phalloides", r.predictions[0].label)
        assertTrue(r.predictions.zipWithNext().all { (a, b) -> a.confidence >= b.confidence })
    }

    @Test fun oneConfidentPhotoCannotOutvoteTwoThatRuleItOut() {
        // 1. foto Agaricus der; 2. ve 3. foto Agaricus'a neredeyse hiç olasılık vermez ve ölümcül Amanita der.
        // Geometrik ortalama yenilebilir sanılan sonucu öne çıkarmamalı.
        val r = Fusion.fuse(
            listOf(p(0.30f, 0.05f, 0.60f, 0.05f), p(0.85f, 0.10f, 0.001f, 0.049f), p(0.80f, 0.15f, 0.001f, 0.049f)),
            labels, groupOf, 3,
        )
        assertEquals("amanita_phalloides", r.predictions[0].label)
    }

    @Test fun photoGuessesFollowEachPhoto() {
        val r = Fusion.fuse(listOf(p(0.9f, 0.05f, 0.03f, 0.02f), p(0.1f, 0.1f, 0.7f, 0.1f)), labels, groupOf, 3)
        assertEquals(listOf("amanita_phalloides", "agaricus_campestris"), r.photoGuesses.map { it.label })
    }

    @Test fun differentFamiliesConfidentlyMeansDifferentMushrooms() {
        val r = Fusion.fuse(listOf(p(0.95f, 0.04f, 0.005f, 0.005f), p(0.005f, 0.005f, 0.01f, 0.98f)), labels, groupOf, 3)
        assertTrue(r.photosDisagree)
    }

    @Test fun sameFamilyIsNotADisagreement() {
        // Biri A. phalloides, biri A. caesarea diyor ama aile aynı (Amanitaceae): uyarı yok.
        val r = Fusion.fuse(listOf(p(0.9f, 0.08f, 0.01f, 0.01f), p(0.08f, 0.9f, 0.01f, 0.01f)), labels, groupOf, 3)
        assertFalse(r.photosDisagree)
    }

    @Test fun unsurePhotosAreNotADisagreement() {
        // Fotoğraflar kendi ailelerinden emin değilse (< SURE) "farklı mantar" denmez.
        val r = Fusion.fuse(listOf(p(0.6f, 0.0f, 0.2f, 0.2f), p(0.2f, 0.0f, 0.2f, 0.6f)), labels, groupOf, 3)
        assertFalse(r.photosDisagree)
    }

    @Test fun emptyInputGivesEmptyResult() {
        val r = Fusion.fuse(emptyList(), labels, groupOf, 3)
        assertTrue(r.predictions.isEmpty())
        assertFalse(r.photosDisagree)
    }
}
