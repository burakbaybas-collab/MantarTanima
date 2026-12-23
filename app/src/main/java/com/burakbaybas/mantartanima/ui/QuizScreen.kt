package com.burakbaybas.mantartanima.ui

import com.burakbaybas.mantartanima.data.t
import androidx.compose.ui.res.painterResource

import android.content.Context
import androidx.activity.compose.BackHandler
import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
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
import androidx.compose.foundation.layout.safeDrawingPadding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.ArrowBack
import androidx.compose.material.icons.filled.Check
import androidx.compose.material.icons.filled.Close
import androidx.compose.material.icons.outlined.EmojiEvents
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.LinearProgressIndicator
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import kotlinx.coroutines.launch
import androidx.compose.ui.unit.IntOffset
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.layout.positionInRoot
import androidx.compose.ui.layout.onGloballyPositioned
import androidx.compose.ui.layout.boundsInRoot
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.geometry.Offset
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.DisposableEffect
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.Canvas
import androidx.compose.animation.core.tween
import androidx.compose.animation.core.FastOutSlowInEasing
import androidx.compose.animation.core.Animatable
import android.media.SoundPool
import android.media.AudioAttributes
import androidx.compose.ui.text.style.TextDecoration
import androidx.compose.material3.TextButton
import androidx.compose.material3.AlertDialog
import androidx.compose.material.icons.filled.CheckCircle
import androidx.compose.material.icons.filled.PlayArrow
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.material.icons.outlined.Timer
import kotlinx.coroutines.delay
import androidx.compose.runtime.mutableLongStateOf
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.ImageBitmap
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.window.Dialog
import androidx.compose.ui.window.DialogProperties
import com.burakbaybas.mantartanima.data.Edibility
import com.burakbaybas.mantartanima.data.Species
import com.burakbaybas.mantartanima.data.SpeciesCatalog

private const val ROUND = 10
private const val LIMIT_MS = 15_000L
/** Seviyeler: ad, açıklama, doğru cevap puanı, en fazla hız bonusu. */
private class Level(val name: String, val sub: String, val base: Int, val bonus: Int)
private val LEVELS get() = listOf(
    Level(t("Kolay"), t("Bilinen türler, çok farklı seçenekler"), 50, 25),
    Level(t("Orta"), t("Bilinen türler, aynı takımdan seçenekler"), 75, 35),
    Level(t("Zor"), t("Tüm türler, aynı cins veya aileden seçenekler"), 100, 50),
)
private class CoinEvent(val id: Int, val start: Offset, val base: Int, val bonus: Int)
private val QGreen = Color(0xFF17502A)
private val QFresh = Color(0xFF4E9A2F)
private val QRed = Color(0xFFB3261E)
private val QText = Color(0xFF33373D)

private class Question(val answer: Species, val options: List<Species>)

private object QuizPrefs {
    private fun p(c: Context) = c.getSharedPreferences("ayarlar", Context.MODE_PRIVATE)
    /** Pazartesi başlayan hafta numarası (yerel saat). */
    fun weekNo(): Long {
        val now = System.currentTimeMillis()
        val day = Math.floorDiv(now + java.util.TimeZone.getDefault().getOffset(now), 86_400_000L)
        return Math.floorDiv(day + 3, 7L)
    }
    private fun rollWeek(c: Context) {
        val w = weekNo(); val pr = p(c)
        val saved = pr.getLong("puan_hafta_no", w)
        if (saved != w) {
            val last = if (saved == w - 1) pr.getInt("puan_hafta", 0) else 0
            pr.edit().putInt("puan_gecen_hafta", last).putInt("puan_hafta", 0).putLong("puan_hafta_no", w).apply()
        } else if (!pr.contains("puan_hafta_no")) pr.edit().putLong("puan_hafta_no", w).apply()
    }
    fun best(c: Context) = p(c).getInt("sinav_en_iyi_puan", 0)
    fun week(c: Context): Int { rollWeek(c); return p(c).getInt("puan_hafta", 0) }
    fun lastWeek(c: Context): Int { rollWeek(c); return p(c).getInt("puan_gecen_hafta", 0) }
    fun total(c: Context) = p(c).getInt("puan_toplam", 0)
    fun weekRecord(c: Context) = p(c).getInt("hafta_rekor", 0)
    /** Tur bitince puanı haftalık ve genel toplama ekler. */
    fun addRound(c: Context, score: Int) {
        rollWeek(c); val pr = p(c)
        val wk = pr.getInt("puan_hafta", 0) + score
        pr.edit()
            .putInt("puan_hafta", wk)
            .putInt("puan_toplam", pr.getInt("puan_toplam", 0) + score)
            .putInt("hafta_rekor", maxOf(pr.getInt("hafta_rekor", 0), wk))
            .putInt("tur_sayisi", pr.getInt("tur_sayisi", 0) + 1)
            .putInt("sinav_en_iyi_puan", maxOf(pr.getInt("sinav_en_iyi_puan", 0), score))
            .apply()
    }
}

