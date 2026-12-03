package com.burakbaybas.mantartanima.data

import android.annotation.SuppressLint
import android.content.Context
import android.location.Geocoder
import android.location.LocationManager
import android.telephony.TelephonyManager
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import java.util.Locale

/**
 * Bulunulan ülkeye göre acil arama ve zehir danışma numaraları.
 *
 * Uygulama DİLİNDEN bağımsızdır: İngilizce kullanan biri Türkiye'deyse Türkiye'nin numaralarını görür.
 * Ülke sırasıyla şuradan bulunur ([chooseCountry]):
 *  1. Son 2 saatteki konum koordinatı -> Geocoder ülke kodu (internet gerekir)
 *  2. Telefonun bağlı olduğu şebekenin ülkesi (internetsiz çalışır, yurt dışında dolaşımda o ülkeyi verir)
 *  3. SIM kartın ülkesi, 4. telefonun bölge ayarı
 * Uygulama her öne geldiğinde ([refresh], MainActivity.onResume) yeniden bakılır; yolculukta uygulama
 * kapatılmasa da ülke güncellenir.
 * Listede olmayan ülkede 112 gösterilir (GSM telefonlarda dünyanın çoğu yerinde yerel acil hatta yönlenir).
 * Kaynak: Vikipedi "Acil telefon numaraları listesi" (ambulans / genel acil numarası).
 */
object EmergencyNumbers {
    data class Numbers(val country: String, val emergency: String, val poison: String?)

    /** ISO ülke kodu -> ambulans/genel acil numarası */
    private val EMERGENCY = mapOf(
        // Avrupa (AB/AEA: 112)
        "AT" to "112", "BE" to "112", "BG" to "112", "HR" to "112", "CY" to "112", "CZ" to "112", "DK" to "112",
        "EE" to "112", "FI" to "112", "FR" to "112", "DE" to "112", "GR" to "112", "HU" to "112", "IE" to "112",
        "IT" to "112", "LV" to "112", "LT" to "112", "LU" to "112", "MT" to "112", "NL" to "112", "PL" to "112",
        "PT" to "112", "RO" to "112", "SK" to "112", "SI" to "112", "ES" to "112", "SE" to "112", "IS" to "112",
        "NO" to "113", "LI" to "144", "CH" to "144", "MC" to "112", "AD" to "112", "SM" to "112", "VA" to "112",
        "GB" to "999", "GG" to "999", "JE" to "999", "IM" to "999", "GI" to "112", "FO" to "112", "GL" to "112",
        "TR" to "112", "RU" to "112", "UA" to "112", "BY" to "103", "MD" to "112", "RS" to "194",
        "BA" to "124", "ME" to "124", "MK" to "194", "AL" to "127", "XK" to "112", "GE" to "112", "AM" to "112",
        "AZ" to "103", "KZ" to "112", "UZ" to "103", "KG" to "103", "TJ" to "103", "TM" to "003", "MN" to "103",
        // Amerika
        "US" to "911", "CA" to "911", "MX" to "911", "BR" to "192", "AR" to "107", "CL" to "131", "CO" to "123",
        "PE" to "106", "VE" to "911", "EC" to "911", "BO" to "118", "UY" to "911", "PY" to "911", "CR" to "911",
        "PA" to "911", "DO" to "911", "CU" to "104", "HN" to "911", "SV" to "911", "PR" to "911", "JM" to "110",
        // Asya / Orta Doğu
        "JP" to "119", "KR" to "119", "CN" to "120", "TW" to "119", "HK" to "999", "MO" to "999", "IN" to "112",
        "PK" to "1122", "BD" to "999", "NP" to "102", "TH" to "1669", "VN" to "115", "MY" to "999", "SG" to "995",
        "ID" to "112", "PH" to "911", "IL" to "101", "PS" to "101", "JO" to "911", "LB" to "140", "SA" to "997",
        "AE" to "998", "QA" to "999", "KW" to "112", "BH" to "999", "OM" to "9999", "IR" to "115", "IQ" to "122",
        // Okyanusya
        "AU" to "000", "NZ" to "111", "FJ" to "911",
        // Afrika
        "ZA" to "10177", "EG" to "123", "MA" to "15", "TN" to "190", "KE" to "999", "NG" to "112", "GH" to "112",
        "ET" to "907", "TZ" to "112", "UG" to "112",
    )

