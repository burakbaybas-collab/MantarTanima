package com.burakbaybas.mantartanima.ui

import com.burakbaybas.mantartanima.data.t
import android.graphics.BitmapFactory
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.horizontalScroll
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
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.outlined.Search
import androidx.compose.material.icons.outlined.Spa
import androidx.compose.material.icons.automirrored.filled.ArrowBack
import androidx.compose.material3.IconButton
import androidx.compose.material3.Icon
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.OutlinedTextFieldDefaults
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.produceState
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.ImageBitmap
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.burakbaybas.mantartanima.data.Edibility
import com.burakbaybas.mantartanima.data.Species
import com.burakbaybas.mantartanima.data.SpeciesCatalog
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import java.text.Normalizer

private val AGreen = Color(0xFF17502A)

private fun norm(s: String) = Normalizer.normalize(s.lowercase()
    .replace('ı', 'i').replace('ğ', 'g').replace('ü', 'u').replace('ş', 's').replace('ö', 'o').replace('ç', 'c'),
    Normalizer.Form.NFD).replace(Regex("\\p{M}"), "")

/** Atlas: uygulamanın tanıdığı tüm türlerin listesi; arama, yenilebilirlik filtresi, tür sayfası. */
@Composable
fun AtlasScreen(pathogens: Boolean = false, onBack: (() -> Unit)? = null) {
    val context = LocalContext.current
    // Yalnızca yüklü modelin tanıdığı türler: örnek fotoğrafı hazır olsa da modelde olmayan türler listelenmez
    val all = remember {
        val labels = runCatching { context.assets.open("labels.txt").bufferedReader().useLines { l -> l.map { it.trim() }.filter { it.isNotEmpty() }.toSet() } }.getOrDefault(emptySet())
        val aliases = com.burakbaybas.mantartanima.data.Merged.aliases(context)
        SpeciesCatalog.all.filter { (labels.isEmpty() || it.id in labels) && it.id !in aliases && ExampleCatalog.forSpecies(context, it.id).isNotEmpty() &&
            com.burakbaybas.mantartanima.data.Pathogens.isPathogen(it.id) == pathogens }
    }
    var query by remember { mutableStateOf("") }
    var filter by remember { mutableStateOf<Edibility?>(null) }
    var open by remember { mutableStateOf<Species?>(null) }
    val q = norm(query.trim())
    val shown = remember(q, filter) {
        all.filter { s ->
            (filter == null || s.edibility == filter) &&
                (q.isEmpty() || norm(s.latinName).contains(q) || norm(s.turkishName).contains(q) || norm(s.otherNames).contains(q) ||
                    norm(com.burakbaybas.mantartanima.data.Synonyms.label(s.id)?.second ?: "").contains(q) ||
                    norm(com.burakbaybas.mantartanima.data.Synonyms.currentOf(s.id) ?: "").contains(q))
        }
    }

    Column(Modifier.fillMaxSize().background(Color(0xFFF7FAF5)).statusBarsPadding()) {
        Row(verticalAlignment = Alignment.CenterVertically, modifier = Modifier.padding(start = if (onBack != null) 4.dp else 16.dp, top = 12.dp)) {
            if (onBack != null) IconButton(onClick = onBack) { Icon(Icons.AutoMirrored.Filled.ArrowBack, t("Geri"), tint = AGreen) }
            Text(if (pathogens) t("Bitki Patojeni Mantarlar") else t("Atlas"), fontWeight = FontWeight.ExtraBold,
                fontSize = if (pathogens) 21.sp else 24.sp, color = AGreen)
        }
        Text(t("{0} türü inceleyin; dokununca fotoğrafları ve bilgileri açılır.", all.size), fontSize = 13.sp,
            color = Color(0xFF5F6660), modifier = Modifier.padding(horizontal = 16.dp))
        OutlinedTextField(
            value = query, onValueChange = { query = it },
            placeholder = { Text(t("Tür ara (Türkçe veya Latince)")) },
            leadingIcon = { Icon(Icons.Outlined.Search, null) },
            singleLine = true,
            shape = RoundedCornerShape(50),
            colors = OutlinedTextFieldDefaults.colors(focusedBorderColor = AGreen, unfocusedContainerColor = Color.White,
                focusedContainerColor = Color.White),
            modifier = Modifier.fillMaxWidth().padding(horizontal = 16.dp, vertical = 8.dp),
        )
        if (!pathogens) Row(Modifier.horizontalScroll(rememberScrollState()).padding(horizontal = 16.dp),
            horizontalArrangement = Arrangement.spacedBy(6.dp)) {
            val opts = listOf(null) + listOf(Edibility.EDIBLE, Edibility.EDIBLE_WITH_CAUTION, Edibility.INEDIBLE, Edibility.POISONOUS, Edibility.DEADLY)
            opts.forEach { e ->
                val sel = filter == e
                val label = e?.style?.label ?: t("Tümü")
                Text(
                    label, fontSize = 13.sp, fontWeight = FontWeight.SemiBold,
                    color = if (sel) Color.White else (e?.style?.color ?: AGreen),
                    modifier = Modifier.clip(RoundedCornerShape(50))
                        .background(if (sel) (e?.style?.color ?: AGreen) else Color.White)
                        .border(1.dp, e?.style?.border ?: Color(0xFFCFE2C3), RoundedCornerShape(50))
                        .clickable { filter = if (sel) null else e }
                        .padding(horizontal = 12.dp, vertical = 6.dp),
                )
            }
        }
        Text(t("{0} tür", shown.size), fontSize = 12.sp, color = Color(0xFF6B716C), modifier = Modifier.padding(start = 16.dp, top = 6.dp))
        if (all.isEmpty() && pathogens) Text(
            t("Bu bölümün türleri ve örnek fotoğrafları, tanıma modeli hazır olduğunda burada görünecek."),
            fontSize = 14.sp, color = Color(0xFF5F6660), modifier = Modifier.padding(16.dp),
        )
        LazyColumn(Modifier.fillMaxSize()) {
            items(shown, key = { it.id }) { s -> SpeciesRow(s) { open = s } }
        }
    }
    open?.let { SpeciesPhotosDialog(it) { open = null } }
}

