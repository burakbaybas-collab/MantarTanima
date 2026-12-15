package com.burakbaybas.mantartanima

import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test
import java.io.File

/**
 * Uygulamaya gömülü veri dosyalarının tutarlılığı: çeviriler eksiksiz mi, her model etiketinin tür kaydı var mı,
 * ölümcül/zehirli her türün zehirlenme bilgisi var mı? Bir veri güncellemesi bunlardan birini bozarsa APK derlenmeden yakalanır.
 */
class AssetsTest {
    private val assets = File("src/main/assets")
    private val langs = listOf("en", "de", "fr", "it", "es", "zh", "ru", "pl", "uk", "ja", "pt", "cs", "ko", "nl", "sv", "fi", "hu", "ro", "bg", "el", "az", "ka", "uz", "kk", "ky", "tk")

    private fun tsv(path: String): List<List<String>> =
        File(assets, path).readLines(Charsets.UTF_8).filter { it.isNotEmpty() }.map { it.split('\t') }

    private val species by lazy { tsv("species.tsv") }
    private val ids by lazy { species.drop(1).map { it[0] } }
    private val col by lazy { species[0].withIndex().associate { it.value to it.index } }

    @Test fun everyModelLabelHasASpeciesRecord() {
        val known = ids.toSet()
        val labels = File(assets, "labels.txt").readLines().map { it.trim() }.filter { it.isNotEmpty() }
        val missing = labels.filter { it !in known }
        assertTrue("Tür kaydı olmayan model etiketleri: $missing", missing.isEmpty())
        assertEquals("Yinelenen tür kimliği", ids.size, ids.toSet().size)
    }

    @Test fun edibilityValuesAreValid() {
        val allowed = setOf("EDIBLE", "EDIBLE_WITH_CAUTION", "INEDIBLE", "POISONOUS", "DEADLY")
        val bad = species.drop(1).filter { it[col.getValue("edibility")] !in allowed }.map { it[0] }
        assertTrue("Geçersiz yenebilirlik: $bad", bad.isEmpty())
    }

    @Test fun knownDeadlySpeciesStayDeadly() {
        val deadly = species.drop(1).filter { it[col.getValue("edibility")] == "DEADLY" }.map { it[0] }.toSet()
        val mustBe = listOf(
            "amanita_phalloides", "amanita_verna", "amanita_virosa", "galerina_marginata",
            "lepiota_brunneoincarnata", "cortinarius_orellanus", "cortinarius_rubellus", "gyromitra_esculenta",
        )
        val lost = mustBe.filter { it !in deadly }
        assertTrue("Ölümcül olarak işaretli olması gereken türler: $lost", lost.isEmpty())
    }

    @Test fun everyDangerousSpeciesHasAPoisoningSyndrome() {
        val syndromes = tsv("syndromes.tsv").drop(1).map { it[0] }.toSet()
        val details = tsv("details.tsv").drop(1).associate { it[0] to it.getOrElse(6) { "" }.trim() }
        val dangerous = species.drop(1).filter { it[col.getValue("edibility")] in setOf("DEADLY", "POISONOUS") }.map { it[0] }
        val missing = dangerous.filter { details[it].isNullOrEmpty() }
        assertTrue("Zehirlenme bilgisi olmayan zehirli türler: $missing", missing.isEmpty())
        val unknown = details.values.filter { it.isNotEmpty() && it !in syndromes }.toSet()
        assertTrue("Tanımsız zehirlenme anahtarları: $unknown", unknown.isEmpty())
    }

    @Test fun uiTranslationsAreComplete() {
        val rows = tsv("i18n/ui.tsv")
        assertEquals(listOf("tr") + langs, rows[0])
        val incomplete = rows.drop(1).filter { r -> r.size != 1 + langs.size || r.any { it.isBlank() } }.map { it[0] }
        assertTrue("Eksik arayüz çevirileri: $incomplete", incomplete.isEmpty())
        val ph = Regex("\\{\\d}")
        val broken = rows.drop(1).filter { r -> r.map { c -> ph.findAll(c).map { it.value }.sorted().toList() }.toSet().size > 1 }.map { it[0] }
        assertTrue("Yer tutucuları ({0}…) dile göre farklı olan metinler: $broken", broken.isEmpty())
    }