    /** Ulusal zehir danışma hattı (yalnızca halka açık, tek ulusal numarası olan ülkeler) */
    private val POISON = mapOf(
        "TR" to "114",
        "CH" to "145",
        "US" to "18002221222",
        "AU" to "131126",
        "NZ" to "0800764766",
        "BE" to "070245245",
        "AT" to "+4314064343",
        "ES" to "+34915620420",
        "PT" to "800250250",
    )

    private const val PREFS = "ayarlar"
    private const val KEY = "acil_ulke"

    var current by mutableStateOf(Numbers("", "112", null))
        private set

    internal fun numbersFor(iso: String): Numbers {
        val c = iso.uppercase(Locale.ROOT)
        return Numbers(c, EMERGENCY[c] ?: "112", POISON[c])
    }

    /** Kaydedilmiş ya da şebekeden okunan ülkeyle hemen başlat (ağ/konum beklemeden). */
    fun init(context: Context) {
        val saved = context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).getString(KEY, null)
        // Açılışta önce şebeke ülkesi (şu an bulunulan yer); yoksa son kaydedilen ülke
        val tm = context.getSystemService(Context.TELEPHONY_SERVICE) as? TelephonyManager
        current = numbersFor(chooseCountry(null, runCatching { tm?.networkCountryIso }.getOrNull(), saved, null)
            ?: offlineCountry(context) ?: "")
    }

    /** Koordinattan ülkeyi bulur; bulunamazsa şebeke/SIM ülkesine düşer. Arka planda çağrılır. */
    suspend fun refresh(context: Context) = withContext(Dispatchers.IO) {
        val tm = context.getSystemService(Context.TELEPHONY_SERVICE) as? TelephonyManager
        val iso = chooseCountry(
            location = fromLocation(context),
            network = runCatching { tm?.networkCountryIso }.getOrNull(),
            sim = runCatching { tm?.simCountryIso }.getOrNull(),
            locale = Locale.getDefault().country,
        ) ?: return@withContext
        context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).edit().putString(KEY, iso).apply()
        current = numbersFor(iso)
    }

    /** Bir koordinatın ülkesi biliniyorsa (ör. tanıma sırasında bulunan konum) doğrudan kullanılır. */
    fun setFromCoordinate(context: Context, lat: Double, lon: Double) {
        geocode(context, lat, lon)?.let { iso ->
            context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).edit().putString(KEY, iso).apply()
            current = numbersFor(iso)
        }
    }

    /** Ülke seçimi: taze konum > şebeke > SIM > bölge ayarı. Geçersiz/boş değerler atlanır. */
    internal fun chooseCountry(location: String?, network: String?, sim: String?, locale: String?): String? =
        listOf(location, network, sim, locale)
            .map { it?.trim()?.uppercase(Locale.ROOT).orEmpty() }
            .firstOrNull { it.length == 2 && it.all { c -> c in 'A'..'Z' } }

    /** Konum bundan eskiyse kullanılmaz: uçakla gelindiğinde son konum hâlâ önceki ülkede olabilir. */
    private const val MAX_FIX_AGE_MS = 2 * 3600_000L

    @SuppressLint("MissingPermission")
    private fun fromLocation(context: Context): String? {
        if (!PlaceFinder.hasPermission(context)) return null
        val lm = context.getSystemService(Context.LOCATION_SERVICE) as? LocationManager ?: return null
        val loc = listOf(LocationManager.NETWORK_PROVIDER, LocationManager.GPS_PROVIDER, LocationManager.PASSIVE_PROVIDER)
            .mapNotNull { runCatching { lm.getLastKnownLocation(it) }.getOrNull() }
            .filter { System.currentTimeMillis() - it.time < MAX_FIX_AGE_MS }
            .maxByOrNull { it.time } ?: return null
        return geocode(context, loc.latitude, loc.longitude)
    }

    @Suppress("DEPRECATION")
    private fun geocode(context: Context, lat: Double, lon: Double): String? = try {
        if (!Geocoder.isPresent()) null
        else Geocoder(context, Locale.ROOT).getFromLocation(lat, lon, 1)?.firstOrNull()?.countryCode?.takeIf { it.length == 2 }
    } catch (e: Exception) {
        null
    }

    private fun offlineCountry(context: Context): String? {
        val tm = context.getSystemService(Context.TELEPHONY_SERVICE) as? TelephonyManager
        return chooseCountry(null, runCatching { tm?.networkCountryIso }.getOrNull(),
            runCatching { tm?.simCountryIso }.getOrNull(), Locale.getDefault().country)
    }
}
