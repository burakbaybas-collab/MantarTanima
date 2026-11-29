package com.burakbaybas.mantartanima.ui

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
private const val LIMIT_MS = 10_000L
private const val MAX_PTS = 150 // 100 doğru + 50'ye kadar hız bonusu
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
 *  Zor: tüm türler; yanlış seçenekler mümkünse aynı cins/aileden (benzer türleri ayırt etmeyi öğretir). */
private fun makeRound(context: Context, hard: Boolean): List<Question> {
    val pool = SpeciesCatalog.all.filter { ExampleCatalog.forSpecies(context, it.id).size >= 3 }
    if (pool.size < 4) return emptyList()
    val family = { s: Species -> TaxonomyCatalog.forSpecies(context, s.id)?.family.orEmpty() }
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
    var hard by remember { mutableStateOf(false) }
    var round by remember { mutableStateOf(makeRound(context, false)) }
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
        StartScreen(
            hard = hard, onHard = { hard = it }, onBack = onBack,
            onStart = {
                round = makeRound(context, hard); index = 0; score = 0; correct = 0; chosen = null; finished = false
                started = true
            },
        )
        return
    }

    Column(Modifier.fillMaxSize().background(Color(0xFFF7FAF5)).safeDrawingPadding()) {
        Image(
            painterResource(com.burakbaybas.mantartanima.R.drawable.logo_mark), "FungiLens logosu",
            modifier = Modifier.padding(top = 6.dp).size(56.dp).align(Alignment.CenterHorizontally),
        )
        Row(Modifier.fillMaxWidth().padding(horizontal = 4.dp), verticalAlignment = Alignment.CenterVertically) {
            IconButton(onClick = onBack) { Icon(Icons.AutoMirrored.Filled.ArrowBack, "Geri", tint = QGreen) }
            Text("Kendini Sına", fontWeight = FontWeight.ExtraBold, fontSize = 22.sp, color = QGreen, modifier = Modifier.weight(1f))
            if (!finished && round.isNotEmpty()) {
                Text("Puan: $score", fontWeight = FontWeight.Bold, color = QFresh, modifier = Modifier.padding(end = 16.dp))
            }
        }
        if (round.isEmpty()) {
            Text("Soru hazırlanamadı.", modifier = Modifier.padding(24.dp))
            return@Column
        }
        if (finished) {
            Finish(score, correct, best) {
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
        LaunchedEffect(started, index, chosen) {
            if (!started || chosen != null) return@LaunchedEffect
            val t0 = System.currentTimeMillis()
            remaining = LIMIT_MS
            while (true) {
                remaining = (LIMIT_MS - (System.currentTimeMillis() - t0)).coerceAtLeast(0)
                if (remaining == 0L) break
                delay(50)
            }
            goNext() // süre doldu: cevapsız, doğrudan sonraki soru
        }
        Column(Modifier.weight(1f).verticalScroll(rememberScrollState()).padding(horizontal = 16.dp)) {
            Text("Soru ${index + 1} / $ROUND", color = QText, fontSize = 14.sp)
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
                Text("${(remaining + 999) / 1000} sn", fontWeight = FontWeight.Bold, color = tColor, fontSize = 14.sp)
            }
            Spacer(Modifier.height(12.dp))
            Text("Bu mantar hangisi?", fontWeight = FontWeight.Bold, fontSize = 18.sp, color = QText)
            Spacer(Modifier.height(8.dp))
            QuizPhotos(q.answer)
            Spacer(Modifier.height(14.dp))
            q.options.forEach { opt ->
                OptionCard(opt, chosen, q.answer.id) {
                    if (chosen == null) {
                        chosen = opt.id
                        if (opt.id == q.answer.id) {
                            correct++
                            score += 100 + (50 * remaining / LIMIT_MS).toInt()
                        }
                    }
                }
                Spacer(Modifier.height(8.dp))
            }
            if (chosen != null) {
                val right = chosen == q.answer.id
                Text(
                    if (right) "Doğru! +${100 + (50 * remaining / LIMIT_MS).toInt()} puan" else "Yanlış. Doğru cevap: ${q.answer.latinName}",
                    color = if (right) QFresh else QRed, fontWeight = FontWeight.Bold, fontSize = 15.sp,
                )
                if (q.answer.description.isNotBlank()) {
                    Spacer(Modifier.height(4.dp))
                    Text(q.answer.description, color = QText, fontSize = 13.sp, lineHeight = 18.sp)
                }
                Spacer(Modifier.height(6.dp))
                EdibilityBadge(q.answer.edibility)
            }
            Spacer(Modifier.height(12.dp))
        }
        if (chosen != null) {
            Button(
                onClick = { goNext() },
                colors = ButtonDefaults.buttonColors(containerColor = QGreen),
                modifier = Modifier.fillMaxWidth().padding(16.dp).height(50.dp),
            ) { Text(if (index == ROUND - 1) "Sonucu gör" else "Sonraki soru", fontWeight = FontWeight.Bold, fontSize = 16.sp) }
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
                if (img != null) Image(img, "Fotoğraf ${i + 1}", contentScale = ContentScale.Crop,
                    modifier = Modifier.fillMaxSize().clickable { open = i })
            }
        }
    }
    Text("Büyütmek için fotoğrafa dokunun.", fontSize = 12.sp, color = Color(0xFF6B716C), modifier = Modifier.padding(top = 4.dp))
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
private fun OptionCard(opt: Species, chosen: String?, answerId: String, onClick: () -> Unit) {
    val isAnswer = opt.id == answerId
    val isChosen = opt.id == chosen
    val (bg, border) = when {
        chosen == null -> Color.White to Color(0xFFD5DED0)
        isAnswer -> Color(0xFFE6F4E1) to QFresh
        isChosen -> Color(0xFFFBE9E7) to QRed
        else -> Color.White to Color(0xFFE3E7E1)
    }
    Row(
        Modifier.fillMaxWidth().clip(RoundedCornerShape(14.dp)).background(bg)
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
private fun Finish(score: Int, correct: Int, best: Int, onAgain: () -> Unit) {
    Column(Modifier.fillMaxSize().padding(24.dp), horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.Center) {
        Icon(Icons.Outlined.EmojiEvents, null, tint = Color(0xFFC79A00), modifier = Modifier.size(72.dp))
        Spacer(Modifier.height(12.dp))
        Text("$score puan", fontWeight = FontWeight.ExtraBold, fontSize = 44.sp, color = QGreen)
        Text("$correct / $ROUND doğru", fontWeight = FontWeight.Bold, fontSize = 18.sp, color = QFresh)
        Text(
            when {
                correct == ROUND -> "Mükemmel! Gerçek bir mantar uzmanısınız."
                correct >= 8 -> "Çok iyi!"
                correct >= 5 -> "Fena değil, biraz daha pratik."
                else -> "Mantarlar zordur; tekrar deneyin."
            },
            fontSize = 17.sp, color = QText, fontWeight = FontWeight.SemiBold,
        )
        Spacer(Modifier.height(6.dp))
        Text(if (score >= best && score > 0) "Yeni tur rekoru!" else "En iyi turunuz: $best puan", fontSize = 14.sp, color = Color(0xFF6B716C))
        Spacer(Modifier.height(4.dp))
        Text("Bu hafta toplam: ${QuizPrefs.week(LocalContext.current)} puan", fontSize = 15.sp, color = QGreen, fontWeight = FontWeight.Bold)
        Spacer(Modifier.height(24.dp))
        Button(onClick = onAgain, colors = ButtonDefaults.buttonColors(containerColor = QGreen),
            modifier = Modifier.fillMaxWidth().height(50.dp)) { Text("Ana ekran", fontWeight = FontWeight.Bold, fontSize = 16.sp) }
        Spacer(Modifier.height(12.dp))
        Text("Unutmayın: bu bir oyundur; mantarları yemeden önce mutlaka uzmana danışın.",
            fontSize = 12.sp, color = Color(0xFF8C1D18))
    }
}

@Composable
private fun StartScreen(hard: Boolean, onHard: (Boolean) -> Unit, onBack: () -> Unit, onStart: () -> Unit) {
    val context = LocalContext.current
    var showHelp by remember { mutableStateOf(false) }
    val week = remember { QuizPrefs.week(context) }
    val total = remember { QuizPrefs.total(context) }
    val record = remember { QuizPrefs.weekRecord(context) }
    Box(Modifier.fillMaxSize().background(Brush.verticalGradient(listOf(Color(0xFFEFF6EA), Color(0xFFD9EBCF)))).safeDrawingPadding()) {
        IconButton(onClick = onBack, modifier = Modifier.align(Alignment.TopStart)) {
            Icon(Icons.AutoMirrored.Filled.ArrowBack, "Geri", tint = QGreen)
        }
        Column(
            Modifier.fillMaxSize().verticalScroll(rememberScrollState()).padding(horizontal = 32.dp, vertical = 24.dp),
            horizontalAlignment = Alignment.CenterHorizontally, verticalArrangement = Arrangement.Center,
        ) {
            Image(painterResource(com.burakbaybas.mantartanima.R.drawable.logo_mark), "FungiLens logosu", modifier = Modifier.size(120.dp))
            Text("Kendini Sına", fontWeight = FontWeight.ExtraBold, fontSize = 36.sp, color = QGreen)
            Text("Mantar bilgini sına, puanları topla!", fontSize = 15.sp, color = Color(0xFFA0522D), fontWeight = FontWeight.SemiBold)
            Spacer(Modifier.height(18.dp))
            Row(
                Modifier.fillMaxWidth().clip(RoundedCornerShape(16.dp)).background(Color.White.copy(alpha = 0.85f))
                    .border(1.dp, QGreen.copy(alpha = 0.15f), RoundedCornerShape(16.dp)).padding(vertical = 10.dp),
            ) {
                Stat("Bu hafta", week, Modifier.weight(1f))
                Stat("Haftalık rekor", record, Modifier.weight(1f))
                Stat("Toplam", total, Modifier.weight(1f))
            }
            Spacer(Modifier.height(24.dp))
            ModeButton("Kolay", "Bilinen türler, farklı seçenekler", !hard) { onHard(false) }
            Spacer(Modifier.height(10.dp))
            ModeButton("Zor", "Birbirine benzeyen türler", hard) { onHard(true) }
            Spacer(Modifier.height(22.dp))
            Box(
                Modifier.fillMaxWidth().height(60.dp).shadow(8.dp, RoundedCornerShape(50)).clip(RoundedCornerShape(50))
                    .background(Brush.verticalGradient(listOf(Color(0xFF3E9A47), QGreen))).clickable(onClick = onStart),
                contentAlignment = Alignment.Center,
            ) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Icon(Icons.Filled.PlayArrow, null, tint = Color.White, modifier = Modifier.size(30.dp))
                    Spacer(Modifier.width(6.dp))
                    Text("BAŞLA", color = Color.White, fontWeight = FontWeight.ExtraBold, fontSize = 22.sp, letterSpacing = 2.sp)
                }
            }
            Spacer(Modifier.height(18.dp))
            Text(
                "Nasıl oynanır?", color = QGreen, fontWeight = FontWeight.Bold, fontSize = 15.sp,
                textDecoration = TextDecoration.Underline,
                modifier = Modifier.clip(RoundedCornerShape(6.dp)).clickable { showHelp = true }.padding(8.dp),
            )
        }
    }
    if (showHelp) {
        AlertDialog(
            onDismissRequest = { showHelp = false },
            confirmButton = { TextButton(onClick = { showHelp = false }) { Text("Anladım", color = QGreen, fontWeight = FontWeight.Bold) } },
            title = { Text("Nasıl oynanır?", fontWeight = FontWeight.Bold, color = QGreen) },
            text = {
                Column(Modifier.verticalScroll(rememberScrollState())) {
                    listOf(
                        "Kolay veya Zor seviyesini seçip BAŞLA'ya dokunun.",
                        "Her turda $ROUND soru vardır. Her soruda bir mantarın 3 fotoğrafı ve 4 seçenek gösterilir.",
                        "Fotoğraflara dokunarak büyütebilirsiniz.",
                        "Her soru için ${LIMIT_MS / 1000} saniyeniz var. Süre dolarsa soru boş geçer ve sonraki soruya geçilir.",
                        "Doğru cevap 100 puan kazandırır. Ne kadar hızlı cevaplarsanız 50 puana kadar bonus alırsınız.",
                        "Kolay: bilinen türler sorulur, seçenekler birbirinden çok farklıdır.",
                        "Zor: seçenekler aynı cins veya aileden, birbirine benzeyen türlerdir.",
                        "Kazandığınız puanlar birikir. Haftalık puan her pazartesi sıfırlanır; en yüksek haftanız rekor olarak saklanır.",
                        "Bu bir bilgi oyunudur. Doğadan topladığınız mantarları uzman onayı olmadan yemeyin.",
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
        Text("$value", fontWeight = FontWeight.ExtraBold, fontSize = 20.sp, color = QGreen)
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
            .clickable(onClick = onClick).padding(horizontal = 18.dp, vertical = 12.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Column(Modifier.weight(1f)) {
            Text(title, fontWeight = FontWeight.ExtraBold, fontSize = 20.sp, color = if (selected) Color.White else QGreen)
            Text(sub, fontSize = 13.sp, color = if (selected) Color.White.copy(alpha = 0.85f) else Color(0xFF5F6660))
        }
        if (selected) Icon(Icons.Filled.CheckCircle, null, tint = Color.White, modifier = Modifier.size(26.dp))
    }
}
