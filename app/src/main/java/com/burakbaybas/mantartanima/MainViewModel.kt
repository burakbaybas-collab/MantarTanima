package com.burakbaybas.mantartanima

import com.burakbaybas.mantartanima.data.t
import android.app.Application
import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.net.Uri
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import com.burakbaybas.mantartanima.classifier.ClassifierFactory
import com.burakbaybas.mantartanima.classifier.MushroomDetector
import com.burakbaybas.mantartanima.classifier.Prediction
import com.burakbaybas.mantartanima.data.Edibility
import com.burakbaybas.mantartanima.data.HistoryEntry
import com.burakbaybas.mantartanima.data.HistoryStore
import com.burakbaybas.mantartanima.data.PlaceFinder
import com.burakbaybas.mantartanima.data.Season
import com.burakbaybas.mantartanima.data.SpeciesCatalog
import java.util.Calendar
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext

/** Mantarın fotoğraflanacağı üç açı. */
enum class PhotoAngle(private val trTitle: String, private val trHint: String) {
    TOP("Üstten", "Şapkanın üst yüzeyi"),
    SIDE("Yandan", "Şapka, sap ve taban birlikte"),
    BOTTOM("Alttan", "Lameller / gözenekler"),
    ;

    val title: String get() = t(trTitle)
    val hint: String get() = t(trHint)
}

sealed interface UiState {
    data object Home : UiState
    /** [found]: tarama sonunda gösterilecek bulunan tür (sonuç sayfasına geçmeden hemen önce). */
    data class Analyzing(val found: String? = null) : UiState
    data class Result(
        val predictions: List<Prediction>, val isDemo: Boolean, val note: String? = null,
        /** Tür belirsizken olasılığın toplandığı cins ve toplam olasılığı (ör. "amanita" to 0.71). */
        val genus: Pair<String, Float>? = null,
    ) : UiState

    /** Fotoğrafta ayırt edilemeyen zehirli eş için sonuçtan önce sorulan soru (assets/uyari_ciftleri.tsv). */
    data class Question(
        val predictions: List<Prediction>, val isDemo: Boolean,
        val questions: List<com.burakbaybas.mantartanima.data.PairQuestion>, val index: Int = 0,
    ) : UiState

    /** Model emin değil: ilk adaylar arasında ayırt edici özellik sorusu (halka, volva, lamel, odun). */
    data class TraitQuestion(
        val candidates: List<Prediction>, val isDemo: Boolean,
        val key: com.burakbaybas.mantartanima.data.Traits.Key,
        val asked: Set<com.burakbaybas.mantartanima.data.Traits.Key> = emptySet(),
    ) : UiState

    /** Fotoğraflar farklı mantarlara ait görünüyor; her fotoğrafın kendi tahmini gösterilir. */
    data class Mismatch(val guesses: List<Prediction>) : UiState

    /** Fotoğrafların çoğunda mantar algılanamadı; tür tahmini gösterilmez. */
    data class NoMushroom(val mushroomPhotos: Int, val totalPhotos: Int, val predictions: List<Prediction> = emptyList()) : UiState
    data class Error(val message: String) : UiState

    /** Geçmiş tanımalar listesi */
    data object History : UiState

    /** Ekstralar sayfası ve bitki patojenleri atlası. */
    data object Extras : UiState
    data object PlantAtlas : UiState

    /** Geçmişteki bir tanımanın ayrıntısı */
    data class HistoryDetail(val entry: HistoryEntry) : UiState
}

class MainViewModel(app: Application) : AndroidViewModel(app) {

    init {
        SpeciesCatalog.load(app)
        com.burakbaybas.mantartanima.data.Pathogens.load(app)
    }

    private val classifier = ClassifierFactory.create(app)
    private val detector = MushroomDetector.create(app)

    val isDemo: Boolean get() = classifier.isDemo

    private val _photos = MutableStateFlow<Map<PhotoAngle, Uri>>(emptyMap())
    val photos: StateFlow<Map<PhotoAngle, Uri>> = _photos.asStateFlow()

    private val _state = MutableStateFlow<UiState>(UiState.Home)
    val state: StateFlow<UiState> = _state.asStateFlow()

