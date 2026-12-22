package com.burakbaybas.mantartanima.ui

import com.burakbaybas.mantartanima.data.t
import com.burakbaybas.mantartanima.data.PlaceFinder

import androidx.compose.material.icons.outlined.History
import androidx.compose.material.icons.filled.Warning
import androidx.compose.material.icons.outlined.HelpOutline
import androidx.compose.material.icons.outlined.Quiz

import android.Manifest
import kotlinx.coroutines.launch
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.foundation.interaction.collectIsPressedAsState

import android.content.Context
import android.net.Uri
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.PickVisualMediaRequest
import androidx.activity.result.contract.ActivityResultContracts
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
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.outlined.GridView
import androidx.compose.material.icons.automirrored.filled.ArrowBack
import androidx.compose.material.icons.filled.AutoAwesome
import androidx.compose.material.icons.filled.CheckCircle
import androidx.compose.material.icons.filled.Close
import androidx.compose.material.icons.filled.PhotoCamera
import androidx.compose.material.icons.filled.PhotoLibrary
import androidx.compose.material.icons.outlined.AddAPhoto
import androidx.compose.material.icons.outlined.Collections
import androidx.compose.material.icons.outlined.Info
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.ListItem
import androidx.compose.material3.ListItemDefaults
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.ModalBottomSheet
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.drawBehind
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.geometry.CornerRadius
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.PathEffect
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.SpanStyle
import androidx.compose.ui.text.buildAnnotatedString
import androidx.compose.ui.text.font.FontStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.withStyle
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.core.content.FileProvider
import coil.compose.AsyncImage
import com.burakbaybas.mantartanima.PhotoAngle
import com.burakbaybas.mantartanima.R
import java.io.File

const val DEVELOPER_NAME = "Burak BAYBAŞ"
const val INSTAGRAM_HANDLE = "@burak_baybas"
const val INSTAGRAM_URL = "https://www.instagram.com/burak_baybas/"

private val DeepGreen = Color(0xFF17502A)
private val FreshGreen = Color(0xFF4E9A2F)
private val Glass = Color(0xE6FBF8F2)       // buzlu cam kart rengi
private val PillGlass = Color(0xD9E6EFDC)

private fun PhotoAngle.exampleRes(plant: Boolean) = if (plant) when (this) {
    PhotoAngle.TOP -> R.drawable.ill_plant_top
    PhotoAngle.SIDE -> R.drawable.ill_plant_side
    PhotoAngle.BOTTOM -> R.drawable.ill_plant_bottom
} else when (this) {
    PhotoAngle.TOP -> R.drawable.ill_top
    PhotoAngle.SIDE -> R.drawable.ill_side
    PhotoAngle.BOTTOM -> R.drawable.ill_bottom
}

private fun PhotoAngle.cardTitle(plant: Boolean) = if (plant) when (this) {
    PhotoAngle.TOP -> t("Bitki")
    PhotoAngle.SIDE -> t("Yakın çekim")
    PhotoAngle.BOTTOM -> t("Alt yüz")
} else when (this) {
    PhotoAngle.TOP -> t("Üstten")
    PhotoAngle.SIDE -> t("Yandan")
    PhotoAngle.BOTTOM -> t("Alttan")
}