/** 10 soruluk tur: örnek fotoğraflardan 3'ü gösterilir, 4 seçenekten doğru tür bulunur.
 *  Kolay: sorular bilinen (yenen/zehirli) türlerden, yanlış seçenekler başka ailelerden (birbirine benzemez).
 *  Orta: bilinen türler, yanlış seçenekler aynı takımdan farklı cinslerden.
 *  Zor: tüm türler; yanlış seçenekler mümkünse aynı cins/aileden (benzer türleri ayırt etmeyi öğretir). */
private fun makeRound(context: Context, level: Int): List<Question> {
    val hard = level == 2
    // Bitki patojenleri (assets/patojen.tsv) mantar sınavına girmez
    val pat = runCatching { context.assets.open("patojen.tsv").bufferedReader().readLines().drop(1).map { it.substringBefore('\t') }.toSet() }.getOrDefault(emptySet())
    val pool = SpeciesCatalog.all.filter { ExampleCatalog.forSpecies(context, it.id).size >= 3 && it.id !in pat }
    if (pool.size < 4) return emptyList()
    val family = { s: Species -> TaxonomyCatalog.forSpecies(context, s.id)?.family.orEmpty() }
    val order = { s: Species -> TaxonomyCatalog.forSpecies(context, s.id)?.order.orEmpty() }
    val genus = { s: Species -> s.latinName.substringBefore(' ') }
    val known = pool.filter {
        it.details != null || it.edibility in setOf(Edibility.EDIBLE, Edibility.DEADLY, Edibility.POISONOUS)
    }
    val answers = (if (hard || known.size < ROUND) pool else known).shuffled().take(ROUND)
    return answers.map { ans ->
        val others = pool.filter { it.id != ans.id }
        val picks = mutableListOf<Species>()
        if (hard) {
            val sameGenus = others.filter { genus(it) == genus(ans) }.shuffled()
            val sameFamily = others.filter { family(it).isNotBlank() && family(it) == family(ans) && genus(it) != genus(ans) }.shuffled()
            picks += (sameGenus.take(2) + sameFamily).distinctBy { it.id }.take(2)
        } else if (level == 1) {
            // Orta: aynı takımdan, farklı cinslerden seçenekler (benzer ama ayırt edilebilir)
            val sameOrder = others.filter { order(it).isNotBlank() && order(it) == order(ans) && genus(it) != genus(ans) }.shuffled()
            val usedG = mutableSetOf(genus(ans))
            for (o in sameOrder) { if (usedG.add(genus(o))) picks += o; if (picks.size == 3) break }
        } else {
            // Her seçenek farklı bir aileden: görünüşleri belirgin şekilde ayrışır
            val used = mutableSetOf(family(ans).ifBlank { genus(ans) })
            for (o in (known.filter { it.id != ans.id } + others).shuffled()) {
                val f = family(o).ifBlank { genus(o) }
                if (f !in used) { picks += o; used += f }
                if (picks.size == 3) break
            }
        }
        others.shuffled().forEach { if (picks.size < 3 && picks.none { p -> p.id == it.id }) picks += it }
        Question(ans, (picks + ans).shuffled())
    }
}

