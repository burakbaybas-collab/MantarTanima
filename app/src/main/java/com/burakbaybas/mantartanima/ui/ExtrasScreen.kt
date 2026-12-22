package com.burakbaybas.mantartanima.ui

import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.ArrowBack
import androidx.compose.material.icons.automirrored.outlined.MenuBook
import androidx.compose.material.icons.outlined.Map
import androidx.compose.material.icons.outlined.PhotoCamera
import androidx.compose.material.icons.outlined.Schedule
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.burakbaybas.mantartanima.R
import com.burakbaybas.mantartanima.data.t
import com.burakbaybas.mantartanima.data.Pathogens

private val XGreen = Color(0xFF17502A)
private val XSub = Color(0xFF5C7A4A)
private val XBorder = Color(0xFFD6E2C8)

/** Ana tanımlamanın dışındaki ek araçlar: bitki patojeni mantarlar, bulgu haritası. */
@Composable
fun ExtrasScreen(onBack: () -> Unit, onPlant: () -> Unit, onPlantAtlas: () -> Unit, onMap: () -> Unit) {
    Column(
        Modifier.fillMaxSize().background(Color(0xFFF7FAF5)).statusBarsPadding().verticalScroll(rememberScrollState())
            .padding(bottom = 16.dp),
    ) {
        Row(verticalAlignment = Alignment.CenterVertically, modifier = Modifier.padding(start = 4.dp, top = 8.dp)) {
            IconButton(onClick = onBack) { Icon(Icons.AutoMirrored.Filled.ArrowBack, t("Geri"), tint = XGreen) }
            Text(t("Ekstralar"), fontWeight = FontWeight.ExtraBold, fontSize = 24.sp, color = XGreen)
        }
        Text(t("Ana tanımlamanın dışındaki ek araçlar"), fontSize = 14.sp, color = XSub,
            modifier = Modifier.padding(horizontal = 16.dp))
        Spacer(Modifier.height(14.dp))

        // Bitki Patojeni Mantarlar
        Surface(
            shape = RoundedCornerShape(22.dp), color = Color.White, border = BorderStroke(1.dp, XBorder),
            modifier = Modifier.fillMaxWidth().padding(horizontal = 16.dp),
        ) {
            Column(Modifier.padding(16.dp)) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Image(
                        painterResource(R.drawable.ill_plant_bottom), null, contentScale = ContentScale.Crop,
                        modifier = Modifier.size(96.dp).clip(RoundedCornerShape(16.dp)),
                    )
                    Spacer(Modifier.width(14.dp))
                    Column(Modifier.weight(1f)) {
                        Text(t("Bitki Patojeni Mantarlar"), fontWeight = FontWeight.Bold, fontSize = 19.sp, color = XGreen, lineHeight = 23.sp)
                        Spacer(Modifier.height(4.dp))
                        Text(t("Pas, külleme, rastık ve diğer bitki hastalığı etkenleri"), fontSize = 13.sp, color = XSub, lineHeight = 17.sp)
                        Spacer(Modifier.height(6.dp))
                        Text(
                            t("{0} tür", Pathogens.ids.size), fontSize = 12.sp, fontWeight = FontWeight.SemiBold, color = XGreen,
                            modifier = Modifier.clip(RoundedCornerShape(50)).background(Color(0xFFE8F0E0)).padding(horizontal = 10.dp, vertical = 3.dp),
                        )
                    }
                }
                Spacer(Modifier.height(14.dp))
                Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                    Button(
                        onClick = onPlant, colors = ButtonDefaults.buttonColors(containerColor = XGreen),
                        modifier = Modifier.weight(1.5f).height(48.dp),
                    ) {
                        Icon(Icons.Outlined.PhotoCamera, null, modifier = Modifier.size(18.dp))
                        Spacer(Modifier.width(6.dp))
                        Text(t("Fotoğrafla tanımla"), maxLines = 1, softWrap = false)
                    }
                    OutlinedButton(
                        onClick = onPlantAtlas, border = BorderStroke(1.5.dp, XGreen),
                        modifier = Modifier.weight(1f).height(48.dp),
                    ) {
                        Icon(Icons.AutoMirrored.Outlined.MenuBook, null, tint = XGreen, modifier = Modifier.size(18.dp))
                        Spacer(Modifier.width(6.dp))
                        Text(t("Atlas"), color = XGreen, maxLines = 1)
                    }
                }
            }
        }
        Spacer(Modifier.height(12.dp))
        ToolCard(Icons.Outlined.Map, t("Bulgu Haritam"), t("Bulgularını arazi haritasında gör"), onClick = onMap)
        Spacer(Modifier.height(12.dp))
        ToolCard(Icons.Outlined.Schedule, t("Yakında"), t("Kültür mantarı kontaminantları"), enabled = false)
    }
}

@Composable
private fun ToolCard(icon: ImageVector, title: String, sub: String, enabled: Boolean = true, onClick: () -> Unit = {}) {
    val a = if (enabled) 1f else 0.5f
    Surface(
        shape = RoundedCornerShape(22.dp), color = Color.White.copy(alpha = if (enabled) 1f else 0.6f), border = BorderStroke(1.dp, XBorder),
        onClick = onClick, enabled = enabled,
        modifier = Modifier.fillMaxWidth().padding(horizontal = 16.dp),
    ) {
        Row(Modifier.padding(16.dp), verticalAlignment = Alignment.CenterVertically) {
            Box(Modifier.size(56.dp).clip(RoundedCornerShape(14.dp)).background(Color(0xFFE8F0E0)), contentAlignment = Alignment.Center) {
                Icon(icon, null, tint = XGreen.copy(alpha = a), modifier = Modifier.size(30.dp))
            }
            Spacer(Modifier.width(14.dp))
            Column(Modifier.weight(1f)) {
                Text(title, fontWeight = FontWeight.Bold, fontSize = 17.sp, color = XGreen.copy(alpha = a))
                Text(sub, fontSize = 13.sp, color = XSub.copy(alpha = a))
            }
        }
    }
}