private fun PhotoAngle.tips(plant: Boolean) = if (plant) when (this) {
    PhotoAngle.TOP -> listOf(
        t("Hastalıklı bitkinin tamamını ya da etkilenen dalı çekin; yaprak biçimi konukçuyu tanımaya yardım eder."),
        t("Gün ışığında, flaşsız çekin."),
    )
    PhotoAngle.SIDE -> listOf(
        t("Lekeye, püstüle ya da unlu örtüye yaklaşın; kadrajı belirti doldursun."),
        t("Netlik belirtinin üzerinde olsun."),
    )
    PhotoAngle.BOTTOM -> listOf(
        t("Yaprağı çevirip alt yüzü çekin: pasların çoğu alt yüzde görünür."),
    )
} else when (this) {
    PhotoAngle.TOP -> listOf(
        t("Şapkayı tam üstten, kadrajı dolduracak kadar yakından çekin."),
        t("Gün ışığında, flaşsız ve gölgesiz çekin."),
    )
    PhotoAngle.SIDE -> listOf(
        t("Sapın dibini toprağı hafifçe açarak gösterin: dipteki kese ya da yumru, ölümcül Amanita türlerini ayırt etmede çok önemlidir."),
        t("Sapta halka varsa görünsün."),
    )
    PhotoAngle.BOTTOM -> listOf(
        t("Mantarı çevirip lamelleri ya da gözenekleri yakından ve net çekin."),
        t("Lamellerin sapa nasıl bağlandığı görünsün."),
    )
}