    private val _history = MutableStateFlow<List<HistoryEntry>>(emptyList())
    val history: StateFlow<List<HistoryEntry>> = _history.asStateFlow()

    init {
        viewModelScope.launch(Dispatchers.IO) { _history.value = HistoryStore.load(app) }
        viewModelScope.launch(Dispatchers.IO) { com.burakbaybas.mantartanima.ui.ExampleFiles.load(app) }
    }

    fun openHistory() {
        _state.value = UiState.History
    }

    /** Bitki modu: Ekstralar > Bitki Patojeni Mantarlar. Fotoğraf yuvaları Bitki / Yakın çekim / Alt yüz olur. */
    private val _plantMode = MutableStateFlow(false)
    val plantMode: StateFlow<Boolean> = _plantMode.asStateFlow()

    /** Ekstralar'daki harita kartından gelindiyse Geçmiş harita görünümüyle açılır. */
    var historyStartsWithMap = false

    private fun clearPhotos() {
        decoded.clear()
        _photos.value = emptyMap()
        _photoIssues.value = emptyMap()
    }

    fun openExtras() {
        if (_plantMode.value) { clearPhotos(); _plantMode.value = false }
        _state.value = UiState.Extras
    }

    fun openPlantMode() {
        if (!_plantMode.value) { clearPhotos(); _plantMode.value = true }
        _state.value = UiState.Home
    }

    fun openPlantAtlas() {
        _state.value = UiState.PlantAtlas
    }

    fun openHistoryMap() {
        historyStartsWithMap = true
        _state.value = UiState.History
    }

    /** Alt menüdeki Keşfet: her zaman mantar tanımlama ana sayfası. */
    fun goMainHome() {
        if (_plantMode.value) { clearPhotos(); _plantMode.value = false }
        _state.value = UiState.Home
    }

    fun openHistoryEntry(entry: HistoryEntry) {
        _state.value = UiState.HistoryDetail(entry)
    }

    fun deleteHistoryEntry(entry: HistoryEntry) {
        viewModelScope.launch(Dispatchers.IO) {
            HistoryStore.delete(getApplication(), entry.id)
            _history.value = HistoryStore.load(getApplication())
        }
    }

    fun deleteHistoryEntries(entries: List<HistoryEntry>) {
        viewModelScope.launch(Dispatchers.IO) {
            val app = getApplication<Application>()
            if (entries.size == _history.value.size) HistoryStore.clear(app)
            else entries.forEach { HistoryStore.delete(app, it.id) }
            _history.value = HistoryStore.load(app)
        }
    }

    fun clearHistory() {
        viewModelScope.launch(Dispatchers.IO) {
            HistoryStore.clear(getApplication())
            _history.value = emptyList()
        }
    }

    /** Geri tuşu: ayrıntıdan listeye, diğer her yerden ana sayfaya. */
    fun back() {
        _state.value = when (_state.value) {
            is UiState.HistoryDetail -> UiState.History
            UiState.PlantAtlas -> UiState.Extras
            UiState.Home -> if (_plantMode.value) { clearPhotos(); _plantMode.value = false; UiState.Extras } else UiState.Home
            else -> UiState.Home
        }
    }

    /** Sonucu, fotoğrafları ve (izin varsa) konumu geçmişe kaydeder; arka planda çalışır. */
    private fun saveToHistory(predictions: List<Prediction>, uris: List<Uri>, bitmaps: List<Bitmap>) {
        val app = getApplication<Application>()
        viewModelScope.launch(Dispatchers.IO) {
            try {
                val place = PlaceFinder.find(app, uris)
                HistoryStore.add(app, predictions, PhotoAngle.entries.filter { _photos.value[it] != null }.zip(bitmaps).toMap(), place)
                _history.value = HistoryStore.load(app)
            } catch (e: Exception) {
                // Geçmişe kayıt başarısız olsa da tanıma etkilenmez
            }
        }
    }

    /** Seçilen fotoğrafların kalite uyarıları (bulanık, karanlık, aşırı parlak, mantar görünmüyor). */
    private val _photoIssues = MutableStateFlow<Map<PhotoAngle, String>>(emptyMap())
    val photoIssues: StateFlow<Map<PhotoAngle, String>> = _photoIssues.asStateFlow()

