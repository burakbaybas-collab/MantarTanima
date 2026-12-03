package com.burakbaybas.mantartanima.ui

import com.burakbaybas.mantartanima.data.t
import android.content.Context
import android.media.AudioAttributes
import android.media.SoundPool
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.outlined.VolumeOff
import androidx.compose.material.icons.automirrored.outlined.VolumeUp
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.mutableStateOf
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext

/** Uygulama seslerinin (tarama, bulundu, yarışma) tek açma/kapama ayarı. */
object AppSound {
    private var loaded = false
    val on = mutableStateOf(true)

    fun enabled(c: Context): Boolean { load(c); return on.value }

    fun load(c: Context) {
        if (!loaded) {
            on.value = c.getSharedPreferences("ayarlar", Context.MODE_PRIVATE).getBoolean("ses_acik", true)
            loaded = true
        }
    }

    fun set(c: Context, v: Boolean) {
        on.value = v
        c.getSharedPreferences("ayarlar", Context.MODE_PRIVATE).edit().putBoolean("ses_acik", v).apply()
    }

    fun newPool(maxStreams: Int): SoundPool = SoundPool.Builder().setMaxStreams(maxStreams).setAudioAttributes(
        AudioAttributes.Builder().setUsage(AudioAttributes.USAGE_GAME)
            .setContentType(AudioAttributes.CONTENT_TYPE_SONIFICATION).build()
    ).build()
}

/** Hoparlör düğmesi: sesleri açar / kapatır. */
@Composable
fun SoundToggle(tint: Color, modifier: Modifier = Modifier) {
    val context = LocalContext.current
    AppSound.load(context)
    val on = AppSound.on.value
    IconButton(onClick = { AppSound.set(context, !on) }, modifier = modifier) {
        Icon(
            if (on) Icons.AutoMirrored.Outlined.VolumeUp else Icons.AutoMirrored.Outlined.VolumeOff,
            if (on) t("Sesleri kapat") else t("Sesleri aç"), tint = tint,
        )
    }
}