private fun PhotoAngle.cardHint(plant: Boolean) = if (plant) when (this) {
    PhotoAngle.TOP -> t("Genel görünüm")
    PhotoAngle.SIDE -> t("Leke / püstül")
    PhotoAngle.BOTTOM -> t("İsteğe bağlı")
} else when (this) {
    PhotoAngle.TOP -> t("Şapka üstü")
    PhotoAngle.SIDE -> t("Şapka ve sap")
    PhotoAngle.BOTTOM -> t("Lameller / gözenekler")
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun HomeScreen(
    photos: Map<PhotoAngle, Uri>,
    photoIssues: Map<PhotoAngle, String> = emptyMap(),
    isDemo: Boolean,
    onPhotoSelected: (PhotoAngle, Uri) -> Unit,
    onPhotoRemoved: (PhotoAngle) -> Unit,
    onAnalyze: () -> Unit,
    historyCount: Int = 0,
    onOpenHistory: () -> Unit = {},
    onOpenTutorial: () -> Unit = {},
    onOpenQuiz: () -> Unit = {},
    plantMode: Boolean = false,
    plantReady: Boolean = true,
    onOpenExtras: () -> Unit = {},
    onExitPlant: () -> Unit = {},
) {
    val context = LocalContext.current
    // Konum izni ilk tanımada bir kez sorulur; verilmese de tanıma yapılır.
    val locationLauncher = rememberLauncherForActivityResult(
        ActivityResultContracts.RequestMultiplePermissions()
    ) { onAnalyze() }
    var showLocationInfo by remember { mutableStateOf(false) }
    if (showLocationInfo) {
        AlertDialog(
            onDismissRequest = { showLocationInfo = false; onAnalyze() },
            title = { Text(t("Konum izni")) },
            text = { Text(t("Konumunuz yalnızca iki şey için kullanılır: bulunduğunuz ülkenin acil durum ve zehir danışma numaralarını göstermek ve tanımlama geçmişinize yer adı eklemek. Konum cihazınızda kalır, hiçbir sunucuda saklanmaz. İzin vermeseniz de tanımlama yapılır.")) },
            confirmButton = {
                TextButton(onClick = {
                    showLocationInfo = false
                    locationLauncher.launch(arrayOf(Manifest.permission.ACCESS_FINE_LOCATION, Manifest.permission.ACCESS_COARSE_LOCATION))
                }) { Text(t("Devam")) }
            },
            dismissButton = { TextButton(onClick = { showLocationInfo = false; onAnalyze() }) { Text(t("Şimdi değil")) } },
        )
    }
    val analyzeWithLocation: () -> Unit = {
        val prefs = context.getSharedPreferences("ayarlar", android.content.Context.MODE_PRIVATE)
        if (!PlaceFinder.hasPermission(context) && !prefs.getBoolean("konum_soruldu", false)) {
            prefs.edit().putBoolean("konum_soruldu", true).apply()
            showLocationInfo = true   // önce konumun ne için kullanıldığı açıklanır, sonra sistem izni sorulur
        } else {
            onAnalyze()
        }
    }
    // Kamera açıkken uygulama arka planda kapanabilir; bu yüzden saklanabilir durum.
    var pendingAngle by rememberSaveable { mutableStateOf<PhotoAngle?>(null) }
    var pendingCameraUri by rememberSaveable { mutableStateOf<Uri?>(null) }
    var sheetFor by remember { mutableStateOf<PhotoAngle?>(null) }
    var showTips by remember { mutableStateOf(false) }
    var showAbout by remember { mutableStateOf(false) }

    val galleryLauncher = rememberLauncherForActivityResult(
        ActivityResultContracts.PickVisualMedia()
    ) { uri ->
        val angle = pendingAngle
        if (uri != null && angle != null) onPhotoSelected(angle, uri)
    }
    val cameraLauncher = rememberLauncherForActivityResult(
        ActivityResultContracts.TakePicture()
    ) { success ->
        val angle = pendingAngle
        val uri = pendingCameraUri
        if (success && angle != null && uri != null) onPhotoSelected(angle, uri)
    }

    // Bitki modunda alt yüz isteğe bağlı: Bitki ve Yakın çekim yeterli
    val required = if (plantMode) listOf(PhotoAngle.TOP, PhotoAngle.SIDE) else PhotoAngle.entries
    val readyCount = required.count { it in photos }
    val allReady = readyCount == required.size && (!plantMode || plantReady)

    Box(Modifier.fillMaxSize()) {
        // Orman arka planı + okunabilirlik için açık renk perde
        Image(
            painter = painterResource(R.drawable.bg_forest),
            contentDescription = null,
            contentScale = ContentScale.Crop,
            modifier = Modifier.fillMaxSize(),
        )
        Box(
            Modifier
                .fillMaxSize()
                .background(
                    Brush.verticalGradient(
                        0f to Color(0xF2FBF8F2),
                        0.55f to Color(0xCCFBF8F2),
                        1f to Color(0x66FBF8F2),
                    )
                )
        )

        Column(
            modifier = Modifier
                .fillMaxSize()
                .statusBarsPadding()
                .navigationBarsPadding()
                .verticalScroll(rememberScrollState())
                .padding(horizontal = 16.dp, vertical = 12.dp),
            horizontalAlignment = Alignment.CenterHorizontally,
        ) {
            if (plantMode) {
                Row(Modifier.fillMaxWidth(), verticalAlignment = Alignment.CenterVertically) {
                    IconButton(onClick = onExitPlant) { Icon(Icons.AutoMirrored.Filled.ArrowBack, t("Geri"), tint = DeepGreen) }
                    Text(t("Bitki Patojeni Mantarlar"), fontSize = 21.sp, fontWeight = FontWeight.ExtraBold, color = DeepGreen,
                        maxLines = 1, softWrap = false, modifier = Modifier.weight(1f))
                }
            } else Box(Modifier.fillMaxWidth()) {
                Row(Modifier.align(Alignment.TopEnd), verticalAlignment = Alignment.CenterVertically) {
                    Box(
                        Modifier.size(46.dp).clip(CircleShape).clickable(onClickLabel = t("Ekstralar"), onClick = onOpenExtras),
                        contentAlignment = Alignment.Center,
                    ) { Icon(Icons.Outlined.GridView, t("Ekstralar"), tint = DeepGreen, modifier = Modifier.size(28.dp)) }
                    SettingsButton(DeepGreen)
                }
                Header()
            }
            Spacer(Modifier.height(14.dp))
            Surface(
                shape = RoundedCornerShape(18.dp), color = Glass,
                border = BorderStroke(1.dp, Color.White.copy(alpha = 0.8f)),
                onClick = { if (!plantMode) showTips = true },
                modifier = Modifier.fillMaxWidth(),
            ) {
                Column(Modifier.padding(horizontal = 16.dp, vertical = 12.dp)) {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Icon(Icons.Outlined.Info, t("İpuçları"), tint = DeepGreen.copy(alpha = 0.7f), modifier = Modifier.size(18.dp))
                        Spacer(Modifier.width(6.dp))
                        // Tek satır: sığmazsa yazı küçülür (uzun dillerde kesilmez)
                        var tipFont by remember(com.burakbaybas.mantartanima.data.I18n.lang) { mutableStateOf(13.sp) }
                        Text(
                            if (plantMode) t("Lekeli bitkiyi ve hastalık belirtisini fotoğraflayın") else t("Doğru teşhis için mantarı 3 farklı açıdan fotoğraflayın"),
                            fontSize = tipFont, color = Color(0xFF33373D), maxLines = 1, softWrap = false,
                            modifier = Modifier.weight(1f),
                            onTextLayout = { r -> if (r.hasVisualOverflow && tipFont.value > 8f) tipFont = (tipFont.value - 0.5f).sp },
                        )
                    }
                }
            }
            Spacer(Modifier.height(14.dp))

            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                PhotoAngle.entries.forEach { angle ->
                    AngleCard(
                        angle = angle,
                        plant = plantMode,
                        uri = photos[angle],
                        onPick = { sheetFor = angle },
                        onRemove = { onPhotoRemoved(angle) },
                        modifier = Modifier.weight(1f),
                    )
                }
            }
            // Kalite uyarıları: fotoğraf seçilir seçilmez, tanımadan önce
            PhotoAngle.entries.filter { photoIssues[it] != null && photos[it] != null }.forEach { angle ->
                Spacer(Modifier.height(6.dp))
                Text(
                    "⚠ " + angle.title + ": " + photoIssues[angle] + " " + t("Yeniden çekmeniz önerilir."),
                    fontSize = 13.sp, lineHeight = 17.sp, color = Color(0xFF8A5A00),
                    modifier = Modifier
                        .fillMaxWidth()
                        .background(Color(0xFFFFF4E0), RoundedCornerShape(10.dp))
                        .padding(horizontal = 10.dp, vertical = 6.dp),
                )
            }
            Spacer(Modifier.height(16.dp))

            AnalyzeButton(
                enabled = allReady,
                label = if (allReady) t("Tanımla") else if (plantMode) t("Tanımla ({0}/2)", readyCount) else t("Tanımla ({0}/3)", photos.size),
                onClick = analyzeWithLocation,
            )
            if (plantMode && !plantReady) {
                Spacer(Modifier.height(8.dp))
                Text(
                    t("Bu bölümün tanıma modeli hazırlanıyor; güncellemeyle birlikte kullanılabilecek."),
                    fontSize = 13.sp, color = Color(0xFF8A5A00), textAlign = TextAlign.Center,
                    modifier = Modifier.fillMaxWidth().background(Color(0xFFFFF4E0), RoundedCornerShape(10.dp)).padding(10.dp),
                )
            }
            if (isDemo) {
                Spacer(Modifier.height(8.dp))
                Text(
                    t("Demo modu: tanıma modeli yüklenmedi."),
                    style = MaterialTheme.typography.labelMedium,
                    color = MaterialTheme.colorScheme.secondary,
                )
            }


            Spacer(Modifier.height(14.dp))
            Row(
                verticalAlignment = Alignment.CenterVertically,
                modifier = Modifier
                    .clip(RoundedCornerShape(6.dp))
                    .clickable { showAbout = true }
                    .padding(horizontal = 8.dp, vertical = 2.dp),
            ) {
                Text(t("Geliştirici: "), style = MaterialTheme.typography.labelMedium, color = DeepGreen.copy(alpha = 0.7f))
                Text(DEVELOPER_NAME, style = MaterialTheme.typography.titleSmall, fontWeight = FontWeight.Bold, color = DeepGreen)
            }
            Spacer(Modifier.height(8.dp))
        }
    }

    // Kamera / galeri seçimi
    sheetFor?.let { angle ->
        ModalBottomSheet(onDismissRequest = { sheetFor = null }) {
            Text(
                if (plantMode) angle.cardTitle(true) else t("{0} görünüm fotoğrafı", angle.cardTitle(false)),
                style = MaterialTheme.typography.titleMedium,
                fontWeight = FontWeight.SemiBold,
                modifier = Modifier.padding(horizontal = 24.dp, vertical = 4.dp),
            )
            Text(
                if (plantMode) angle.cardHint(true) else angle.hint,
                style = MaterialTheme.typography.bodySmall,
                modifier = Modifier.padding(horizontal = 24.dp),
            )
            // Çekim ipuçları: ayırt edici özellikler (ör. Amanita'da sap dibindeki kese) görünsün
            Column(
                Modifier.padding(horizontal = 24.dp, vertical = 6.dp).fillMaxWidth()
                    .background(Color(0xFFF1F7EC), RoundedCornerShape(10.dp)).padding(10.dp),
            ) {
                angle.tips(plantMode).forEach { tip ->
                    Row(Modifier.padding(vertical = 2.dp)) {
                        Text("•", style = MaterialTheme.typography.bodySmall, color = DeepGreen, fontWeight = FontWeight.Bold)
                        Spacer(Modifier.width(6.dp))
                        Text(tip, style = MaterialTheme.typography.bodySmall, color = Color(0xFF33373D))
                    }
                }
            }
            Spacer(Modifier.height(8.dp))
            ListItem(
                headlineContent = { Text(t("Kamera ile çek")) },
                leadingContent = { Icon(Icons.Filled.PhotoCamera, null, tint = DeepGreen) },
                colors = ListItemDefaults.colors(containerColor = Color.Transparent),
                modifier = Modifier.clickable {
                    sheetFor = null
                    val uri = createCameraUri(context)
                    pendingAngle = angle
                    pendingCameraUri = uri
                    cameraLauncher.launch(uri)
                },
            )
            ListItem(
                headlineContent = { Text(t("Galeriden seç")) },
                leadingContent = { Icon(Icons.Filled.PhotoLibrary, null, tint = DeepGreen) },
                colors = ListItemDefaults.colors(containerColor = Color.Transparent),
                modifier = Modifier.clickable {
                    sheetFor = null
                    pendingAngle = angle
                    galleryLauncher.launch(
                        PickVisualMediaRequest(ActivityResultContracts.PickVisualMedia.ImageOnly)
                    )
                },
            )
            Spacer(Modifier.height(24.dp))
        }
    }

    if (showAbout) {
        AboutDialog(onDismiss = { showAbout = false }, onOpenTutorial = { showAbout = false; onOpenTutorial() })
    }

    if (showTips) {
        PhotoGuideDialog(onDismiss = { showTips = false })
    }
}