    /** Fotoğraf eklenirken çözülen görüntüler; Tanımla'da dosya yeniden açılmaz (galeri sağlayıcısı
     *  ikinci açılışta zaman zaman "open failed: EFAULT" hatası verebiliyor). */
    private val decoded = java.util.concurrent.ConcurrentHashMap<Uri, Bitmap>()

    fun setPhoto(angle: PhotoAngle, uri: Uri) {
        _photos.value[angle]?.let { if (it != uri) decoded.remove(it) }
        _photos.update { it + (angle to uri) }
        _photoIssues.update { it - angle }
        viewModelScope.launch {
            val msg = withContext(Dispatchers.Default) {
                runCatching {
                    val b = decodeBitmap(uri) ?: return@runCatching null
                    decoded[uri] = b
                    val q = com.burakbaybas.mantartanima.data.PhotoQuality.check(b)
                    when {
                        com.burakbaybas.mantartanima.data.PhotoQuality.Issue.DARK in q -> t("Fotoğraf çok karanlık.")
                        com.burakbaybas.mantartanima.data.PhotoQuality.Issue.BRIGHT in q -> t("Fotoğraf çok parlak, ayrıntılar kaybolmuş.")
                        com.burakbaybas.mantartanima.data.PhotoQuality.Issue.BLURRY in q -> t("Fotoğraf bulanık görünüyor.")
                        // Genel algılayıcı raf mantarlarını (ör. Trametes) ve kâse mantarlarını tanımayabilir:
                        // tür modeli fotoğraftan yeterince eminse uyarı verilmez
                        !_plantMode.value && detector != null && !detector.looksLikeMushroom(b) && classifier.singleTop(b) < CLASSIFIER_OVERRIDE ->
                            t("Fotoğrafta mantar seçilemiyor; mantara yaklaşın.")
                        else -> null
                    }
                }.getOrNull()
            }
            if (_photos.value[angle] == uri) _photoIssues.update { if (msg == null) it - angle else it + (angle to msg) }
        }
    }

    fun removePhoto(angle: PhotoAngle) {
        _photos.value[angle]?.let { decoded.remove(it) }
        _photos.update { it - angle }
        _photoIssues.update { it - angle }
    }

    /**
     * Bugünün ayına göre mevsim dışı, seçili ülkeye göre de o bölgede kaydı olmayan türlerin olasılığını azaltır
     * ve yeniden normalleştirir. Hiçbir türü gizlemez; zehirli türlerde alt sınır vardır.
     */
    /** Son tanımada olasılığın toplandığı cins (tür belirsizken gösterilir). */
    private var genusHint: Pair<String, Float>? = null

    /** Tüm türlerin olasılığını cinslere toplar. En olası cins %30'u geçiyor ve ikinci cinsin en az
     *  1,5 katıysa döner (olasılık birçok türe dağıldığında cins yine de belirgin olabilir). */
    private fun genusOf(ranked: List<Prediction>): Pair<String, Float>? {
        val total = ranked.sumOf { it.confidence.toDouble() }.toFloat().takeIf { it > 0f } ?: return null
        val byGenus = ranked.groupBy { it.label.substringBefore('_') }
            .mapValues { (_, v) -> v.sumOf { it.confidence.toDouble() }.toFloat() / total }
            .entries.sortedByDescending { it.value }
        val best = byGenus.firstOrNull() ?: return null
        val second = byGenus.getOrNull(1)?.value ?: 0f
        if (best.value >= 0.3f && best.value >= 1.5f * second) return best.key to best.value
        // Güvenlik: cins net değil ama ilk tahmin ölümcül türler içeren bir cinsten ve o cinsin payı
        // azımsanmayacak düzeydeyse yine de uyar ("Amanita olabilir").
        val top = ranked.firstOrNull()?.label?.substringBefore('_') ?: return null
        val share = byGenus.firstOrNull { it.key == top }?.value ?: return null
        return if (top in com.burakbaybas.mantartanima.ui.DANGER_GENERA && share >= 0.15f) top to share else null
    }

