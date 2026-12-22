package com.burakbaybas.mantartanima.ui

import com.burakbaybas.mantartanima.data.pct
import androidx.compose.foundation.layout.heightIn
import androidx.compose.ui.draw.clipToBounds
import androidx.compose.material.icons.filled.Close
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.foundation.gestures.detectTapGestures
import androidx.compose.foundation.gestures.detectTransformGestures
import com.burakbaybas.mantartanima.data.t
import android.content.Intent
import android.net.Uri
import androidx.compose.material.icons.filled.Call
import androidx.compose.material.icons.outlined.Checklist
import androidx.compose.material.icons.outlined.Spa
import androidx.compose.runtime.remember
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.SpanStyle
import androidx.compose.ui.text.buildAnnotatedString
import androidx.compose.ui.text.withStyle
import com.burakbaybas.mantartanima.data.Syndrome
import androidx.compose.material3.TopAppBarDefaults
import androidx.compose.ui.graphics.Brush
import androidx.compose.foundation.BorderStroke
import androidx.compose.animation.animateContentSize
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.lazy.itemsIndexed
import androidx.compose.material.icons.filled.ExpandLess
import androidx.compose.material.icons.filled.ExpandMore
import androidx.compose.material.icons.outlined.CalendarMonth
import androidx.compose.material.icons.automirrored.outlined.CompareArrows
import androidx.compose.material.icons.outlined.Fingerprint
import androidx.compose.material.icons.outlined.Forest
import androidx.compose.material.icons.outlined.Info
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import kotlin.math.roundToInt
import androidx.compose.material.icons.automirrored.filled.ArrowBack
import androidx.compose.material.icons.filled.Warning
import androidx.compose.material3.Card
import androidx.compose.material3.CardDefaults
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.material3.TopAppBar
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.material.icons.outlined.PhotoLibrary
import androidx.compose.ui.text.style.TextDecoration
import androidx.compose.ui.draw.alpha
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.text.font.FontStyle
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import coil.compose.AsyncImage
import com.burakbaybas.mantartanima.PhotoAngle
import com.burakbaybas.mantartanima.UiState
import com.burakbaybas.mantartanima.classifier.Prediction
import com.burakbaybas.mantartanima.data.Edibility
import com.burakbaybas.mantartanima.data.SpeciesCatalog

private val ResultGreen = Color(0xFF17502A)

/** Bu güvenin altındaki en iyi tahmin "emin değil" olarak gösterilir. */
private const val LOW_CONFIDENCE = 0.6f

/** Bu olasılığın altındaki 2. ve 3. tahminler gösterilmez (anlamsız düşük olasılıklar). */
private const val MIN_SHOWN = 0.05f

/** Bunun altında "Tanınamadı" denir. */
private const val VERY_LOW_CONFIDENCE = 0.25f

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun ResultScreen(
    photos: Map<PhotoAngle, Uri>,
    predictions: List<Prediction>?, // null = analiz sürüyor
    isDemo: Boolean,
    onBack: () -> Unit,
    onStartOver: () -> Unit,
    noMushroom: UiState.NoMushroom? = null,
    /** "Mantar algılanamadı" durumunda tür tahminini yine de gösterir. */
    onShowAnyway: () -> Unit = {},
    /** Fotoğraflar farklı mantarlara aitse her fotoğrafın kendi tahmini (fotoğraf sırasıyla). */
    mismatch: List<Prediction>? = null,
    /** Fotoğrafların altında gösterilecek ek kart (geçmiş ayrıntısında tarih ve konum). */
    infoCard: (@Composable () -> Unit)? = null,
    /** Geçmiş ayrıntısında "Fotoğrafları değiştir" düğmesi gizlenir. */
    fromHistory: Boolean = false,
    /** Tür belirsizken olasılığın toplandığı cins ve oranı. */
    genus: Pair<String, Float>? = null,
) {
    // Kullanıcının fotoğrafına dokununca tam ekran, iki parmakla yakınlaştırılabilir görünüm
    var zoomed by remember { mutableStateOf<PhotoAngle?>(null) }
    zoomed?.let { a -> photos[a]?.let { ZoomPhotoDialog(it, a.title) { zoomed = null } } }
    Scaffold(
        containerColor = Color.Transparent,
        topBar = {
            TopAppBar(
                title = { Text(t("Tanımlama Sonucu"), fontWeight = FontWeight.Bold) },
                navigationIcon = {
                    IconButton(onClick = onBack) {
                        Icon(Icons.AutoMirrored.Filled.ArrowBack, contentDescription = t("Geri"))
                    }
                },
                colors = TopAppBarDefaults.topAppBarColors(
                    containerColor = Color(0xFFE6F0DC),
                    titleContentColor = ResultGreen,
                    navigationIconContentColor = ResultGreen,
                ),
            )
        },
        modifier = Modifier.background(
            Brush.verticalGradient(listOf(Color(0xFFF3F8EE), Color(0xFFFDFBF7)))
        ),
    ) { padding ->
        LazyColumn(
            modifier = Modifier.fillMaxSize().padding(padding),
            contentPadding = PaddingValues(16.dp),
            verticalArrangement = Arrangement.spacedBy(12.dp),
        ) {
            if (noMushroom == null && mismatch == null && !isDemo && !predictions.isNullOrEmpty()) {
                item {
                    val sh = predictions.filterIndexed { i, p -> i == 0 || p.confidence >= MIN_SHOWN }
                    // En olası tür zararsız görünse de diğer olasılıklarda ölümcül tür varsa hükmün açıklaması da başlıkta yazılır
                    val tE = SpeciesCatalog.find(sh.first().label)?.edibility
                    val dO = sh.drop(1).any { SpeciesCatalog.find(it.label)?.edibility == Edibility.DEADLY }
                    VerdictHeader(verdictOf(sh), genus, showSub = dO && tE != Edibility.DEADLY && tE != Edibility.POISONOUS)
                }
            }
            item {
                Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    PhotoAngle.entries.forEach { angle ->
                        Column(Modifier.weight(1f), horizontalAlignment = Alignment.CenterHorizontally) {
                            AsyncImage(
                                model = photos[angle],
                                contentDescription = angle.title,
                                contentScale = ContentScale.Crop,
                                modifier = Modifier
                                    .fillMaxWidth()
                                    .aspectRatio(1f)
                                    .clip(RoundedCornerShape(12.dp))
                                    .clickable(enabled = photos[angle] != null) { zoomed = angle },
                            )
                            Spacer(Modifier.height(4.dp))
                            Text(angle.title, style = MaterialTheme.typography.labelMedium)
                        }
                    }
                }
            }
            if (infoCard != null) item { infoCard() }
            when {
                mismatch != null -> item { MismatchCard(mismatch) }
                noMushroom != null -> item {
                    InfoCard(
                        t("Fotoğraflarda mantar algılanamadı ({0} fotoğraftan {1} tanesinde mantar görüldü). ", noMushroom.totalPhotos, noMushroom.mushroomPhotos) +
                            t("Mantarı yakından, kadrajı dolduracak şekilde ve iyi ışıkta yeniden çekin.")
                    )
                    if (noMushroom.predictions.isNotEmpty()) {
                        Spacer(Modifier.height(8.dp))
                        androidx.compose.material3.OutlinedButton(
                            onClick = onShowAnyway,
                            modifier = Modifier.fillMaxWidth(),
                        ) { Text(t("Yine de tahmini göster")) }
                    }
                }
                predictions == null -> item {
                    Box(Modifier.fillMaxWidth().padding(24.dp), contentAlignment = Alignment.Center) {
                        CircularProgressIndicator()
                    }
                }
                isDemo -> item {
                    InfoCard(
                        t("Tanıma modeli henüz eklenmedi. Üç fotoğraf alındı; model eklendiğinde veri tabanıyla karşılaştırma sonuçları burada görünecek.")
                    )
                }
                predictions.isEmpty() -> item { InfoCard(t("Bu fotoğraflar için tahmin üretilemedi.")) }
                else -> {
                    val shown = predictions.filterIndexed { i, p -> i == 0 || p.confidence >= MIN_SHOWN }
                    // Hüküm kutusu yalnızca kartta yazmayan önemli bir bilgi varsa gösterilir:
                    // en olası tür zararsız görünse de diğer olasılıklarda ölümcül tür varsa.
                    val unknown = shown.first().confidence < VERY_LOW_CONFIDENCE
                    if (unknown) {
                        item {
                            Text(
                                t("Düşük olasılıklı tahminler (yalnızca fikir için)"),
                                style = MaterialTheme.typography.titleSmall, color = Color(0xFF6B7280),
                            )
                        }
                    }
                    itemsIndexed(shown) { i, p ->
                        PredictionCard(p, i, unknown)
                        if (i == 0 && !unknown && !isDemo) {
                            Spacer(Modifier.height(12.dp))
                            ExamplePhotos(p.label)
                        }
                    }
                }
            }
            item { SafetyNotice() }
            item {
                Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    if (!fromHistory) {
                        OutlinedButton(onClick = onBack, modifier = Modifier.weight(1f)) {
                            Text(t("Fotoğrafları değiştir"))
                        }
                    }
                    OutlinedButton(onClick = onStartOver, modifier = Modifier.weight(1f)) {
                        Text(t("Yeni tanıma"))
                    }
                }
            }
        }
    }
}

