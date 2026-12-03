package com.burakbaybas.mantartanima.ui

import com.burakbaybas.mantartanima.data.t
import android.content.Context
import android.graphics.BitmapFactory
import androidx.compose.animation.core.RepeatMode
import androidx.compose.animation.core.animateFloat
import androidx.compose.animation.core.infiniteRepeatable
import androidx.compose.animation.core.rememberInfiniteTransition
import androidx.compose.animation.core.tween
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.border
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
import androidx.compose.foundation.pager.HorizontalPager
import androidx.compose.foundation.pager.rememberPagerState
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Call
import androidx.compose.material.icons.filled.Warning
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.Icon
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.CornerRadius
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Rect
import androidx.compose.ui.geometry.RoundRect
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.ImageBitmap
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.PathFillType
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.graphics.drawscope.DrawScope
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.IntOffset
import androidx.compose.ui.unit.IntSize
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.burakbaybas.mantartanima.data.Edibility
import kotlinx.coroutines.launch
import androidx.activity.compose.BackHandler
import androidx.compose.foundation.gestures.detectHorizontalDragGestures
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.runtime.mutableFloatStateOf
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.foundation.clickable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.setValue
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.layout.onSizeChanged
import kotlinx.coroutines.delay
import kotlin.math.atan2
import kotlin.math.cos
import kotlin.math.hypot
import kotlin.math.sin

/** İlk açılışta bir kez gösterilen kısa kullanım eğitimi (ana ekrandan tekrar açılabilir). */
object Tutorial {
    private const val PREFS = "ayarlar"
    private const val KEY = "egitim_goruldu"
    fun isSeen(context: Context) = context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).getBoolean(KEY, false)
    fun markSeen(context: Context) =
        context.getSharedPreferences(PREFS, Context.MODE_PRIVATE).edit().putBoolean(KEY, true).apply()
}

private val TGreen = Color(0xFF17502A)
private val Accent = Color(0xFFFF8F00)

/** Ekran görüntüsündeki bir öğe (1080x2400 piksel koordinatı) ve açıklaması. */
private class Mark(val r: Rect, val text: String)

private class TPage(val title: String, val image: String, val marks: List<Mark>)

private val CROP = Rect(0f, 130f, 1080f, 2268f)  // durum çubuğu ve alt gezinme çubuğu hariç

