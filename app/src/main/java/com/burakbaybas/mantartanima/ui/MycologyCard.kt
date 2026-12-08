package com.burakbaybas.mantartanima.ui

import android.content.Context
import androidx.compose.animation.animateContentSize
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.ExpandLess
import androidx.compose.material.icons.filled.ExpandMore
import androidx.compose.material.icons.outlined.Science
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.burakbaybas.mantartanima.data.I18n
import com.burakbaybas.mantartanima.data.Species
import com.burakbaybas.mantartanima.data.t

/**
 * Mikolojik ayrıntı kartı (assets/mikoloji.tsv; kaynağı training/mikoloji_data.py).
 * Sütunlar başlık adıyla okunur. Metinler şimdilik yalnızca Türkçe: başka dilde
 * i18n/<dil>/mikoloji.tsv yoksa kart gösterilmez.
 */
object MycologyCatalog {
    @Volatile private var cache: Pair<String, Map<String, Map<String, String>>>? = null

    fun forSpecies(context: Context, id: String): Map<String, String>? {
        val lang = I18n.lang
        val c = cache?.takeIf { it.first == lang } ?: (lang to load(context, lang)).also { cache = it }
        return c.second[id]
    }

    private fun load(context: Context, lang: String): Map<String, Map<String, String>> {
        val file = if (lang == "tr") "mikoloji.tsv" else "i18n/$lang/mikoloji.tsv"
        return runCatching {
            val lines = context.assets.open(file).bufferedReader(Charsets.UTF_8).readLines().filter { it.isNotBlank() }
            val head = lines.first().split('\t')
            lines.drop(1).map { it.split('\t') }.associate { r ->
                r[0] to head.indices.associate { head[it] to r.getOrElse(it) { "" }.trim() }
            }
        }.getOrDefault(emptyMap())
    }
}

private val Green = Color(0xFF17502A)
private val Ink = Color(0xFF33373D)
private val Line = Color(0xFFDDE5D8)

/** Katlanabilir "Mikolojik ayrıntılar" kartı; veri yoksa hiçbir şey çizmez. */
@Composable
fun MycologyCard(species: Species, startOpen: Boolean = false) {
    val context = LocalContext.current
    val m = remember(species.id, I18n.lang) { MycologyCatalog.forSpecies(context, species.id) } ?: return
    var open by rememberSaveable(species.id) { mutableStateOf(startOpen) }
    fun v(k: String) = m[k].orEmpty()

    Spacer(Modifier.height(12.dp))
    Column(
        Modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(12.dp))
            .border(1.dp, Line, RoundedCornerShape(12.dp))
            .animateContentSize(),
    ) {
        Row(
            Modifier.fillMaxWidth().clickable { open = !open }.background(Color(0xFFF4F7F2)).padding(12.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            Icon(Icons.Outlined.Science, null, tint = Green, modifier = Modifier.size(20.dp))
            Spacer(Modifier.width(8.dp))
            Column(Modifier.weight(1f)) {
                Text(t("Mikolojik ayrıntılar"), fontWeight = FontWeight.Bold, color = Green, fontSize = 15.sp)
                Text(
                    "${species.latinName} ${v("author")}".trim(),
                    fontStyle = FontStyle.Italic, fontSize = 12.sp, color = Color(0xFF5F6660),
                )
            }
            Icon(if (open) Icons.Filled.ExpandLess else Icons.Filled.ExpandMore, contentDescription = null, tint = Green)
        }
        if (open) {
            Column(Modifier.padding(horizontal = 12.dp, vertical = 8.dp)) {
                Section(t("Makroskobik"), listOf(
                    t("Genel görünüm") to v("genel"), t("Şapka") to v("cap"), t("Lameller") to v("gills"), t("Sap") to v("stem"),
                    t("Halka") to v("ring"), t("Volva") to v("volva"), t("Et") to v("flesh"),
                ))
                Section(t("Mikroskobik"), listOf(t("Sporlar") to v("spores"), t("Tepkimeler") to v("reactions")))
                Section(t("Ekoloji ve dönem"), listOf(
                    t("Yaşam şekli") to v("lifestyle"), t("Konak / yer") to v("hosts"),
                    t("Dönem") to v("phenology"), t("Türkiye") to v("turkiye"),
                ))
                Section(t("Toksikoloji"), listOf(t("Toksinler") to v("toxins"), t("Not") to v("tox_note")), danger = true)
                if (v("kaynak").isNotBlank()) {
                    Spacer(Modifier.height(6.dp))
                    Text(
                        t("Karşılaştırılan kaynaklar") + ": " + v("kaynak"),
                        fontSize = 11.sp, color = Color(0xFF5F6B5F), lineHeight = 15.sp,
                    )
                }
                if (v("status") == "ozet") {
                    Spacer(Modifier.height(6.dp))
                    Text(
                        t("Özet kart: tür tablosundan derlendi; ayrıntılı kart hazırlanıyor."),
                        fontSize = 11.sp, color = Color(0xFF8A5A00), lineHeight = 15.sp,
                    )
                }
                if (v("status") == "kalip") {
                    Spacer(Modifier.height(6.dp))
                    Text(
                        t("Kalıp kart: cins ve biçim bilgisiyle tür tablosundan derlendi; türe özgü ölçüler eklenecek."),
                        fontSize = 11.sp, color = Color(0xFF8A5A00), lineHeight = 15.sp,
                    )
                }
                if (v("status") == "taslak") {
                    Spacer(Modifier.height(6.dp))
                    Text(
                        t("Taslak: uzman kontrolü bekliyor. Ölçüler Avrupa literatüründeki genel aralıklardır."),
                        fontSize = 11.sp, color = Color(0xFF8A5A00), lineHeight = 15.sp,
                    )
                }
            }
        }
    }
}

@Composable
private fun Section(title: String, rows: List<Pair<String, String>>, danger: Boolean = false) {
    val shown = rows.filter { it.second.isNotBlank() && it.second != "—" }
    if (shown.isEmpty()) return
    val color = if (danger) Color(0xFF8C1D18) else Green
    Spacer(Modifier.height(6.dp))
    Text(title, fontWeight = FontWeight.Bold, color = color, style = MaterialTheme.typography.labelLarge)
    Spacer(Modifier.height(2.dp))
    shown.forEach { (k, value) ->
        Row(Modifier.fillMaxWidth().padding(vertical = 3.dp)) {
            Text(k, fontWeight = FontWeight.Bold, fontSize = 13.sp, color = Ink, modifier = Modifier.width(92.dp))
            Text(value, fontSize = 13.sp, color = Ink, lineHeight = 18.sp, modifier = Modifier.weight(1f))
        }
    }
}