    /** Son tanımada bölge ayarının geriye ittiği, modelin çok emin olduğu tür hakkında not (yoksa null). */
    private var regionHint: String? = null

    private fun withSeason(all: List<Prediction>): List<Prediction> {
        regionHint = null
        if (all.isEmpty()) return all
        val app = getApplication<android.app.Application>()
        com.burakbaybas.mantartanima.data.Region.load(app)
        val month = com.burakbaybas.mantartanima.data.Region.seasonMonth(Calendar.getInstance().get(Calendar.MONTH) + 1)
        com.burakbaybas.mantartanima.data.RegionPrior.ensure(app, com.burakbaybas.mantartanima.data.Region.code)
        val RPw = com.burakbaybas.mantartanima.data.RegionPrior
        val seasoned = all.map { it.label to it.confidence * Season.weight(SpeciesCatalog.find(it.label), month) }
        val rw = all.associate { it.label to RPw.weight(SpeciesCatalog.find(it.label), it.label) }
        val conf = seasoned.associate { (id, c) -> id to c * (rw[id] ?: 1f) }.toMutableMap()
        // Kardeş aktarımı: bölgede kaydı olmayan türün (ör. Kuzey Amerika'daki Laetiporus gilbertsonii) bölge ayarıyla
        // düşen payı, bölgede görülen aynı cinsten en olası türe (L. sulphureus) aktarılır. Zehirli/ölümcül türün payı
        // yalnızca yine zehirli/ölümcül bir türe gider; böylece tehlike payı hiçbir zaman yenir bir türe geçmez.
        fun danger(id: String) = SpeciesCatalog.find(id)?.edibility.let { it == Edibility.POISONOUS || it == Edibility.DEADLY }
        val byGenus = all.groupBy { RPw.transferGroup(it.label) }
        val moved = mutableMapOf<String, String>()
        for ((id, c) in seasoned) {
            val w = rw[id] ?: 1f
            if (w >= 0.99f || c < 1e-4f) continue
            val target = byGenus[RPw.transferGroup(id)].orEmpty()
                .filter { (rw[it.label] ?: 1f) >= 0.99f && RPw.tier(it.label) != null && (!danger(id) || danger(it.label)) }
                .maxByOrNull { conf[it.label] ?: 0f } ?: continue
            // Tehlike payı yine tehlikeli bir türe geçtiği için zehirli tabanına gerek kalmaz: ham bölge ağırlığı kullanılır
            val wi = if (danger(id)) RPw.rawWeight(id) else w
            conf[id] = c * wi
            conf[target.label] = (conf[target.label] ?: 0f) + c * (1f - wi)
            moved[id] = target.label
        }
        val weighted = all.map { it.copy(confidence = conf[it.label] ?: 0f) }
        val sum = weighted.sumOf { it.confidence.toDouble() }.toFloat().takeIf { it > 0f } ?: return all
        val out = weighted.map { it.copy(confidence = it.confidence / sum) }.sortedByDescending { it.confidence }
        // Bölge ayarı, modelin çok emin olduğu türü geriye ittiyse kullanıcıya söylenir (yurtdışı fotoğrafları)
        regionHint = all.maxByOrNull { it.confidence }?.let { raw ->
            val sp = SpeciesCatalog.find(raw.label)
            // Payı bölgedeki kardeşine aktarıldıysa (ör. A. basii -> A. caesarea) sonuç zaten o türün yerel karşılığıdır: uyarı gösterilmez
            if (raw.confidence >= 0.5f && out.firstOrNull()?.label != raw.label && moved[raw.label] != out.firstOrNull()?.label &&
                com.burakbaybas.mantartanima.data.RegionPrior.weight(sp, raw.label) < 0.99f
            ) t("Fotoğraflar, seçili bölgede kaydı olmayan {0} türüne çok benziyor (bölge ayarı uygulanmadan %{1}). Mantar başka bir ülkede çekildiyse Ayarlar'dan bölgeyi değiştirin.",
                sp?.latinName ?: raw.label, (raw.confidence * 100).toInt())
            else null
        }
        if (app.packageName.endsWith(".deneme")) {
            val RP = com.burakbaybas.mantartanima.data.RegionPrior
            val fin = out.associate { it.label to it.confidence }
            val rows = (all.sortedByDescending { it.confidence }.take(5).map { it.label } + out.take(3).map { it.label }).distinct().map { id ->
                val sp = SpeciesCatalog.find(id)
                val raw = all.first { it.label == id }.confidence
                "%s  ham %%%.0f × mevsim %.2f × bölge %.2f (%s) = %%%.0f".format(java.util.Locale.ROOT, id, raw * 100, Season.weight(sp, month), RP.weight(sp, id), RP.tier(id) ?: '-', (fin[id] ?: 0f) * 100)
            }
            com.burakbaybas.mantartanima.data.Diagnostics.text =
                "TANI · ülke=\"${com.burakbaybas.mantartanima.data.Region.code}\" · tablo=${RP.size} tür · ay=$month\n" + rows.joinToString("\n")
        }
        return out
    }