@Composable
fun QuizScreen(onBack: () -> Unit) {
    val context = LocalContext.current
    var level by remember { mutableIntStateOf(0) }
    var round by remember { mutableStateOf(makeRound(context, 0)) }
    var shownScore by remember { mutableIntStateOf(0) }
    var coin by remember { mutableStateOf<CoinEvent?>(null) }
    var coinSeq by remember { mutableIntStateOf(0) }
    var optCenters by remember { mutableStateOf(mapOf<String, Offset>()) }
    var scorePos by remember { mutableStateOf(Offset.Zero) }
    var rootPos by remember { mutableStateOf(Offset.Zero) }
    var scorePulse by remember { mutableIntStateOf(0) }
    val sound = rememberCoinSound()
    val tick = rememberTickSound()
    var index by remember { mutableIntStateOf(0) }
    var score by remember { mutableIntStateOf(0) }
    var correct by remember { mutableIntStateOf(0) }
    var started by remember { mutableStateOf(false) }
    var remaining by remember { mutableLongStateOf(LIMIT_MS) }
    var chosen by remember { mutableStateOf<String?>(null) }
    var finished by remember { mutableStateOf(false) }
    var best by remember { mutableIntStateOf(QuizPrefs.best(context)) }

    BackHandler { if (started && !finished) started = false else onBack() }
    if (!started) {
        LaunchedEffect(Unit) { tick.stop() }
        StartScreen(
            level = level, onLevel = { level = it }, onBack = onBack,
            onStart = {
                round = makeRound(context, level); index = 0; score = 0; shownScore = 0; correct = 0; chosen = null; finished = false; coin = null
                started = true
            },
        )
        return
    }

    val lv = LEVELS[level]
    Box(Modifier.fillMaxSize().onGloballyPositioned { rootPos = it.positionInRoot() }) {
    Column(Modifier.fillMaxSize().background(Color(0xFFF7FAF5)).safeDrawingPadding()) {
        Image(
            painterResource(com.burakbaybas.mantartanima.R.drawable.logo_mark), t("FungiLens logosu"),
            modifier = Modifier.padding(top = 6.dp).size(56.dp).align(Alignment.CenterHorizontally),
        )
        Row(Modifier.fillMaxWidth().padding(horizontal = 4.dp), verticalAlignment = Alignment.CenterVertically) {
            IconButton(onClick = onBack) { Icon(Icons.AutoMirrored.Filled.ArrowBack, t("Geri"), tint = QGreen) }
            Text(t("Kendini Sına"), fontWeight = FontWeight.ExtraBold, fontSize = 22.sp, color = QGreen, modifier = Modifier.weight(1f))
            if (!finished && round.isNotEmpty()) {
                val pulse = remember { Animatable(1f) }
                LaunchedEffect(scorePulse) { if (scorePulse > 0) { pulse.snapTo(1.35f); pulse.animateTo(1f, tween(350)) } }
                Row(
                    Modifier.padding(end = 16.dp).graphicsLayer { scaleX = pulse.value; scaleY = pulse.value }
                        .onGloballyPositioned { val b = it.boundsInRoot(); scorePos = Offset(b.left + 12f, b.center.y) },
                    verticalAlignment = Alignment.CenterVertically,
                ) {
                    CoinIcon(20.dp)
                    Spacer(Modifier.width(5.dp))
                    Text("$shownScore", fontWeight = FontWeight.ExtraBold, fontSize = 18.sp, color = Color(0xFFB07800))
                }
            }
        }
        if (round.isEmpty()) {
            Text(t("Soru hazırlanamadı."), modifier = Modifier.padding(24.dp))
            return@Column
        }
        if (finished) {
            LaunchedEffect(Unit) { tick.stop() }
            Finish(score, correct, best, lv.name) {
                best = QuizPrefs.best(context); started = false
            }
            return@Column
        }
        val q = round[index]
        val goNext = {
            if (index == ROUND - 1) {
                QuizPrefs.addRound(context, score)
                finished = true
            } else { index++; chosen = null }
        }
        // Cevap verilince doğru/yanlış kısa bir an gösterilir, sonra kendiliğinden sonraki soruya geçilir
        LaunchedEffect(index, chosen) {
            if (chosen != null) { delay(1000); goNext() }
        }
        LaunchedEffect(started, index, chosen) {
            if (!started || chosen != null) { tick.stop(); return@LaunchedEffect }
            tick.start() // her soruda saniye sesi baştan başlar
            val t0 = System.currentTimeMillis()
            remaining = LIMIT_MS
            while (true) {
                remaining = (LIMIT_MS - (System.currentTimeMillis() - t0)).coerceAtLeast(0)
                if (remaining == 0L) break
                delay(50)
            }
            tick.stop()
            goNext() // süre doldu: cevapsız, doğrudan sonraki soru
        }
        Column(Modifier.weight(1f).verticalScroll(rememberScrollState()).padding(horizontal = 16.dp)) {
            Text(t("Soru {0} / {1}  ·  {2}", index + 1, ROUND, lv.name), color = QText, fontSize = 14.sp)
            Spacer(Modifier.height(4.dp))
            LinearProgressIndicator(
                progress = { (index + if (chosen != null) 1 else 0).toFloat() / ROUND },
                modifier = Modifier.fillMaxWidth().height(6.dp).clip(RoundedCornerShape(50)),
                color = QFresh, trackColor = QGreen.copy(alpha = 0.12f),
            )
            Spacer(Modifier.height(10.dp))
            val frac = remaining.toFloat() / LIMIT_MS
            val tColor = if (frac > 0.5f) QFresh else if (frac > 0.25f) Color(0xFFE08A00) else QRed
            Row(verticalAlignment = Alignment.CenterVertically) {
                Icon(Icons.Outlined.Timer, null, tint = tColor, modifier = Modifier.size(20.dp))
                Spacer(Modifier.width(6.dp))
                LinearProgressIndicator(
                    progress = { frac },
                    modifier = Modifier.weight(1f).height(10.dp).clip(RoundedCornerShape(50)),
                    color = tColor, trackColor = tColor.copy(alpha = 0.15f),
                )
                Spacer(Modifier.width(8.dp))
                Text(t("{0} sn", (remaining + 999) / 1000), fontWeight = FontWeight.Bold, color = tColor, fontSize = 14.sp)
            }
            Spacer(Modifier.height(12.dp))
            Text(t("Bu mantar hangisi?"), fontWeight = FontWeight.Bold, fontSize = 18.sp, color = QText)
            Spacer(Modifier.height(8.dp))
            QuizPhotos(q.answer)
            Spacer(Modifier.height(14.dp))
            q.options.forEach { opt ->
                OptionCard(opt, chosen, q.answer.id,
                    Modifier.onGloballyPositioned { optCenters = optCenters + (opt.id to it.boundsInRoot().center) }) {
                    if (chosen == null) {
                        chosen = opt.id
                        if (opt.id == q.answer.id) {
                            correct++
                            val b = (lv.bonus * remaining / LIMIT_MS).toInt()
                            score += lv.base + b
                            coin = CoinEvent(++coinSeq, optCenters[opt.id] ?: Offset.Zero, lv.base, b)
                        }
                    }
                }
                Spacer(Modifier.height(8.dp))
            }
            if (chosen != null) {
                val right = chosen == q.answer.id
                Text(
                    if (right) t("Doğru! +{0} puan", lv.base) + (((lv.bonus * remaining / LIMIT_MS).toInt()).takeIf { it > 0 }?.let { t(", +{0} hız bonusu", it) } ?: "") else t("Yanlış. Doğru cevap: {0}", q.answer.latinName),
                    color = if (right) QFresh else QRed, fontWeight = FontWeight.Bold, fontSize = 15.sp,
                )
            }
            Spacer(Modifier.height(12.dp))
        }
    }
    coin?.let { ev ->
        CoinFlight(ev, ev.start - rootPos, scorePos - rootPos) {
            sound(ev.bonus > 0)
            shownScore = score; scorePulse++
            if (coin?.id == ev.id) coin = null
        }
    }
    }
}