@Composable
private fun PredictionCard(prediction: Prediction, rank: Int, unknown: Boolean = false) {
    val species = SpeciesCatalog.find(prediction.label)
    // Tanınamayan fotoğrafta hiçbir kart açık gelmez ve yenilebilirlik etiketi gösterilmez (yanıltmasın)
    var expanded by rememberSaveable(prediction.label) { mutableStateOf(rank == 0 && !unknown) }
    val dangerous = species?.edibility == Edibility.POISONOUS || species?.edibility == Edibility.DEADLY

    Card(
        modifier = Modifier.fillMaxWidth().animateContentSize(),
        colors = CardDefaults.cardColors(containerColor = Color.White),
        border = BorderStroke(1.dp, Color(0xFFCFE2C3)),
        elevation = CardDefaults.cardElevation(defaultElevation = 2.dp),
    ) {
        Column(Modifier.padding(16.dp)) {
            if (rank > 0 || unknown) {
            Row(
                verticalAlignment = Alignment.CenterVertically,
                modifier = Modifier.clickable(enabled = species != null) { expanded = !expanded },
            ) {
                Column(Modifier.weight(1f)) {
                    Text(
                        (if (unknown) "${rank + 1}. " else if (rank == 0) t("En olası: ") else t("{0}. olasılık: ", rank + 1)) +
                            (species?.latinName ?: prediction.label),
                        style = MaterialTheme.typography.titleMedium,
                        fontWeight = FontWeight.SemiBold,
                        fontStyle = FontStyle.Italic,
                    )
                    if (species != null && species.turkishName.isNotBlank()) {
                        Text(
                            species.turkishName,
                            style = MaterialTheme.typography.bodyMedium,
                            maxLines = 1, overflow = TextOverflow.Ellipsis,
                        )
                    }
                }
                Text(
                    pct(prediction.confidence),
                    style = MaterialTheme.typography.titleMedium,
                    fontWeight = FontWeight.Bold,
                )
                if (species != null) {
                    Icon(
                        if (expanded) Icons.Filled.ExpandLess else Icons.Filled.ExpandMore,
                        contentDescription = if (expanded) "Daralt" else t("Ayrıntılar"),
                    )
                }
            }
            Spacer(Modifier.height(8.dp))
            LinearProgressIndicator(
                progress = { prediction.confidence },
                modifier = Modifier.fillMaxWidth(),
                color = Color(0xFF4E9A2F),
                trackColor = Color(0xFFE1EDD8),
            )
            if (species != null && !unknown) {
                Spacer(Modifier.height(12.dp))
                EdibilityBadge(species.edibility)
            }
            if (species != null && !expanded) {
                Spacer(Modifier.height(6.dp))
                Text(
                    t("Ayrıntılar için dokunun"),
                    style = MaterialTheme.typography.labelMedium,
                    color = MaterialTheme.colorScheme.primary,
                    modifier = Modifier.clickable { expanded = true },
                )
            }
            }
            if (species != null && expanded) {
            if (rank > 0 || unknown) Spacer(Modifier.height(10.dp))
            // Diğer olasılıklarda kutucuk başlıkta zaten var; açılınca yalnızca açıklama kutusu
            CoverageWarnings.forSpecies(LocalContext.current, species.id, species.latinName, prediction.confidence, species.edibility)?.let { msg ->
                Row(
                    Modifier
                        .fillMaxWidth()
                        .background(Color(0xFFFFF4DC), RoundedCornerShape(12.dp))
                        .border(1.dp, Color(0xFFE8B84A), RoundedCornerShape(12.dp))
                        .padding(12.dp),
                ) {
                    Icon(Icons.Filled.Warning, contentDescription = null, tint = Color(0xFF9A5B00), modifier = Modifier.size(20.dp))
                    Spacer(Modifier.width(8.dp))
                    Column {
                        Text(t("Tanınmayan benzer türler"), style = MaterialTheme.typography.labelLarge,
                            fontWeight = FontWeight.Bold, color = Color(0xFF7A4600))
                        Text(msg, style = MaterialTheme.typography.bodySmall, color = Color(0xFF7A4600))
                    }
                }
                Spacer(Modifier.height(10.dp))
            }
            EdibilityStatusBox(species.edibility, showBadge = rank == 0 || unknown)
            Spacer(Modifier.height(10.dp))
            Text(species.description, style = MaterialTheme.typography.bodyMedium)
            // Diğer olasılıklarda da örnek fotoğraflar (en olası türünki kartın altında ayrıca gösterilir)
            if (rank > 0 || unknown) {
                Spacer(Modifier.height(10.dp))
                ExamplePhotos(species.id)
            }

            if (species.note.isNotBlank()) {
                Spacer(Modifier.height(10.dp))
                val bg = if (dangerous) Color(0xFFFDECEA) else Color(0xFFEFF5EA)
                val fg = if (dangerous) Color(0xFF8C1D18) else Color(0xFF1F4D2A)
                Row(
                    Modifier
                        .fillMaxWidth()
                        .background(bg, RoundedCornerShape(12.dp))
                        .padding(12.dp),
                ) {
                    Icon(
                        if (dangerous) Icons.Filled.Warning else Icons.Outlined.Info,
                        contentDescription = null,
                        tint = fg,
                        modifier = Modifier.size(20.dp),
                    )
                    Spacer(Modifier.width(8.dp))
                    Column {
                        Text(
                            if (dangerous) t("Zehirlilik") else t("Önemli not"),
                            style = MaterialTheme.typography.labelLarge,
                            fontWeight = FontWeight.Bold,
                            color = fg,
                        )
                        Text(species.note, style = MaterialTheme.typography.bodySmall, color = fg)
                    }
                }
            }

            species.details?.syndrome?.let { PoisoningBox(it) }
            species.details?.let { d ->
                if (d.features.isNotEmpty()) FeatureChecklist(species.id, d.features)
                if (d.compare.isNotEmpty()) CompareSection(d.compare)
            }
            Spacer(Modifier.height(12.dp))
            Row(verticalAlignment = Alignment.CenterVertically) {
                Icon(Icons.Outlined.Info, null, tint = Color(0xFF1B5E2E), modifier = Modifier.size(20.dp))
                Spacer(Modifier.width(8.dp))
                Text(t("Temel Bilgiler"), style = MaterialTheme.typography.titleSmall, fontWeight = FontWeight.Bold)
            }
            Spacer(Modifier.height(6.dp))
            val taxonomy = TaxonomyCatalog.forSpecies(LocalContext.current, species.id)
            val rows = buildList {
                taxonomy?.let { tx ->
                    add(t("Alem") to (if (tx.kingdom == "Fungi") t("Mantarlar – Fungi") else tx.kingdom))
                    add(t("Bölüm") to tx.phylum)
                    add(t("Sınıf") to tx.klass)
                    add(t("Takım") to tx.order)
                    add(t("Aile") to tx.family)
                }
                add(t("Cins") to species.latinName.substringBefore(' '))
                add(t("Sezon") to species.season)
                if (com.burakbaybas.mantartanima.data.Pathogens.isPathogen(species.id)) {
                    // Bitki patojeni: "Konukçu: …" satırı; spor izi yok
                    add(t("Konukçu") to species.habitat.substringAfter(": "))
                } else {
                    add(t("Habitat") to species.habitat)
                    add(t("Spor izi") to species.sporePrint)
                }
                species.details?.let { d ->
                    add(t("Koku") to d.smell)
                    add(t("Tat") to d.taste)
                    add(t("Renk değişimi") to d.colorChange)
                }
            }.filter { it.second.isNotBlank() }
            Column(
                Modifier
                    .fillMaxWidth()
                    .clip(RoundedCornerShape(10.dp))
                    .border(1.dp, Color(0xFFE3E7E1), RoundedCornerShape(10.dp)),
            ) {
                rows.forEachIndexed { i, (k, v) ->
                    InfoTableRow(k, v, shaded = i % 2 == 0)
                }
                if (species.lookalikes.isNotEmpty()) {
                    Row(
                        Modifier.fillMaxWidth().background(if (rows.size % 2 == 0) Color(0xFFF4F7F2) else Color.White)
                            .padding(horizontal = 12.dp, vertical = 8.dp),
                        verticalAlignment = Alignment.Top,
                    ) {
                        Text(t("Benzer türler"), style = MaterialTheme.typography.labelLarge, fontWeight = FontWeight.Bold,
                            modifier = Modifier.width(104.dp))
                        Column(Modifier.weight(1f)) {
                            species.lookalikes.forEach { SpeciesLink(it) }
                        }
                    }
                }
            }
            MycologyCard(species)
            }
        }
    }
}

