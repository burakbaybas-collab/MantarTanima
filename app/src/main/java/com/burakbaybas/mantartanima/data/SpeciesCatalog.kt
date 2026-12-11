package com.burakbaybas.mantartanima.data

import android.content.Context

enum class Edibility(private val trLabel: String) {
    EDIBLE("Yenir"),
    EDIBLE_WITH_CAUTION("Dikkatle yenir"),
    INEDIBLE("Yenmez"),
    POISONOUS("Zehirli"),
    DEADLY("Ölümcül zehirli"),
    ;

    val label: String get() = t(trLabel)
}

data class Species(
    val id: String,
    val latinName: String,
    val turkishName: String,
    val edibility: Edibility,
    val description: String,
    val lookalikes: List<String> = emptyList(),
    val season: String = "",
    val habitat: String = "",
    val sporePrint: String = "",
    val note: String = "",
    /** Yöresel / diğer Türkçe adlar (virgülle). */
    val otherNames: String = "",
    val details: SpeciesDetails? = null,
    /** Türkçe sezon metni: mevsime göre ağırlık (Season.kt) her dilde bunu okur. */
    val seasonTr: String = "",
) {
    /** Türkçe adı yoksa Latince adı gösterilir. */
    val displayName: String get() = turkishName.ifBlank { latinName }
}

/**
 * Tür bilgileri `assets/species.tsv` tablosundan okunur (sekmeyle ayrılmış).
 * Aynı tablo modeli eğitirken de kullanılır; yeni tür eklemek için yalnızca
 * tabloya satır eklemek yeterlidir.
 *
 * Sütunlar: id, taxon, turkish_name, edibility, description, lookalikes (; ile ayrılmış),
 *          season, habitat, spore_print, note, other_names
 */
/** Zehirlenme tablosu (assets/syndromes.tsv). */
data class Syndrome(val title: String, val toxin: String, val onset: String, val symptoms: String)

/** Ayrıntılar (assets/details.tsv): kontrol listesi, benzer türlerle farklar, koku/tat/renk değişimi, zehirlenme. */
data class SpeciesDetails(
    val features: List<String>,
    val compare: List<Pair<String, String>>,
    val smell: String,
    val taste: String,
    val colorChange: String,
    val syndrome: Syndrome?,
)

/** Yenir tür sonuç çıktığında zehirli eşini ayırmak için kullanıcıya sorulan soru; "Evet" zehirli eşi gösterir. */
data class PairQuestion(val edibleId: String, val poisonousId: String, val question: String)

object SpeciesCatalog {
    private var byId: Map<String, Species> = emptyMap()

    /**
     * Zorunlu uyarı çiftleri (assets/uyari_ciftleri.tsv): fotoğrafta neredeyse ayırt edilemeyen yenir–zehirli
     * çiftler. Yenir tür sonuç çıktığında zehirli eşi her zaman uyarı olarak gösterilir. Regresyon testi de
     * aynı dosyayı okur. Değer: zehirli tür kimliği -> ayırt edici ipucu (Türkçe anahtar, ui.tsv'de çevrili).
     */
    var warningPairs: Map<String, List<Pair<String, String>>> = emptyMap()
        private set

    /** Sonuçtan önce sorulacak ayırt edici sorular (Evet = zehirli eşin özelliği), yenir tür kimliğine göre. */
    var pairQuestions: Map<String, List<PairQuestion>> = emptyMap()
        private set

    val all: List<Species> get() = byId.values.sortedBy { it.latinName }

    private var loadedLang = ""

    /** Dil değişince türleri o dilin adları ve açıklamalarıyla yeniden okur. */
    fun reload(context: Context) {
        byId = emptyMap()
        load(context)
    }