private val pages get() = listOf(
    TPage(t("Ana sayfa"), "home.jpg", listOf(
        Mark(Rect(45f, 788f, 1035f, 925f), t("Bu karta dokununca iyi fotoğraf çekme ipuçları açılır.")),
        Mark(Rect(45f, 962f, 1035f, 1662f), t("Mantarın üstten, yandan ve alttan fotoğrafını ekleyin. Karta dokunup kamerayla çekin ya da galeriden seçin. Köşedeki X fotoğrafı kaldırır.")),
        Mark(Rect(118f, 1708f, 962f, 1878f), t("Üç fotoğraf eklenince \"Tanımla\"ya basın. Uygulama fotoğrafları 1000'i aşkın türle karşılaştırır.")),
        Mark(Rect(300f, 1912f, 780f, 1992f), t("Uygulama ve geliştirici bilgileri, iletişim, fotoğraf lisansları ve bu rehber buradan açılır.")),
        Mark(Rect(290f, 2068f, 515f, 2232f), t("Geçmiş: önceki tanımlamalarınız fotoğraf, tarih ve konumla saklanır.")),
        Mark(Rect(565f, 2068f, 790f, 2232f), t("Atlas: uygulamanın tanıdığı tüm türleri fotoğraf ve bilgileriyle inceleyin.")),
        Mark(Rect(845f, 2068f, 1060f, 2232f), t("Kendini Sına: mantar bilginizi sınayan puanlı oyun.")),
    )),
    TPage(t("Sonuç"), "sonuc1.jpg", listOf(
        Mark(Rect(80f, 395f, 740f, 550f), t("En olası tür: büyük yazı Latince adı, altındaki Türkçe adı.")),
        Mark(Rect(820f, 420f, 1005f, 615f), t("Yüzde ve çubuk modelin ne kadar emin olduğunu gösterir. Düşükse \"emin değil\" uyarısı çıkar.")),
        Mark(Rect(40f, 675f, 1040f, 1050f), t("Tanımlamada kullanılan sizin fotoğraflarınız.")),
        Mark(Rect(88f, 1128f, 572f, 1230f), t("Yenilebilirlik etiketi. Dokununca tüm kategorilerin açıklaması açılır. Zehirli türlerde simge yanıp söner.")),
        Mark(Rect(88f, 1645f, 992f, 1955f), t("Zehirli türlerde zehirlilik özeti.")),
        Mark(Rect(88f, 1978f, 992f, 2265f), t("Zehirlenme kutusu: zehir, belirtilerin başlama süresi, ilk yardım ve bulunduğunuz ülkenin acil arama düğmeleri.")),
    )),
    TPage(t("Tür bilgileri"), "sonuc2.jpg", listOf(
        Mark(Rect(85f, 320f, 995f, 835f), t("Türü tanımaya yarayan özellikler; elinizdeki mantarla karşılaştırın.")),
        Mark(Rect(88f, 868f, 992f, 1518f), t("Bu türle karıştırılabilecek türler. Altı çizili adlara dokununca o türün fotoğrafları açılır.")),
        Mark(Rect(88f, 1550f, 992f, 2265f), t("Temel Bilgiler: alemden cinse sınıflandırma, sezon, yaşam alanı, spor izi, koku, tat ve renk değişimi.")),
    )),
    TPage(t("Örnekler ve uyarı"), "sonuc3.jpg", listOf(
        Mark(Rect(42f, 1155f, 1038f, 1772f), t("Bu türün örnek fotoğrafları. Dokununca büyür; fotoğrafçının adı ve lisansı yazar.")),
        Mark(Rect(42f, 1800f, 1038f, 2030f), t("Unutmayın: hiçbir mantarı yalnızca uygulamaya bakarak yemeyin, mutlaka uzmana danışın.")),
        Mark(Rect(42f, 2058f, 1038f, 2228f), t("\"Fotoğrafları değiştir\" aynı mantarı yeniden dener; \"Yeni tanıma\" baştan başlar.")),
    )),
    TPage(t("Atlas"), "atlas.jpg", listOf(
        Mark(Rect(45f, 400f, 1035f, 558f), t("Türkçe veya Latince adla arayın; Türkçe karakter yazmanız gerekmez.")),
        Mark(Rect(40f, 580f, 1080f, 685f), t("Türleri yenilebilirliğe göre süzün.")),
        Mark(Rect(40f, 785f, 1040f, 955f), t("Bir türe dokununca fotoğrafları ve tüm bilgileri açılır.")),
    )),
    TPage(t("Kendini Sına"), "sinav.jpg", listOf(
        Mark(Rect(90f, 828f, 990f, 1018f), t("Bu haftaki, en iyi haftanızdaki ve toplam puanınız. Haftalık puan her pazartesi sıfırlanır.")),
        Mark(Rect(90f, 1087f, 990f, 1522f), t("Seviyeyi seçin. Kolay: birbirinden farklı türler. Zor: birbirine benzeyen türler.")),
        Mark(Rect(90f, 1585f, 990f, 1755f), t("Oyunu başlatır: 10 soru, her soru için 15 saniye. Hızlı cevap bonus puan kazandırır.")),
        Mark(Rect(380f, 1825f, 700f, 1900f), t("Kuralları ve puanlamayı ayrıntılı anlatır.")),
    )),
)

