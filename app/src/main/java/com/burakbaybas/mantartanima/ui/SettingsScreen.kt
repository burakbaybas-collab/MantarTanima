package com.burakbaybas.mantartanima.ui

import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.outlined.VolumeUp
import androidx.compose.material.icons.outlined.Public
import androidx.compose.material.icons.outlined.Settings
import androidx.compose.material.icons.outlined.SystemUpdate
import androidx.compose.material.icons.outlined.Translate
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Icon
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Switch
import androidx.compose.material3.SwitchDefaults
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.platform.LocalUriHandler
import com.burakbaybas.mantartanima.data.Update
import kotlinx.coroutines.launch
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.burakbaybas.mantartanima.R
import com.burakbaybas.mantartanima.data.I18n
import com.burakbaybas.mantartanima.data.Region
import com.burakbaybas.mantartanima.data.t

private val SGreen = Color(0xFF17502A)

/** Ana sayfadaki ayarlar çarkı: dil, ülke ve ses ayarlarını açar. */
@Composable
fun SettingsButton(tint: Color) {
    var open by remember { mutableStateOf(false) }
    Box(
        Modifier
            .size(46.dp)
            .clip(CircleShape)
            .clickable(onClickLabel = t("Ayarlar")) { open = true },
        contentAlignment = Alignment.Center,
    ) {
        Icon(Icons.Outlined.Settings, t("Ayarlar"), tint = tint, modifier = Modifier.size(30.dp))
    }
    if (open) SettingsDialog { open = false }
}

@Composable
fun SettingsDialog(onDismiss: () -> Unit) {
    val context = LocalContext.current
    AppSound.load(context)
    Region.load(context)
    var langOpen by remember { mutableStateOf(false) }
    var countryOpen by remember { mutableStateOf(false) }
    var aboutOpen by remember { mutableStateOf(false) }
    var updateState by remember { mutableStateOf<Update.Result?>(null) }
    var checking by remember { mutableStateOf(false) }
    val scope = rememberCoroutineScope()
    val uriHandler = LocalUriHandler.current
    val langRow = I18n.LANGS.firstOrNull { it.first == I18n.lang }
    AlertDialog(
        onDismissRequest = onDismiss,
        confirmButton = { TextButton(onClick = onDismiss) { Text(t("Kapat")) } },
        icon = { Icon(Icons.Outlined.Settings, null, tint = SGreen) },
        title = { Text(t("Ayarlar")) },
        text = {
            Column(verticalArrangement = Arrangement.spacedBy(10.dp)) {
                SettingRow(Icons.Outlined.Translate, t("Dil"), "${langRow?.third ?: ""} ${langRow?.second ?: ""}".trim()) { langOpen = true }
                SettingRow(Icons.Outlined.Public, t("Ülke"), "${Region.flag(Region.code)} ${Region.name(Region.code)}") { countryOpen = true }
                Text(
                    t("Ülke, sonuçlarda o bölgede görülen türleri öne almak için kullanılır; hiçbir tür gizlenmez."),
                    fontSize = 12.sp, color = Color(0xFF6B7280), modifier = Modifier.padding(horizontal = 6.dp),
                )
                Row(
                    Modifier
                        .fillMaxWidth()
                        .background(Color.White, RoundedCornerShape(14.dp))
                        .border(1.dp, Color(0xFFD7E3D0), RoundedCornerShape(14.dp))
                        .clickable { AppSound.set(context, !AppSound.on.value) }
                        .padding(horizontal = 14.dp, vertical = 8.dp),
                    verticalAlignment = Alignment.CenterVertically,
                ) {
                    Icon(Icons.AutoMirrored.Outlined.VolumeUp, null, tint = SGreen)
                    Spacer(Modifier.width(12.dp))
                    Text(t("Sesler"), fontSize = 16.sp, fontWeight = FontWeight.SemiBold, modifier = Modifier.weight(1f))
                    Switch(
                        checked = AppSound.on.value, onCheckedChange = { AppSound.set(context, it) },
                        colors = SwitchDefaults.colors(checkedTrackColor = SGreen),
                    )
                }
                Row(
                    Modifier
                        .fillMaxWidth()
                        .background(Color.White, RoundedCornerShape(14.dp))
                        .border(1.dp, Color(0xFFD7E3D0), RoundedCornerShape(14.dp))
                        .clickable(enabled = !checking) {
                            val st = updateState
                            if (Update.fromPlay(context)) {
                                uriHandler.openUri(Update.playUrl(context))
                            } else if (st is Update.Result.Available) {
                                uriHandler.openUri(Update.apkUrl(context))
                            } else {
                                checking = true
                                scope.launch { updateState = Update.check(context); checking = false }
                            }
                        }
                        .padding(horizontal = 14.dp, vertical = 12.dp),
                    verticalAlignment = Alignment.CenterVertically,
                ) {
                    Icon(Icons.Outlined.SystemUpdate, null, tint = SGreen)
                    Spacer(Modifier.width(12.dp))
                    Column(Modifier.weight(1f)) {
                        val st = updateState
                        Text(
                            if (st is Update.Result.Available) t("Yeni sürümü indir") else t("Güncellemeleri denetle"),
                            fontSize = 16.sp, fontWeight = FontWeight.SemiBold, color = Color(0xFF1F2A1F),
                        )
                        val sub = when {
                            checking -> t("Denetleniyor…")
                            st is Update.Result.Available -> t("Yeni sürüm var: {0}", st.name)
                            st == Update.Result.UpToDate -> t("Güncel sürümü kullanıyorsunuz.")
                            st == Update.Result.Failed -> t("Bağlantı kurulamadı. İnternet bağlantınızı denetleyin.")
                            else -> null
                        }
                        if (sub != null) Text(sub, fontSize = 13.sp, color = if (st is Update.Result.Available) SGreen else Color(0xFF6B7280))
                    }
                }
                Text(
                    t("Uygulama hakkında"),
                    fontSize = 15.sp, fontWeight = FontWeight.SemiBold, color = SGreen,
                    textDecoration = androidx.compose.ui.text.style.TextDecoration.Underline,
                    modifier = Modifier
                        .align(Alignment.CenterHorizontally)
                        .clip(RoundedCornerShape(8.dp))
                        .clickable { aboutOpen = true }
                        .padding(horizontal = 12.dp, vertical = 8.dp),
                )
                Text(
                    t("Sürüm {0}", Update.versionName(context)),
                    fontSize = 12.sp, color = Color(0xFF9CA3AF),
                    modifier = Modifier.align(Alignment.CenterHorizontally),
                )
            }
        },
    )
    if (aboutOpen) AboutDialog(onDismiss = { aboutOpen = false })
    if (langOpen) LanguageDialog { langOpen = false }
    if (countryOpen) CountryDialog { countryOpen = false }
}