/** Zehirli türlerde: toksin, belirtilerin başlama süresi, belirtiler ve ne yapılmalı (acil numaraya yönlendirme). */
@Composable
private fun PoisoningBox(sy: Syndrome) {
    val context = LocalContext.current
    val red = Color(0xFF8C1D18)
    Spacer(Modifier.height(10.dp))
    Column(
        Modifier
            .fillMaxWidth()
            .background(Color(0xFFFDECEA), RoundedCornerShape(12.dp))
            .border(1.dp, Color(0xFFF2B8B5), RoundedCornerShape(12.dp))
            .padding(12.dp),
    ) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            Icon(Icons.Filled.Warning, null, tint = red, modifier = Modifier.size(20.dp).alpha(rememberBlinkAlpha()))
            Spacer(Modifier.width(8.dp))
            Text(sy.title, color = red, fontWeight = FontWeight.Bold, style = MaterialTheme.typography.titleSmall)
        }
        Spacer(Modifier.height(6.dp))
        PoisonLine(t("Zehir"), sy.toxin)
        PoisonLine(t("Belirtiler başlar"), sy.onset)
        PoisonLine(t("Belirtiler"), sy.symptoms)
        val em = com.burakbaybas.mantartanima.data.EmergencyNumbers.current
        PoisonLine(t("Ne yapmalı?"), t("Belirtileri beklemeden acil numarayı ({0}) arayın.", em.emergency) +
            (em.poison?.let { " " + t("Zehir danışma hattı: {0}.", it) } ?: "") + " " +
            t("Kalan mantarı ve yemek artığını saklayın, aynı yemeği yiyen herkes başvursun. Kendiliğinizden kusturmaya çalışmayın."))
        Spacer(Modifier.height(6.dp))
        Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            // Numaralar bulunulan ülkeye göre (EmergencyNumbers); zehir hattı yalnızca ulusal hattı olan ülkelerde
            listOfNotNull(em.emergency, em.poison).forEach { n ->
                OutlinedButton(onClick = {
                    runCatching { context.startActivity(Intent(Intent.ACTION_DIAL, Uri.parse("tel:$n"))) }
                }) {
                    Icon(Icons.Filled.Call, null, Modifier.size(18.dp), tint = red)
                    Spacer(Modifier.width(6.dp))
                    Text(if (n == em.emergency) t("Acil {0}", n) else t("Zehir hattı {0}", n), color = red)
                }
            }
        }
    }
}

