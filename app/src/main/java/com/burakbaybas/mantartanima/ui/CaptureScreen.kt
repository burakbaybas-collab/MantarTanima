package com.burakbaybas.mantartanima.ui

import android.Manifest
import android.content.Context
import android.content.pm.PackageManager
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.graphics.Matrix
import android.media.ExifInterface
import android.net.Uri
import android.widget.Toast
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.PickVisualMediaRequest
import androidx.activity.result.contract.ActivityResultContracts
import androidx.camera.core.ImageCapture
import androidx.camera.core.ImageCaptureException
import androidx.camera.core.ImageProxy
import androidx.camera.view.CameraController
import androidx.camera.view.LifecycleCameraController
import androidx.camera.view.PreviewView
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.gestures.detectTransformGestures
import androidx.compose.foundation.gestures.detectVerticalDragGestures
import androidx.compose.foundation.gestures.detectTapGestures
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.offset
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Check
import androidx.compose.material.icons.filled.Close
import androidx.compose.material.icons.filled.FlashOff
import androidx.compose.material.icons.filled.FlashOn
import androidx.compose.material.icons.outlined.PhotoLibrary
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableFloatStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.ImageBitmap
import androidx.compose.ui.graphics.Path
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.graphics.drawscope.DrawScope
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.IntOffset
import androidx.compose.ui.unit.IntSize
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.viewinterop.AndroidView
import androidx.compose.ui.window.Dialog
import androidx.compose.ui.window.DialogProperties
import androidx.core.content.ContextCompat
import androidx.lifecycle.compose.LocalLifecycleOwner
import coil.compose.AsyncImage
import com.burakbaybas.mantartanima.PhotoAngle
import com.burakbaybas.mantartanima.data.t
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import java.io.File
import kotlin.math.max
import kotlin.math.min

private val Leaf = Color(0xFF4E9A2F)
private val LeafDark = Color(0xFF17502A)

/**
 * Uygulama içi kamera (CameraX): canlı görüntü, açıya göre çizgi siluet, üç açı adımı, galeri,
 * deklanşör. Üç açı da tamamlanınca ana sayfaya kendiliğinden dönülür; tanımlama orada başlatılır.
 * Tam ekran pencere olarak açılır; geri tuşu kapatır.
 */
@Composable
fun CaptureDialog(
    photos: Map<PhotoAngle, Uri>,
    startAngle: PhotoAngle,
    onPhoto: (PhotoAngle, Uri) -> Unit,
    onRemove: (PhotoAngle) -> Unit,
    onClose: () -> Unit,
) {
    Dialog(
        onDismissRequest = onClose,
        properties = DialogProperties(usePlatformDefaultWidth = false, decorFitsSystemWindows = false),
    ) {
        CaptureScreen(photos, startAngle, onPhoto, onRemove, onClose)
    }
}

