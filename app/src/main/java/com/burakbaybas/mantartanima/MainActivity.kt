package com.burakbaybas.mantartanima

import com.burakbaybas.mantartanima.data.t
import android.net.Uri
import kotlinx.coroutines.launch
import androidx.lifecycle.lifecycleScope
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.BackHandler
import androidx.activity.compose.setContent
import androidx.activity.SystemBarStyle
import androidx.activity.enableEdgeToEdge
import androidx.compose.runtime.Composable
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.platform.LocalContext
import androidx.lifecycle.viewmodel.compose.viewModel
import com.burakbaybas.mantartanima.ui.Disclaimer
import com.burakbaybas.mantartanima.ui.DisclaimerScreen
import com.burakbaybas.mantartanima.ui.ErrorScreen
import com.burakbaybas.mantartanima.ui.HistoryInfoCard
import com.burakbaybas.mantartanima.ui.HistoryScreen
import com.burakbaybas.mantartanima.ui.HomeScreen
import com.burakbaybas.mantartanima.ui.TutorialScreen
import com.burakbaybas.mantartanima.ui.Tutorial
import com.burakbaybas.mantartanima.ui.ResultScreen
import com.burakbaybas.mantartanima.ui.ScanScreen
import com.burakbaybas.mantartanima.ui.QuizScreen
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.WindowInsets
import androidx.compose.foundation.layout.consumeWindowInsets
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.outlined.MenuBook
import androidx.compose.material.icons.outlined.EmojiEvents
import androidx.compose.material.icons.outlined.History
import androidx.compose.material.icons.outlined.GridView
import androidx.compose.material.icons.outlined.PhotoCamera
import androidx.compose.material3.Icon
import androidx.compose.material3.NavigationBar
import androidx.compose.material3.NavigationBarItem
import androidx.compose.material3.NavigationBarItemDefaults
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.burakbaybas.mantartanima.ui.AtlasScreen
import com.burakbaybas.mantartanima.data.HistoryEntry
import com.burakbaybas.mantartanima.ui.theme.MantarTanimaTheme

class MainActivity : ComponentActivity() {
    /** Uygulama her öne geldiğinde acil numaraların ülkesi yeniden belirlenir (yolculukta kapatılmasa da güncel kalsın). */
    override fun onResume() {
        super.onResume()
        lifecycleScope.launch {
            com.burakbaybas.mantartanima.data.EmergencyNumbers.refresh(this@MainActivity)
        }
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge(
            statusBarStyle = SystemBarStyle.light(android.graphics.Color.TRANSPARENT, android.graphics.Color.TRANSPARENT),
            navigationBarStyle = SystemBarStyle.light(android.graphics.Color.TRANSPARENT, android.graphics.Color.TRANSPARENT),
        )
        setContent {
            MantarTanimaTheme {
              val context = LocalContext.current
              // Dil geçişi: önce geçiş ekranı belirir, arkada dil değişip ekranlar yeni dille kurulur, sonra ekran kaybolur
              val switching = com.burakbaybas.mantartanima.data.I18n.switching
              LaunchedEffect(switching) {
                  if (switching != null) {
                      kotlinx.coroutines.delay(260)
                      com.burakbaybas.mantartanima.data.I18n.set(context, switching)
                      kotlinx.coroutines.delay(450)
                      com.burakbaybas.mantartanima.data.I18n.switching = null
                  }
              }
              Box(Modifier.fillMaxSize()) {
              androidx.compose.runtime.key(com.burakbaybas.mantartanima.data.I18n.lang) {
                var langChosen by remember {
                    com.burakbaybas.mantartanima.data.I18n.init(context)
                    com.burakbaybas.mantartanima.data.EmergencyNumbers.init(context)
                    mutableStateOf(com.burakbaybas.mantartanima.data.I18n.isChosen(context))
                }
                var accepted by remember { mutableStateOf(Disclaimer.isAccepted(context)) }
                var countryChosen by remember {
                    com.burakbaybas.mantartanima.data.Region.load(context)
                    mutableStateOf(com.burakbaybas.mantartanima.data.Region.isChosen(context))
                }
                if (!langChosen) {
                    com.burakbaybas.mantartanima.ui.LanguageScreen(onChosen = { langChosen = true })
                } else if (!countryChosen) {
                    com.burakbaybas.mantartanima.ui.CountryScreen(onChosen = { countryChosen = true })
                } else if (!accepted) {
                    DisclaimerScreen(onAccept = {
                        Disclaimer.accept(context)
                        accepted = true
                    })
                } else {
                    var showTutorial by remember { mutableStateOf(false) }  // rehber yalnızca "Nasıl kullanılır?" ile açılır
                    if (showTutorial) {
                        BackHandler { Tutorial.markSeen(context); showTutorial = false }
                        TutorialScreen(onDone = { Tutorial.markSeen(context); showTutorial = false })
                    } else {
                        AppContent(onOpenTutorial = { showTutorial = true })
                    }
                }
              }
              com.burakbaybas.mantartanima.ui.LanguageSwitchOverlay()
              }
            }
        }
    }
}