@Composable
private fun PoisonLine(k: String, v: String) {
    if (v.isBlank()) return
    Text(buildAnnotatedString {
        withStyle(SpanStyle(fontWeight = FontWeight.Bold)) { append("$k: ") }
        append(v)
    }, style = MaterialTheme.typography.bodySmall, color = Color(0xFF410E0B), modifier = Modifier.padding(vertical = 2.dp))
}

/** Türün ayırt edici özellikleri (madde madde). */
@Composable
private fun FeatureChecklist(id: String, features: List<String>) {
    Spacer(Modifier.height(12.dp))
    Row(verticalAlignment = Alignment.CenterVertically) {
        Icon(Icons.Outlined.Checklist, null, tint = Color(0xFF1B5E2E), modifier = Modifier.size(20.dp))
        Spacer(Modifier.width(8.dp))
        Text(t("Ayırt edici özellikler"), style = MaterialTheme.typography.titleSmall, fontWeight = FontWeight.Bold)
    }
    Spacer(Modifier.height(4.dp))
    features.forEach { f ->
        Row(Modifier.fillMaxWidth().padding(vertical = 2.dp), verticalAlignment = Alignment.Top) {
            Text("•", style = MaterialTheme.typography.bodyMedium, color = Color(0xFF1B5E2E),
                fontWeight = FontWeight.Bold, modifier = Modifier.width(16.dp))
            Text(f, style = MaterialTheme.typography.bodySmall, modifier = Modifier.weight(1f))
        }
    }
}

/** Benzer türlerden nasıl ayrılır. */
@Composable
private fun CompareSection(items: List<Pair<String, String>>) {
    Spacer(Modifier.height(12.dp))
    Row(verticalAlignment = Alignment.CenterVertically) {
        Icon(Icons.AutoMirrored.Outlined.CompareArrows, null, tint = Color(0xFF1B5E2E), modifier = Modifier.size(20.dp))
        Spacer(Modifier.width(8.dp))
        Text(t("Karıştırılabilecek türler"), style = MaterialTheme.typography.titleSmall, fontWeight = FontWeight.Bold)
    }
    Spacer(Modifier.height(6.dp))
    Column(
        Modifier.fillMaxWidth().clip(RoundedCornerShape(10.dp)).border(1.dp, Color(0xFFE3E7E1), RoundedCornerShape(10.dp)),
    ) {
        items.forEachIndexed { i, (name, diff) ->
            Row(Modifier.fillMaxWidth().background(if (i % 2 == 0) Color(0xFFF4F7F2) else Color.White)
                .padding(horizontal = 12.dp, vertical = 8.dp), verticalAlignment = Alignment.CenterVertically) {
                CompareThumb(name)
                Column(Modifier.weight(1f)) {
                    SpeciesLink(name)
                    SpeciesCatalog.findByName(name)?.edibility?.style?.let { st ->
                        Text(st.label, style = MaterialTheme.typography.labelMedium, fontWeight = FontWeight.Bold, color = st.color)
                    }
                    Text(diff, style = MaterialTheme.typography.bodySmall)
                }
            }
        }
    }
}

/** Karıştırılabilecek türün örnek fotoğrafı; çerçeve yenilebilirlik renginde (ölümcülde kalın kırmızı). Dokununca fotoğraflar açılır. */
@Composable
private fun CompareThumb(name: String) {
    val context = LocalContext.current
    val sp = remember(name) { SpeciesCatalog.findByName(name) } ?: return
    val img = remember(sp.id) { loadExampleImages(context, ExampleCatalog.forSpecies(context, sp.id).take(1)).firstOrNull() } ?: return
    var open by remember { mutableStateOf(false) }
    val st = sp.edibility.style
    androidx.compose.foundation.Image(
        img, sp.latinName, contentScale = ContentScale.Crop,
        modifier = Modifier.size(72.dp).clip(RoundedCornerShape(10.dp))
            .border(if (sp.edibility == Edibility.DEADLY) 3.dp else 2.dp, st.color, RoundedCornerShape(10.dp))
            .clickable { open = true },
    )
    Spacer(Modifier.width(10.dp))
    if (open) SpeciesPhotosDialog(sp) { open = false }
}

