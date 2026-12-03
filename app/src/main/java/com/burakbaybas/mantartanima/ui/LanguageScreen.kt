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
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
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
                    if (code != I18n.lang) {
                        I18n.set(context, code)
                        restart(context)
                    } else onDismiss()
                }
            }
        },
    )
}

private fun restart(context: Context) {
    val activity = context as? Activity ?: return
    val intent = context.packageManager.getLaunchIntentForPackage(context.packageName)?.apply {
        addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TASK)
    } ?: return
    activity.startActivity(intent)
    activity.finish()
    Runtime.getRuntime().exit(0)
}
