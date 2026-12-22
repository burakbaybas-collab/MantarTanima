package com.burakbaybas.mantartanima.ui

import com.burakbaybas.mantartanima.data.t
import android.content.Context
import android.graphics.BitmapFactory
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.border
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.TextButton
import androidx.compose.ui.text.font.FontStyle
import com.burakbaybas.mantartanima.data.Species
import com.burakbaybas.mantartanima.data.SpeciesCatalog
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.Image
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.outlined.PhotoLibrary
import androidx.compose.material3.Card
import androidx.compose.material3.CardDefaults
import androidx.compose.material3.Icon
import androidx.compose.ui.Alignment
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.ImageBitmap
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.window.Dialog

data class ExamplePhoto(val file: String, val license: String, val attribution: String)

/** assets/examples.tsv: id, file, license, attribution. Uygulamaya gömülü, internet gerekmez. */
object ExampleCatalog {
    @Volatile private var cache: Map<String, List<ExamplePhoto>>? = null

    fun forSpecies(context: Context, id: String): List<ExamplePhoto> {
        val map = cache ?: load(context).also { cache = it }
        return map[id].orEmpty()
    }

    private fun load(context: Context): Map<String, List<ExamplePhoto>> = runCatching {
        context.assets.open("examples.tsv").bufferedReader(Charsets.UTF_8).useLines { lines ->
            lines.drop(1).mapNotNull { line ->
                val c = line.split('\t')
                if (c.size < 4) null else c[0] to ExamplePhoto(c[1], c[2], c[3])
            }.groupBy({ it.first }, { it.second })
        }
    }.getOrDefault(emptyMap())
}

private fun credit(p: ExamplePhoto): String {
    // iNaturalist biçimi: "(c) Ad, some rights reserved (CC BY-NC)" -> "© Ad · CC BY-NC"
    val name = p.attribution
        .replace(Regex("""^\(c\)\s*""", RegexOption.IGNORE_CASE), "")
        .replace(Regex(""",?\s*(some|all|no) rights reserved.*$""", RegexOption.IGNORE_CASE), "")
        .trim()
    return if (name.isBlank()) "${p.license} · iNaturalist" else "© $name · ${p.license} · iNaturalist"
}

@Composable
fun ExamplePhotos(speciesId: String) {
    val context = LocalContext.current
    val photos = remember(speciesId) { ExampleCatalog.forSpecies(context, speciesId) }
    if (photos.isEmpty()) return
    val images: List<ImageBitmap?> = remember(speciesId) { loadExampleImages(context, photos) }
    var open by remember { mutableStateOf<Int?>(null) }

    Card(
        modifier = Modifier.fillMaxWidth(),
        colors = CardDefaults.cardColors(containerColor = Color.White),
        border = BorderStroke(1.dp, Color(0xFFCFE2C3)),
        elevation = CardDefaults.cardElevation(defaultElevation = 2.dp),
    ) {
        Column(Modifier.padding(16.dp)) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Icon(Icons.Outlined.PhotoLibrary, null, tint = Color(0xFF2E7D32), modifier = Modifier.size(22.dp))
                Spacer(Modifier.width(8.dp))
                Text(t("Bu türün örnek fotoğrafları"), fontWeight = FontWeight.Bold, color = Color(0xFF1F2A22), fontSize = 17.sp)
            }
            Spacer(Modifier.height(2.dp))
            Text(t("Kendi mantarınızla karşılaştırmak için dokunup büyütün."), fontSize = 13.sp, color = Color(0xFF5F6660))
            Spacer(Modifier.height(10.dp))
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                images.forEachIndexed { i, img ->
                    if (img != null) {
                        Image(
                            img, contentDescription = t("Örnek fotoğraf {0}", i + 1), contentScale = ContentScale.Crop,
                            modifier = Modifier.weight(1f).aspectRatio(1f).clip(RoundedCornerShape(10.dp))
                                .clickable { open = i },
                        )
                    } else {
                        Spacer(Modifier.weight(1f))
                    }
                }
                repeat(3 - images.size) { Spacer(Modifier.weight(1f)) }
            }
        }
    }

    open?.let { i ->
        val img = images.getOrNull(i)
        if (img != null) {
            Dialog(onDismissRequest = { open = null }) {
                // Fotoğraflar 400 piksel; çok büyütülünce bulanıklaşmasın diye en çok 320dp genişlikte gösterilir
                Column(
                    Modifier.widthIn(max = 320.dp).clip(RoundedCornerShape(14.dp)).background(Color.White).clickable { open = null },
                ) {
                    Image(img, null, contentScale = ContentScale.FillWidth, modifier = Modifier.fillMaxWidth())
                    Text(
                        credit(photos[i]), fontSize = 12.sp, color = Color(0xFF444A45),
                        modifier = Modifier.padding(10.dp),
                    )
                }
            }
        }
    }
}

