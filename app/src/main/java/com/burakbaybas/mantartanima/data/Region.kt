package com.burakbaybas.mantartanima.data

import android.content.Context
import android.telephony.TelephonyManager
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import java.text.Collator
import java.util.Locale

/**
 * Kullanıcının seçtiği ülke (ISO 3166 iki harfli kod). Boş kod = "Tüm dünya" (bölge kullanılmaz).
 * Tanıma sonuçlarında o bölgede kaydı olan türleri öne almak için kullanılır; hiçbir türü gizlemez.
 */
object Region {
    private const val PREFS = "ayarlar"
    private const val KEY = "ulke"
    const val WORLD = ""

    var code by mutableStateOf(WORLD)
        private set
    private var loaded = false

    fun load(c: Context) {
        if (loaded) return
        code = (c.getSharedPreferences(PREFS, Context.MODE_PRIVATE).getString(KEY, WORLD) ?: WORLD).let { if (it == "UM") "US" else it }
        loaded = true
    }

    fun isChosen(c: Context) = c.getSharedPreferences(PREFS, Context.MODE_PRIVATE).contains(KEY)

    fun set(c: Context, newCode: String) {
        code = newCode
        loaded = true
        c.getSharedPreferences(PREFS, Context.MODE_PRIVATE).edit().putString(KEY, newCode).apply()
    }

    /** Telefonun SIM / şebeke / sistem ayarından önerilen ülke. */
    fun suggested(c: Context): String {
        val tm = c.getSystemService(Context.TELEPHONY_SERVICE) as? TelephonyManager
        val cands = listOfNotNull(
            runCatching { tm?.simCountryIso }.getOrNull(),
            runCatching { tm?.networkCountryIso }.getOrNull(),
            Locale.getDefault().country,
        )
        val all = Locale.getISOCountries().toSet() - UNINHABITED
        return cands.map { it.uppercase(Locale.ROOT) }.firstOrNull { it in all } ?: WORLD
    }

    /** Güney yarımkürede mevsimler ters: tür kartındaki "sonbahar" orada Mart–Mayıs'tır. Ekvator kuşağındaki
     *  ülkeler listede yok (mevsim adı oralarda anlam taşımaz, ay kaydırılmaz). */
    private val SOUTHERN = setOf("AR", "AU", "BO", "BW", "CL", "FK", "LS", "MG", "MU", "MZ", "NA", "NC", "NZ", "PY", "RE", "SZ", "UY", "ZA", "ZM", "ZW")

    /** Mevsim ağırlığında kullanılacak ay: güney yarımküre ülkesi seçiliyse altı ay kaydırılır. */
    fun seasonMonth(month: Int): Int = if (code in SOUTHERN) (month + 5) % 12 + 1 else month

    /** Yerleşik nüfusu olmayan bölgeler listede gösterilmez: "Amerika" diye aranınca ABD yerine
     *  "ABD Küçük Dış Adaları" (UM) seçilebiliyordu ve o satırda hiçbir türün kaydı yok. */
    private val UNINHABITED = setOf("UM", "AQ", "BV", "HM", "TF", "GS", "IO")

    /** Tüm ülkeler (ISO listesi), uygulama dilindeki adlarıyla alfabetik. */
    fun countries(): List<Pair<String, String>> {
        val loc = Locale.forLanguageTag(I18n.lang)
        val coll = Collator.getInstance(loc)
        return Locale.getISOCountries().filter { it !in UNINHABITED }.map { it to name(it) }.sortedWith { a, b -> coll.compare(a.second, b.second) }
    }

    fun name(c: String): String =
        if (c == WORLD) t("Tüm dünya") else Locale("", c).getDisplayCountry(Locale.forLanguageTag(I18n.lang)).ifBlank { c }

    fun flag(c: String): String =
        if (c.length != 2) "🌍" else String(Character.toChars(0x1F1E6 + (c[0] - 'A'))) + String(Character.toChars(0x1F1E6 + (c[1] - 'A')))
}

/**
 * Bölge önceliği: assets/bolge.tsv (GBIF ülke dağılımından training/bolge_tablo.py ile üretilir).
 * Her ülke için tür başına bir rakam: 2 = bölgede görülür, 1 = az / komşu bölgede, 0 = kaydı yok denecek kadar az.
 * Yalnızca olasılığı azaltır, türü gizlemez; zehirli türlerde alt sınır vardır (mevsim ağırlığıyla aynı mantık).
 */
object RegionPrior {
    const val IN = 1.0f
    const val NEAR = 0.4f
    const val OUT = 0.08f  // 2026-12-09 ölçümü: 0.3 ile TR üç foto %98,3; 0.08 ile %98,7 (regresyon_bolge.py)
    const val DANGEROUS_FLOOR = 0.7f

    private var loadedFor: String? = null
    private var tiers: Map<String, Char> = emptyMap()

    /** Yüklü ülke kodu ve tablo boyutu; deneme sürümündeki tanı satırı için. */
    val loadedCode: String? get() = loadedFor
    val size: Int get() = tiers.size
    fun tier(id: String): Char? = tiers[id]

    /** Kardeş aktarımı için cins grubu: yakın zamanda ayrılmış cinsler tek grup sayılır
     *  (Maublancomyces/Neogyromitra/Discina -> Gyromitra). Diğerlerinde cins adı. */
    private val GROUP = mapOf("maublancomyces" to "gyromitra", "neogyromitra" to "gyromitra", "discina" to "gyromitra")
    fun transferGroup(id: String): String = id.substringBefore('_').let { GROUP[it] ?: it }

    /** bolge.tsv satırlarından bir ülkenin tür -> rakam eşlemesini çıkarır (Android'siz; birim testte de kullanılır). */
    fun parse(lines: Sequence<String>, code: String): Map<String, Char> {
        var ids: List<String> = emptyList()
        for (l in lines) {
            val tab = l.indexOf('\t')
            if (tab < 0) continue
            val key = l.substring(0, tab)
            if (key == "id") { ids = l.substring(tab + 1).split(' '); continue }
            if (key == code) {
                val s = l.substring(tab + 1)
                return ids.indices.filter { it < s.length }.associate { ids[it] to s[it] }
            }
        }
        return emptyMap()
    }

    fun use(code: String, table: Map<String, Char>) { loadedFor = code; tiers = table }

    @Synchronized
    fun ensure(context: Context, code: String) {
        if (loadedFor == code) return
        tiers = emptyMap()
        loadedFor = code
        if (code == Region.WORLD) return
        runCatching {
            tiers = context.assets.open("bolge.tsv").bufferedReader(Charsets.UTF_8).useLines { parse(it, code) }
        }
    }

    /** Zehirli tabanı uygulanmamış bölge ağırlığı (kardeş aktarımında tehlike payı başka bir tehlikeli türe geçerken). */
    fun rawWeight(id: String): Float = when (tiers[id]) { '0' -> OUT; '1' -> NEAR; else -> IN }

    fun weight(species: Species?, id: String): Float {
        val w = rawWeight(id)
        val dangerous = species?.edibility == Edibility.POISONOUS || species?.edibility == Edibility.DEADLY
        return if (dangerous) maxOf(w, DANGEROUS_FLOOR) else w
    }
}

/** Deneme sürümünde sonuç ekranında gösterilen tanı metni: ham olasılık × mevsim × bölge = son değer. */
object Diagnostics {
    var text by mutableStateOf("")
}