@Composable
private fun Header() {
    Column(horizontalAlignment = Alignment.CenterHorizontally, modifier = Modifier.fillMaxWidth()) {
        Image(
            painter = painterResource(R.drawable.logo_mark),
            contentDescription = t("FungiLens logosu"),
            modifier = Modifier.size(110.dp),
        )
        Text(
            buildAnnotatedString {
                withStyle(SpanStyle(color = DeepGreen)) { append(t("Fungi")) }
                withStyle(SpanStyle(color = FreshGreen)) { append(t("Lens")) }
            },
            fontSize = 40.sp,
            fontWeight = FontWeight.ExtraBold,
            lineHeight = 44.sp,
            textAlign = TextAlign.Center,
        )
        Text(
            t("Yapay Zekâ Destekli Mantar Tanımlama Sistemi"),
            style = MaterialTheme.typography.titleSmall,
            fontWeight = FontWeight.SemiBold,
            color = DeepGreen,
            textAlign = TextAlign.Center,
        )
        Spacer(Modifier.height(6.dp))
        Box(
            Modifier
                .width(160.dp)
                .height(2.dp)
                .background(
                    Brush.horizontalGradient(
                        listOf(FreshGreen.copy(alpha = 0f), FreshGreen, FreshGreen.copy(alpha = 0f))
                    ),
                    RoundedCornerShape(1.dp),
                )
        )
        Spacer(Modifier.height(6.dp))
        Text(
            t("Doğayı Keşfet, Mantarları Tanı."),
            style = MaterialTheme.typography.bodyMedium,
            fontStyle = FontStyle.Italic,
            color = MaterialTheme.colorScheme.secondary,
            textAlign = TextAlign.Center,
        )
    }
}