    fun load(context: Context) {
        I18n.init(context)
        if (byId.isNotEmpty() && loadedLang == I18n.lang) return
        loadedLang = I18n.lang
        // Zehirlenme metinleri elle çevrildi (assets/i18n/<dil>/syndromes.tsv); makine çevirisine bırakılmaz
        val synFile = if (I18n.lang == "tr") "syndromes.tsv" else "i18n/${I18n.lang}/syndromes.tsv"
        val syndromes = readTsv(context, synFile).ifEmpty { readTsv(context, "syndromes.tsv") }.associate { c ->
            c[0] to Syndrome(c.getOrElse(1) { "" }, c.getOrElse(2) { "" }, c.getOrElse(3) { "" }, c.getOrElse(4) { "" })
        }
        val details = readTsv(context, "details.tsv").associate { c ->
            fun list(i: Int) = c.getOrElse(i) { "" }.split('§').map { it.trim() }.filter { it.isNotEmpty() }
            c[0] to SpeciesDetails(
                features = list(1),
                compare = list(2).map { it.substringBefore('|').trim() to it.substringAfter('|', "").trim() },
                smell = c.getOrElse(3) { "" }.trim(),
                taste = c.getOrElse(4) { "" }.trim(),
                colorChange = c.getOrElse(5) { "" }.trim(),
                syndrome = syndromes[c.getOrElse(6) { "" }.trim()],
            )
        }
        byId = context.assets.open("species.tsv").bufferedReader(Charsets.UTF_8).useLines { lines ->
            lines.drop(1)
                .filter { it.isNotBlank() }
                .mapNotNull { parse(it) }
                .map { it.copy(details = details[it.id]) }
                .associateBy { it.id }
        }
        if (I18n.lang != "tr") byId = localized(context, I18n.lang, byId)
        val pairRows = readTsv(context, "uyari_ciftleri.tsv").filter { it.size >= 2 }
        warningPairs = pairRows.groupBy({ it[0].trim() }, { it[1].trim() to it.getOrElse(2) { "" }.trim() })
        pairQuestions = pairRows.filter { it.getOrElse(3) { "" }.isNotBlank() }
            .map { PairQuestion(it[0].trim(), it[1].trim(), it[3].trim()) }
            .groupBy { it.edibleId }
    }

    /**
     * Türkçe dışındaki dillerde ad (assets/i18n/names.tsv) ve metinler (assets/i18n/<dil>/species.tsv,
     * details.tsv) çevirileriyle değiştirilir. Çevirisi olmayan alan boş bırakılmaz, Türkçe kalır;
     * yerel ad yoksa Latince ad gösterilir (displayName).
     */
    private fun localized(context: Context, lang: String, base: Map<String, Species>): Map<String, Species> {
        val nameCol = readTsvWithHead(context, "i18n/names.tsv").let { (h, rows) ->
            val i = h.indexOf(lang)
            if (i < 0) emptyMap() else rows.associate { it[0] to it.getOrElse(i) { "" }.trim() }
        }
        val sp = readTsvWithHead(context, "i18n/$lang/species.tsv").let { (h, rows) ->
            rows.associate { r -> r[0] to h.indices.associate { h[it] to r.getOrElse(it) { "" }.trim() } }
        }
        val dt = readTsv(context, "i18n/$lang/details.tsv").associateBy { it[0] }
        return base.mapValues { (id, s) ->
            val x = sp[id]
            fun f(col: String, old: String) = x?.get(col)?.takeIf { it.isNotBlank() } ?: old
            val d = dt[id]
            val details = s.details?.let { o ->
                if (d == null) o else {
                    fun list(i: Int) = d.getOrElse(i) { "" }.split('§').map { it.trim() }.filter { it.isNotEmpty() }
                    o.copy(
                        features = list(1).ifEmpty { o.features },
                        compare = list(2).map { it.substringBefore('|').trim() to it.substringAfter('|', "").trim() }.ifEmpty { o.compare },
                        smell = d.getOrElse(3) { "" }.trim().ifBlank { o.smell },
                        taste = d.getOrElse(4) { "" }.trim().ifBlank { o.taste },
                        colorChange = d.getOrElse(5) { "" }.trim().ifBlank { o.colorChange },
                    )
                }
            }
            s.copy(
                turkishName = nameCol[id].orEmpty(),
                otherNames = "",
                description = f("description", s.description),
                lookalikes = x?.get("lookalikes")?.takeIf { it.isNotBlank() }
                    ?.split(';')?.map { it.trim() }?.filter { it.isNotEmpty() } ?: s.lookalikes,
                season = f("season", s.season),
                habitat = f("habitat", s.habitat),
                sporePrint = f("spore_print", s.sporePrint),
                note = f("note", s.note),
                details = details,
            )
        }
    }