/** Doğru cevapta seçenekten puan sayacına uçan altın paralar (bonus varsa ikinci para da birlikte). */
@Composable
private fun CoinFlight(ev: CoinEvent, from: Offset, to: Offset, onArrive: () -> Unit) {
    val t = remember(ev.id) { Animatable(0f) }
    LaunchedEffect(ev.id) {
        t.animateTo(1f, tween(850, easing = FastOutSlowInEasing))
        onArrive()
    }
    val density = LocalDensity.current
    val coins = buildList { add("+${ev.base}" to 0f); if (ev.bonus > 0) add("+${ev.bonus}" to 1f) }
    coins.forEach { (label, k) ->
        val p = t.value
        val lift = with(density) { 90.dp.toPx() } * kotlin.math.sin(Math.PI * p).toFloat()
        val side = with(density) { (if (k > 0) 34.dp else 0.dp).toPx() } * (1f - p)
        val x = from.x + (to.x - from.x) * p + side
        val y = from.y + (to.y - from.y) * p - lift
        val sc = 1.3f - 0.7f * p
        Box(
            Modifier.offset { IntOffset((x - with(density) { 22.dp.toPx() }).toInt(), (y - with(density) { 22.dp.toPx() }).toInt()) }
                .graphicsLayer { scaleX = sc; scaleY = sc; alpha = if (p > 0.85f) (1f - p) / 0.15f else 1f },
        ) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                CoinIcon(44.dp, if (k > 0) Color(0xFFFFE082) else Color(0xFFFFD54F))
                Text(label, fontWeight = FontWeight.ExtraBold, fontSize = 18.sp, color = Color(0xFFB07800),
                    modifier = Modifier.padding(start = 4.dp))
            }
        }
    }
}

