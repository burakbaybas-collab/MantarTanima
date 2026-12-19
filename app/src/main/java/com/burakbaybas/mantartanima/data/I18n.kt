package com.burakbaybas.mantartanima.data

import android.content.Context
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue

/**
 * Uygulama dili. Arayüz metinleri kaynakta Türkçe yazılır ve [t] ile çevrilir:
 * assets/i18n/ui.tsv (sütunlar: tr ve LANGS sırasındaki 26 dil). Çevirisi olmayan metin Türkçe kalır.
 * Metin içindeki {0}, {1} … yer tutucuları [t]'nin ek bağımsız değişkenleriyle doldurulur.
 */
object I18n {
    val LANGS = listOf(
        Triple("tr", "Türkçe", "🇹🇷"),
        Triple("en", "English", "🇬🇧"),
        Triple("de", "Deutsch", "🇩🇪"),
        Triple("fr", "Français", "🇫🇷"),
        Triple("it", "Italiano", "🇮🇹"),
        Triple("es", "Español", "🇪🇸"),
        Triple("zh", "中文", "🇨🇳"),
        Triple("ru", "Русский", "🇷🇺"),
        Triple("pl", "Polski", "🇵🇱"),
        Triple("uk", "Українська", "🇺🇦"),
        Triple("ja", "日本語", "🇯🇵"),
        Triple("pt", "Português", "🇵🇹"),
        Triple("cs", "Čeština", "🇨🇿"),
        Triple("ko", "한국어", "🇰🇷"),
        Triple("nl", "Nederlands", "🇳🇱"),
        Triple("sv", "Svenska", "🇸🇪"),
        Triple("fi", "Suomi", "🇫🇮"),
        Triple("hu", "Magyar", "🇭🇺"),
        Triple("ro", "Română", "🇷🇴"),
        Triple("bg", "Български", "🇧🇬"),
        Triple("el", "Ελληνικά", "🇬🇷"),
        Triple("az", "Azərbaycanca", "🇦🇿"),
        Triple("ka", "ქართული", "🇬🇪"),
        Triple("uz", "Oʻzbekcha", "🇺🇿"),
        Triple("kk", "Қазақша", "🇰🇿"),
        Triple("ky", "Кыргызча", "🇰🇬"),
        Triple("tk", "Türkmençe", "🇹🇲"),
    )
    private const val PREFS = "ayarlar"
    private const val KEY = "dil"

    /** Seçili dil kodu; Compose bu değeri okuyan ekranları dil değişince yeniden çizer. */
    var lang by mutableStateOf("tr")
        private set
    private var table: Map<String, Map<String, String>> = emptyMap()
    private var loaded = false

    fun init(context: Context) {
        if (loaded) return
        loaded = true
        lang = context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).getString(KEY, null) ?: "tr"
        table = runCatching {
            context.assets.open("i18n/ui.tsv").bufferedReader(Charsets.UTF_8).readLines()
        }.getOrDefault(emptyList()).let { lines ->
            val head = lines.firstOrNull()?.split('\t') ?: return@let emptyMap()
            lines.drop(1).mapNotNull { l ->
                val c = l.split('\t')
                if (c.isEmpty() || c[0].isBlank()) null
                else unescape(c[0]) to head.indices.drop(1).associate { i -> head[i] to unescape(c.getOrElse(i) { "" }) }
            }.toMap()
        }
    }

    /** Kullanıcı ilk açılışta dil seçti mi? */
    fun isChosen(context: Context) =
        context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).contains(KEY)

    /** Dil geçişi sürüyorsa hedef dil kodu (geçiş ekranı bunu gösterir). */
    var switching by mutableStateOf<String?>(null)

    /** Uygulamayı yeniden başlatmadan, geçiş ekranıyla dili değiştirir (asıl değişim MainActivity'de). */
    fun switchTo(code: String) {
        if (code != lang) switching = code
    }

    fun set(context: Context, code: String) {
        context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).edit().putString(KEY, code).apply()
        lang = code
        SpeciesCatalog.reload(context)
    }

    fun t(tr: String): String {
        if (lang == "tr") return tr
        return table[tr]?.get(lang)?.takeIf { it.isNotBlank() } ?: tr
    }

    private fun unescape(s: String) = s.replace("\\n", "\n")
}

/** Türkçe metni seçili dile çevirir. */
fun t(tr: String): String = I18n.t(tr)

/** Yer tutuculu metin: t("{0} tür tanınıyor", 1057). */
fun t(tr: String, vararg args: Any?): String {
    var s = I18n.t(tr)
    args.forEachIndexed { i, a -> s = s.replace("{$i}", a?.toString() ?: "") }
    return s
}

/** Yüzde, dilin kuralıyla: Türkçe "%99", İngilizce "99%", Almanca/Fransızca "99 %". */
fun pct(v: Float): String = runCatching {
    java.text.NumberFormat.getPercentInstance(java.util.Locale.forLanguageTag(I18n.lang)).apply { maximumFractionDigits = 0 }
        .format((v * 100).toInt() / 100.0)
}.getOrDefault("%" + (v * 100).toInt())

/** Tarih ve ay adları için seçili dilin yerel ayarı. */
fun appLocale(): java.util.Locale = java.util.Locale.forLanguageTag(I18n.lang)
