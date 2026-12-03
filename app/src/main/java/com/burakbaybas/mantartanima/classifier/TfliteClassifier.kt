package com.burakbaybas.mantartanima.classifier

import android.content.Context
import android.graphics.Bitmap
import org.tensorflow.lite.Interpreter
import java.io.FileInputStream
import java.nio.ByteBuffer
import java.nio.ByteOrder
import java.nio.MappedByteBuffer
import java.nio.channels.FileChannel

/**
 * TensorFlow Lite görüntü sınıflandırıcı.
 * Beklenen girdi: [1, H, W, 3] float32, 0..1 aralığında (H ve W modelden okunur).
 * Beklenen çıktı: [1, N] float32.
 */
class TfliteClassifier(
    context: Context,
    modelFile: String,
    labelsFile: String,
) : MushroomClassifier {

    override val isDemo = false

    private val interpreter: Interpreter
    private val labels: List<String>
    private val inputWidth: Int
    private val inputHeight: Int

    /** Sıcaklık kalibrasyonu (assets/temperature.txt; yoksa 1 = değişiklik yok). Sıralamayı değiştirmez. */
    private val temperature: Float = runCatching {
        context.assets.open("temperature.txt").bufferedReader().readText().trim().toFloat()
    }.getOrDefault(1f).takeIf { it in 0.2f..5f } ?: 1f

    init {
        interpreter = Interpreter(loadModel(context, modelFile), Interpreter.Options().setNumThreads(4))
        labels = context.assets.open(labelsFile).bufferedReader().readLines()
            .map { it.trim() }
            .filter { it.isNotEmpty() }
        val shape = interpreter.getInputTensor(0).shape() // [1, H, W, 3]
        inputHeight = shape[1]
        inputWidth = shape[2]
    }

    /** Tür -> aile (assets/taxonomy.tsv). Farklı fotoğraf kontrolünde cins yerine aile karşılaştırılır:
     *  ör. Bovista ve Calvatia (puf mantarları) aynı ailede olduğu için "farklı mantar" sayılmaz. */
    private val family: Map<String, String> = runCatching {
        context.assets.open("taxonomy.tsv").bufferedReader().readLines().drop(1).mapNotNull { line ->
            val c = line.split('\t')
            if (c.size >= 6 && c[5].isNotBlank()) c[0] to c[5] else null
        }.toMap()
    }.getOrDefault(emptyMap())

    private fun groupOf(label: String) = family[label] ?: label.substringBefore('_')

    override var lastPhotoGuesses: List<Prediction> = emptyList()
        private set
    override var photosDisagree: Boolean = false
        private set

    override fun classify(bitmaps: List<Bitmap>, topK: Int): List<Prediction> {
        if (bitmaps.isEmpty()) return emptyList()
        val r = Fusion.fuse(bitmaps.map { probabilitiesFor(it) }, labels, ::groupOf, topK)
        lastPhotoGuesses = r.photoGuesses
        photosDisagree = r.photosDisagree
        return r.predictions
    }

    // Test zamanı çoğaltma (ayna + yakınlaştırma) şimdilik kapalı: hız için tek bakış.
    // Açmak için views = listOf(bitmap, mirrored(bitmap), centerCrop(bitmap, 0.8f)) ortalaması kullanılabilir.
    private fun probabilitiesFor(bitmap: Bitmap): FloatArray = runOnce(bitmap)

    private fun runOnce(bitmap: Bitmap): FloatArray {
        val output = Array(1) { FloatArray(labels.size) }
        interpreter.run(toInputBuffer(bitmap), output)
        return Fusion.calibrate(output[0], temperature)
    }

    private fun mirrored(b: Bitmap): Bitmap {
        val m = android.graphics.Matrix().apply { preScale(-1f, 1f) }
        return Bitmap.createBitmap(b, 0, 0, b.width, b.height, m, true)
    }

    private fun centerCrop(b: Bitmap, frac: Float): Bitmap {
        val w = (b.width * frac).toInt().coerceAtLeast(1)
        val h = (b.height * frac).toInt().coerceAtLeast(1)
        return Bitmap.createBitmap(b, (b.width - w) / 2, (b.height - h) / 2, w, h)
    }

    override fun close() = interpreter.close()

    private fun toInputBuffer(bitmap: Bitmap): ByteBuffer {
        val scaled = Bitmap.createScaledBitmap(bitmap, inputWidth, inputHeight, true)
        val buffer = ByteBuffer.allocateDirect(4 * inputWidth * inputHeight * 3)
            .order(ByteOrder.nativeOrder())
        val pixels = IntArray(inputWidth * inputHeight)
        scaled.getPixels(pixels, 0, inputWidth, 0, 0, inputWidth, inputHeight)
        for (p in pixels) {
            buffer.putFloat(((p shr 16) and 0xFF) / 255f)
            buffer.putFloat(((p shr 8) and 0xFF) / 255f)
            buffer.putFloat((p and 0xFF) / 255f)
        }
        buffer.rewind()
        return buffer
    }

    private fun loadModel(context: Context, file: String): MappedByteBuffer =
        context.assets.openFd(file).use { fd ->
            FileInputStream(fd.fileDescriptor).use { stream ->
                stream.channel.map(FileChannel.MapMode.READ_ONLY, fd.startOffset, fd.declaredLength)
            }
        }
}