    private val MIN_SCAN_MS = 4000L


    fun analyze() {
        val plant = _plantMode.value
        val uris = PhotoAngle.entries.mapNotNull { _photos.value[it] }
        // Bitki modunda ilk iki fotoğraf (Bitki, Yakın çekim) yeterli; alt yüz isteğe bağlı
        if (plant) { if (_photos.value[PhotoAngle.TOP] == null || _photos.value[PhotoAngle.SIDE] == null) return }
        else if (uris.size < PhotoAngle.entries.size) return
        _state.value = UiState.Analyzing()
        viewModelScope.launch {
            val t0 = android.os.SystemClock.elapsedRealtime()
            // Tarama ekranının ilk kareleri çizilsin; model işlemciyi doldurmadan önce ekran hemen değişir
            kotlinx.coroutines.delay(120)
            try {
                val result = withContext(Dispatchers.Default) {
                    val bitmaps = uris.map { decoded[it] ?: decodeBitmap(it) ?: error(t("Fotoğraf açılamadı")) }
                    val hidden = com.burakbaybas.mantartanima.classifier.HiddenSpecies.ids(getApplication())
                    val merged = com.burakbaybas.mantartanima.data.Merged.merge(getApplication(), classifier.classify(bitmaps, topK = Int.MAX_VALUE))
                    // Ana tanımlama bitki patojenlerini, bitki modu da mantarları göstermez (olasılıklar yeniden dağıtılmaz:
                    // fotoğraf patojen değilse düşük güven olarak görünür)
                    val ranked = withSeason(merged).filterNot { it.label in hidden }
                        .filter { com.burakbaybas.mantartanima.data.Pathogens.isPathogen(it.label) == plant }
                    genusHint = genusOf(ranked)
                    if (getApplication<Application>().packageName.endsWith(".deneme")) {
                        val tot = ranked.sumOf { it.confidence.toDouble() }.takeIf { it > 0 } ?: 1.0
                        val g = ranked.groupBy { it.label.substringBefore('_') }
                            .mapValues { (_, v) -> v.sumOf { it.confidence.toDouble() } / tot }
                            .entries.sortedByDescending { it.value }.take(5)
                            .joinToString(" · ") { "%s %%%.0f".format(java.util.Locale.ROOT, it.key, it.value * 100) }
                        com.burakbaybas.mantartanima.data.Diagnostics.text += "\nCİNS: $g → not: ${genusHint?.first ?: "yok"}"
                    }
                    val candidates = ranked.take(8)
                    val predictions = candidates.take(3)
                    val mushroomPhotos = if (plant) null else detector?.let { d -> bitmaps.count { d.looksLikeMushroom(it) } }
                    // Genel algılayıcı kâse, kulak ve jöle mantarlarını tanımayabilir. Tür modeli yeterince
                    // eminse sonucu yine gösteririz; ikisi de emin değilse "mantar algılanamadı" deriz.
                    // Hiçbir fotoğrafta mantar görülmediyse tür modeline güvenilmez: aynı sahnenin üç fotoğrafı
                    // (ör. bacak, halı) birleşince tür modeli %70'in üstüne çıkabiliyor. Kullanıcı
                    // "yine de göster" ile tahmini açabilir.
                    val classifierSure = (predictions.firstOrNull()?.confidence ?: 0f) >= CLASSIFIER_OVERRIDE
                    if (plant) {
                        if (!classifier.isDemo && predictions.isNotEmpty()) saveToHistory(predictions, uris, bitmaps)
                        UiState.Result(predictions, classifier.isDemo)
                    } else if (mushroomPhotos != null && (mushroomPhotos == 0 || (mushroomPhotos < MIN_MUSHROOM_PHOTOS && !classifierSure))) {
                        UiState.NoMushroom(mushroomPhotos, bitmaps.size, predictions)
                    } else if (classifier.photosDisagree) {
                        UiState.Mismatch(classifier.lastPhotoGuesses)
                    } else {
                        if (!classifier.isDemo && predictions.isNotEmpty()) saveToHistory(predictions, uris, bitmaps)
                        traitOrResult(candidates, classifier.isDemo, emptySet(), regionHint)
                    }
                }
                // Tarama ekranı en az ~4 sn görünsün
                val wait = MIN_SCAN_MS - (android.os.SystemClock.elapsedRealtime() - t0)
                if (wait > 0) kotlinx.coroutines.delay(wait)
                // Bulunan türü tarama ekranında kısaca göster, sonra sonuca geç
                val top = when (result) {
                    is UiState.Result -> result.predictions.firstOrNull()?.takeIf { !result.isDemo }
                    is UiState.Question -> result.predictions.firstOrNull()?.takeIf { !result.isDemo }
                    else -> null
                }
                if (top != null && top.confidence >= 0.25f) {
                    _state.value = UiState.Analyzing(found = top.label)
                    kotlinx.coroutines.delay(1600)
                }
                _state.value = result
            } catch (e: Exception) {
                val m = e.message.orEmpty()
                _state.value = UiState.Error(
                    if (m.contains("open failed") || m.contains("EFAULT") || e is java.io.IOException || e is SecurityException)
                        t("Fotoğraf okunamadı. Fotoğrafı yeniden ekleyip tekrar deneyin.")
                    else m.ifEmpty { t("Bilinmeyen hata") }
                )
            }
        }
    }