@Composable
private fun AppContent(onOpenTutorial: () -> Unit = {}) {
    val vm: MainViewModel = viewModel()
    val state by vm.state.collectAsState()
    val photos by vm.photos.collectAsState()
    val history by vm.history.collectAsState()
    val plantMode by vm.plantMode.collectAsState()
    // Alt menü: 0 Keşfet, 1 Geçmiş, 2 Atlas, 4 Ekstralar, 3 Kendini Sına (sırası listede)
    var tab by rememberSaveable { mutableIntStateOf(0) }
    LaunchedEffect(state, plantMode) {
        when {
            state is UiState.History -> tab = 1
            plantMode || state is UiState.Extras || state is UiState.PlantAtlas -> if (tab < 2 || tab == 4) tab = 4
            (tab == 1 || tab == 4) && state is UiState.Home -> tab = 0
        }
    }
    val showBar = tab == 2 || tab == 3 || state is UiState.Home || state is UiState.History || state is UiState.Extras || state is UiState.PlantAtlas

    BackHandler(enabled = tab == 2 || tab == 3) { tab = 0 }
    BackHandler(enabled = (tab < 2 || tab == 4) && (state !is UiState.Home || plantMode)) { vm.back() }

    Scaffold(
        containerColor = Color(0xFFF7FAF5),
        contentWindowInsets = WindowInsets(0),
        bottomBar = {
            if (showBar) {
                NavigationBar(containerColor = Color.White, tonalElevation = 4.dp) {
                    val items = listOf(
                        Triple(t("Keşfet"), Icons.Outlined.PhotoCamera, 0),
                        Triple(t("Geçmiş"), Icons.Outlined.History, 1),
                        Triple(t("Atlas"), Icons.AutoMirrored.Outlined.MenuBook, 2),
                        Triple(t("Ekstralar"), Icons.Outlined.GridView, 4),
                        Triple(t("Kendini Sına"), Icons.Outlined.EmojiEvents, 3),
                    )
                    items.forEach { (label, icon, i) ->
                        NavigationBarItem(
                            selected = tab == i,
                            onClick = {
                                tab = i
                                when (i) {
                                    0 -> vm.goMainHome()
                                    1 -> vm.openHistory()
                                    4 -> vm.openExtras()
                                }
                            },
                            icon = { Icon(icon, label) },
                            label = { Text(label, fontSize = 11.sp, maxLines = 1) },
                            colors = NavigationBarItemDefaults.colors(
                                selectedIconColor = Color(0xFF17502A), selectedTextColor = Color(0xFF17502A),
                                indicatorColor = Color(0xFFDDEBD5),
                            ),
                        )
                    }
                }
            }
        },
    ) { pad ->
        Box(Modifier.fillMaxSize().padding(pad).consumeWindowInsets(pad)) {
            when (tab) {
                2 -> AtlasScreen()
                3 -> QuizScreen(onBack = { tab = 0 })
                else -> MainContent(vm, state, photos, history, onOpenTutorial, plantMode)
            }
        }
    }
}