@Composable
private fun CoinIcon(size: Dp, light: Color = Color(0xFFFFD54F)) {
    Canvas(Modifier.size(size)) {
        val r = this.size.minDimension / 2
        drawCircle(Brush.radialGradient(listOf(light, Color(0xFFF4A300)), center = center - Offset(r * 0.3f, r * 0.3f), radius = r * 1.4f), r)
        drawCircle(Color(0xFFC77C00), r, style = Stroke(r * 0.12f))
        drawCircle(Color(0xFFE09400), r * 0.62f, style = Stroke(r * 0.08f))
        drawCircle(Color.White.copy(alpha = 0.55f), r * 0.16f, center = center - Offset(r * 0.35f, r * 0.38f))
    }
}

/** Bozuk para sesi (res/raw/coin.wav); bonus varsa iki kez çalar. */
@Composable
private fun rememberCoinSound(): (Boolean) -> Unit {
    val context = LocalContext.current
    val scope = rememberCoroutineScope()
    val pool = remember {
        SoundPool.Builder().setMaxStreams(3).setAudioAttributes(
            AudioAttributes.Builder().setUsage(AudioAttributes.USAGE_GAME).setContentType(AudioAttributes.CONTENT_TYPE_SONIFICATION).build()
        ).build()
    }
    val id = remember { pool.load(context, com.burakbaybas.mantartanima.R.raw.coin, 1) }
    DisposableEffect(Unit) { onDispose { pool.release() } }
    return { double ->
        if (AppSound.enabled(context)) {
            pool.play(id, 1f, 1f, 1, 0, 1f)
            if (double) scope.launch { delay(110); pool.play(id, 0.8f, 0.8f, 1, 0, 1.12f) }
        }
    }
}

@Composable
private fun QuizPhotos(sp: Species) {
    val context = LocalContext.current
    val photos = remember(sp.id) { ExampleCatalog.forSpecies(context, sp.id).take(3) }
    val images: List<ImageBitmap?> = remember(sp.id) { loadExampleImages(context, photos) }
    var open by remember(sp.id) { mutableStateOf<Int?>(null) }
    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
        images.forEachIndexed { i, img ->
            Box(Modifier.weight(1f).aspectRatio(1f).clip(RoundedCornerShape(12.dp)).background(Color(0xFFE6EBE3))) {
                if (img != null) Image(img, t("Fotoğraf {0}", i + 1), contentScale = ContentScale.Crop,
                    modifier = Modifier.fillMaxSize().clickable { open = i })
            }
        }
    }
    Text(t("Büyütmek için fotoğrafa dokunun."), fontSize = 12.sp, color = Color(0xFF6B716C), modifier = Modifier.padding(top = 4.dp))
    open?.let { i ->
        images.getOrNull(i)?.let { img ->
            Dialog(onDismissRequest = { open = null }, properties = DialogProperties(usePlatformDefaultWidth = false)) {
                Image(img, null, contentScale = ContentScale.Crop,
                    modifier = Modifier.fillMaxWidth(0.94f).aspectRatio(1f).clip(RoundedCornerShape(14.dp)).clickable { open = null })
            }
        }
    }
}

