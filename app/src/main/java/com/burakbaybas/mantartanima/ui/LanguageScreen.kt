package com.burakbaybas.mantartanima.ui

import android.app.Activity
import android.content.Context
import android.content.Intent
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.ui.draw.clip
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.burakbaybas.mantartanima.R
import com.burakbaybas.mantartanima.data.I18n
import com.burakbaybas.mantartanima.data.t

/** İlk açılışta gösterilen dil seçimi (her dil kendi adıyla). */
@Composable
fun LanguageScreen(onChosen: () -> Unit) {
    val context = LocalContext.current
    Column(
        Modifier
            .fillMaxSize()
            .background(Color(0xFFF7FAF5))
            .statusBarsPadding()
            .navigationBarsPadding()
            .verticalScroll(rememberScrollState())
            .padding(horizontal = 28.dp, vertical = 24.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
    ) {
        Spacer(Modifier.height(20.dp))
        Image(painterResource(R.drawable.logo_mark), contentDescription = "FungiLens", modifier = Modifier.size(110.dp))
        Spacer(Modifier.height(10.dp))
        Text("FungiLens", fontSize = 30.sp, fontWeight = FontWeight.ExtraBold, color = Color(0xFF17502A))
        Spacer(Modifier.height(18.dp))
        Text("Dil seçin · Choose your language", fontSize = 15.sp, color = Color(0xFF4B5563))
        Spacer(Modifier.height(18.dp))
        LanguageList(current = null) { code ->
            I18n.set(context, code)
            onChosen()
        }
    }
}

@Composable
private fun LanguageList(current: String?, onPick: (String) -> Unit) {
    Column(verticalArrangement = Arrangement.spacedBy(10.dp)) {
        I18n.LANGS.forEach { (code, name, flag) ->
            val sel = code == current
            Row(
                Modifier
                    .fillMaxWidth()
                    .background(if (sel) Color(0xFFDDEBD5) else Color.White, RoundedCornerShape(16.dp))
                    .border(1.5.dp, if (sel) Color(0xFF17502A) else Color(0xFFD7E3D0), RoundedCornerShape(16.dp))
                    .clickable { onPick(code) }
                    .padding(horizontal = 18.dp, vertical = 14.dp),
                verticalAlignment = Alignment.CenterVertically,
            ) {
                Text(flag, fontSize = 26.sp)
                Spacer(Modifier.width(14.dp))
                Text(name, fontSize = 18.sp, fontWeight = FontWeight.SemiBold, color = Color(0xFF1F2A1F))
            }
        }
    }
}

/** Geliştirici penceresinden dil değiştirme; seçimden sonra uygulama yeni dille yeniden açılır. */
@Composable
fun LanguageDialog(onDismiss: () -> Unit) {
    val context = LocalContext.current
    AlertDialog(
        onDismissRequest = onDismiss,
        confirmButton = { TextButton(onClick = onDismiss) { Text(t("Kapat")) } },
        title = { Text(t("Dil")) },
        text = {
            Column(Modifier.verticalScroll(rememberScrollState())) {
                LanguageList(current = I18n.lang) { code ->
                    onDismiss()
                    I18n.switchTo(code)
                }
            }
        },
    )
}

/** Dil değişirken kısa süre görünen geçiş ekranı: yeşil zemin, seçilen dilin bayrağı ve adı. */
@Composable
fun LanguageSwitchOverlay() {
    val target = I18n.switching
    var shown by androidx.compose.runtime.remember { androidx.compose.runtime.mutableStateOf<String?>(null) }
    if (target != null) shown = target
    androidx.compose.animation.AnimatedVisibility(
        visible = target != null,
        enter = androidx.compose.animation.fadeIn(androidx.compose.animation.core.tween(220)),
        exit = androidx.compose.animation.fadeOut(androidx.compose.animation.core.tween(380)),
    ) {
        val lang = I18n.LANGS.firstOrNull { it.first == shown }
        // Ana sayfayla aynı zemin: orman fotoğrafı + açık krem perde
        androidx.compose.foundation.layout.Box(Modifier.fillMaxSize().clickable(enabled = false) {}) {
            Image(
                painterResource(R.drawable.bg_forest), contentDescription = null,
                contentScale = androidx.compose.ui.layout.ContentScale.Crop, modifier = Modifier.fillMaxSize(),
            )
            androidx.compose.foundation.layout.Box(
                Modifier.fillMaxSize().background(
                    androidx.compose.ui.graphics.Brush.verticalGradient(
                        0f to Color(0xF2FBF8F2), 0.55f to Color(0xCCFBF8F2), 1f to Color(0x66FBF8F2),
                    )
                )
            )
            Column(
                Modifier.fillMaxSize(),
                verticalArrangement = Arrangement.Center,
                horizontalAlignment = Alignment.CenterHorizontally,
            ) {
                // Logo: çerçevesiz, zeminsiz; altında iki renkli FungiLens yazısı (ana sayfadaki gibi)
                Image(painterResource(R.drawable.logo_mark), contentDescription = "FungiLens", modifier = Modifier.size(130.dp))
                Text(
                    androidx.compose.ui.text.buildAnnotatedString {
                        pushStyle(androidx.compose.ui.text.SpanStyle(color = Color(0xFF17502A))); append("Fungi"); pop()
                        pushStyle(androidx.compose.ui.text.SpanStyle(color = Color(0xFF4E9A2F))); append("Lens"); pop()
                    },
                    fontSize = 44.sp, fontWeight = FontWeight.ExtraBold, lineHeight = 48.sp,
                )
                Spacer(Modifier.height(36.dp))
                Text(lang?.third ?: "🌐", fontSize = 56.sp)
                Spacer(Modifier.height(10.dp))
                Text(lang?.second ?: "", fontSize = 22.sp, fontWeight = FontWeight.Bold, color = Color(0xFF17502A))
            }
        }
    }
}