data class Taxonomy(val kingdom: String, val phylum: String, val klass: String, val order: String, val family: String)

/** assets/taxonomy.tsv: id, kingdom, phylum, class, order, family (GBIF). */
object TaxonomyCatalog {
    @Volatile private var cache: Map<String, Taxonomy>? = null

    fun forSpecies(context: Context, id: String): Taxonomy? {
        val map = cache ?: load(context).also { cache = it }
        return map[id]
    }

    private fun load(context: Context): Map<String, Taxonomy> = runCatching {
        context.assets.open("taxonomy.tsv").bufferedReader(Charsets.UTF_8).useLines { lines ->
            lines.drop(1).mapNotNull { line ->
                val c = line.split('\t')
                if (c.size < 6) null else c[0] to Taxonomy(c[1], c[2], c[3], c[4], c[5])
            }.toMap()
        }
    }.getOrDefault(emptyMap())
}

internal fun loadExampleImages(context: Context, photos: List<ExamplePhoto>): List<ImageBitmap?> = photos.map { p ->
    runCatching {
        context.assets.open("examples/${p.file}").use { BitmapFactory.decodeStream(it).asImageBitmap() }
    }.getOrNull()
}

/** Benzer türün adına dokununca: üstte türün adı, altında 3 örnek fotoğrafı. */
@Composable
fun SpeciesPhotosDialog(species: Species, onDismiss: () -> Unit) {
    val context = LocalContext.current
    val photos = remember(species.id) { ExampleCatalog.forSpecies(context, species.id) }
    val images = remember(species.id) { loadExampleImages(context, photos) }
    var sel by remember(species.id) { mutableStateOf(0) }
    Dialog(onDismissRequest = onDismiss) {
        Column(
            Modifier.widthIn(max = 340.dp).clip(RoundedCornerShape(18.dp)).background(Color.White)
                .verticalScroll(rememberScrollState()).padding(16.dp),
        ) {
            Text(species.latinName, fontStyle = FontStyle.Italic, fontWeight = FontWeight.ExtraBold, fontSize = 21.sp,
                color = Color(0xFF1F2A22))
            if (species.turkishName.isNotBlank()) {
                Text(species.turkishName, fontWeight = FontWeight.SemiBold, fontSize = 16.sp, color = Color(0xFF444A45))
            }
            Spacer(Modifier.height(8.dp))
            EdibilityBadge(species.edibility)
            Spacer(Modifier.height(12.dp))
            if (images.none { it != null }) {
                Text(t("Bu tür için örnek fotoğraf yok."), fontSize = 14.sp, color = Color(0xFF5F6660))
            } else {
                images.getOrNull(sel)?.let { img ->
                    Image(img, null, contentScale = ContentScale.Crop,
                        modifier = Modifier.fillMaxWidth().aspectRatio(1f).clip(RoundedCornerShape(12.dp)))
                    Text(credit(photos[sel]), fontSize = 11.sp, color = Color(0xFF5F6660),
                        modifier = Modifier.padding(top = 4.dp))
                }
                Spacer(Modifier.height(8.dp))
                Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    images.forEachIndexed { i, img ->
                        if (img != null) {
                            Image(
                                img, t("Örnek fotoğraf {0}", i + 1), contentScale = ContentScale.Crop,
                                modifier = Modifier.weight(1f).aspectRatio(1f).clip(RoundedCornerShape(8.dp))
                                    .border(if (i == sel) 3.dp else 0.dp, Color(0xFF2E7D32), RoundedCornerShape(8.dp))
                                    .clickable { sel = i },
                            )
                        } else Spacer(Modifier.weight(1f))
                    }
                    repeat(3 - images.size) { Spacer(Modifier.weight(1f)) }
                }
            }
            SpeciesInfo(species)
            Spacer(Modifier.height(10.dp))
            TextButton(onClick = onDismiss, modifier = Modifier.align(Alignment.End)) {
                Text(t("Kapat"), color = Color(0xFF17502A), fontWeight = FontWeight.Bold)
            }
        }
    }
}