@Composable
private fun SpeciesRow(s: Species, onClick: () -> Unit) {
    val context = LocalContext.current
    val thumb by produceState<ImageBitmap?>(null, s.id) {
        value = withContext(Dispatchers.IO) {
            ExampleCatalog.forSpecies(context, s.id).firstOrNull()?.let { p ->
                runCatching {
                    context.assets.open("examples/${p.file}").use {
                        BitmapFactory.decodeStream(it, null, BitmapFactory.Options().apply { inSampleSize = 3 })?.asImageBitmap()
                    }
                }.getOrNull()
            }
        }
    }
    Row(
        Modifier.fillMaxWidth().clickable(onClick = onClick).padding(horizontal = 16.dp, vertical = 8.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Box(Modifier.size(56.dp).clip(RoundedCornerShape(10.dp)).background(Color(0xFFE6EBE3))) {
            thumb?.let { Image(it, null, contentScale = ContentScale.Crop, modifier = Modifier.fillMaxSize()) }
        }
        Spacer(Modifier.width(12.dp))
        Column(Modifier.weight(1f)) {
            Text(s.latinName, fontStyle = FontStyle.Italic, fontWeight = FontWeight.Bold, fontSize = 15.sp, color = Color(0xFF22262A))
            if (s.turkishName.isNotBlank()) Text(s.turkishName, fontSize = 13.sp, color = Color(0xFF5F6660))
            com.burakbaybas.mantartanima.data.Synonyms.currentOf(s.id)?.let {
                Text(t("güncel adı: {0}", it), fontSize = 12.sp, fontStyle = FontStyle.Italic, color = Color(0xFF8A908B))
            }
            com.burakbaybas.mantartanima.data.Synonyms.label(s.id)?.let { (lb, nm) ->
                Text("${lb.lowercase()}: $nm", fontSize = 12.sp, fontStyle = FontStyle.Italic, color = Color(0xFF8A908B))
            }
        }
        Spacer(Modifier.width(8.dp))
        val st = s.edibility.style
        if (com.burakbaybas.mantartanima.data.Pathogens.isPathogen(s.id) && s.edibility != Edibility.POISONOUS && s.edibility != Edibility.DEADLY) {
            PathogenBadge()
            return@Row
        }
        Row(
            Modifier.clip(RoundedCornerShape(50)).background(st.background).border(1.dp, st.border, RoundedCornerShape(50))
                .padding(horizontal = 8.dp, vertical = 3.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            EdibilityIcon(s.edibility, 14.dp)
            Spacer(Modifier.width(4.dp))
            Text(st.label, color = st.color, fontSize = 11.sp, fontWeight = FontWeight.Bold)
        }
    }
    Spacer(Modifier.height(0.dp))
}

/** Bitki patojeni türlerde yenebilirlik yerine gösterilen etiket. */
@Composable
fun PathogenBadge() {
    Row(
        Modifier.clip(RoundedCornerShape(50)).background(Color(0xFFFFF3E0)).border(1.dp, Color(0xFFE8C48A), RoundedCornerShape(50))
            .padding(horizontal = 8.dp, vertical = 3.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Icon(Icons.Outlined.Spa, null, tint = Color(0xFF9A5B00), modifier = Modifier.size(14.dp))
        Spacer(Modifier.width(4.dp))
        Text(t("Bitki patojeni"), color = Color(0xFF9A5B00), fontSize = 11.sp, fontWeight = FontWeight.Bold)
    }
}