@Composable
private fun MainContent(
    vm: MainViewModel,
    state: UiState,
    photos: Map<PhotoAngle, Uri>,
    history: List<HistoryEntry>,
    onOpenTutorial: () -> Unit,
    plantMode: Boolean,
) {
    when (val s = state) {
        UiState.Extras -> com.burakbaybas.mantartanima.ui.ExtrasScreen(
            onBack = vm::back,
            onPlant = vm::openPlantMode,
            onPlantAtlas = vm::openPlantAtlas,
            onMap = vm::openHistoryMap,
        )
        UiState.PlantAtlas -> AtlasScreen(pathogens = true, onBack = vm::back)
        UiState.Home -> HomeScreen(
            plantMode = plantMode,
            plantReady = com.burakbaybas.mantartanima.data.Pathogens.modelReady,
            onOpenExtras = vm::openExtras,
            onExitPlant = vm::back,
            onOpenTutorial = onOpenTutorial,
            photos = photos,
            photoIssues = vm.photoIssues.collectAsState().value,
            isDemo = vm.isDemo,
            onPhotoSelected = vm::setPhoto,
            onPhotoRemoved = vm::removePhoto,
            onAnalyze = vm::analyze,
            historyCount = history.size,
            onOpenHistory = vm::openHistory,
        )
        is UiState.Analyzing -> ScanScreen(photos, s.found)
        is UiState.Result -> ResultScreen(
            photos = photos,
            predictions = s.predictions,
            isDemo = s.isDemo,
            onBack = vm::backToHome,
            onStartOver = vm::startOver,
            infoCard = if (s.note != null) ({ com.burakbaybas.mantartanima.ui.AnswerNoteCard(s.note) }) else null,
            genus = s.genus,
        )
        is UiState.TraitQuestion -> com.burakbaybas.mantartanima.ui.TraitQuestionScreen(
            s = s,
            onAnswer = vm::answerTrait,
            onBack = vm::backToHome,
        )
        is UiState.Question -> com.burakbaybas.mantartanima.ui.QuestionScreen(
            s = s,
            onAnswer = vm::answerQuestion,
            onBack = vm::backToHome,
        )
        is UiState.NoMushroom -> ResultScreen(
            photos = photos,
            predictions = emptyList(),
            isDemo = false,
            onBack = vm::backToHome,
            onStartOver = vm::startOver,
            noMushroom = s,
            onShowAnyway = vm::showAnyway,
        )
        is UiState.Mismatch -> ResultScreen(
            photos = photos,
            predictions = emptyList(),
            isDemo = false,
            onBack = vm::backToHome,
            onStartOver = vm::startOver,
            mismatch = s.guesses,
        )
        is UiState.Error -> ErrorScreen(message = s.message, onBack = vm::backToHome)
        UiState.History -> HistoryScreen(
            initialMap = androidx.compose.runtime.remember { vm.historyStartsWithMap.also { vm.historyStartsWithMap = false } },
            entries = history,
            onBack = vm::backToHome,
            onOpen = vm::openHistoryEntry,
            onDelete = vm::deleteHistoryEntry,
            onDeleteMany = vm::deleteHistoryEntries,
        )
        is UiState.HistoryDetail -> ResultScreen(
            photos = s.entry.photos.mapValues { Uri.fromFile(it.value) },
            predictions = s.entry.predictions,
            isDemo = false,
            onBack = vm::openHistory,
            onStartOver = vm::startOver,
            infoCard = { HistoryInfoCard(s.entry) },
            fromHistory = true,
        )
    }
}