@Composable
private fun OptionCard(opt: Species, chosen: String?, answerId: String, modifier: Modifier = Modifier, onClick: () -> Unit) {
    val isAnswer = opt.id == answerId
    val isChosen = opt.id == chosen
    val (bg, border) = when {
        chosen == null -> Color.White to Color(0xFFD5DED0)
        isAnswer -> Color(0xFFE6F4E1) to QFresh
        isChosen -> Color(0xFFFBE9E7) to QRed
        else -> Color.White to Color(0xFFE3E7E1)
    }
    Row(
        modifier.fillMaxWidth().clip(RoundedCornerShape(14.dp)).background(bg)
            .border(BorderStroke(if (chosen != null && (isAnswer || isChosen)) 2.dp else 1.dp, border), RoundedCornerShape(14.dp))
            .clickable(enabled = chosen == null, onClick = onClick).padding(horizontal = 14.dp, vertical = 12.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Column(Modifier.weight(1f)) {
            Text(opt.latinName, fontStyle = FontStyle.Italic, fontWeight = FontWeight.Bold, fontSize = 16.sp, color = QText)
            if (opt.turkishName.isNotBlank()) Text(opt.turkishName, fontSize = 14.sp, color = Color(0xFF5F6660))
        }
        if (chosen != null && (isAnswer || isChosen)) {
            Box(Modifier.size(28.dp).clip(CircleShape).background(if (isAnswer) QFresh else QRed), contentAlignment = Alignment.Center) {
                Icon(if (isAnswer) Icons.Filled.Check else Icons.Filled.Close, null, tint = Color.White, modifier = Modifier.size(18.dp))
            }
        }
    }
}

@Composable
private fun Finish(score: Int, correct: Int, best: Int, levelName: String, onAgain: () -> Unit) {
    Column(Modifier.fillMaxSize().padding(24.dp), horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.Center) {
        Icon(Icons.Outlined.EmojiEvents, null, tint = Color(0xFFC79A00), modifier = Modifier.size(72.dp))
        Spacer(Modifier.height(12.dp))
        Text("$score puan", fontWeight = FontWeight.ExtraBold, fontSize = 44.sp, color = QGreen)
        Text(t("{0} / {1} doğru · {2}", correct, ROUND, levelName), fontWeight = FontWeight.Bold, fontSize = 18.sp, color = QFresh)
        Text(
            when {
                correct == ROUND -> t("Mükemmel! Gerçek bir mantar uzmanısınız.")
                correct >= 8 -> t("Çok iyi!")
                correct >= 5 -> t("Fena değil, biraz daha pratik.")
                else -> t("Mantarlar zordur; tekrar deneyin.")
            },
            fontSize = 17.sp, color = QText, fontWeight = FontWeight.SemiBold,
        )
        Spacer(Modifier.height(6.dp))
        Text(if (score >= best && score > 0) t("Yeni tur rekoru!") else t("En iyi turunuz: {0} puan", best), fontSize = 14.sp, color = Color(0xFF6B716C))
        Spacer(Modifier.height(4.dp))
        Text(t("Bu hafta toplam: {0} puan", QuizPrefs.week(LocalContext.current)), fontSize = 15.sp, color = QGreen, fontWeight = FontWeight.Bold)
        Spacer(Modifier.height(24.dp))
        Button(onClick = onAgain, colors = ButtonDefaults.buttonColors(containerColor = QGreen),
            modifier = Modifier.fillMaxWidth().height(50.dp)) { Text(t("Ana ekran"), fontWeight = FontWeight.Bold, fontSize = 16.sp) }
        Spacer(Modifier.height(12.dp))
        Text(t("Unutmayın: bu bir oyundur; mantarları yemeden önce mutlaka uzmana danışın."),
            fontSize = 12.sp, color = Color(0xFF8C1D18))
    }
}

@Composable
private fun StartScreen(level: Int, onLevel: (Int) -> Unit, onBack: () -> Unit, onStart: () -> Unit) {
    val context = LocalContext.current
    var showHelp by remember { mutableStateOf(false) }
    val week = remember { QuizPrefs.week(context) }
    val total = remember { QuizPrefs.total(context) }
    val record = remember { QuizPrefs.weekRecord(context) }
    Box(Modifier.fillMaxSize().background(Brush.verticalGradient(listOf(Color(0xFFEFF6EA), Color(0xFFD9EBCF)))).safeDrawingPadding()) {
        IconButton(onClick = onBack, modifier = Modifier.align(Alignment.TopStart)) {
            Icon(Icons.AutoMirrored.Filled.ArrowBack, t("Geri"), tint = QGreen)
        }
        SoundToggle(QGreen, Modifier.align(Alignment.TopEnd))
        Column(
            Modifier.fillMaxSize().verticalScroll(rememberScrollState()).padding(horizontal = 28.dp, vertical = 8.dp),
            horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.Center,
        ) {
            Image(painterResource(com.burakbaybas.mantartanima.R.drawable.logo_mark), t("FungiLens logosu"), modifier = Modifier.size(84.dp))
            Text(t("Kendini Sına"), fontWeight = FontWeight.ExtraBold, fontSize = 30.sp, color = QGreen, lineHeight = 34.sp)
            Text(t("Mantar bilgini sına, puanları topla!"), fontSize = 15.sp, color = Color(0xFFA0522D), fontWeight = FontWeight.SemiBold)
            Spacer(Modifier.height(12.dp))
            Row(
                Modifier.fillMaxWidth().clip(RoundedCornerShape(16.dp)).background(Color.White.copy(alpha = 0.85f))
                    .border(1.dp, QGreen.copy(alpha = 0.15f), RoundedCornerShape(16.dp)).padding(vertical = 6.dp),
            ) {
                Stat(t("Bu hafta"), week, Modifier.weight(1f))
                Stat(t("Haftalık rekor"), record, Modifier.weight(1f))
                Stat(t("Toplam"), total, Modifier.weight(1f))
            }
            Spacer(Modifier.height(14.dp))
            LEVELS.forEachIndexed { i, l ->
                if (i > 0) Spacer(Modifier.height(8.dp))
                ModeButton(l.name, t("{0}\nSoru başı {1} puan + {2}'e kadar bonus", l.sub, l.base, l.bonus), level == i) { onLevel(i) }
            }
            Spacer(Modifier.height(14.dp))
            Box(
                Modifier.fillMaxWidth().height(54.dp).shadow(8.dp, RoundedCornerShape(50)).clip(RoundedCornerShape(50))
                    .background(Brush.verticalGradient(listOf(Color(0xFF3E9A47), QGreen))).clickable(onClick = onStart),
                contentAlignment = Alignment.Center,
            ) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Icon(Icons.Filled.PlayArrow, null, tint = Color.White, modifier = Modifier.size(30.dp))
                    Spacer(Modifier.width(6.dp))
                    Text(t("BAŞLA"), color = Color.White, fontWeight = FontWeight.ExtraBold, fontSize = 22.sp, letterSpacing = 2.sp)
                }
            }
            Spacer(Modifier.height(4.dp))
            Text(
                t("Nasıl oynanır?"), color = QGreen, fontWeight = FontWeight.Bold, fontSize = 15.sp,
                textDecoration = TextDecoration.Underline,
                modifier = Modifier.clip(RoundedCornerShape(6.dp)).clickable { showHelp = true }.padding(8.dp),
            )
        }
    }
    if (showHelp) {
        AlertDialog(
            onDismissRequest = { showHelp = false },
            confirmButton = { TextButton(onClick = { showHelp = false }) { Text(t("Anladım"), color = QGreen, fontWeight = FontWeight.Bold) } },
            title = { Text(t("Nasıl oynanır?"), fontWeight = FontWeight.Bold, color = QGreen) },
            text = {
                Column(Modifier.verticalScroll(rememberScrollState())) {
                    listOf(
                        t("Kolay, Orta veya Zor seviyesini seçip BAŞLA'ya dokunun."),
                        t("Her turda {0} soru vardır. Her soruda bir mantarın 3 fotoğrafı ve 4 seçenek gösterilir.", ROUND),
                        t("Fotoğraflara dokunarak büyütebilirsiniz."),
                        t("Her soru için {0} saniyeniz var. Süre dolarsa soru boş geçer ve sonraki soruya geçilir.", LIMIT_MS / 1000),
                        t("Doğru cevap altın kazandırır; ne kadar hızlı cevaplarsanız o kadar hız bonusu alırsınız."),
                        t("Kolay: bilinen türler, seçenekler birbirinden çok farklı. Soru başı 50 puan + 25'e kadar bonus."),
                        t("Orta: bilinen türler, seçenekler aynı takımdan. Soru başı 75 puan + 35'e kadar bonus."),
                        t("Zor: tüm türler, seçenekler aynı cins veya aileden. Soru başı 100 puan + 50'ye kadar bonus."),
                        t("Kazandığınız puanlar birikir. Haftalık puan her pazartesi sıfırlanır; en yüksek haftanız rekor olarak saklanır."),
                        t("Bu bir bilgi oyunudur. Doğadan topladığınız mantarları uzman onayı olmadan yemeyin."),
                    ).forEachIndexed { i, t ->
                        Row(Modifier.padding(vertical = 3.dp)) {
                            Text("${i + 1}.", fontWeight = FontWeight.Bold, color = QGreen, modifier = Modifier.width(22.dp))
                            Text(t, fontSize = 14.sp, color = QText, lineHeight = 19.sp)
                        }
                    }
                }
            },
            containerColor = Color.White,
        )
    }
}

