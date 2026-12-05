package com.burakbaybas.mantartanima.ui

import android.content.Context
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.graphics.Matrix
import android.media.ExifInterface
import android.net.Uri
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.gestures.detectTransformGestures
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableFloatStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Rect
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.ClipOp
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.graphics.drawscope.clipRect
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.IntOffset
import androidx.compose.ui.unit.IntSize
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.window.Dialog
import androidx.compose.ui.window.DialogProperties
import com.burakbaybas.mantartanima.data.t
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import java.io.File
import kotlin.math.max
import kotlin.math.min
import kotlin.math.roundToInt

/**
 * Fotoğraf seçildikten / çekildikten sonra mantarın çevresini kare olarak kırpma ekranı.
 * İnce ve küçük mantarlarda modelin arka plan yerine mantarı görmesini sağlar.
 * "Kırpmadan kullan" fotoğrafı olduğu gibi bırakır.
 */
@Composable
fun CropDialog(uri: Uri, onDone: (Uri) -> Unit, onSkip: () -> Unit) {
    val context = LocalContext.current
    var bitmap by remember { mutableStateOf<Bitmap?>(null) }
    LaunchedEffect(uri) { bitmap = withContext(Dispatchers.IO) { loadUpright(context, uri) } }

    var zoom by remember { mutableFloatStateOf(1f) }
    var offset by remember { mutableStateOf(Offset.Zero) }
    var saving by remember { mutableStateOf(false) }
    var frame by remember { mutableStateOf(Rect.Zero) }
    var imgScale by remember { mutableFloatStateOf(1f) }

    Dialog(onDismissRequest = onSkip, properties = DialogProperties(usePlatformDefaultWidth = false)) {
        Column(Modifier.fillMaxSize().background(Color.Black).statusBarsPadding().navigationBarsPadding()) {
            Text(
                t("Mantarı kare içine alın"),
                color = Color.White, fontWeight = FontWeight.Bold, fontSize = 18.sp,
                modifier = Modifier.fillMaxWidth().padding(top = 16.dp, start = 16.dp, end = 16.dp),
                textAlign = TextAlign.Center,
            )
            Text(
                t("İki parmakla yakınlaştırın, sürükleyerek kaydırın."),
                color = Color(0xFFCCCCCC), fontSize = 14.sp,
                modifier = Modifier.fillMaxWidth().padding(horizontal = 16.dp, vertical = 4.dp),
                textAlign = TextAlign.Center,
            )
            BoxWithConstraints(Modifier.weight(1f).fillMaxWidth(), contentAlignment = Alignment.Center) {
                val bmp = bitmap
                if (bmp == null) {
                    CircularProgressIndicator(color = Color.White)
                } else {
                    val density = LocalDensity.current
                    val boxW = with(density) { maxWidth.toPx() }
                    val boxH = with(density) { maxHeight.toPx() }
                    val side = min(boxW, boxH) * 0.88f
                    val f = Rect(Offset((boxW - side) / 2, (boxH - side) / 2), Size(side, side))
                    frame = f
                    val base = side / min(bmp.width, bmp.height)  // kareyi tam kaplayan ölçek
                    fun clamp(o: Offset, z: Float): Offset {
                        val s = base * z
                        val mx = (bmp.width * s - side) / 2
                        val my = (bmp.height * s - side) / 2
                        return Offset(o.x.coerceIn(-mx, mx), o.y.coerceIn(-my, my))
                    }
                    val image = remember(bmp) { bmp.asImageBitmap() }
                    Canvas(
                        Modifier.fillMaxSize().pointerInput(bmp) {
                            detectTransformGestures { _, pan, gZoom, _ ->
                                val z = (zoom * gZoom).coerceIn(1f, 8f)
                                zoom = z
                                offset = clamp(offset + pan, z)
                            }
                        }
                    ) {
                        val s = base * zoom
                        imgScale = s
                        val w = bmp.width * s
                        val h = bmp.height * s
                        val left = f.center.x + offset.x - w / 2
                        val top = f.center.y + offset.y - h / 2
                        drawImage(
                            image,
                            dstOffset = IntOffset(left.roundToInt(), top.roundToInt()),
                            dstSize = IntSize(w.roundToInt(), h.roundToInt()),
                        )
                        clipRect(f.left, f.top, f.right, f.bottom, clipOp = ClipOp.Difference) {
                            drawRect(Color(0xAA000000))
                        }
                        drawRect(Color.White, topLeft = f.topLeft, size = f.size, style = Stroke(width = 3f))
                        // üçte bir kılavuz çizgileri
                        for (i in 1..2) {
                            val x = f.left + f.width * i / 3
                            val y = f.top + f.height * i / 3
                            drawLine(Color(0x66FFFFFF), Offset(x, f.top), Offset(x, f.bottom), 1.5f)
                            drawLine(Color(0x66FFFFFF), Offset(f.left, y), Offset(f.right, y), 1.5f)
                        }
                    }
                }
            }
            Row(
                Modifier.fillMaxWidth().padding(16.dp),
                horizontalArrangement = Arrangement.spacedBy(12.dp),
            ) {
                OutlinedButton(onClick = onSkip, modifier = Modifier.weight(1f), enabled = !saving) {
                    Text(t("Kırpmadan kullan"), color = Color.White, textAlign = TextAlign.Center)
                }
                Button(
                    onClick = {
                        val bmp = bitmap ?: return@Button
                        saving = true
                        val s = base(bmp, frame) * zoom
                        val w = bmp.width * s
                        val h = bmp.height * s
                        val imgLeft = frame.center.x + offset.x - w / 2
                        val imgTop = frame.center.y + offset.y - h / 2
                        val x = ((frame.left - imgLeft) / s).roundToInt().coerceIn(0, bmp.width - 1)
                        val y = ((frame.top - imgTop) / s).roundToInt().coerceIn(0, bmp.height - 1)
                        val size = (frame.width / s).roundToInt()
                            .coerceAtMost(min(bmp.width - x, bmp.height - y)).coerceAtLeast(1)
                        val out = saveCrop(context, uri, Bitmap.createBitmap(bmp, x, y, size, size))
                        onDone(out)
                    },
                    modifier = Modifier.weight(1f),
                    enabled = bitmap != null && !saving,
                    colors = ButtonDefaults.buttonColors(containerColor = Color(0xFF2E7D32)),
                ) { Text(t("Kırp ve kullan"), textAlign = TextAlign.Center) }
            }
            Spacer(Modifier.height(4.dp))
        }
    }
}

