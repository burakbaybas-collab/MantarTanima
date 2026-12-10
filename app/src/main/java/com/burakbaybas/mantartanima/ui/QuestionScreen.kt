package com.burakbaybas.mantartanima.ui

import com.burakbaybas.mantartanima.data.t
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.ArrowBack
import androidx.compose.material.icons.filled.Warning
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.material3.TopAppBar
import androidx.compose.material3.TopAppBarDefaults
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.burakbaybas.mantartanima.UiState
import com.burakbaybas.mantartanima.data.SpeciesCatalog

private val QGreen = Color(0xFF17502A)
private val QWarn = Color(0xFF8C1D18)

/**
 * Model, fotoğrafta zehirli eşinden ayırt edilemeyen bir yenir türü bulduğunda sonuçtan önce açılır
 * (ör. Lepista tarda / Clitocybe fragrans: anason kokusu). "Evet" zehirli eşe yönlendirir; "Hayır" ve
 * "Emin değilim" sonucu uyarılarla birlikte gösterir — "Hayır" hiçbir zaman güvenli anlamına gelmez.
 */
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun QuestionScreen(s: UiState.Question, onAnswer: (Int) -> Unit, onBack: () -> Unit) {
    val q = s.questions[s.index]
    val edible = SpeciesCatalog.find(q.edibleId)?.displayName ?: q.edibleId
    val poison = SpeciesCatalog.find(q.poisonousId)?.displayName ?: q.poisonousId
    Scaffold(
        containerColor = Color(0xFFFDFBF7),
        topBar = {
            TopAppBar(
                title = { Text(t("Güvenlik Kontrolü"), fontWeight = FontWeight.Bold) },
                navigationIcon = {
                    IconButton(onClick = onBack) {
                        Icon(Icons.AutoMirrored.Filled.ArrowBack, contentDescription = t("Geri"))
                    }
                },
                colors = TopAppBarDefaults.topAppBarColors(
                    containerColor = Color(0xFFE6F0DC),
                    titleContentColor = QGreen,
                    navigationIconContentColor = QGreen,
                ),
            )
        },
    ) { padding ->
        Column(
            Modifier.fillMaxSize().padding(padding).verticalScroll(rememberScrollState()).padding(20.dp),
            verticalArrangement = Arrangement.spacedBy(16.dp),
        ) {
            Row(
                Modifier.fillMaxWidth()
                    .background(Color(0xFFFDECEA), RoundedCornerShape(14.dp))
                    .border(1.dp, Color(0xFFF2B8B5), RoundedCornerShape(14.dp))
                    .padding(14.dp),
                verticalAlignment = Alignment.Top,
            ) {
                Icon(Icons.Filled.Warning, contentDescription = null, tint = QWarn, modifier = Modifier.size(22.dp))
                Spacer(Modifier.size(10.dp))
                Text(
                    t("Fotoğraflar {0} türüne benziyor. Bu tür, fotoğraftan ayırt edilmesi zor olan zehirli {1} ile karışabilir. Mantarınıza bakarak cevaplayın.", edible, poison),
                    color = QWarn, style = MaterialTheme.typography.bodyMedium,
                )
            }
            if (s.questions.size > 1) {
                Text(t("Soru {0} / {1}", s.index + 1, s.questions.size),
                    color = Color(0xFF4B5563), style = MaterialTheme.typography.labelLarge)
            }
            Text(
                t(q.question),
                fontSize = 22.sp, lineHeight = 30.sp, fontWeight = FontWeight.Bold, color = QGreen,
                modifier = Modifier.fillMaxWidth(), textAlign = TextAlign.Start,
            )
            Spacer(Modifier.height(4.dp))
            Button(
                onClick = { onAnswer(0) },
                modifier = Modifier.fillMaxWidth().height(54.dp),
                colors = ButtonDefaults.buttonColors(containerColor = QWarn),
            ) { Text(t("Evet"), fontSize = 18.sp, fontWeight = FontWeight.Bold) }
            Button(
                onClick = { onAnswer(1) },
                modifier = Modifier.fillMaxWidth().height(54.dp),
                colors = ButtonDefaults.buttonColors(containerColor = QGreen),
            ) { Text(t("Hayır"), fontSize = 18.sp, fontWeight = FontWeight.Bold) }
            OutlinedButton(
                onClick = { onAnswer(2) },
                modifier = Modifier.fillMaxWidth().height(50.dp),
            ) { Text(t("Emin değilim"), fontSize = 16.sp) }
            Text(
                t("Emin değilseniz \"Emin değilim\"i seçin; sonuç uyarılarla birlikte gösterilir."),
                color = Color(0xFF4B5563), style = MaterialTheme.typography.bodySmall,
            )
        }
    }
}

