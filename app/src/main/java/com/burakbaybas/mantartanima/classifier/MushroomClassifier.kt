package com.burakbaybas.mantartanima.classifier

import android.content.Context
import android.graphics.Bitmap

data class Prediction(
    val label: String,
    val confidence: Float, // 0..1
)

/** Tüm sınıflandırıcıların uyduğu ortak arayüz. Model değişse de ekranlar aynı kalır. */
interface MushroomClassifier {
    /** Gerçek bir model yüklü değilse true. */
    val isDemo: Boolean

    /**
     * Aynı mantarın farklı açılardan (üstten, yandan, alttan) çekilmiş fotoğraflarını
     * birlikte değerlendirir; her türün olasılığı fotoğrafların ortalamasıdır.
     */
    fun classify(bitmaps: List<Bitmap>, topK: Int = 3): List<Prediction>

    /** Son [classify] çağrısında her fotoğrafın kendi başına en olası türü (fotoğraf sırasıyla). */
    val lastPhotoGuesses: List<Prediction> get() = emptyList()

    /**
     * Son [classify] çağrısında fotoğraflar farklı mantarlara ait görünüyorsa true:
     * en az iki fotoğraf ayrı ayrı farklı türlerden emin ve birbirinin türüne neredeyse hiç olasılık vermiyor.
     */
    val photosDisagree: Boolean get() = false

    /** Tek fotoğrafın en olası türünün olasılığı (kırpmasız, hızlı); fotoğraf uyarısında kullanılır. */
    fun singleTop(bitmap: Bitmap): Float = 0f

    fun close() {}
}

/** Model dosyası yokken kullanılan yer tutucu. Tahmin üretmez. */
class DemoClassifier : MushroomClassifier {
    override val isDemo = true
    override fun classify(bitmaps: List<Bitmap>, topK: Int): List<Prediction> = emptyList()
}

object ClassifierFactory {
    const val MODEL_FILE = "model.tflite"
    const val LABELS_FILE = "labels.txt"

    fun create(context: Context): MushroomClassifier {
        val assets = context.assets.list("")?.toSet().orEmpty()
        return if (MODEL_FILE in assets && LABELS_FILE in assets) {
            try {
                TfliteClassifier(context, MODEL_FILE, LABELS_FILE)
            } catch (e: Exception) {
                DemoClassifier()
            }
        } else {
            DemoClassifier()
        }
    }
}