@Composable
fun TutorialScreen(onDone: () -> Unit) {
    val pager = rememberPagerState { pages.size }
    val scope = rememberCoroutineScope()
    var page by remember { mutableIntStateOf(0) }
    var step by remember { mutableIntStateOf(0) }
    val isLast = page == pages.lastIndex && step == pages[page].marks.lastIndex
    val isFirst = page == 0 && step == 0

    fun go(p: Int, s: Int) {
        if (p != page) scope.launch { pager.animateScrollToPage(p) }
        page = p; step = s
    }

    fun prev() {
        if (isFirst) return
        if (step > 0) go(page, step - 1) else go(page - 1, pages[page - 1].marks.lastIndex)
    }

    fun next() {
        when {
            isLast -> onDone()
            step < pages[page].marks.lastIndex -> go(page, step + 1)
            else -> go(page + 1, 0)
        }
    }

    BackHandler(enabled = !isFirst) { prev() }

    Column(Modifier.fillMaxSize().background(Color(0xFF1B1F1C)).safeDrawingPadding()) {
        Row(Modifier.fillMaxWidth().padding(start = 16.dp, end = 4.dp), verticalAlignment = Alignment.CenterVertically) {
            Text("${page + 1}/${pages.size}  ${pages[page].title}", color = Color.White,
                fontWeight = FontWeight.Bold, fontSize = 16.sp, modifier = Modifier.weight(1f))
            if (!isLast) TextButton(onClick = onDone) { Text(t("Geç"), color = Color.White) }
            else Spacer(Modifier.height(48.dp))
        }
        // Parmakla sola kaydırma: ileri, sağa kaydırma: geri (son adımda sola kaydırmak rehberi kapatmaz)
        var drag by remember { mutableFloatStateOf(0f) }
        HorizontalPager(
            state = pager, userScrollEnabled = false,
            modifier = Modifier.weight(1f).pointerInput(page, step) {
                detectHorizontalDragGestures(
                    onDragStart = { drag = 0f },
                    onHorizontalDrag = { _, d -> drag += d },
                    onDragEnd = {
                        val limit = 60.dp.toPx()
                        if (drag < -limit && !isLast) next() else if (drag > limit) prev()
                    },
                )
            },
        ) { i ->
            Box(Modifier.fillMaxSize().padding(horizontal = 8.dp), contentAlignment = Alignment.Center) {
                Shot(pages[i], if (i == page) step else 0)
            }
        }
        Row(Modifier.fillMaxWidth().padding(horizontal = 12.dp, vertical = 8.dp), verticalAlignment = Alignment.CenterVertically) {
            if (!isFirst) {
                TextButton(onClick = { prev() }) { Text(t("Geri"), color = Color.White, fontSize = 16.sp) }
            }
            Spacer(Modifier.weight(1f))
            Button(
                onClick = { next() },
                colors = ButtonDefaults.buttonColors(containerColor = Color(0xFF4E9A2F)),
            ) { Text(if (isLast) t("Mantarların Dünyasına Giriş") else t("İleri"), fontWeight = FontWeight.Bold, fontSize = 16.sp) }
        }
    }
}