/** Türün adı; uygulamada kayıtlı bir türse dokununca örnek fotoğrafları açılır. */
@Composable
private fun SpeciesLink(text: String) {
    val target = remember(text) { SpeciesCatalog.findByName(text) }
    var open by remember { mutableStateOf(false) }
    if (target == null) {
        Text(text, style = MaterialTheme.typography.labelLarge, fontWeight = FontWeight.Bold, fontStyle = FontStyle.Italic)
        return
    }
    Row(
        Modifier.clip(RoundedCornerShape(6.dp)).clickable { open = true }.padding(vertical = 2.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Text(
            text, style = MaterialTheme.typography.labelLarge, fontWeight = FontWeight.Bold, fontStyle = FontStyle.Italic,
            color = Color(0xFF1B5E2E), textDecoration = TextDecoration.Underline, modifier = Modifier.weight(1f, fill = false),
        )
        Spacer(Modifier.width(6.dp))
        Icon(Icons.Outlined.PhotoLibrary, t("Fotoğrafları göster"), tint = Color(0xFF1B5E2E), modifier = Modifier.size(16.dp))
    }
    if (open) SpeciesPhotosDialog(target) { open = false }
}

@Composable
private fun InfoTableRow(title: String, value: String, shaded: Boolean) {
    Row(
        Modifier
            .fillMaxWidth()
            .background(if (shaded) Color(0xFFF4F7F2) else Color.White)
            .padding(horizontal = 12.dp, vertical = 8.dp),
        verticalAlignment = Alignment.Top,
    ) {
        Text(title, style = MaterialTheme.typography.labelLarge, fontWeight = FontWeight.Bold,
            modifier = Modifier.width(104.dp))
        Text(value, style = MaterialTheme.typography.bodySmall, modifier = Modifier.weight(1f))
    }
}

@Composable
private fun InfoRow(icon: ImageVector, title: String, value: String) {
    if (value.isBlank()) return
    Row(Modifier.fillMaxWidth().padding(vertical = 4.dp), verticalAlignment = Alignment.Top) {
        Icon(icon, null, tint = MaterialTheme.colorScheme.primary, modifier = Modifier.size(20.dp))
        Spacer(Modifier.width(10.dp))
        Column {
            Text(title, style = MaterialTheme.typography.labelMedium, fontWeight = FontWeight.SemiBold,
                color = MaterialTheme.colorScheme.primary)
            Text(value, style = MaterialTheme.typography.bodySmall)
        }
    }
}

private data class Verdict(
    val title: String, val sub: String, val icon: Edibility?,
    val color: Color, val bg: Color, val border: Color,
    val name: String, val latin: String?, val confidence: Float,
    val otherNames: String? = null,
    val oldName: String? = null,
    val currentName: String? = null,
    val plant: Boolean = false,
)

/**
 * En olası türün yenilebilirliğine, modelin ne kadar emin olduğuna ve diğer olasılıklar
 * arasında tehlikeli tür olup olmadığına göre sonuç sayfasının hükmünü oluşturur.
 * Yenir bir tür için bile hiçbir zaman "yiyebilirsiniz" denmez; uzman doğrulaması istenir.
 */
private fun verdictOf(shown: List<Prediction>): Verdict {
    val top = shown.first()
    val sp = SpeciesCatalog.find(top.label)
    val name = sp?.displayName ?: top.label
    val others = shown.drop(1).mapNotNull { SpeciesCatalog.find(it.label) }
    val deadlyOthers = others.filter { it.edibility == Edibility.DEADLY }
    // Zorunlu uyarı çiftleri: model emin olsa bile fotoğraftan ayrılamayan zehirli eş her zaman gösterilir
    val pairs = SpeciesCatalog.warningPairs[top.label].orEmpty()
    val poisonOthers = (others.filter { it.edibility == Edibility.POISONOUS } +
        pairs.mapNotNull { SpeciesCatalog.find(it.first) }).distinctBy { it.id }
    val pairHints = pairs.map { it.second }.filter { it.isNotBlank() }.joinToString(" ") { t(it) }
    val low = top.confidence < LOW_CONFIDENCE
    val veryLow = top.confidence < VERY_LOW_CONFIDENCE
    val e = sp?.edibility

    val grey = Triple(Color(0xFF4B5563), Color(0xFFF1F2F4), Color(0xFFD3D6DB))
    fun st(x: Edibility) = x.style
    val V = { t: String, sub: String, ic: Edibility?, c: Color, bg: Color, br: Color ->
        Verdict(t, sub, ic, c, bg, br, sp?.latinName ?: name, sp?.turkishName?.takeIf { it.isNotBlank() }, top.confidence,
            sp?.otherNames?.takeIf { it.isNotBlank() }, com.burakbaybas.mantartanima.data.Synonyms.label(sp?.id)?.let { "${it.first}: ${it.second}" },
            com.burakbaybas.mantartanima.data.Synonyms.currentOf(sp?.id))
    }
    return when {
        com.burakbaybas.mantartanima.data.Pathogens.isPathogen(top.label) && e != Edibility.DEADLY && e != Edibility.POISONOUS -> when {
            veryLow -> V(
                t("TANINAMADI"),
                t("Fotoğraftaki belirti tanıdığımız bitki patojenleri arasında olmayabilir. Belirtiye yaklaşarak, iyi ışıkta yeniden çekin."),
                null, grey.first, grey.second, grey.third).copy(plant = true)
            low -> V(
                t("EMİN DEĞİL"),
                t("Model bu fotoğraflardan emin değil. Aşağıdaki sonuçları yalnızca fikir için kullanın; kesin teşhis için bir bitki koruma uzmanına danışın."),
                null, grey.first, grey.second, grey.third).copy(plant = true)
            else -> V(
                t("BİTKİ HASTALIĞI ETKENİ"),
                t("Bu mantar bitkide hastalık yapar; yenmez. Konukçu bitki ve korunma önerileri aşağıda."),
                null, Color(0xFF9A5B00), Color(0xFFFFF3E0), Color(0xFFE8C48A)).copy(plant = true)
        }
        e == Edibility.DEADLY -> V(
            t("ÖLÜMCÜL ZEHİRLİ – kesinlikle yemeyin"),
            if (low) t("Model tam emin değil, ancak bu mantarı kesinlikle tüketmeyin.")
            else t("Bu mantarı kesinlikle tüketmeyin. Zehirlenme şüphesinde acil numarayı ({0}) arayın.", com.burakbaybas.mantartanima.data.EmergencyNumbers.current.emergency),
            Edibility.DEADLY, st(Edibility.DEADLY).color, st(Edibility.DEADLY).background, st(Edibility.DEADLY).border)
        e == Edibility.POISONOUS -> V(
            t("ZEHİRLİ – yemeyin"),
            if (low) t("Model tam emin değil, ancak bu mantarı tüketmeyin.")
            else t("Tüketilmemelidir; sağlık açısından zararlı etkiler oluşturabilir."),
            Edibility.POISONOUS, st(Edibility.POISONOUS).color, st(Edibility.POISONOUS).background, st(Edibility.POISONOUS).border)
        deadlyOthers.isNotEmpty() -> V(
            t("ÖLÜMCÜL TÜRLERLE KARIŞABİLİR – yemeyin"),
            t("Olası sonuçlar arasında ölümcül zehirli {0} de var. Bir uzmana gösterin.", deadlyOthers.joinToString(", ") { it.displayName }),
            Edibility.DEADLY, st(Edibility.DEADLY).color, st(Edibility.DEADLY).background, st(Edibility.DEADLY).border)
        veryLow -> V(
            t("TANINAMADI – yemeyin"),
            t("Bu mantar veri tabanında olmayabilir ya da fotoğraflar yeterince net değil. Yakından ve iyi ışıkta yeniden çekin."),
            null, grey.first, grey.second, grey.third)
        low -> V(
            t("EMİN DEĞİL – yemeyin"),
            t("Model bu fotoğraflardan emin değil. Mantar, uygulamanın tanıdığı türler arasında olmayabilir ya da fotoğraflar yetersiz olabilir. Aşağıdaki sonuçları yalnızca fikir için kullanın."),
            null, grey.first, grey.second, grey.third)
        e == Edibility.INEDIBLE || e == null -> V(
            t("YENMEZ"),
            t("Zehirli olmayabilir, ancak yenen bir mantar değildir."),
            Edibility.INEDIBLE, st(Edibility.INEDIBLE).color, st(Edibility.INEDIBLE).background, st(Edibility.INEDIBLE).border)
        else -> {
            val x = if (poisonOthers.isNotEmpty()) Edibility.EDIBLE_WITH_CAUTION else (e ?: Edibility.INEDIBLE)
            V(
                if (e == Edibility.EDIBLE) t("YENİR") else t("DİKKATLE YENİR"),
                (if (poisonOthers.isNotEmpty()) t("Zehirli {0} ile karışabilir. ", poisonOthers.joinToString(", ") { it.displayName }) else "") +
                    (if (pairHints.isNotEmpty()) "$pairHints " else "") +
                    t("Yemeden önce mutlaka bir uzmana doğrulatın."),
                x, st(x).color, st(x).background, st(x).border)
        }
    }
}

/** En üstte: tür adı, Latince adı, oran ve çubuk. */
@Composable
private fun VerdictHeader(v: Verdict, genus: Pair<String, Float>? = null, showSub: Boolean = false) {
    Column(
        Modifier
            .fillMaxWidth()
            .background(v.bg, RoundedCornerShape(18.dp))
            .border(1.5.dp, v.border, RoundedCornerShape(18.dp))
            .padding(16.dp),
    ) {
        if (v.confidence < VERY_LOW_CONFIDENCE) {
            // Tanınamadı: tür adı büyük gösterilmez (mantar olmayan fotoğraflarda yanıltıcı olur)
            Row(verticalAlignment = Alignment.CenterVertically) {
                Icon(Icons.Outlined.Info, null, tint = Color(0xFF4B5563), modifier = Modifier.size(30.dp))
                Spacer(Modifier.width(10.dp))
                Text(t("Tanınamadı"), fontWeight = FontWeight.ExtraBold, fontSize = 26.sp, color = Color(0xFF1F2A1F))
            }
            Spacer(Modifier.height(8.dp))
            Text(
                if (v.plant) t("Fotoğraftaki belirti tanıdığımız bitki patojenleri arasında olmayabilir. Belirtiye yaklaşarak, iyi ışıkta yeniden çekin.")
                else t("Fotoğraftaki mantar veri tabanında olmayabilir ya da bu bir mantar olmayabilir. Mantarı yakından, iyi ışıkta ve kadrajı dolduracak şekilde yeniden çekin. Tanınmayan mantarı yemeyin."),
                fontSize = 14.sp, lineHeight = 19.sp, color = Color(0xFF4B5563),
            )
            GenusNote(genus)
            val d = com.burakbaybas.mantartanima.data.Diagnostics.text
            if (d.isNotEmpty() && LocalContext.current.packageName.endsWith(".deneme")) {
                Spacer(Modifier.height(8.dp))
                Text(d, fontSize = 10.sp, lineHeight = 13.sp, color = Color(0xFF6B7280), fontFamily = androidx.compose.ui.text.font.FontFamily.Monospace)
            }
            return@Column
        }
        // Tür adı ve oran
        Row(verticalAlignment = Alignment.CenterVertically) {
            Column(Modifier.weight(1f)) {
                Text(v.name, fontWeight = FontWeight.ExtraBold, fontStyle = FontStyle.Italic, fontSize = 26.sp, lineHeight = 30.sp,
                    color = Color(0xFF1F2A1F))
                if (v.latin != null) {
                    Text(v.latin, fontWeight = FontWeight.SemiBold, fontSize = 18.sp, color = Color(0xFF374151), lineHeight = 22.sp)
                }
                if (v.currentName != null) {
                    Text(t("Güncel adı: {0}", v.currentName), fontSize = 13.sp, fontStyle = FontStyle.Italic, color = Color(0xFF6B7280),
                        maxLines = 1, overflow = TextOverflow.Ellipsis)
                }
                if (v.oldName != null) {
                    Text(v.oldName, fontSize = 13.sp, fontStyle = FontStyle.Italic, color = Color(0xFF6B7280), lineHeight = 17.sp)
                }
                if (v.otherNames != null) {
                    Text(t("Diğer yöresel adları: {0}", v.otherNames), fontSize = 13.sp, color = Color(0xFF6B7280), lineHeight = 17.sp)
                }
            }
            Spacer(Modifier.width(8.dp))
            Column(horizontalAlignment = Alignment.End) {
                Text(pct(v.confidence), fontWeight = FontWeight.ExtraBold, fontSize = 28.sp, color = v.color)
                Text(confidenceWord(v.confidence), fontSize = 12.sp, fontWeight = FontWeight.SemiBold, color = Color(0xFF4B5563))
            }
        }
        Spacer(Modifier.height(10.dp))
        LinearProgressIndicator(
            progress = { v.confidence },
            modifier = Modifier.fillMaxWidth().height(8.dp).clip(RoundedCornerShape(4.dp)),
            color = v.color,
            trackColor = Color.White.copy(alpha = 0.8f),
        )
        // Hüküm (yenilebilirlik) tür adının hemen altında: sayfayı kaydırmadan görünür
        Spacer(Modifier.height(10.dp))
        Row(verticalAlignment = Alignment.CenterVertically) {
            val ic = v.icon
            if (ic != null) EdibilityIcon(ic, 26.dp, tint = v.color, blink = true)
            else Icon(if (v.plant) Icons.Outlined.Spa else Icons.Outlined.Info, null, tint = v.color, modifier = Modifier.size(26.dp))
            Spacer(Modifier.width(8.dp))
            Text(v.title, color = v.color, fontWeight = FontWeight.ExtraBold, fontSize = 18.sp, lineHeight = 22.sp)
        }
        if (showSub) {
            Spacer(Modifier.height(4.dp))
            Text(v.sub, fontSize = 14.sp, lineHeight = 18.sp, color = Color(0xFF33373D))
        }
        if (v.confidence < LOW_CONFIDENCE) {
            Spacer(Modifier.height(8.dp))
            Text(
                t("Model bu fotoğraflardan emin değil; sonuçları yalnızca fikir için kullanın."),
                fontSize = 14.sp, lineHeight = 18.sp, color = Color(0xFF4B5563),
            )
        }
        // Yalnızca deneme sürümünde: mevsim ve bölge ağırlığının sonuca nasıl yansıdığı
        val diag = com.burakbaybas.mantartanima.data.Diagnostics.text
        if (diag.isNotEmpty() && LocalContext.current.packageName.endsWith(".deneme")) {
            Spacer(Modifier.height(8.dp))
            Text(diag, fontSize = 10.sp, lineHeight = 13.sp, color = Color(0xFF6B7280), fontFamily = androidx.compose.ui.text.font.FontFamily.Monospace)
        }
    }
}

/** Fotoğrafların altında: tek cümlelik hüküm (ör. "ZEHİRLİ – yemeyin"). */
@Composable
private fun VerdictBox(v: Verdict) {
    Row(
        Modifier
            .fillMaxWidth()
            .background(v.bg, RoundedCornerShape(18.dp))
            .border(1.5.dp, v.border, RoundedCornerShape(18.dp))
            .padding(16.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
            val ic = v.icon
            if (ic != null) {
                EdibilityIcon(ic, 34.dp, tint = v.color, blink = true)
            } else {
                Icon(Icons.Outlined.Info, null, tint = v.color, modifier = Modifier.size(34.dp))
            }
            Spacer(Modifier.width(12.dp))
            Column {
                Text(v.title, color = v.color, fontWeight = FontWeight.ExtraBold, fontSize = 20.sp, lineHeight = 24.sp)
                Spacer(Modifier.height(2.dp))
                Text(v.sub, fontSize = 14.5.sp, lineHeight = 19.sp, color = Color(0xFF33373D))
            }
    }
}

@Composable
private fun MismatchCard(guesses: List<Prediction>) {
    Card(
        modifier = Modifier.fillMaxWidth(),
        colors = CardDefaults.cardColors(containerColor = Color(0xFFFFF4E5)),
        border = BorderStroke(1.dp, Color(0xFFE8B86A)),
    ) {
        Column(Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Icon(Icons.Filled.Warning, contentDescription = null, tint = Color(0xFFC77700))
                Spacer(Modifier.width(10.dp))
                Text(
                    t("Fotoğraflar farklı mantarlara ait görünüyor"),
                    style = MaterialTheme.typography.titleMedium,
                    fontWeight = FontWeight.Bold,
                    color = Color(0xFF8A5300),
                )
            }
            Text(
                t("Doğru sonuç için üç fotoğrafın da aynı mantarın üstten, yandan ve alttan görünüşü olması gerekir. Her fotoğraf ayrı ayrı değerlendirildiğinde:"),
                style = MaterialTheme.typography.bodyMedium,
            )
            PhotoAngle.entries.zip(guesses).forEach { (angle, g) ->
                val name = SpeciesCatalog.find(g.label)?.latinName ?: g.label.replace('_', ' ')
                Text(
                    "• ${angle.title}: $name (%${(g.confidence * 100).roundToInt()})",
                    style = MaterialTheme.typography.bodyMedium,
                    fontWeight = FontWeight.Medium,
                )
            }
            Text(
                t("Aynı mantarın fotoğraflarıyla yeniden deneyin."),
                style = MaterialTheme.typography.bodyMedium,
            )
        }
    }
}

@Composable
private fun InfoCard(text: String) {
    Card(
        modifier = Modifier.fillMaxWidth(),
        colors = CardDefaults.cardColors(containerColor = Color.White),
        border = BorderStroke(1.dp, Color(0xFFCFE2C3)),
    ) {
        Text(text, modifier = Modifier.padding(16.dp), style = MaterialTheme.typography.bodyMedium)
    }
}

@Composable
fun SafetyNotice() {
    Card(
        colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.errorContainer),
        modifier = Modifier.fillMaxWidth(),
    ) {
        Row(Modifier.padding(16.dp), verticalAlignment = Alignment.Top) {
            Icon(
                Icons.Filled.Warning,
                contentDescription = null,
                tint = MaterialTheme.colorScheme.onErrorContainer,
            )
            Spacer(Modifier.width(12.dp))
            Text(
                t("Bu uygulama yalnızca bilgi amaçlıdır. Bir mantarın yenilebilir olduğuna asla yalnızca bu uygulamaya bakarak karar vermeyin; mutlaka uzmana danışın."),
                style = MaterialTheme.typography.bodySmall,
                color = MaterialTheme.colorScheme.onErrorContainer,
            )
        }
    }
}

