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
    fun best(c: Context) = c.getSharedPreferences("ayarlar", Context.MODE_PRIVATE).getInt("sinav_en_iyi_puan", 0)
    fun save(c: Context, v: Int) = c.getSharedPreferences("ayarlar", Context.MODE_PRIVATE).edit().putInt("sinav_en_iyi_puan", v).apply()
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

    BackHandler { onBack() }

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
                round = makeRound(context, hard); index = 0; score = 0; correct = 0; chosen = null; finished = false; started = false
            }
            return@Column
        }
        val q = round[index]
        val goNext = {
            if (index == ROUND - 1) {
                if (score > best) { best = score; QuizPrefs.save(context, score) }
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
        if (!started) {
            Column(Modifier.fillMaxWidth().padding(24.dp), horizontalAlignment = Alignment.CenterHorizontally) {
                Text("Her turda $ROUND soru var.", fontSize = 16.sp, color = QText, fontWeight = FontWeight.SemiBold)
                Spacer(Modifier.height(6.dp))
                Text("Her soru için ${LIMIT_MS / 1000} saniyeniz var. Doğru cevap 100 puan, ne kadar hızlı cevaplarsanız 50 puana kadar bonus. Süre dolarsa sonraki soruya geçilir.",
                    fontSize = 14.sp, color = QText, lineHeight = 20.sp, textAlign = TextAlign.Center)
                Spacer(Modifier.height(18.dp))
                Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    listOf(false to "Kolay", true to "Zor").forEach { (h, label) ->
                        val sel = hard == h
                        Text(
                            label, fontWeight = FontWeight.Bold, fontSize = 15.sp,
                            color = if (sel) Color.White else QGreen,
                            modifier = Modifier.clip(RoundedCornerShape(50)).background(if (sel) QGreen else Color(0xFFE6EFE2))
                                .clickable { if (!sel) { hard = h; round = makeRound(context, h) } }
                                .padding(horizontal = 22.dp, vertical = 8.dp),
                        )
                    }
                }
                Spacer(Modifier.height(10.dp))
                Text("En iyi puanınız: $best", fontSize = 14.sp, color = Color(0xFF6B716C))
                Spacer(Modifier.height(20.dp))
                Button(onClick = { started = true }, colors = ButtonDefaults.buttonColors(containerColor = QGreen),
                    modifier = Modifier.fillMaxWidth().height(52.dp)) { Text("Başla", fontWeight = FontWeight.Bold, fontSize = 17.sp) }
            }
            return@Column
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
        Text(if (score >= best && score > 0) "Yeni rekor!" else "En iyi puanınız: $best", fontSize = 14.sp, color = Color(0xFF6B716C))
        Spacer(Modifier.height(24.dp))
        Button(onClick = onAgain, colors = ButtonDefaults.buttonColors(containerColor = QGreen),
            modifier = Modifier.fillMaxWidth().height(50.dp)) { Text("Tekrar oyna", fontWeight = FontWeight.Bold, fontSize = 16.sp) }
        Spacer(Modifier.height(12.dp))
        Text("Unutmayın: bu bir oyundur; mantarları yemeden önce mutlaka uzmana danışın.",
            fontSize = 12.sp, color = Color(0xFF8C1D18))
    }
}
