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
        code = c.getSharedPreferences(PREFS, Context.MODE_PRIVATE).getString(KEY, WORLD) ?: WORLD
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
        val all = Locale.getISOCountries().toSet()
        return cands.map { it.uppercase(Locale.ROOT) }.firstOrNull { it in all } ?: WORLD
    }

    /** Tüm ülkeler (ISO listesi), uygulama dilindeki adlarıyla alfabetik. */
    fun countries(): List<Pair<String, String>> {
        val loc = Locale.forLanguageTag(I18n.lang)
        val coll = Collator.getInstance(loc)
        return Locale.getISOCountries().map { it to name(it) }.sortedWith { a, b -> coll.compare(a.second, b.second) }
    }

    fun name(c: String): String =
        if (c == WORLD) t("Tüm dünya") else Locale("", c).getDisplayCountry(Locale.forLanguageTag(I18n.lang)).ifBlank { c }

    fun flag(c: String): String =
        if (c.length != 2) "🌍" else String(Character.toChars(0x1F1E6 + (c[0] - 'A'))) + String(Character.toChars(0x1F1E6 + (c[1] - 'A')))
}