/** Tam sayfa ekran görüntüsü; vurgu, ok ve açıklama İleri/Geri ile öğeden öğeye geçer. */
@Composable
private fun Shot(page: TPage, step: Int) {
    val context = LocalContext.current
    val img: ImageBitmap? = remember(page.image) {
        runCatching { context.assets.open("tutorial/${page.image}").use { BitmapFactory.decodeStream(it).asImageBitmap() } }.getOrNull()
    }
    val m = page.marks[step]
    val anim = tween<Float>(500)
    val l by animateFloatAsState(m.r.left, anim, label = "l")
    val t by animateFloatAsState(m.r.top, anim, label = "t")
    val rr by animateFloatAsState(m.r.right, anim, label = "r")
    val b by animateFloatAsState(m.r.bottom, anim, label = "b")
    val pulse by rememberInfiniteTransition(label = "vurgu").animateFloat(
        0.5f, 1f, infiniteRepeatable(tween(700), RepeatMode.Reverse), label = "vurgu",
    )
    // Açıklama, vurgulanan öğe ekranın alt yarısındaysa üstte, değilse altta durur
    val bubbleTop = (m.r.center.y - CROP.top) / CROP.height > 0.5f
    var bubbleH by remember { mutableIntStateOf(0) }

    Box(
        Modifier
            .aspectRatio(CROP.width / CROP.height, matchHeightConstraintsFirst = true)
            .clip(RoundedCornerShape(16.dp)),
    ) {
        Canvas(Modifier.fillMaxSize()) {
            if (img == null) return@Canvas
            val k = img.width / 1080f
            drawImage(
                img,
                srcOffset = IntOffset((CROP.left * k).toInt(), (CROP.top * k).toInt()),
                srcSize = IntSize((CROP.width * k).toInt(), (CROP.height * k).toInt()),
                dstSize = IntSize(size.width.toInt(), size.height.toInt()),
            )
            val sc = size.width / CROP.width
            val r = Rect((l - CROP.left) * sc, (t - CROP.top) * sc, (rr - CROP.left) * sc, (b - CROP.top) * sc)
            val corner = CornerRadius(12.dp.toPx())
            val dim = Path().apply {
                fillType = PathFillType.EvenOdd
                addRect(Rect(Offset.Zero, size))
                addRoundRect(RoundRect(r, corner))
            }
            drawPath(dim, Color.Black.copy(alpha = 0.6f))
            drawRoundRect(Accent.copy(alpha = pulse), r.topLeft, Size(r.width, r.height), corner, style = Stroke(3.5.dp.toPx()))
            val margin = 12.dp.toPx()
            val start = if (bubbleTop) Offset(size.width * 0.5f, margin + bubbleH + 4.dp.toPx())
            else Offset(size.width * 0.5f, size.height - margin - bubbleH - 4.dp.toPx())
            val gap = (if (bubbleTop) r.top - start.y else start.y - r.bottom)
            if (gap > 24.dp.toPx()) drawArrow(start, r)
        }
        Column(
            Modifier
                .align(if (bubbleTop) Alignment.TopCenter else Alignment.BottomCenter)
                .padding(12.dp)
                .fillMaxWidth()
                .onSizeChanged { bubbleH = it.height }
                .shadow(8.dp, RoundedCornerShape(14.dp))
                .clip(RoundedCornerShape(14.dp))
                .background(Color.White)
                .border(2.dp, Accent, RoundedCornerShape(14.dp))
                .padding(horizontal = 14.dp, vertical = 10.dp),
        ) {
            Text(m.text, color = Color(0xFF22262A), fontSize = 15.sp, lineHeight = 20.sp, fontWeight = FontWeight.Medium)
            Spacer(Modifier.height(4.dp))
            Row(horizontalArrangement = Arrangement.spacedBy(5.dp)) {
                page.marks.indices.forEach { j ->
                    Box(Modifier.size(if (j == step) 8.dp else 6.dp).clip(RoundedCornerShape(50))
                        .background(if (j == step) Accent else Color(0xFFCCCCCC)))
                }
            }
        }
    }
}

/** [start] noktasından vurgulanan kutunun kenarına kıvrık ok çizer. */
private fun DrawScope.drawArrow(start: Offset, target: Rect) {
    val gap = 6.dp.toPx()
    val inset = 14.dp.toPx()
    val px = start.x.coerceIn(target.left + inset, target.right - inset)
    val end = if (start.y > target.bottom) Offset(px, target.bottom + gap) else Offset(px, target.top - gap)
    val dx = end.x - start.x
    val dy = end.y - start.y
    val ctrl = Offset((start.x + end.x) / 2 - dy * 0.25f, (start.y + end.y) / 2 + dx * 0.25f)
    val path = Path().apply { moveTo(start.x, start.y); quadraticBezierTo(ctrl.x, ctrl.y, end.x, end.y) }
    val ang = atan2(end.y - ctrl.y, end.x - ctrl.x)
    val h = 14.dp.toPx()
    val head = Path().apply {
        moveTo(end.x - h * cos(ang - 0.45f), end.y - h * sin(ang - 0.45f))
        lineTo(end.x, end.y)
        lineTo(end.x - h * cos(ang + 0.45f), end.y - h * sin(ang + 0.45f))
    }
    for ((c, w) in listOf(Color.White to 7.dp.toPx(), Accent to 4.dp.toPx())) {
        drawPath(path, c, style = Stroke(w, cap = StrokeCap.Round))
        drawPath(head, c, style = Stroke(w, cap = StrokeCap.Round))
    }
}