/** Örnek fotoğrafların hak sahipleri ve lisansları (Creative Commons atıf yükümlülüğü). */
@Composable
fun PhotoCreditsDialog(onDismiss: () -> Unit) {
    val context = LocalContext.current
    val rows = remember {
        SpeciesCatalog.all.flatMap { sp ->
            ExampleCatalog.forSpecies(context, sp.id).map { sp.latinName to credit(it) }
        }
    }
    // Pencere boyutu sabit: içerik kaydırıldıkça satır uzunluğuna göre büyüyüp küçülmez
    Dialog(onDismissRequest = onDismiss, properties = androidx.compose.ui.window.DialogProperties(usePlatformDefaultWidth = false)) {
        Column(
            Modifier.fillMaxWidth(0.92f).fillMaxHeight(0.86f)
                .clip(RoundedCornerShape(18.dp)).background(Color.White).padding(16.dp)
        ) {
            Text(t("Kaynaklar ve lisanslar"), fontWeight = FontWeight.ExtraBold, fontSize = 19.sp, color = Color(0xFF17502A))
            Spacer(Modifier.height(8.dp))
            // Başlıktaki açıklamalar da listeyle birlikte kayar; böylece fotoğraf listesi dar bir alana sıkışmaz
            LazyColumn(Modifier.weight(1f).fillMaxWidth()) {
                item { Column {
                    if (com.burakbaybas.mantartanima.data.I18n.lang == "tr") {  // Türkçe adların kaynağı yalnızca Türkçede gösterilir
                        Column(Modifier.fillMaxWidth().clip(RoundedCornerShape(10.dp)).background(Color(0xFFEAF3E4)).padding(10.dp)) {
                            Text("Türkçe adlar", fontWeight = FontWeight.Bold, fontSize = 14.sp, color = Color(0xFF17502A))
                            Spacer(Modifier.height(4.dp))
                            Text(
                                "Mantarların Türkçe bilimsel adları esas olarak aşağıdaki eserden alınmıştır:",
                                fontSize = 13.sp, color = Color(0xFF33373D), lineHeight = 18.sp,
                            )
                            Spacer(Modifier.height(4.dp))
                            Text(
                                "Sesli, E., Asan, A., Selçuk, F. (ed.), Abacı Günyar, Ö., Akata, I., Akgül, H. ve diğ. (2020). Türkiye Mantarları Listesi (The Checklist of Fungi of Turkey). Ali Nihat Gökyiğit Vakfı Yayını, İstanbul.",
                                fontSize = 12.sp, fontStyle = FontStyle.Italic, color = Color(0xFF33373D), lineHeight = 17.sp,
                            )
                            Spacer(Modifier.height(6.dp))
                            Text(
                                "Kitapta yer almayan türlerde ve halk arasında yerleşmiş adlarda mantarliyasam.com adresinden yararlanılmıştır. Halk arasında bilinen bazı adlar (ör. Sinek Mantarı) ana ad olarak korunmuş, kitaptaki ad \"diğer adlar\" bölümünde verilmiştir.",
                                fontSize = 12.sp, color = Color(0xFF33373D), lineHeight = 17.sp,
                            )
                        }
                        Spacer(Modifier.height(10.dp))
                    }
                    Text(t("Fotoğraflar"), fontWeight = FontWeight.Bold, fontSize = 15.sp, color = Color(0xFF17502A))
                    Spacer(Modifier.height(4.dp))
                    Text(
                        t("Türlerin örnek fotoğrafları iNaturalist kullanıcılarına aittir ve Creative Commons lisanslarıyla kullanılmaktadır: CC0 (kamu malı), CC BY 4.0 (atıf) ve CC BY-NC 4.0 (atıf, ticari olmayan kullanım). Fotoğraflar uygulamaya sığması için mantarın çevresinden kırpılmış, küçültülmüş ve sıkıştırılmıştır; başka bir değişiklik yapılmamıştır. Lisans metinleri: creativecommons.org/licenses/by/4.0, creativecommons.org/licenses/by-nc/4.0, creativecommons.org/publicdomain/zero/1.0. Kaynak: inaturalist.org"),
                        fontSize = 13.sp, color = Color(0xFF33373D), lineHeight = 18.sp,
                    )
                    Spacer(Modifier.height(10.dp))
                } }
                items(rows.size) { i ->
                    val (name, c) = rows[i]
                    Column(Modifier.padding(vertical = 4.dp)) {
                        Text(name, fontStyle = FontStyle.Italic, fontWeight = FontWeight.SemiBold, fontSize = 13.sp)
                        Text(c, fontSize = 12.sp, color = Color(0xFF5F6660))
                    }
                }
            }
            TextButton(onClick = onDismiss, modifier = Modifier.align(Alignment.End)) {
                Text(t("Kapat"), color = Color(0xFF17502A), fontWeight = FontWeight.Bold)
            }
        }
    }
}


