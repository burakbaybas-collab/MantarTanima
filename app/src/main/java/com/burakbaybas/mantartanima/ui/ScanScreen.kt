package com.burakbaybas.mantartanima.ui

import com.burakbaybas.mantartanima.data.t
import android.net.Uri
import androidx.compose.animation.core.LinearEasing
import androidx.compose.animation.core.RepeatMode
import androidx.compose.animation.core.animateFloat
import androidx.compose.animation.core.infiniteRepeatable
import androidx.compose.animation.core.rememberInfiniteTransition
import androidx.compose.animation.core.tween
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.text.SpanStyle
import androidx.compose.ui.text.buildAnnotatedString
import androidx.compose.ui.text.withStyle
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableFloatStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.alpha
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.scale
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.burakbaybas.mantartanima.PhotoAngle
import com.burakbaybas.mantartanima.R
import kotlinx.coroutines.delay
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.draw.rotate
import androidx.compose.foundation.shape.CircleShape
import kotlinx.coroutines.withContext
import kotlinx.coroutines.Dispatchers
import com.burakbaybas.mantartanima.data.SpeciesCatalog
import androidx.compose.ui.text.font.FontStyle
import androidx.compose.runtime.mutableStateOf
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.graphics.ImageBitmap
import androidx.compose.ui.platform.LocalContext
import android.graphics.BitmapFactory

private val ScanGreen = Color(0xFF5BE36B)
private val Deep = Color(0xFF17502A)
private val Fresh = Color(0xFF4E9A2F)

/** Modelin tanıdığı tür sayısı (labels.txt satır sayısı). */
/** examples/ klasöründeki ~7.000 dosyanın adı. assets.list() ana iş parçacığında saniyeler sürebildiği için
 *  uygulama açılırken arka planda bir kez okunur; tarama ekranı bekletilmez. */
internal object ExampleFiles {
    @Volatile var list: List<String>? = null; private set
    fun load(context: android.content.Context): List<String> = list ?: runCatching {
        context.assets.list("examples")?.toList().orEmpty()
    }.getOrDefault(emptyList()).also { list = it }
}

internal object ModelSpecies {
    @Volatile private var n = 0
    fun count(context: android.content.Context): Int {
        if (n == 0) n = runCatching {
            context.assets.open("labels.txt").bufferedReader().useLines { l -> l.count { it.isNotBlank() } } - com.burakbaybas.mantartanima.classifier.HiddenSpecies.ids(context).size
        }.getOrDefault(1000)
        return n
    }
}

private fun stepTexts(n: Int) = listOf(
    t("Fotoğraflar inceleniyor…"),
    t("Şapka, sap ve lameller karşılaştırılıyor…"),
    t("{0} türle karşılaştırılıyor…", n),
    t("En olası türler sıralanıyor…"),
)