@Composable
private fun AngleCard(
    angle: PhotoAngle,
    plant: Boolean,
    uri: Uri?,
    onPick: () -> Unit,
    onRemove: () -> Unit,
    modifier: Modifier = Modifier,
) {
    val shape = RoundedCornerShape(20.dp)
    Column(
        modifier
            .shadow(6.dp, shape, ambientColor = DeepGreen.copy(alpha = 0.25f), spotColor = DeepGreen.copy(alpha = 0.25f))
            .clip(shape)
            .background(Glass)
            .border(1.dp, Color.White.copy(alpha = 0.8f), shape)
            .clickable(onClick = onPick)
            .padding(6.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
    ) {
        Box(
            Modifier
                .fillMaxWidth()
                .aspectRatio(1f)
                .clip(RoundedCornerShape(15.dp)),
        ) {
            if (uri != null) {
                AsyncImage(
                    model = uri,
                    contentDescription = angle.title,
                    contentScale = ContentScale.Crop,
                    modifier = Modifier.fillMaxSize(),
                )
                Icon(
                    Icons.Filled.CheckCircle,
                    contentDescription = t("Eklendi"),
                    tint = Color.White,
                    modifier = Modifier
                        .align(Alignment.TopStart)
                        .padding(5.dp)
                        .size(22.dp)
                        .background(FreshGreen, CircleShape),
                )
                Box(
                    Modifier
                        .align(Alignment.TopEnd)
                        .padding(4.dp)
                        .size(26.dp)
                        .background(Color.Black.copy(alpha = 0.45f), CircleShape)
                        .clickable(onClick = onRemove),
                    contentAlignment = Alignment.Center,
                ) {
                    Icon(Icons.Filled.Close, t("Kaldır"), tint = Color.White, modifier = Modifier.size(16.dp))
                }
            } else {
                Image(
                    painter = painterResource(angle.exampleRes(plant)),
                    contentDescription = t("{0} çizimi", angle.title),
                    contentScale = ContentScale.Crop,
                    modifier = Modifier.fillMaxSize(),
                )
            }
        }
        Spacer(Modifier.height(8.dp))
        Text(
            angle.cardTitle(plant),
            style = MaterialTheme.typography.titleSmall,
            fontWeight = FontWeight.Bold,
            color = DeepGreen,
        )
        Text(
            angle.cardHint(plant),
            style = MaterialTheme.typography.labelSmall,
            color = DeepGreen.copy(alpha = 0.75f),
            textAlign = TextAlign.Center,
            maxLines = 2,
            minLines = 2,
        )
        Spacer(Modifier.height(6.dp))
        // Kesik çizgili yükleme alanı
        Column(
            Modifier
                .fillMaxWidth()
                .drawBehind {
                    drawRoundRect(
                        color = DeepGreen.copy(alpha = 0.35f),
                        style = Stroke(width = 1.5.dp.toPx(), pathEffect = PathEffect.dashPathEffect(floatArrayOf(14f, 10f))),
                        cornerRadius = CornerRadius(12.dp.toPx()),
                    )
                }
                .padding(vertical = 10.dp),
            horizontalAlignment = Alignment.CenterHorizontally,
        ) {
            Icon(Icons.Outlined.AddAPhoto, null, tint = DeepGreen, modifier = Modifier.size(24.dp))
            Spacer(Modifier.height(2.dp))
            Text(
                if (uri == null) t("Fotoğraf Yükle") else t("Değiştir"),
                fontSize = 11.sp,
                fontWeight = FontWeight.SemiBold,
                color = DeepGreen,
            )
        }
    }
}

@Composable
private fun AnalyzeButton(enabled: Boolean, label: String, onClick: () -> Unit) {
    val shape = RoundedCornerShape(50)
    val brush = if (enabled) {
        Brush.verticalGradient(listOf(Color(0xFF2E7D3A), DeepGreen))
    } else {
        Brush.verticalGradient(listOf(Color(0xFF9DB39F), Color(0xFF86A08A)))
    }
    // Gerçek düğme hissi: basılıyken küçülür ve gölgesi iner, bırakınca yaylanarak geri gelir
    val interaction = remember { androidx.compose.foundation.interaction.MutableInteractionSource() }
    val held by interaction.collectIsPressedAsState()
    // Kısa dokunuşta da basılma görünsün: tıklanınca düğme ~0,2 sn basılı kalır, sonra ekran geçer
    var clicked by remember { mutableStateOf(false) }
    val pressed = held || clicked
    val scope = androidx.compose.runtime.rememberCoroutineScope()
    val scale by androidx.compose.animation.core.animateFloatAsState(
        if (pressed && enabled) 0.93f else 1f,
        androidx.compose.animation.core.spring(dampingRatio = 0.45f, stiffness = 900f), label = "dugme",
    )
    val haptic = androidx.compose.ui.platform.LocalHapticFeedback.current
    Box(
        Modifier
            .fillMaxWidth(0.85f)
            .height(60.dp)
            .graphicsLayer { scaleX = scale; scaleY = scale }
            .shadow(if (enabled) (if (pressed) 3.dp else 10.dp) else 0.dp, shape, spotColor = DeepGreen)
            .clip(shape)
            .background(brush)
            .then(if (pressed && enabled) Modifier.background(Color.Black.copy(alpha = 0.12f)) else Modifier)
            .border(2.dp, Color.White.copy(alpha = 0.35f), shape)
            .clickable(interactionSource = interaction, indication = androidx.compose.material3.ripple(color = Color.White), enabled = enabled && !clicked) {
                haptic.performHapticFeedback(androidx.compose.ui.hapticfeedback.HapticFeedbackType.LongPress)
                clicked = true
                scope.launch {
                    kotlinx.coroutines.delay(220)
                    clicked = false
                    onClick()
                }
            },
        contentAlignment = Alignment.Center,
    ) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            Icon(Icons.Filled.AutoAwesome, null, tint = Color.White, modifier = Modifier.size(24.dp))
            Spacer(Modifier.width(10.dp))
            Text(label, color = Color.White, fontSize = 22.sp, fontWeight = FontWeight.Bold)
        }
    }
}

private fun createCameraUri(context: Context): Uri {
    val dir = File(context.cacheDir, "images").apply { mkdirs() }
    val file = File(dir, "photo_${System.currentTimeMillis()}.jpg")
    return FileProvider.getUriForFile(context, "${context.packageName}.fileprovider", file)
}


@Composable
private fun Pill(icon: androidx.compose.ui.graphics.vector.ImageVector, label: String, onClick: () -> Unit) {
    Surface(
        shape = RoundedCornerShape(50),
        color = PillGlass,
        border = BorderStroke(1.dp, Color.White.copy(alpha = 0.7f)),
        onClick = onClick,
    ) {
        Row(Modifier.padding(horizontal = 14.dp, vertical = 5.dp), verticalAlignment = Alignment.CenterVertically) {
            Icon(icon, null, tint = DeepGreen, modifier = Modifier.size(20.dp))
            Spacer(Modifier.width(6.dp))
            Text(label, color = DeepGreen, fontWeight = FontWeight.SemiBold, fontSize = 14.sp)
        }
    }
}