/** Benzer tür penceresinde fotoğrafların altında türün kısa bilgileri. */
@Composable
private fun SpeciesInfo(species: Species) {
    val context = LocalContext.current
    val tax = remember(species.id) { TaxonomyCatalog.forSpecies(context, species.id) }
    val d = species.details
    val green = Color(0xFF17502A)
    val text = Color(0xFF33373D)
    Spacer(Modifier.height(12.dp))
    if (species.description.isNotBlank()) {
        Text(species.description, fontSize = 14.sp, color = text, lineHeight = 19.sp)
    }
    d?.syndrome?.let { syn ->
        Spacer(Modifier.height(8.dp))
        Column(Modifier.fillMaxWidth().clip(RoundedCornerShape(10.dp)).background(Color(0xFFFBE9E7)).padding(10.dp)) {
            Text(syn.title, fontWeight = FontWeight.Bold, color = Color(0xFF8C1D18), fontSize = 14.sp)
            if (syn.toxin.isNotBlank()) Text(t("Zehir: {0}", syn.toxin), fontSize = 13.sp, color = text)
            if (syn.onset.isNotBlank()) Text(t("Belirtiler başlar: {0}", syn.onset), fontSize = 13.sp, color = text)
        }
    }
    if (species.note.isNotBlank()) {
        Spacer(Modifier.height(8.dp))
        Text(species.note, fontSize = 13.sp, color = Color(0xFF5F4B1E), lineHeight = 18.sp,
            modifier = Modifier.fillMaxWidth().clip(RoundedCornerShape(10.dp)).background(Color(0xFFFFF8E1)).padding(10.dp))
    }
    d?.features?.takeIf { it.isNotEmpty() }?.let { feats ->
        Spacer(Modifier.height(10.dp))
        Text(t("Ayırt edici özellikler"), fontWeight = FontWeight.Bold, color = green, fontSize = 15.sp)
        feats.forEach { Text("• $it", fontSize = 13.sp, color = text, lineHeight = 18.sp) }
    }
    val rows = buildList {
        tax?.let { tx -> if (tx.family.isNotBlank()) add(t("Aile") to tx.family) }
        if (species.season.isNotBlank()) add(t("Sezon") to species.season)
        if (com.burakbaybas.mantartanima.data.Pathogens.isPathogen(species.id)) {
            if (species.habitat.isNotBlank()) add(t("Konukçu") to species.habitat.substringAfter(": "))
        } else {
            if (species.habitat.isNotBlank()) add(t("Habitat") to species.habitat)
            if (species.sporePrint.isNotBlank()) add(t("Spor izi") to species.sporePrint)
        }
        d?.smell?.takeIf { it.isNotBlank() }?.let { add(t("Koku") to it) }
        d?.taste?.takeIf { it.isNotBlank() }?.let { add(t("Tat") to it) }
        d?.colorChange?.takeIf { it.isNotBlank() }?.let { add(t("Renk değişimi") to it) }
    }
    if (rows.isNotEmpty()) {
        Spacer(Modifier.height(10.dp))
        Text(t("Temel Bilgiler"), fontWeight = FontWeight.Bold, color = green, fontSize = 15.sp)
        Spacer(Modifier.height(4.dp))
        Column(Modifier.fillMaxWidth().clip(RoundedCornerShape(10.dp)).border(1.dp, Color(0xFFDDE5D8), RoundedCornerShape(10.dp))) {
            rows.forEachIndexed { i, (k, v) ->
                Row(Modifier.fillMaxWidth().background(if (i % 2 == 0) Color(0xFFF4F7F2) else Color.White).padding(horizontal = 10.dp, vertical = 6.dp)) {
                    Text(k, fontWeight = FontWeight.Bold, fontSize = 13.sp, color = text, modifier = Modifier.width(92.dp))
                    Text(v, fontSize = 13.sp, color = text, modifier = Modifier.weight(1f))
                }
            }
        }
    }
    MycologyCard(species)
}
