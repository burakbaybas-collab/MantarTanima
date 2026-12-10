package com.burakbaybas.mantartanima.data

import android.content.Context
import android.os.Build
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import java.net.HttpURLConnection
import java.net.URL

/**
 * Ayarlar > Güncellemeleri denetle: GitHub'daki yayının surum.txt dosyasını (sürüm kodu <tab> sürüm adı) okur.
 * Yalnızca kullanıcı düğmeye basınca çalışır; başka hiçbir veri gönderilmez.
 */
object Update {
    private const val BASE = "https://github.com/burakbaybas-collab/MantarTanima/releases/download"

    private fun trial(c: Context) = c.packageName.endsWith(".deneme")
    fun apkUrl(c: Context) = if (trial(c)) "$BASE/deneme-surum/FungiLens-Deneme.apk" else "$BASE/son-surum/FungiLens.apk"
    private fun infoUrl(c: Context) = if (trial(c)) "$BASE/deneme-surum/surum.txt" else "$BASE/son-surum/surum.txt"

    /** Google Play'den kurulduysa güncelleme Play üzerinden yapılır (GitHub APK'sı Play imzasıyla uyuşmaz). */
    fun fromPlay(c: Context): Boolean = runCatching {
        val installer = if (Build.VERSION.SDK_INT >= 30) c.packageManager.getInstallSourceInfo(c.packageName).installingPackageName
        else @Suppress("DEPRECATION") c.packageManager.getInstallerPackageName(c.packageName)
        installer == "com.android.vending"
    }.getOrDefault(false)

    fun playUrl(c: Context) = "https://play.google.com/store/apps/details?id=${c.packageName}"

    fun versionName(c: Context): String =
        runCatching { c.packageManager.getPackageInfo(c.packageName, 0).versionName }.getOrNull() ?: "?"

    fun versionCode(c: Context): Long = runCatching {
        val p = c.packageManager.getPackageInfo(c.packageName, 0)
        if (Build.VERSION.SDK_INT >= 28) p.longVersionCode else @Suppress("DEPRECATION") p.versionCode.toLong()
    }.getOrDefault(0L)

    sealed interface Result {
        data object UpToDate : Result
        data class Available(val name: String) : Result
        data object Failed : Result
    }

    suspend fun check(c: Context): Result = withContext(Dispatchers.IO) {
        runCatching {
            val con = URL(infoUrl(c)).openConnection() as HttpURLConnection
            con.connectTimeout = 10_000
            con.readTimeout = 10_000
            con.instanceFollowRedirects = true
            val text = con.inputStream.bufferedReader().use { it.readText() }.trim()
            val parts = text.split('\t')
            val code = parts[0].trim().toLong()
            val name = parts.getOrNull(1)?.trim().orEmpty()
            if (code > versionCode(c)) Result.Available(name.ifEmpty { code.toString() }) else Result.UpToDate
        }.getOrDefault(Result.Failed)
    }
}