    /** "Mantar algılanamadı" ekranında kullanıcı yine de tür tahminini görmek isterse. */
    fun showAnyway() {
        val s = _state.value as? UiState.NoMushroom ?: return
        if (s.predictions.isNotEmpty()) _state.value = withQuestions(UiState.Result(s.predictions, false, genus = genusHint))
    }

    /** En olası tür, fotoğrafta zehirli eşinden ayrılamayan bir yenir türse sonuçtan önce soru sorulur. */
    private fun withQuestions(r: UiState.Result): UiState {
        val top = r.predictions.firstOrNull() ?: return r
        val qs = SpeciesCatalog.pairQuestions[top.label].orEmpty()
            .filter { SpeciesCatalog.find(it.poisonousId) != null }
        return if (qs.isEmpty()) r else UiState.Question(r.predictions, r.isDemo, qs)
    }

    /** Soru cevabı: 0 = Evet (zehirli eşin özelliği var), 1 = Hayır, 2 = Emin değilim / atla. */
    fun answerQuestion(answer: Int) {
        val s = _state.value as? UiState.Question ?: return
        val q = s.questions[s.index]
        val poison = SpeciesCatalog.find(q.poisonousId)
        when (answer) {
            0 -> {
                val conf = s.predictions.firstOrNull()?.confidence ?: 1f
                val preds = listOf(Prediction(q.poisonousId, conf)) + s.predictions.filter { it.label != q.poisonousId }
                _state.value = UiState.Result(preds.take(3), s.isDemo,
                    t("Cevabınıza göre sonuç zehirli {0} olarak değiştirildi. Bu mantarı yemeyin.", poison?.displayName ?: q.poisonousId))
            }
            1 -> if (s.index + 1 < s.questions.size) {
                _state.value = s.copy(index = s.index + 1)
            } else {
                _state.value = UiState.Result(s.predictions, s.isDemo,
                    t("Cevabınız \"Hayır\" olsa da zehirli {0} ile karışma olasılığı tamamen ortadan kalkmaz. Yemeden önce mutlaka bir uzmana doğrulatın.",
                        s.questions.mapNotNull { SpeciesCatalog.find(it.poisonousId)?.displayName }.distinct().joinToString(", ")))
            }
            else -> _state.value = UiState.Result(s.predictions, s.isDemo, genus = genusHint)
        }
    }