@Composable
fun ErrorScreen(message: String, onBack: () -> Unit) {
    Scaffold { padding ->
        Column(
            Modifier.fillMaxSize().padding(padding).padding(24.dp),
            verticalArrangement = Arrangement.Center,
            horizontalAlignment = Alignment.CenterHorizontally,
        ) {
            Text(t("Bir sorun oluştu"), style = MaterialTheme.typography.titleLarge)
            Spacer(Modifier.height(8.dp))
            Text(message, style = MaterialTheme.typography.bodyMedium)
            Spacer(Modifier.height(24.dp))
            OutlinedButton(onClick = onBack) { Text(t("Geri dön")) }
        }
    }
}

/**
 * Modelin henüz tanımadığı, ama sonuçtaki türle karıştırılabilecek türler için uyarı.
 * Model bilmediği bir türü gördüğünde en benzer bildiği türü yüksek güvenle seçebilir.
 */
internal object CoverageWarnings {
    private const val TRUFFLES = "Uygulama şu an yalnızca 2 trüf türünü (Tuber aestivum, T. melanosporum) tanıyor. " +
        "Beyaz trüf (Tuber magnatum), T. borchii, T. brumale, T. macrosporum ve çöl trüfleri (Terfezia) henüz tanınmıyor; fotoğraf bunlardan birine ait olabilir. Kesin teşhis için uzmana danışın."
    private const val CHOIRO = "Uygulama beyaz trüfleri (Tuber magnatum, T. borchii) henüz tanımıyor. Bu fotoğraf değerli ve yenen bir beyaz trüfe ait olabilir; yüksek yüzde bunu dışlamaz. Kesin teşhis için uzmana danışın."
    private val map = mapOf(
        "choiromyces_meandriformis" to CHOIRO,
        "tuber_aestivum" to TRUFFLES,
        "tuber_melanosporum" to TRUFFLES,
    )
    /** assets/genus_coverage.tsv: cins, listede olmayan türlerin Avrupa gözlemlerindeki payı, toplam gözlem,
     *  en yaygın eksik türler (training/ood_test.py --genus). */
    private var genus: Map<String, Triple<Float, Int, String>>? = null