/** "Tanımla"ya basınca gösterilen tarama ekranı: fotoğraflar sırayla taranır. */
@Composable
fun ScanScreen(photos: Map<PhotoAngle, Uri>, found: String? = null) {
    val context = LocalContext.current
    val nSp = remember { ModelSpecies.count(context) }
    val steps = remember { stepTexts(nSp) }
    // Uygulamadaki türlerin örnek fotoğrafları hızla akar (aranıyor görüntüsü)
    var files by remember { mutableStateOf(ExampleFiles.list?.shuffled() ?: emptyList()) }
    LaunchedEffect(Unit) {
        if (files.isEmpty()) files = withContext(Dispatchers.IO) { ExampleFiles.load(context).shuffled() }
    }
    var frame by remember { mutableStateOf<Pair<ImageBitmap, String>?>(null) }
    LaunchedEffect(files, found) {
        if (found != null) {
            val f = files.filter { it.startsWith(found + "_") }.minOrNull()
            val bmp = f?.let { name ->
                withContext(Dispatchers.IO) {
                    runCatching { context.assets.open("examples/$name").use { BitmapFactory.decodeStream(it) } }.getOrNull()
                }
            }
            // Bulunan türün örnek fotoğrafı yoksa kullanıcının kendi fotoğrafı gösterilir; aksi halde akan
            // örneklerden son kalan (başka türe ait) fotoğraf ve adı ekranda kalıyordu.
            val img = bmp ?: (photos[PhotoAngle.TOP] ?: photos.values.firstOrNull())?.let { uri ->
                withContext(Dispatchers.IO) {
                    runCatching {
                        val o = BitmapFactory.Options().apply { inSampleSize = 4 }
                        context.contentResolver.openInputStream(uri)?.use { BitmapFactory.decodeStream(it, null, o) }
                    }.getOrNull()
                }
            }
            val name = SpeciesCatalog.find(found)?.latinName ?: found
            frame = img?.asImageBitmap()?.let { it to name } ?: frame?.copy(second = name)
            return@LaunchedEffect
        }
        var k = 0
        while (files.isNotEmpty() && found == null) {
            val f = files[k % files.size]; k++
            val bmp = withContext(Dispatchers.IO) {
                runCatching { context.assets.open("examples/$f").use { BitmapFactory.decodeStream(it) } }.getOrNull()
            }
            if (bmp != null) {
                val id = f.substringBeforeLast('_')
                frame = bmp.asImageBitmap() to (SpeciesCatalog.find(id)?.latinName ?: "")
            }
            delay(75)
        }
    }
    var idx by remember { mutableIntStateOf(0) }
    var progress by remember { mutableFloatStateOf(0f) }
    LaunchedEffect(found) {
        if (found != null) { progress = 1f; idx = 3; return@LaunchedEffect }
        val total = 4000L
        val stepMs = 40L
        var t = 0L
        while (true) {
            delay(stepMs); t += stepMs
            progress = (t.toFloat() / total).coerceAtMost(0.97f)
            idx = ((t / (total / 4)).toInt()).coerceAtMost(3)
        }
    }
    // Sesler: tarama boyunca kısık, giderek incelen tarayıcı uğultusu; tür bulununca "di-ding"
    val soundOn = remember { AppSound.enabled(context) }
    val pool = remember { AppSound.newPool(2) }
    var loadedIds by remember { mutableStateOf(setOf<Int>()) }
    val scanId = remember { pool.load(context, com.burakbaybas.mantartanima.R.raw.scan, 1) }
    val foundId = remember { pool.load(context, com.burakbaybas.mantartanima.R.raw.found, 1) }
    var scanStream by remember { mutableIntStateOf(0) }
    DisposableEffect(Unit) {
        pool.setOnLoadCompleteListener { _, id, status -> if (status == 0) loadedIds = loadedIds + id }
        onDispose { pool.release() }
    }
    LaunchedEffect(scanId in loadedIds, found) {
        if (!soundOn) return@LaunchedEffect
        if (found == null && scanId in loadedIds && scanStream == 0) {
            scanStream = pool.play(scanId, 0.35f, 0.35f, 1, -1, 0.9f)
        }
        if (found != null) {
            if (scanStream != 0) { pool.stop(scanStream); scanStream = 0 }
            if (foundId in loadedIds) pool.play(foundId, 0.9f, 0.9f, 2, 0, 1f)
        }
    }
    LaunchedEffect(progress) {
        if (scanStream != 0) pool.setRate(scanStream, 0.9f + 0.35f * progress)
    }
    val inf = rememberInfiniteTransition(label = "tarama")
    val line by inf.animateFloat(0f, 1f, infiniteRepeatable(tween(1100, easing = LinearEasing), RepeatMode.Reverse), label = t("çizgi"))
    val spin by inf.animateFloat(0f, 360f, infiniteRepeatable(tween(1400, easing = LinearEasing)), label = "halka")
    val pulse by inf.animateFloat(0.9f, 1.1f, infiniteRepeatable(tween(600), RepeatMode.Reverse), label = t("nabız"))

    Box(Modifier.fillMaxSize()) {
        // Ana sayfadaki orman arka planı ve açık perde
        Image(painterResource(R.drawable.bg_forest), null, contentScale = ContentScale.Crop, modifier = Modifier.fillMaxSize())
        Box(
            Modifier.fillMaxSize().background(
                Brush.verticalGradient(0f to Color(0xF2FBF8F2), 0.55f to Color(0xD9FBF8F2), 1f to Color(0x99FBF8F2))
            )
        )
        Column(
            Modifier.fillMaxSize().statusBarsPadding().padding(horizontal = 24.dp, vertical = 16.dp),
            horizontalAlignment = Alignment.CenterHorizontally,
            verticalArrangement = Arrangement.Center,
        ) {
            Image(
                painterResource(R.drawable.logo_mark), t("FungiLens logosu"),
                modifier = Modifier.size(84.dp).scale(pulse),
            )
            Text(
                buildAnnotatedString {
                    withStyle(SpanStyle(color = Deep)) { append(t("Fungi")) }
                    withStyle(SpanStyle(color = Fresh)) { append(t("Lens")) }
                },
                fontSize = 30.sp, fontWeight = FontWeight.ExtraBold,
            )
            Spacer(Modifier.height(4.dp))
            Text(if (found != null) t("Tanımlandı") else t("Tanımlanıyor"), color = Deep, fontWeight = FontWeight.Bold, fontSize = 20.sp)
            Spacer(Modifier.height(16.dp))

            // Yuvarlak mercek: foto daire içinde akar, çevresinde dönen yeşil halka (logodaki büyüteç gibi)
            Box(Modifier.fillMaxWidth(0.72f).aspectRatio(1f), contentAlignment = Alignment.Center) {
                Canvas(Modifier.fillMaxSize().rotate(if (found != null) 0f else spin)) {
                    val w = 6.dp.toPx()
                    val inset = w / 2
                    val arcSize = Size(size.width - w, size.height - w)
                    if (found != null) {
                        drawCircle(Fresh, radius = size.minDimension / 2 - inset, style = Stroke(w))
                    } else {
                        drawCircle(Deep.copy(alpha = 0.12f), radius = size.minDimension / 2 - inset, style = Stroke(w))
                        drawArc(
                            Brush.sweepGradient(listOf(Color.Transparent, Fresh.copy(alpha = 0.6f), ScanGreen)),
                            startAngle = 0f, sweepAngle = 300f, useCenter = false,
                            topLeft = Offset(inset, inset), size = arcSize, style = Stroke(w, cap = StrokeCap.Round),
                        )
                    }
                }
                Box(
                    Modifier.fillMaxSize(0.9f).shadow(10.dp, CircleShape).clip(CircleShape).background(Color.Black)
                        .border(4.dp, Color.White, CircleShape),
                ) {
                    frame?.let { (img, _) ->
                        Image(img, null, contentScale = ContentScale.Crop, modifier = Modifier.fillMaxSize())
                    }
                    if (found == null) {
                        Canvas(Modifier.fillMaxSize()) {
                            drawRect(Color(0x1A17502A))
                            val y = size.height * line
                            val glow = 60.dp.toPx()
                            drawRect(
                                Brush.verticalGradient(listOf(Color.Transparent, ScanGreen.copy(alpha = 0.35f)), startY = y - glow, endY = y),
                                topLeft = Offset(0f, y - glow), size = Size(size.width, glow),
                            )
                            drawLine(ScanGreen, Offset(0f, y), Offset(size.width, y), 3.dp.toPx())
                        }
                    }
                }
            }
            Spacer(Modifier.height(10.dp))
            Text(
                frame?.second.orEmpty(), color = Deep, fontStyle = FontStyle.Italic, fontWeight = FontWeight.Bold,
                fontSize = 15.sp, maxLines = 1, modifier = Modifier.height(22.dp),
            )
            Spacer(Modifier.height(12.dp))
            Text(
                t("Taranan tür: {0} / {1}", if (found != null) nSp else (progress / 0.97f * nSp).toInt().coerceIn(0, nSp), nSp),
                color = Deep.copy(alpha = 0.8f), fontSize = 14.sp, fontWeight = FontWeight.Medium,
            )
            Spacer(Modifier.height(20.dp))
            val foundSp = found?.let { SpeciesCatalog.find(it) }
            if (found != null) {
                Text(
                    buildAnnotatedString {
                        append(t("Bulundu: "))
                        withStyle(SpanStyle(fontStyle = FontStyle.Italic)) { append(foundSp?.latinName ?: found) }
                    },
                    color = Deep, fontWeight = FontWeight.ExtraBold, fontSize = 18.sp,
                )
                foundSp?.turkishName?.takeIf { it.isNotBlank() }?.let {
                    Text(it, color = Deep.copy(alpha = 0.8f), fontWeight = FontWeight.SemiBold, fontSize = 15.sp)
                }
            } else Text(
                steps[idx.coerceIn(0, steps.lastIndex)],
                color = Deep, fontWeight = if (found != null) FontWeight.ExtraBold else FontWeight.SemiBold,
                fontSize = if (found != null) 18.sp else 16.sp,
                modifier = Modifier.alpha(0.95f))
            Spacer(Modifier.height(12.dp))
            LinearProgressIndicator(
                progress = { progress },
                modifier = Modifier.fillMaxWidth().height(6.dp).clip(RoundedCornerShape(50)),
                color = Fresh, trackColor = Deep.copy(alpha = 0.15f),
            )
        }
    }
}