    @Test fun everyTranslatedLiteralInCodeHasATranslation() {
        val keys = tsv("i18n/ui.tsv").drop(1).map { it[0] }.toSet()
        // Biçim kalıpları ve marka adı çevrilmez
        val ignore = setOf("dd.MM.yyyy HH:mm", "%.5f, %.5f", "d MMMM yyyy, HH:mm", "Fungi", "Lens", "{0} tür tanınıyor")
        val call = Regex("""\bt\("((?:[^"\\]|\\.)*)"""")
        val missing = File("src/main/java").walkTopDown().filter { it.extension == "kt" }.flatMap { f ->
            call.findAll(f.readText()).map { it.groupValues[1].replace("\\\"", "\"") }
                .filter { it !in keys && it !in ignore }.map { "${f.name}: $it" }
        }.toList()
        assertTrue("ui.tsv'de çevirisi olmayan t(\"…\") metinleri:\n" + missing.joinToString("\n"), missing.isEmpty())
    }

    @Test fun everyLanguageHasEverySpeciesInOrder() {
        for (lang in langs) {
            val rows = tsv("i18n/$lang/species.tsv")
            assertEquals("$lang: tür sırası/kimlikleri farklı", ids, rows.drop(1).map { it[0] })
            val empty = rows.drop(1).filter { it.getOrElse(1) { "" }.isBlank() }.map { it[0] }
            assertTrue("$lang: açıklaması boş türler: $empty", empty.isEmpty())
        }
    }

    @Test fun everyLanguageHasEverySyndrome() {
        val keys = tsv("syndromes.tsv").drop(1).map { it[0] }.toSet()
        for (lang in langs) {
            val rows = tsv("i18n/$lang/syndromes.tsv").drop(1)
            assertEquals("$lang: zehirlenme anahtarları", keys, rows.map { it[0] }.toSet())
            val empty = rows.filter { r -> r.size < 5 || r.drop(1).any { it.isBlank() } }.map { it[0] }
            assertTrue("$lang: eksik zehirlenme metni: $empty", empty.isEmpty())
        }
    }

    @Test fun commonNamesHaveAllLanguages() {
        assertEquals(listOf("id") + langs, tsv("i18n/names.tsv")[0])
    }

    @Test fun regionTableMatchesSpecies() {
        val lines = File(assets, "bolge.tsv").readLines(Charsets.UTF_8).filter { it.isNotBlank() }
        val tableIds = lines[0].substringAfter('\t').split(' ')
        assertEquals("bolge.tsv tür sırası species.tsv ile aynı olmalı (training/bolge_tablo.py)", ids, tableIds)
        val bad = lines.drop(1).filter { l -> l.substringAfter('\t').let { it.length != ids.size || it.any { c -> c !in "012" } } }.map { it.substringBefore('\t') }
        assertTrue("bolge.tsv bozuk satırlar: $bad", bad.isEmpty())
        assertTrue("Türkiye satırı yok", lines.any { it.startsWith("TR\t") })
    }

    /** Bölge ağırlığı gerçek tabloyla: uygulamadaki ayrıştırıcı ve ağırlık işlevi beklenen değerleri vermeli. */
    @Test fun regionWeightsFromRealTable() {
        val RP = com.burakbaybas.mantartanima.data.RegionPrior
        fun load(code: String) = RP.use(code, File(assets, "bolge.tsv").useLines(Charsets.UTF_8) { RP.parse(it, code) })
        load("TR")
        assertEquals(ids.size, RP.size)
        assertEquals("TR: H. americanum kaydı yok", RP.OUT, RP.weight(null, "hericium_americanum"))
        assertEquals("TR: H. novae-zealandiae kaydı yok", RP.OUT, RP.weight(null, "hericium_novae-zealandiae"))
        assertEquals("TR: H. coralloides görülür", RP.IN, RP.weight(null, "hericium_coralloides"))
        load("US")
        assertEquals("US: H. americanum görülür", RP.IN, RP.weight(null, "hericium_americanum"))
        assertEquals("US: H. novae-zealandiae kaydı yok", RP.OUT, RP.weight(null, "hericium_novae-zealandiae"))
        load("NZ")
        assertEquals("NZ: H. novae-zealandiae görülür", RP.IN, RP.weight(null, "hericium_novae-zealandiae"))
        load("")
        assertEquals("Tüm dünya: ağırlık yok", RP.IN, RP.weight(null, "hericium_americanum"))
    }
}