    private fun readTsvWithHead(context: Context, name: String): Pair<List<String>, List<List<String>>> = runCatching {
        val lines = context.assets.open(name).bufferedReader(Charsets.UTF_8).readLines().filter { it.isNotBlank() }
        lines.first().split('\t') to lines.drop(1).map { it.split('\t') }
    }.getOrDefault(emptyList<String>() to emptyList())

    private fun readTsv(context: Context, name: String): List<List<String>> = runCatching {
        context.assets.open(name).bufferedReader(Charsets.UTF_8).useLines { lines ->
            lines.drop(1).filter { it.isNotBlank() }.map { it.split('\t') }.toList()
        }
    }.getOrDefault(emptyList())

    private fun parse(line: String): Species? {
        val c = line.split('\t')
        if (c.size < 4) return null
        val edibility = runCatching { Edibility.valueOf(c[3].trim()) }.getOrNull() ?: return null
        return Species(
            id = c[0].trim(),
            latinName = c[1].trim(),
            turkishName = c[2].trim(),
            edibility = edibility,
            description = c.getOrElse(4) { "" }.trim(),
            lookalikes = c.getOrElse(5) { "" }.split(';').map { it.trim() }.filter { it.isNotEmpty() },
            season = c.getOrElse(6) { "" }.trim(),
            seasonTr = c.getOrElse(6) { "" }.trim(),
            habitat = c.getOrElse(7) { "" }.trim(),
            sporePrint = c.getOrElse(8) { "" }.trim(),
            note = c.getOrElse(9) { "" }.trim(),
            // Ana adın yalnızca yazım farkı olan tekrarları (ğ/g, â/a, büyük-küçük harf) gösterilmez
            otherNames = c.getOrElse(10) { "" }.split(',').map { it.trim() }
                .filter { it.isNotEmpty() && plainName(it) != plainName(c.getOrElse(2) { "" }) }.joinToString(", "),
        )
    }

    fun find(id: String): Species? = byId[id.trim().lowercase()]

    private var latinCache: Pair<Map<String, Species>, Map<String, Species>>? = null
    private val byLatin: Map<String, Species>
        get() = latinCache?.takeIf { it.first === byId }?.second
            ?: byId.values.associateBy { it.latinName.lowercase() }.also { latinCache = byId to it }

    /** "Agaricus campestris (Çayır mantarı)" gibi bir metnin başındaki Latince addan türü bulur. */
    fun findByName(text: String): Species? {
        val m = Regex("""^\s*([A-Z][a-z-]+ [a-z-]+)""").find(text) ?: return null
        val name = m.groupValues[1].lowercase()
        if (name.endsWith(" türleri") || name.endsWith(" spp")) return null
        return byLatin[name] ?: byId[name.replace(' ', '_')]
    }
}

/** Türkçe ad karşılaştırması için sadeleştirme: küçük harf, ı→i, aksan ve boşluk yok. */
internal fun plainName(x: String): String =
    java.text.Normalizer.normalize(x.lowercase(java.util.Locale.ROOT).replace('ı', 'i'), java.text.Normalizer.Form.NFD)
        .replace(Regex("\\p{Mn}+"), "").replace(" ", "")