@Composable
private fun SettingRow(icon: ImageVector, title: String, value: String, onClick: () -> Unit) {
    Row(
        Modifier
            .fillMaxWidth()
            .background(Color.White, RoundedCornerShape(14.dp))
            .border(1.dp, Color(0xFFD7E3D0), RoundedCornerShape(14.dp))
            .clickable(onClick = onClick)
            .padding(horizontal = 14.dp, vertical = 14.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Icon(icon, null, tint = SGreen)
        Spacer(Modifier.width(12.dp))
        Column(Modifier.weight(1f)) {
            Text(title, fontSize = 13.sp, color = Color(0xFF6B7280))
            Text(value, fontSize = 16.sp, fontWeight = FontWeight.SemiBold, color = Color(0xFF1F2A1F))
        }
        Text("›", fontSize = 22.sp, color = Color(0xFF9CA3AF))
    }
}

/** Arama kutulu ülke listesi; en üstte "Tüm dünya", ardından telefonun önerdiği ülke. */
@Composable
private fun CountryList(current: String?, suggested: String, onPick: (String) -> Unit, modifier: Modifier = Modifier) {
    var q by remember { mutableStateOf("") }
    val all = remember(I18n.lang) { Region.countries() }
    val shown = remember(q, all) {
        val s = q.trim().lowercase()
        if (s.isEmpty()) all else all.filter { it.second.lowercase().contains(s) || it.first.lowercase() == s }
    }
    Column(modifier) {
        OutlinedTextField(
            value = q, onValueChange = { q = it }, singleLine = true,
            placeholder = { Text(t("Ülke ara")) }, modifier = Modifier.fillMaxWidth(),
        )
        Spacer(Modifier.height(8.dp))
        LazyColumn(verticalArrangement = Arrangement.spacedBy(6.dp)) {
            if (q.isBlank()) {
                val top = listOf(Region.WORLD) + listOfNotNull(suggested.takeIf { it.isNotEmpty() })
                items(top) { c -> CountryItem(c, c == current, onPick) }
                item { Spacer(Modifier.height(6.dp)) }
            }
            items(shown, key = { it.first }) { (c, _) -> CountryItem(c, c == current, onPick) }
        }
    }
}

@Composable
private fun CountryItem(code: String, selected: Boolean, onPick: (String) -> Unit) {
    Row(
        Modifier
            .fillMaxWidth()
            .background(if (selected) Color(0xFFDDEBD5) else Color.White, RoundedCornerShape(12.dp))
            .border(1.dp, if (selected) SGreen else Color(0xFFD7E3D0), RoundedCornerShape(12.dp))
            .clickable { onPick(code) }
            .padding(horizontal = 14.dp, vertical = 11.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Text(Region.flag(code), fontSize = 22.sp)
        Spacer(Modifier.width(12.dp))
        Text(Region.name(code), fontSize = 16.sp, fontWeight = FontWeight.Medium, color = Color(0xFF1F2A1F))
    }
}

@Composable
fun CountryDialog(onDismiss: () -> Unit) {
    val context = LocalContext.current
    val suggested = remember { Region.suggested(context) }
    AlertDialog(
        onDismissRequest = onDismiss,
        confirmButton = { TextButton(onClick = onDismiss) { Text(t("Kapat")) } },
        title = { Text(t("Ülke")) },
        text = {
            CountryList(Region.code, suggested, onPick = { Region.set(context, it); onDismiss() }, Modifier.heightIn(max = 480.dp))
        },
    )
}

/** İlk açılışta dil seçiminden sonra gösterilen ülke seçimi. */
@Composable
fun CountryScreen(onChosen: () -> Unit) {
    val context = LocalContext.current
    val suggested = remember { Region.suggested(context) }
    Column(
        Modifier
            .fillMaxSize()
            .background(Color(0xFFF7FAF5))
            .statusBarsPadding()
            .navigationBarsPadding()
            .padding(horizontal = 24.dp, vertical = 16.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
    ) {
        Image(painterResource(R.drawable.logo_mark), contentDescription = "FungiLens", modifier = Modifier.size(72.dp))
        Spacer(Modifier.height(8.dp))
        Text(t("Ülkenizi seçin"), fontSize = 22.sp, fontWeight = FontWeight.Bold, color = SGreen)
        Spacer(Modifier.height(6.dp))
        Text(
            t("Ülke, sonuçlarda o bölgede görülen türleri öne almak için kullanılır; hiçbir tür gizlenmez."),
            fontSize = 13.sp, color = Color(0xFF4B5563),
        )
        Spacer(Modifier.height(12.dp))
        CountryList(null, suggested, onPick = { Region.set(context, it); onChosen() }, Modifier.weight(1f))
    }
}