    /** Model emin değilse ayırt edici soru; değilse (ya da soru kalmadıysa) sonuç ve gerekirse güvenlik sorusu. */
    private fun traitOrResult(cands: List<Prediction>, isDemo: Boolean, asked: Set<com.burakbaybas.mantartanima.data.Traits.Key>, note: String? = null): UiState {
        val T = com.burakbaybas.mantartanima.data.Traits
        T.ensure(getApplication())
        val top = cands.firstOrNull()?.confidence ?: 1f
        if (!isDemo && top < T.UNSURE && asked.size < T.MAX_QUESTIONS) {
            val k = T.best(cands, asked)
            if (k != null) return UiState.TraitQuestion(cands, isDemo, k, asked)
        }
        return withQuestions(UiState.Result(cands.take(3), isDemo, note, genusHint))
    }

    /** Ayırt edici soru cevabı: 0 = Evet, 1 = Hayır, 2 = Bilmiyorum. */
    fun answerTrait(answer: Int) {
        val s = _state.value as? UiState.TraitQuestion ?: return
        val asked = s.asked + s.key
        val cands = if (answer == 2) s.candidates else com.burakbaybas.mantartanima.data.Traits.apply(s.candidates, s.key, answer == 0)
        val note = if (answer == 2 && s.asked.isEmpty()) null
            else t("Sonuçlar cevaplarınıza göre yeniden sıralandı. Cevaplar tanımayı kesinleştirmez; yemeden önce mutlaka bir uzmana doğrulatın.")
        _state.value = traitOrResult(cands, s.isDemo, asked, listOfNotNull(note, regionHint).joinToString("\n\n").ifEmpty { null })
    }

    /** Sonuçtan ana sayfaya döner; fotoğraflar korunur. */
    fun backToHome() {
        _state.value = UiState.Home
    }

    /** Fotoğrafları temizleyip yeni tanıma başlatır. */
    fun startOver() {
        _photos.value = emptyMap()
        decoded.clear()
        _photoIssues.value = emptyMap()
        _state.value = UiState.Home
    }

    /** Büyük fotoğrafları belleği doldurmadan küçülterek açar. */
    /** Galeri sağlayıcısındaki geçici açılma hatalarına karşı birkaç kez dener. */
    private fun decodeBitmap(uri: Uri, maxSide: Int = 1024): Bitmap? {
        var last: Exception? = null
        repeat(3) { i ->
            try { return decodeOnce(uri, maxSide) } catch (e: java.io.IOException) { last = e } catch (e: android.system.ErrnoException) { last = e }
            Thread.sleep(150L * (i + 1))
        }
        throw last ?: java.io.IOException("open failed")
    }

    private fun decodeOnce(uri: Uri, maxSide: Int): Bitmap? {
        val resolver = getApplication<Application>().contentResolver
        val bounds = BitmapFactory.Options().apply { inJustDecodeBounds = true }
        resolver.openInputStream(uri)?.use { BitmapFactory.decodeStream(it, null, bounds) }
        var sample = 1
        while (bounds.outWidth / sample > maxSide || bounds.outHeight / sample > maxSide) sample *= 2
        val opts = BitmapFactory.Options().apply { inSampleSize = sample }
        val b = resolver.openInputStream(uri)?.use { BitmapFactory.decodeStream(it, null, opts) } ?: return null
        // Ekran görüntüsüyse uygulama arayüzünü (üst/alt çubuklar, yazılar) kırp
        return runCatching { com.burakbaybas.mantartanima.data.ScreenshotTrim.trim(b) }.getOrDefault(b)
    }

    override fun onCleared() {
        classifier.close()
        detector?.close()
    }

    companion object {
        /** Üç fotoğraftan en az bu kadarında mantar algılanmalı. */
        const val MIN_MUSHROOM_PHOTOS = 2

        /** Algılayıcı mantar görmese de tür modeli bu güvenin üstündeyse sonuç gösterilir. */
        const val CLASSIFIER_OVERRIDE = 0.40f
    }
}