@Composable
private fun CaptureScreen(
    photos: Map<PhotoAngle, Uri>,
    startAngle: PhotoAngle,
    onPhoto: (PhotoAngle, Uri) -> Unit,
    onRemove: (PhotoAngle) -> Unit,
    onClose: () -> Unit,
) {
    val context = LocalContext.current
    val scope = rememberCoroutineScope()
    var angle by remember { mutableStateOf(startAngle) }
    var granted by remember {
        mutableStateOf(ContextCompat.checkSelfPermission(context, Manifest.permission.CAMERA) == PackageManager.PERMISSION_GRANTED)
    }
    var asked by remember { mutableStateOf(false) }
    val permLauncher = rememberLauncherForActivityResult(ActivityResultContracts.RequestPermission()) {
        granted = it; asked = true
    }
    LaunchedEffect(Unit) { if (!granted) permLauncher.launch(Manifest.permission.CAMERA) }

    var cropSource by remember { mutableStateOf<Uri?>(null) }
    // Telefonun kendi Galeri uygulaması (ACTION_PICK): Android'in fotoğraf seçicisi bazı telefonlarda
    // galerideki fotoğrafların çoğunu göstermiyor (bulut küçük resimleri gri kalıyor).
    val pickLauncher = rememberLauncherForActivityResult(ActivityResultContracts.StartActivityForResult()) { res ->
        res.data?.data?.let { cropSource = it }
    }
    // Galeri uygulaması yoksa yedek: Android fotoğraf seçicisi
    val galleryLauncher = rememberLauncherForActivityResult(ActivityResultContracts.PickVisualMedia()) { uri ->
        if (uri != null) cropSource = uri
    }
    val openGallery: () -> Unit = {
        val pick = android.content.Intent(android.content.Intent.ACTION_PICK, android.provider.MediaStore.Images.Media.EXTERNAL_CONTENT_URI)
            .setType("image/*")
        if (pick.resolveActivity(context.packageManager) != null) runCatching { pickLauncher.launch(pick) }.onFailure {
            galleryLauncher.launch(PickVisualMediaRequest(ActivityResultContracts.PickVisualMedia.ImageOnly))
        } else galleryLauncher.launch(PickVisualMediaRequest(ActivityResultContracts.PickVisualMedia.ImageOnly))
    }

    // Çekimden sonra: üç açı tamamsa ana sayfaya dön, değilse eksik kalan sıradaki açıya geç
    fun advance(after: PhotoAngle) {
        val order = PhotoAngle.entries
        if (order.all { it == after || it in photos }) { onClose(); return }
        val next = (order.drop(order.indexOf(after) + 1) + order).firstOrNull { it != after && it !in photos }
        if (next != null) angle = next
    }

    val lifecycleOwner = LocalLifecycleOwner.current
    val controller = remember {
        LifecycleCameraController(context).apply {
            setEnabledUseCases(CameraController.IMAGE_CAPTURE)
            imageCaptureMode = ImageCapture.CAPTURE_MODE_MINIMIZE_LATENCY
        }
    }
    DisposableEffect(granted) {
        if (granted) controller.bindToLifecycle(lifecycleOwner)
        onDispose { controller.unbind() }
    }
    var flashOn by remember { mutableStateOf(false) }
    var zoom by remember { mutableFloatStateOf(0f) }
    var busy by remember { mutableStateOf(false) }
    var blink by remember { mutableStateOf(false) }

    Column(Modifier.fillMaxSize().background(Color.Black)) {
        Box(Modifier.weight(1f).fillMaxWidth()) {
            if (granted) {
                AndroidView(
                    factory = { ctx ->
                        PreviewView(ctx).apply {
                            scaleType = PreviewView.ScaleType.FILL_CENTER
                            this.controller = controller
                        }
                    },
                    modifier = Modifier.fillMaxSize(),
                )
            } else {
                Column(
                    Modifier.align(Alignment.Center).padding(32.dp),
                    horizontalAlignment = Alignment.CenterHorizontally,
                ) {
                    Text(t("Kamera izni gerekli"), color = Color.White, fontWeight = FontWeight.Bold, fontSize = 18.sp)
                    Spacer(Modifier.height(8.dp))
                    Text(
                        t("Mantarı uygulama içinde çekmek için kamera iznine izin verin. Galeriden de seçebilirsiniz."),
                        color = Color(0xFFD3D1C7), fontSize = 14.sp, textAlign = TextAlign.Center,
                    )
                    if (asked) {
                        Spacer(Modifier.height(16.dp))
                        Text(
                            t("İzin ver"), color = Color.White, fontWeight = FontWeight.Bold,
                            modifier = Modifier.clip(RoundedCornerShape(20.dp)).background(Leaf)
                                .clickable { permLauncher.launch(Manifest.permission.CAMERA) }
                                .padding(horizontal = 20.dp, vertical = 10.dp),
                        )
                    }
                }
            }

            // Çerçeve ve açı silueti
            if (granted) {
                Box(Modifier.align(Alignment.Center).fillMaxWidth(0.72f).aspectRatio(1f)) {
                    Canvas(Modifier.fillMaxSize()) { drawCorners() }
                    Canvas(Modifier.fillMaxSize(0.62f).align(Alignment.Center).offset(y = (-10).dp)) { drawSilhouette(angle) }
                    Text(
                        angle.title, color = Color.White, fontSize = 16.sp,
                        modifier = Modifier.align(Alignment.BottomCenter).padding(bottom = 14.dp),
                    )
                }
                ZoomBar(
                    value = zoom,
                    onChange = { zoom = it; controller.setLinearZoom(it) },
                    modifier = Modifier.align(Alignment.CenterEnd).padding(end = 14.dp),
                )
            }
            if (blink) Box(Modifier.fillMaxSize().background(Color.White.copy(alpha = 0.6f)))

            // Üst şerit
            Row(
                Modifier.fillMaxWidth().statusBarsPadding().padding(horizontal = 8.dp, vertical = 6.dp),
                verticalAlignment = Alignment.CenterVertically,
            ) {
                IconButton(onClick = onClose) { Icon(Icons.Filled.Close, t("Kapat"), tint = Color.White) }
                Spacer(Modifier.weight(1f))
                Text(
                    "${angle.title} · ${PhotoAngle.entries.indexOf(angle) + 1}/3",
                    color = Color.White, fontSize = 13.sp,
                    modifier = Modifier.clip(RoundedCornerShape(14.dp)).background(Color.Black.copy(alpha = 0.45f))
                        .padding(horizontal = 12.dp, vertical = 5.dp),
                )
                Spacer(Modifier.weight(1f))
                IconButton(onClick = {
                    flashOn = !flashOn
                    controller.imageCaptureFlashMode = if (flashOn) ImageCapture.FLASH_MODE_ON else ImageCapture.FLASH_MODE_OFF
                }) {
                    Icon(if (flashOn) Icons.Filled.FlashOn else Icons.Filled.FlashOff, t("Flaş"), tint = Color.White)
                }
            }

            // İpucu ve üç açı adımı
            Column(
                Modifier.align(Alignment.BottomCenter).fillMaxWidth()
                    .background(Color.Black.copy(alpha = 0.35f)).padding(vertical = 10.dp),
                horizontalAlignment = Alignment.CenterHorizontally,
            ) {
                Text(t("Üç açıdan çekmek doğruluğu artırır"), color = Color(0xFFF1EFE8), fontSize = 12.sp)
                Spacer(Modifier.height(8.dp))
                Row(horizontalArrangement = Arrangement.spacedBy(10.dp)) {
                    PhotoAngle.entries.forEach { a ->
                        StepChip(a, photos[a], selected = a == angle, onClick = { angle = a }, onRemove = { onRemove(a); angle = a })
                    }
                }
            }
        }

        // Alt şerit: Galeri · deklanşör
        Row(
            Modifier.fillMaxWidth().background(Color.White).navigationBarsPadding()
                .padding(horizontal = 20.dp, vertical = 14.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            Column(
                Modifier.weight(1f).clip(RoundedCornerShape(10.dp)).clickable(onClick = openGallery).padding(6.dp),
                horizontalAlignment = Alignment.CenterHorizontally,
            ) {
                Icon(Icons.Outlined.PhotoLibrary, null, tint = LeafDark, modifier = Modifier.size(26.dp))
                Text(t("Galeri"), fontSize = 12.sp, color = LeafDark)
            }
            Box(
                Modifier.size(74.dp).border(4.dp, LeafDark, CircleShape).padding(7.dp).clip(CircleShape)
                    .background(if (granted && !busy) Leaf else Color(0xFFB4B2A9))
                    .clickable(enabled = granted && !busy) {
                        busy = true
                        val target = angle
                        scope.launch { blink = true; kotlinx.coroutines.delay(120); blink = false }
                        controller.takePicture(ContextCompat.getMainExecutor(context), object : ImageCapture.OnImageCapturedCallback() {
                            override fun onCaptureSuccess(image: ImageProxy) {
                                scope.launch {
                                    val uri = withContext(Dispatchers.IO) { saveCaptured(context, image) }
                                    busy = false
                                    if (uri != null) { onPhoto(target, uri); advance(target) }
                                }
                            }
                            override fun onError(exc: ImageCaptureException) {
                                busy = false
                                Toast.makeText(context, t("Fotoğraf çekilemedi. Tekrar deneyin."), Toast.LENGTH_SHORT).show()
                            }
                        })
                    },
            )
            Spacer(Modifier.weight(1f))
        }
    }

    cropSource?.let { src ->
        CropDialog(
            source = src,
            onCancel = { cropSource = null },
            onDone = { uri ->
                cropSource = null
                val target = angle
                onPhoto(target, uri)
                advance(target)
            },
        )
    }
}

@Composable
private fun StepChip(a: PhotoAngle, uri: Uri?, selected: Boolean, onClick: () -> Unit, onRemove: () -> Unit) {
    val shape = RoundedCornerShape(8.dp)
    Box(Modifier.size(58.dp)) {
        Box(
            Modifier.fillMaxSize().clip(shape)
                .border(if (selected) 2.dp else 1.dp, if (selected) Color(0xFF97C459) else Color(0xFF888780), shape)
                .clickable(onClick = onClick),
            contentAlignment = Alignment.Center,
        ) {
            if (uri != null) {
                AsyncImage(model = uri, contentDescription = a.title, contentScale = ContentScale.Crop, modifier = Modifier.fillMaxSize())
            } else {
                Text(a.title, color = if (selected) Color(0xFFC0DD97) else Color(0xFFB4B2A9), fontSize = 11.sp)
            }
        }
        if (uri != null) {
            Box(
                Modifier.align(Alignment.TopEnd).offset(x = 6.dp, y = (-6).dp).size(20.dp).clip(CircleShape)
                    .background(Color(0xFFE24B4A)).clickable(onClick = onRemove),
                contentAlignment = Alignment.Center,
            ) { Icon(Icons.Filled.Close, t("Kaldır"), tint = Color.White, modifier = Modifier.size(13.dp)) }
        }
    }
}

/** Dikey yakınlaştırma çubuğu (0 = geniş, 1 = en yakın); iki parmakla yakınlaştırma da çalışır. */
@Composable
private fun ZoomBar(value: Float, onChange: (Float) -> Unit, modifier: Modifier = Modifier) {
    val h = 150.dp
    Box(
        modifier.width(30.dp).height(h)
            .pointerInput(Unit) {
                detectTapGestures { o -> onChange((1f - o.y / size.height).coerceIn(0f, 1f)) }
            }
            .pointerInput(Unit) {
                detectVerticalDragGestures { change, _ -> onChange((1f - change.position.y / size.height).coerceIn(0f, 1f)) }
            },
    ) {
        Canvas(Modifier.fillMaxSize()) {
            val x = size.width / 2
            drawLine(Color.White.copy(alpha = 0.6f), Offset(x, 0f), Offset(x, size.height), 2.dp.toPx())
            drawCircle(Color.White, 8.dp.toPx(), Offset(x, size.height * (1f - value)))
        }
        Text("+", color = Color.White, fontSize = 14.sp, modifier = Modifier.align(Alignment.TopCenter).offset(y = (-20).dp))
    }
}

private fun DrawScope.drawCorners() {
    val w = size.width; val hh = size.height; val l = w * 0.2f; val sw = 3.dp.toPx(); val c = Color.White
    val s = Stroke(sw, cap = StrokeCap.Round)
    fun corner(p: Path) = drawPath(p, c, style = s)
    corner(Path().apply { moveTo(0f, l); lineTo(0f, 0f); lineTo(l, 0f) })
    corner(Path().apply { moveTo(w - l, 0f); lineTo(w, 0f); lineTo(w, l) })
    corner(Path().apply { moveTo(0f, hh - l); lineTo(0f, hh); lineTo(l, hh) })
    corner(Path().apply { moveTo(w - l, hh); lineTo(w, hh); lineTo(w, hh - l) })
}

/** Açıya göre beyaz çizgi siluet: üstten şapka yüzeyi, yandan şapka ile sap, alttan lameller. */
private fun DrawScope.drawSilhouette(angle: PhotoAngle) {
    val w = size.width; val h = size.height; val c = Color.White
    val s = Stroke(2.5.dp.toPx(), cap = StrokeCap.Round)
    when (angle) {
        PhotoAngle.TOP -> {
            drawOval(c, Offset(w * 0.08f, h * 0.12f), Size(w * 0.84f, h * 0.72f), style = s)
            listOf(Triple(0.34f, 0.34f, 0.08f), Triple(0.64f, 0.30f, 0.07f), Triple(0.50f, 0.58f, 0.09f), Triple(0.26f, 0.58f, 0.06f), Triple(0.74f, 0.56f, 0.06f))
                .forEach { (x, y, r) -> drawCircle(c, w * r, Offset(w * x, h * y), style = s) }
        }
        PhotoAngle.SIDE -> {
            val cap = Path().apply {
                moveTo(w * 0.06f, h * 0.46f)
                cubicTo(w * 0.10f, h * 0.02f, w * 0.90f, h * 0.02f, w * 0.94f, h * 0.46f)
                cubicTo(w * 0.70f, h * 0.40f, w * 0.30f, h * 0.40f, w * 0.06f, h * 0.46f)
            }
            drawPath(cap, c, style = s)
            for (i in 1..7) {
                val x = w * (0.14f + i * 0.09f)
                drawLine(c, Offset(x, h * 0.42f), Offset(w * 0.5f + (x - w * 0.5f) * 0.35f, h * 0.48f), 1.5.dp.toPx())
            }
            val stem = Path().apply {
                moveTo(w * 0.42f, h * 0.46f)
                cubicTo(w * 0.40f, h * 0.70f, w * 0.38f, h * 0.86f, w * 0.40f, h * 0.96f)
                lineTo(w * 0.60f, h * 0.96f)
                cubicTo(w * 0.62f, h * 0.86f, w * 0.60f, h * 0.70f, w * 0.58f, h * 0.46f)
            }
            drawPath(stem, c, style = s)
        }
        PhotoAngle.BOTTOM -> {
            val center = Offset(w / 2, h / 2)
            val r = min(w, h) * 0.46f
            drawCircle(c, r, center, style = s)
            drawCircle(c, r * 0.18f, center, style = s)
            for (i in 0 until 28) {
                val a = Math.toRadians(i * 360.0 / 28)
                val inner = r * (if (i % 2 == 0) 0.20f else 0.55f)
                drawLine(
                    c,
                    Offset(center.x + (inner * kotlin.math.cos(a)).toFloat(), center.y + (inner * kotlin.math.sin(a)).toFloat()),
                    Offset(center.x + (r * 0.96f * kotlin.math.cos(a)).toFloat(), center.y + (r * 0.96f * kotlin.math.sin(a)).toFloat()),
                    1.5.dp.toPx(),
                )
            }
        }
    }
}

/**
 * Çekilen kareyi dik konuma çevirir; tam çözünürlüklü kopyasını telefon galerisine (Resimler/FungiLens)
 * kaydeder, tanıma için en uzun kenarı 1600 px olan kopyasını uygulama önbelleğine yazar.
 */
private fun saveCaptured(context: Context, image: ImageProxy): Uri? = try {
    val rot = image.imageInfo.rotationDegrees
    var bmp = image.toBitmap()
    image.close()
    if (rot != 0) bmp = Bitmap.createBitmap(bmp, 0, 0, bmp.width, bmp.height, Matrix().apply { postRotate(rot.toFloat()) }, true)
    saveToGallery(context, bmp)
    writeJpeg(context, downscale(bmp, 1600), "kamera")
} catch (e: Exception) {
    runCatching { image.close() }
    null
}

/** Android 10 ve üstünde izin gerekmeden galeriye yazar; eski sürümlerde (izin gerektirdiği için) atlanır. */
private fun saveToGallery(context: Context, b: Bitmap) {
    if (android.os.Build.VERSION.SDK_INT < android.os.Build.VERSION_CODES.Q) return
    runCatching {
        val r = context.contentResolver
        val name = "FungiLens_" + java.text.SimpleDateFormat("yyyyMMdd_HHmmss", java.util.Locale.US).format(java.util.Date()) + ".jpg"
        val v = android.content.ContentValues().apply {
            put(android.provider.MediaStore.Images.Media.DISPLAY_NAME, name)
            put(android.provider.MediaStore.Images.Media.MIME_TYPE, "image/jpeg")
            put(android.provider.MediaStore.Images.Media.RELATIVE_PATH, android.os.Environment.DIRECTORY_PICTURES + "/FungiLens")
            put(android.provider.MediaStore.Images.Media.IS_PENDING, 1)
        }
        val uri = r.insert(android.provider.MediaStore.Images.Media.EXTERNAL_CONTENT_URI, v) ?: return
        r.openOutputStream(uri)?.use { b.compress(Bitmap.CompressFormat.JPEG, 95, it) }
        v.clear(); v.put(android.provider.MediaStore.Images.Media.IS_PENDING, 0)
        r.update(uri, v, null, null)
    }
}

private fun downscale(b: Bitmap, maxSide: Int): Bitmap {
    val m = max(b.width, b.height)
    if (m <= maxSide) return b
    val f = maxSide.toFloat() / m
    return Bitmap.createScaledBitmap(b, (b.width * f).toInt(), (b.height * f).toInt(), true)
}

private fun writeJpeg(context: Context, b: Bitmap, prefix: String): Uri {
    val dir = File(context.cacheDir, "images").apply { mkdirs() }
    val f = File(dir, "${prefix}_${System.currentTimeMillis()}.jpg")
    f.outputStream().use { b.compress(Bitmap.CompressFormat.JPEG, 92, it) }
    return Uri.fromFile(f)
}

/** Galeriden seçilen fotoğrafı EXIF yönüne göre dik okur (en uzun kenar ~2048 px). */
private fun loadUpright(context: Context, uri: Uri): Bitmap? = runCatching {
    val r = context.contentResolver
    val bounds = BitmapFactory.Options().apply { inJustDecodeBounds = true }
    r.openInputStream(uri)?.use { BitmapFactory.decodeStream(it, null, bounds) }
    var sample = 1
    while (max(bounds.outWidth, bounds.outHeight) / sample > 2048) sample *= 2
    val bmp = r.openInputStream(uri)?.use { BitmapFactory.decodeStream(it, null, BitmapFactory.Options().apply { inSampleSize = sample }) }
        ?: return null
    val deg = r.openInputStream(uri)?.use {
        when (ExifInterface(it).getAttributeInt(ExifInterface.TAG_ORIENTATION, ExifInterface.ORIENTATION_NORMAL)) {
            ExifInterface.ORIENTATION_ROTATE_90 -> 90f
            ExifInterface.ORIENTATION_ROTATE_180 -> 180f
            ExifInterface.ORIENTATION_ROTATE_270 -> 270f
            else -> 0f
        }
    } ?: 0f
    if (deg == 0f) bmp else Bitmap.createBitmap(bmp, 0, 0, bmp.width, bmp.height, Matrix().apply { postRotate(deg) }, true)
}.getOrNull()

/**
 * Galeriden seçilen fotoğraf için kare çerçeve: iki parmakla yakınlaştırılıp kaydırılır,
 * onaylanınca yalnızca çerçevenin içi (1024 px kare) kaydedilir.
 */
@Composable
private fun CropDialog(source: Uri, onCancel: () -> Unit, onDone: (Uri) -> Unit) {
    val context = LocalContext.current
    val scope = rememberCoroutineScope()
    var bmp by remember(source) { mutableStateOf<Bitmap?>(null) }
    LaunchedEffect(source) {
        bmp = withContext(Dispatchers.IO) { loadUpright(context, source) }
        if (bmp == null) {
            Toast.makeText(context, t("Fotoğraf çekilemedi. Tekrar deneyin."), Toast.LENGTH_SHORT).show()
            onCancel()
        }
    }
    var scale by remember(source) { mutableFloatStateOf(1f) }
    var off by remember(source) { mutableStateOf(Offset.Zero) }
    val frame = remember { floatArrayOf(1f) } // ekrandaki çerçeve kenarı (px), çizimde güncellenir
    fun clamp(o: Offset, sc: Float, b: Bitmap): Offset {
        val side = frame[0]
        val k = max(side / b.width, side / b.height) * sc
        val mx = (b.width * k - side) / 2; val my = (b.height * k - side) / 2
        return Offset(o.x.coerceIn(-mx, mx), o.y.coerceIn(-my, my))
    }

    Dialog(onDismissRequest = onCancel, properties = DialogProperties(usePlatformDefaultWidth = false, decorFitsSystemWindows = false)) {
        Column(Modifier.fillMaxSize().background(Color.Black)) {
            Row(Modifier.fillMaxWidth().statusBarsPadding().padding(8.dp)) {
                IconButton(onClick = onCancel) { Icon(Icons.Filled.Close, t("Vazgeç"), tint = Color.White) }
            }
            BoxWithConstraints(Modifier.weight(1f).fillMaxWidth(), contentAlignment = Alignment.Center) {
                val b = bmp ?: return@BoxWithConstraints
                val img: ImageBitmap = remember(b) { b.asImageBitmap() }
                Canvas(
                    Modifier.fillMaxSize().pointerInput(b) {
                        detectTransformGestures { _, pan, zoom, _ ->
                            scale = (scale * zoom).coerceIn(1f, 6f)
                            off = clamp(off + pan, scale, b)
                        }
                    },
                ) {
                    val side = size.width * 0.86f
                    frame[0] = side
                    val frameTopLeft = Offset((size.width - side) / 2, (size.height - side) / 2)
                    val base = max(side / b.width, side / b.height)
                    val k = base * scale
                    val dw = b.width * k; val dh = b.height * k
                    val left = size.width / 2 + off.x - dw / 2
                    val top = size.height / 2 + off.y - dh / 2
                    drawImage(img, dstOffset = IntOffset(left.toInt(), top.toInt()), dstSize = IntSize(dw.toInt(), dh.toInt()))
                    val dim = Color.Black.copy(alpha = 0.55f)
                    drawRect(dim, Offset.Zero, Size(size.width, frameTopLeft.y))
                    drawRect(dim, Offset(0f, frameTopLeft.y + side), Size(size.width, size.height - frameTopLeft.y - side))
                    drawRect(dim, Offset(0f, frameTopLeft.y), Size(frameTopLeft.x, side))
                    drawRect(dim, Offset(frameTopLeft.x + side, frameTopLeft.y), Size(frameTopLeft.x, side))
                    drawRect(Color.White, frameTopLeft, Size(side, side), style = Stroke(2.dp.toPx()))
                }
                Text(
                    t("Mantarı çerçevenin ortasına getirin. İki parmakla yakınlaştırın."),
                    color = Color.White, fontSize = 13.sp, textAlign = TextAlign.Center,
                    modifier = Modifier.align(Alignment.BottomCenter).padding(24.dp),
                )
            }
            Row(
                Modifier.fillMaxWidth().background(Color.White).navigationBarsPadding().padding(16.dp),
                horizontalArrangement = Arrangement.SpaceBetween,
                verticalAlignment = Alignment.CenterVertically,
            ) {
                Text(
                    t("Vazgeç"), color = LeafDark, fontWeight = FontWeight.Bold,
                    modifier = Modifier.clip(RoundedCornerShape(20.dp)).clickable(onClick = onCancel).padding(12.dp),
                )
                Box(
                    Modifier.size(64.dp).clip(CircleShape).background(Leaf).clickable(enabled = bmp != null) {
                        val b = bmp ?: return@clickable
                        val s = scale; val o = clamp(off, scale, b); val side = frame[0]
                        scope.launch {
                            val uri = withContext(Dispatchers.IO) { cropToFrame(context, b, s, o, side) }
                            onDone(uri)
                        }
                    },
                    contentAlignment = Alignment.Center,
                ) { Icon(Icons.Filled.Check, t("Onayla"), tint = Color.White, modifier = Modifier.size(32.dp)) }
                Spacer(Modifier.width(60.dp))
            }
        }
    }
}

/** Ekrandaki çerçevenin (kenarı [side] px, ekran ortasında) resimde karşılık geldiği kareyi keser. */
private fun cropToFrame(context: Context, b: Bitmap, scale: Float, off: Offset, side: Float): Uri {
    val base = max(side / b.width, side / b.height)
    val k = base * scale
    val cropSide = side / k
    val cx = b.width / 2f - off.x / k
    val cy = b.height / 2f - off.y / k
    val x0 = (cx - cropSide / 2).coerceIn(0f, b.width - cropSide)
    val y0 = (cy - cropSide / 2).coerceIn(0f, b.height - cropSide)
    val c = Bitmap.createBitmap(b, x0.toInt(), y0.toInt(), cropSide.toInt().coerceAtMost(b.width), cropSide.toInt().coerceAtMost(b.height))
    return writeJpeg(context, downscale(c, 1024), "galeri")
}