    private fun genusTable(context: android.content.Context) = genus ?: runCatching {
        context.assets.open("genus_coverage.tsv").bufferedReader().readLines().drop(1).mapNotNull { l ->
            val c = l.split('\t')
            if (c.size >= 4) c[0] to Triple(c[1].toFloat(), c[2].toInt(), c[3]) else null
        }.toMap()
    }.getOrDefault(emptyMap()).also { genus = it }

    private const val TR_NOTE_MAX_CONF = 0.75f

    /** assets/tr_eksik.tsv: cins -> Türkiye'de bulunan (Mantarlı Yaşam listesi) ama uygulamanın tanımadığı türler. */
    private var turkey: Map<String, List<String>>? = null

    private fun turkeyTable(context: android.content.Context) = turkey ?: runCatching {
        // Model sonradan öğrendiyse tür listeden düşer (ör. "Amanita jacksonii" artık tanınıyor)
        val known = context.assets.open("labels.txt").bufferedReader().readLines().map { it.trim() }.toSet()
        context.assets.open("tr_eksik.tsv").bufferedReader().readLines().drop(1).mapNotNull { l ->
            val c = l.split('\t')
            if (c.size < 2) return@mapNotNull null
            val list = c[1].split("; ").filter { e ->
                e.substringBefore(" (").trim().lowercase().replace(' ', '_') !in known
            }
            if (list.isEmpty()) null else c[0] to list
        }.toMap()
    }.getOrDefault(emptyMap()).also { turkey = it }