/** Soru cevabından sonra sonuç sayfasında gösterilen not. */
@Composable
fun AnswerNoteCard(note: String) {
    Row(
        Modifier.fillMaxWidth()
            .background(Color(0xFFFFF4E5), RoundedCornerShape(14.dp))
            .border(1.dp, Color(0xFFF5C27A), RoundedCornerShape(14.dp))
            .padding(14.dp),
        verticalAlignment = Alignment.Top,
    ) {
        Icon(Icons.Filled.Warning, contentDescription = null, tint = Color(0xFF8A4B00), modifier = Modifier.size(22.dp))
        Spacer(Modifier.size(10.dp))
        Text(note, color = Color(0xFF5C3300), style = MaterialTheme.typography.bodyMedium)
    }
}

/** Model emin değilken sorulan ayırt edici özellik sorusu. */
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun TraitQuestionScreen(s: UiState.TraitQuestion, onAnswer: (Int) -> Unit, onBack: () -> Unit) {
    val names = s.candidates.take(3).map { SpeciesCatalog.find(it.label)?.displayName ?: it.label }
    Scaffold(
        containerColor = Color(0xFFFDFBF7),
        topBar = {
            TopAppBar(
                title = { Text(t("Ayırt Edici Soru"), fontWeight = FontWeight.Bold) },
                navigationIcon = {
                    IconButton(onClick = onBack) {
                        Icon(Icons.AutoMirrored.Filled.ArrowBack, contentDescription = t("Geri"))
                    }
                },
                colors = TopAppBarDefaults.topAppBarColors(
                    containerColor = Color(0xFFE6F0DC),
                    titleContentColor = QGreen,
                    navigationIconContentColor = QGreen,
                ),
            )
        },
    ) { padding ->
        Column(
            Modifier.fillMaxSize().padding(padding).verticalScroll(rememberScrollState()).padding(20.dp),
            verticalArrangement = Arrangement.spacedBy(16.dp),
        ) {
            Text(
                t("Model bu fotoğraflardan emin değil. Olası türler: {0}. Mantarınıza bakarak cevaplarsanız sonuç daralır.", names.joinToString(", ")),
                color = Color(0xFF374151), style = MaterialTheme.typography.bodyMedium,
                modifier = Modifier.fillMaxWidth()
                    .background(Color(0xFFF1F5EC), RoundedCornerShape(14.dp))
                    .padding(14.dp),
            )
            if (s.asked.isNotEmpty()) {
                Text(t("Soru {0} / {1}", s.asked.size + 1, com.burakbaybas.mantartanima.data.Traits.MAX_QUESTIONS),
                    color = Color(0xFF4B5563), style = MaterialTheme.typography.labelLarge)
            }
            Text(
                t(s.key.question),
                fontSize = 22.sp, lineHeight = 30.sp, fontWeight = FontWeight.Bold, color = QGreen,
                modifier = Modifier.fillMaxWidth(), textAlign = TextAlign.Start,
            )
            Spacer(Modifier.height(4.dp))
            Button(
                onClick = { onAnswer(0) },
                modifier = Modifier.fillMaxWidth().height(54.dp),
                colors = ButtonDefaults.buttonColors(containerColor = QGreen),
            ) { Text(t("Evet"), fontSize = 18.sp, fontWeight = FontWeight.Bold) }
            Button(
                onClick = { onAnswer(1) },
                modifier = Modifier.fillMaxWidth().height(54.dp),
                colors = ButtonDefaults.buttonColors(containerColor = QGreen),
            ) { Text(t("Hayır"), fontSize = 18.sp, fontWeight = FontWeight.Bold) }
            OutlinedButton(
                onClick = { onAnswer(2) },
                modifier = Modifier.fillMaxWidth().height(50.dp),
            ) { Text(t("Bilmiyorum"), fontSize = 16.sp) }
        }
    }
}