@Composable
private fun Stat(label: String, value: Int, modifier: Modifier = Modifier) {
    Column(modifier, horizontalAlignment = Alignment.CenterHorizontally) {
        Text("$value", fontWeight = FontWeight.ExtraBold, fontSize = 18.sp, color = QGreen)
        Text(label, fontSize = 12.sp, color = Color(0xFF5F6660))
    }
}

@Composable
private fun ModeButton(title: String, sub: String, selected: Boolean, onClick: () -> Unit) {
    val shape = RoundedCornerShape(18.dp)
    Row(
        Modifier.fillMaxWidth().clip(shape)
            .background(if (selected) QGreen else Color.White)
            .border(2.dp, if (selected) QGreen else QGreen.copy(alpha = 0.3f), shape)
            .clickable(onClick = onClick).padding(horizontal = 16.dp, vertical = 7.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Column(Modifier.weight(1f)) {
            Text(title, fontWeight = FontWeight.ExtraBold, fontSize = 17.sp, color = if (selected) Color.White else QGreen)
            Text(sub, fontSize = 12.sp, lineHeight = 15.sp, color = if (selected) Color.White.copy(alpha = 0.85f) else Color(0xFF5F6660))
        }
        if (selected) Icon(Icons.Filled.CheckCircle, null, tint = Color.White, modifier = Modifier.size(22.dp))
    }
}

/** Geri sayım tıkırtısı (res/raw/tick.ogg, 15 sn): her soruda baştan başlar, cevap verilince durur. */
private class TickSound(private val context: Context, private val pool: SoundPool, private val id: Int) {
    private var stream = 0
    fun start() { stop(); if (AppSound.enabled(context)) stream = pool.play(id, 0.9f, 0.9f, 1, 0, 1f) }
    fun stop() { if (stream != 0) { pool.stop(stream); stream = 0 } }
}

@Composable
private fun rememberTickSound(): TickSound {
    val context = LocalContext.current
    val pool = remember {
        SoundPool.Builder().setMaxStreams(1).setAudioAttributes(
            AudioAttributes.Builder().setUsage(AudioAttributes.USAGE_GAME).setContentType(AudioAttributes.CONTENT_TYPE_SONIFICATION).build()
        ).build()
    }
    val tick = remember { TickSound(context, pool, pool.load(context, com.burakbaybas.mantartanima.R.raw.tick, 1)) }
    DisposableEffect(Unit) { onDispose { tick.stop(); pool.release() } }
    return tick
}