    /** Konum Türkiye'deyse: bu cinsten Türkiye'de bulunan, modelin tanımadığı türler (en fazla 4). */
    private fun turkeyNote(context: android.content.Context, genus: String): String? {
        if (com.burakbaybas.mantartanima.data.EmergencyNumbers.current.country != "TR") return null
        val list = turkeyTable(context)[genus] ?: return null
        val tr = com.burakbaybas.mantartanima.data.I18n.lang == "tr"
        val names = list.take(4).joinToString(", ") { if (tr) it else it.substringBefore(" (") } +
            if (list.size > 4) " …" else ""
        return t("Türkiye'de bu cinsten uygulamanın henüz tanımadığı türler de var: {0}. Fotoğraftaki mantar bunlardan biri olabilir; kesin ayrım çoğu zaman mikroskopla yapılır.", names)
    }

    fun forSpecies(
        context: android.content.Context, id: String, latin: String,
        confidence: Float = 0f, edibility: com.burakbaybas.mantartanima.data.Edibility? = null,
    ): String? {
        map[id]?.let { return t(it) }
        val g = latin.substringBefore(' ')
        val europe = genusTable(context)[g]?.let { (share, total, missing) ->
            if (share < GENUS_WARN_SHARE || total < 50 || missing.isBlank()) null
            else t("Avrupa'daki {0} gözlemlerinin yaklaşık %{1}'i uygulamanın henüz tanımadığı türlere ait (ör. {2}). Fotoğraftaki mantar bunlardan biri olabilir.", g, (share * 100).toInt(), missing)
        }
        // Türkiye notu yalnızca model emin değilken ve tür zehirli/ölümcül değilken gösterilir:
        // emin bir sonuçta gereksiz kalabalık yapar, tehlikeli bir sonuçta "başka tür olabilir" algısı riskli
        val dangerous = edibility == com.burakbaybas.mantartanima.data.Edibility.POISONOUS ||
            edibility == com.burakbaybas.mantartanima.data.Edibility.DEADLY
        val tr = if (confidence < TR_NOTE_MAX_CONF && !dangerous) turkeyNote(context, g) else null
        return listOfNotNull(tr, europe).joinToString("\n\n").ifBlank { null }
    }
}

/** Bir cinste listede olmayan türlerin payı bundan fazlaysa sonuç kartında uyarı gösterilir. */
private const val GENUS_WARN_SHARE = 0.25f

/** Ölümcül ya da ağır zehirli türler içeren cinsler: cins notu uyarı olarak gösterilir. */
internal val DANGER_GENERA = setOf(
    "amanita", "galerina", "lepiota", "cortinarius", "conocybe", "pholiotina", "gyromitra", "inocybe",
    "clitocybe", "entoloma", "hebeloma", "omphalotus", "paxillus", "podostroma", "trogia",
)

/** Tür belirlenemediğinde olasılığın toplandığı cins ("Cins düzeyinde: büyük olasılıkla Amanita (%71)"). */
@Composable
private fun GenusNote(genus: Pair<String, Float>?) {
    val (g, p) = genus ?: return
    val name = g.replaceFirstChar { it.uppercase() }
    val danger = g in DANGER_GENERA
    val fg = if (danger) Color(0xFF8B1E1E) else Color(0xFF1F4D2B)
    Spacer(Modifier.height(10.dp))
    Column(
        Modifier
            .fillMaxWidth()
            .background(if (danger) Color(0xFFFBE4E4) else Color(0xFFE8F1EA), RoundedCornerShape(12.dp))
            .padding(horizontal = 12.dp, vertical = 10.dp),
    ) {
        Text(
            if (p >= 0.3f) t("Cins düzeyinde: büyük olasılıkla {0} (%{1})", name, (p * 100).toInt())
            else t("Cins düzeyinde: {0} olabilir (%{1})", name, (p * 100).toInt()), fontWeight = FontWeight.Bold, fontSize = 15.sp,
            fontStyle = FontStyle.Normal, color = fg)
        Text(
            when {
                g == "amanita" -> t("Bu cinste ölümcül türler bulunur. Volvalı ve beyaz lamelli mantarları kesinlikle yemeyin.")
                danger -> t("Bu cinste ölümcül ya da ağır zehirli türler bulunur. Tanınmayan mantarı kesinlikle yemeyin.")
                else -> t("Tür belirlenemedi; fotoğraftaki mantar bu cinsin listede olmayan bir türü olabilir.")
            },
            fontSize = 13.sp, lineHeight = 18.sp, color = fg,
        )
    }
}

/** Oranın sözlü karşılığı: kullanıcı %59 ile %93 arasındaki farkı daha kolay anlar. */
private fun confidenceWord(c: Float) = when {
    c >= 0.85f -> t("Yüksek güven")
    c >= LOW_CONFIDENCE -> t("Orta güven")
    else -> t("Düşük güven")
}

/** Kullanıcının fotoğrafı pencerede: başlık ve kapatma düğmesi üstte; iki parmakla yakınlaştırma, çift dokunuşla 2,5x / 1x. */
@Composable
private fun ZoomPhotoDialog(uri: Uri, title: String, onDismiss: () -> Unit) {
    var scale by remember { mutableStateOf(1f) }
    var offset by remember { mutableStateOf(androidx.compose.ui.geometry.Offset.Zero) }
    androidx.compose.ui.window.Dialog(onDismissRequest = onDismiss) {
        Column(Modifier.fillMaxWidth().clip(RoundedCornerShape(14.dp)).background(Color.White)) {
            Row(Modifier.fillMaxWidth().padding(start = 14.dp), verticalAlignment = Alignment.CenterVertically) {
                Text(title, fontWeight = FontWeight.Bold, color = Color(0xFF1F2A1F), modifier = Modifier.weight(1f))
                IconButton(onClick = onDismiss) { Icon(Icons.Filled.Close, t("Kapat"), tint = Color(0xFF1F2A1F)) }
            }
            Box(
                Modifier.fillMaxWidth().clipToBounds().background(Color(0xFFF1F2F4))
                    .pointerInput(Unit) {
                        detectTransformGestures { _, pan, zoom, _ ->
                            scale = (scale * zoom).coerceIn(1f, 6f)
                            offset = if (scale == 1f) androidx.compose.ui.geometry.Offset.Zero else offset + pan
                        }
                    }
                    .pointerInput(Unit) {
                        detectTapGestures(onDoubleTap = {
                            if (scale > 1f) { scale = 1f; offset = androidx.compose.ui.geometry.Offset.Zero } else scale = 2.5f
                        })
                    },
            ) {
                AsyncImage(
                    model = uri, contentDescription = title, contentScale = ContentScale.FillWidth,
                    modifier = Modifier.fillMaxWidth().heightIn(max = 520.dp).graphicsLayer {
                        scaleX = scale; scaleY = scale; translationX = offset.x; translationY = offset.y
                    },
                )
            }
        }
    }
}