private fun base(bmp: Bitmap, frame: Rect) = frame.width / min(bmp.width, bmp.height)

/** Fotoğrafı EXIF yönüne göre düz çevirerek açar (en uzun kenar en fazla 2048 px). */
private fun loadUpright(context: Context, uri: Uri): Bitmap? = try {
    val r = context.contentResolver
    val b = BitmapFactory.Options().apply { inJustDecodeBounds = true }
    r.openInputStream(uri)?.use { BitmapFactory.decodeStream(it, null, b) }
    var sample = 1
    while (max(b.outWidth, b.outHeight) / sample > 2048) sample *= 2
    val bmp = r.openInputStream(uri)?.use {
        BitmapFactory.decodeStream(it, null, BitmapFactory.Options().apply { inSampleSize = sample })
    }
    val deg = r.openInputStream(uri)?.use {
        when (ExifInterface(it).getAttributeInt(ExifInterface.TAG_ORIENTATION, ExifInterface.ORIENTATION_NORMAL)) {
            ExifInterface.ORIENTATION_ROTATE_90 -> 90f
            ExifInterface.ORIENTATION_ROTATE_180 -> 180f
            ExifInterface.ORIENTATION_ROTATE_270 -> 270f
            else -> 0f
        }
    } ?: 0f
    if (bmp != null && deg != 0f) {
        Bitmap.createBitmap(bmp, 0, 0, bmp.width, bmp.height, Matrix().apply { postRotate(deg) }, true)
    } else bmp
} catch (e: Exception) { null }

/** Kırpılmış kareyi önbelleğe JPEG olarak yazar; asıl fotoğraftaki konum (GPS) bilgisini korur. */
private fun saveCrop(context: Context, src: Uri, crop: Bitmap): Uri {
    val dir = File(context.cacheDir, "kirpim").apply { mkdirs() }
    dir.listFiles()?.filter { System.currentTimeMillis() - it.lastModified() > 86_400_000L }?.forEach { it.delete() }
    val file = File(dir, "kirpim_${System.currentTimeMillis()}.jpg")
    file.outputStream().use { crop.compress(Bitmap.CompressFormat.JPEG, 92, it) }
    try {
        val gps = listOf(
            ExifInterface.TAG_GPS_LATITUDE, ExifInterface.TAG_GPS_LATITUDE_REF,
            ExifInterface.TAG_GPS_LONGITUDE, ExifInterface.TAG_GPS_LONGITUDE_REF,
            ExifInterface.TAG_DATETIME_ORIGINAL, ExifInterface.TAG_DATETIME,
        )
        val values = context.contentResolver.openInputStream(src)?.use { s ->
            val e = ExifInterface(s); gps.associateWith { e.getAttribute(it) }
        }.orEmpty()
        if (values.values.any { it != null }) {
            val outExif = ExifInterface(file.absolutePath)
            values.forEach { (k, v) -> if (v != null) outExif.setAttribute(k, v) }
            outExif.saveAttributes()
        }
    } catch (_: Exception) { }
    return Uri.fromFile(file)
}
