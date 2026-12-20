package com.burakbaybas.mantartanima.ui

import android.Manifest
import android.annotation.SuppressLint
import android.content.Context
import android.content.pm.PackageManager
import android.graphics.Bitmap
import android.graphics.Canvas
import android.graphics.Paint
import android.graphics.Path
import android.graphics.RectF
import android.graphics.drawable.BitmapDrawable
import android.hardware.Sensor
import android.hardware.SensorEvent
import android.hardware.SensorEventListener
import android.hardware.SensorManager
import android.location.Location
import android.location.LocationListener
import android.location.LocationManager
import android.os.Looper
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Close
import androidx.compose.material.icons.filled.MyLocation
import androidx.compose.material.icons.filled.Navigation
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.Card
import androidx.compose.material3.CardDefaults
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.SmallFloatingActionButton
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.rotate
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.toArgb
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.viewinterop.AndroidView
import androidx.core.content.ContextCompat
import coil.compose.AsyncImage
import com.burakbaybas.mantartanima.data.Edibility
import com.burakbaybas.mantartanima.data.HistoryEntry
import com.burakbaybas.mantartanima.PhotoAngle
import com.burakbaybas.mantartanima.data.SpeciesCatalog
import com.burakbaybas.mantartanima.data.pct
import com.burakbaybas.mantartanima.data.t
import org.osmdroid.config.Configuration
import org.osmdroid.tileprovider.tilesource.XYTileSource
import org.osmdroid.util.BoundingBox
import org.osmdroid.util.GeoPoint
import org.osmdroid.views.CustomZoomButtonsController
import org.osmdroid.views.MapView
import org.osmdroid.views.overlay.Marker
import org.osmdroid.views.overlay.mylocation.GpsMyLocationProvider
import org.osmdroid.views.overlay.mylocation.MyLocationNewOverlay
import java.io.File
import kotlin.math.roundToInt

/** Arazi haritası (OpenTopoMap): eş yükselti eğrileri ve patikalar. Görülen paftalar cihazda önbelleğe alınır. */
private val TOPO = XYTileSource(
    "OpenTopoMap", 0, 17, 256, ".png",
    arrayOf("https://a.tile.opentopomap.org/", "https://b.tile.opentopomap.org/", "https://c.tile.opentopomap.org/"),
    "© OpenStreetMap katkıcıları, SRTM | © OpenTopoMap (CC-BY-SA)",
)

private fun hasLocation(ctx: Context) =
    ContextCompat.checkSelfPermission(ctx, Manifest.permission.ACCESS_FINE_LOCATION) == PackageManager.PERMISSION_GRANTED ||
        ContextCompat.checkSelfPermission(ctx, Manifest.permission.ACCESS_COARSE_LOCATION) == PackageManager.PERMISSION_GRANTED

/** Yenilebilirlik renginde, içinde beyaz mantar çizimi olan yuvarlak işaret. */
private fun markerIcon(ctx: Context, color: Int, deadly: Boolean): BitmapDrawable {
    val d = ctx.resources.displayMetrics.density
    val s = (40 * d).toInt()
    val bmp = Bitmap.createBitmap(s, s, Bitmap.Config.ARGB_8888)
    val c = Canvas(bmp)
    val p = Paint(Paint.ANTI_ALIAS_FLAG)
    val r = s / 2f
    p.color = android.graphics.Color.WHITE; c.drawCircle(r, r, r, p)
    p.color = color; c.drawCircle(r, r, r - (if (deadly) 2.5f else 3.5f) * d, p)
    p.color = android.graphics.Color.WHITE
    c.drawArc(RectF(r - 11 * d, r - 10 * d, r + 11 * d, r + 6 * d), 180f, 180f, true, p) // şapka
    val stem = Path().apply {
        moveTo(r - 4 * d, r - 2 * d); lineTo(r + 4 * d, r - 2 * d)
        lineTo(r + 5 * d, r + 10 * d); lineTo(r - 5 * d, r + 10 * d); close()
    }
    c.drawPath(stem, p) // sap
    return BitmapDrawable(ctx.resources, bmp)
}

private fun distanceText(m: Float) = if (m < 1000) "${m.roundToInt()} m" else "%.1f km".format(m / 1000f)

/**
 * Geçmişteki bulguları haritada gösterir. "Buraya git" ile seçilen noktaya yön oku ve mesafe gösterilir;
 * bu kısım yalnızca GPS ve pusula kullandığı için internet olmadan da çalışır.
 */
@SuppressLint("MissingPermission")
@Composable
fun FindsMap(entries: List<HistoryEntry>, onOpen: (HistoryEntry) -> Unit, modifier: Modifier = Modifier) {
    val ctx = LocalContext.current
    val located = remember(entries) { entries.filter { it.place != null } }
    var selected by remember { mutableStateOf<HistoryEntry?>(null) }
    var target by remember { mutableStateOf<HistoryEntry?>(null) }
    var permission by remember { mutableStateOf(hasLocation(ctx)) }
    var myLoc by remember { mutableStateOf<Location?>(null) }
    var heading by remember { mutableStateOf(0f) }
    var mapRef by remember { mutableStateOf<MapView?>(null) }
    val launcher = rememberLauncherForActivityResult(ActivityResultContracts.RequestMultiplePermissions()) {
        permission = hasLocation(ctx)
    }

    // Konum (GPS) ve pusula: yön bulma için, internetsiz çalışır
    DisposableEffect(permission) {
        val lm = ctx.getSystemService(Context.LOCATION_SERVICE) as LocationManager
        val sm = ctx.getSystemService(Context.SENSOR_SERVICE) as SensorManager
        val listener = LocationListener { myLoc = it }
        val sensorListener = object : SensorEventListener {
            val rot = FloatArray(9); val ori = FloatArray(3)
            override fun onSensorChanged(e: SensorEvent) {
                SensorManager.getRotationMatrixFromVector(rot, e.values)
                SensorManager.getOrientation(rot, ori)
                heading = Math.toDegrees(ori[0].toDouble()).toFloat()
            }
            override fun onAccuracyChanged(s: Sensor?, a: Int) {}
        }
        if (permission) {
            for (prov in listOf(LocationManager.GPS_PROVIDER, LocationManager.NETWORK_PROVIDER)) {
                runCatching {
                    if (lm.isProviderEnabled(prov)) {
                        lm.getLastKnownLocation(prov)?.let { if (myLoc == null) myLoc = it }
                        lm.requestLocationUpdates(prov, 2000L, 2f, listener, Looper.getMainLooper())
                    }
                }
            }
        }
        sm.getDefaultSensor(Sensor.TYPE_ROTATION_VECTOR)?.let { sm.registerListener(sensorListener, it, SensorManager.SENSOR_DELAY_UI) }
        onDispose {
            runCatching { lm.removeUpdates(listener) }
            sm.unregisterListener(sensorListener)
        }
    }

    Box(modifier.fillMaxSize()) {
        AndroidView(
            modifier = Modifier.fillMaxSize(),
            factory = { c ->
                Configuration.getInstance().apply {
                    userAgentValue = c.packageName
                    osmdroidBasePath = File(c.filesDir, "harita")
                    osmdroidTileCache = File(c.cacheDir, "harita_paftalar")
                    tileFileSystemCacheMaxBytes = 300L * 1024 * 1024 // gezilen bölgeler çevrimdışı için saklanır
                }
                MapView(c).apply {
                    setTileSource(TOPO)
                    setMultiTouchControls(true)
                    zoomController.setVisibility(CustomZoomButtonsController.Visibility.NEVER)
                    isTilesScaledToDpi = true
                    minZoomLevel = 3.0
                    located.forEach { e ->
                        val p = e.place!!
                        val sp = e.predictions.firstOrNull()?.let { SpeciesCatalog.find(it.label) }
                        val col = sp?.edibility?.style?.color?.toArgb() ?: android.graphics.Color.GRAY
                        overlays.add(Marker(this).apply {
                            position = GeoPoint(p.lat, p.lon)
                            icon = markerIcon(c, col, sp?.edibility == Edibility.DEADLY)
                            setAnchor(Marker.ANCHOR_CENTER, Marker.ANCHOR_CENTER)
                            title = sp?.latinName
                            setOnMarkerClickListener { _, _ -> selected = e; true }
                        })
                    }
                    if (hasLocation(c)) {
                        overlays.add(MyLocationNewOverlay(GpsMyLocationProvider(c), this).apply { enableMyLocation() })
                    }
                    val pts = located.map { GeoPoint(it.place!!.lat, it.place.lon) }
                    post {
                        when {
                            pts.size >= 2 -> zoomToBoundingBox(BoundingBox.fromGeoPoints(pts).increaseByScale(1.4f), false)
                            pts.size == 1 -> { controller.setZoom(15.0); controller.setCenter(pts[0]) }
                            else -> { controller.setZoom(6.0); controller.setCenter(GeoPoint(39.0, 35.0)) }
                        }
                    }
                    mapRef = this
                }
            },
            onRelease = { it.onDetach() },
        )

        // Harita lisansı gereği kaynak gösterimi
        Text(
            "© OpenStreetMap katkıcıları · © OpenTopoMap (CC-BY-SA)",
            fontSize = 10.sp, color = Color(0xFF33373D),
            modifier = Modifier.align(Alignment.BottomStart).background(Color.White.copy(alpha = 0.75f)).padding(horizontal = 6.dp, vertical = 2.dp),
        )

        // Konumuma git
        SmallFloatingActionButton(
            onClick = {
                if (!permission) launcher.launch(arrayOf(Manifest.permission.ACCESS_FINE_LOCATION, Manifest.permission.ACCESS_COARSE_LOCATION))
                else myLoc?.let { mapRef?.controller?.animateTo(GeoPoint(it.latitude, it.longitude), 16.0, 600L) }
            },
            containerColor = Color.White, contentColor = HGreen,
            modifier = Modifier.align(Alignment.TopEnd).padding(12.dp),
        ) { Icon(Icons.Filled.MyLocation, t("Konumum")) }

        if (located.isEmpty()) {
            Card(
                Modifier.align(Alignment.TopCenter).padding(top = 12.dp, start = 16.dp, end = 72.dp),
                colors = CardDefaults.cardColors(containerColor = Color.White),
            ) {
                Text(t("Haritada gösterilecek konumlu kayıt yok."), Modifier.padding(12.dp), fontSize = 13.sp)
            }
        }

        val nav = target
        if (nav != null) {
            NavigationPanel(nav, myLoc, heading, permission,
                onAskPermission = { launcher.launch(arrayOf(Manifest.permission.ACCESS_FINE_LOCATION, Manifest.permission.ACCESS_COARSE_LOCATION)) },
                onClose = { target = null },
                modifier = Modifier.align(Alignment.BottomCenter))
        } else selected?.let { e ->
            FindCard(e, myLoc, onOpen = { onOpen(e) }, onNavigate = { target = e; selected = null }, onClose = { selected = null },
                modifier = Modifier.align(Alignment.BottomCenter))
        }
    }
}

@Composable
private fun FindCard(
    e: HistoryEntry, myLoc: Location?, onOpen: () -> Unit, onNavigate: () -> Unit, onClose: () -> Unit, modifier: Modifier,
) {
    val top = e.predictions.firstOrNull()
    val sp = top?.let { SpeciesCatalog.find(it.label) }
    Card(
        modifier.fillMaxWidth().padding(12.dp).padding(bottom = 14.dp),
        colors = CardDefaults.cardColors(containerColor = Color.White),
        elevation = CardDefaults.cardElevation(6.dp),
    ) {
        Column(Modifier.padding(12.dp)) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                AsyncImage(
                    model = e.photos[PhotoAngle.SIDE] ?: e.photos.values.firstOrNull(), contentDescription = null,
                    contentScale = ContentScale.Crop, modifier = Modifier.size(64.dp).clip(RoundedCornerShape(10.dp)),
                )
                Spacer(Modifier.width(10.dp))
                Column(Modifier.weight(1f)) {
                    Text(sp?.latinName ?: "-", fontStyle = FontStyle.Italic, fontWeight = FontWeight.Bold)
                    sp?.let { Text("${it.edibility.style.label} · ${pct(top.confidence)}", color = it.edibility.style.color, fontSize = 13.sp, fontWeight = FontWeight.SemiBold) }
                    Text(formatDate(e.time), fontSize = 12.sp, color = Color(0xFF4B5563))
                    val p = e.place
                    if (p != null && myLoc != null) {
                        val r = FloatArray(1)
                        Location.distanceBetween(myLoc.latitude, myLoc.longitude, p.lat, p.lon, r)
                        Text(t("Uzaklık: {0}", distanceText(r[0])), fontSize = 12.sp, color = Color(0xFF4B5563))
                    }
                }
                IconButton(onClick = onClose) { Icon(Icons.Filled.Close, t("Kapat")) }
            }
            Spacer(Modifier.height(8.dp))
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                OutlinedButton(onClick = onOpen, modifier = Modifier.weight(1f)) { Text(t("Sonucu aç")) }
                Button(onClick = onNavigate, modifier = Modifier.weight(1f), colors = ButtonDefaults.buttonColors(containerColor = HGreen)) {
                    Icon(Icons.Filled.Navigation, null, Modifier.size(18.dp)); Spacer(Modifier.width(6.dp)); Text(t("Buraya git"))
                }
            }
        }
    }
}

/** Yön oku ve kalan mesafe: telefonun GPS'i ve pusulasıyla, internet olmadan çalışır. */
@Composable
private fun NavigationPanel(
    e: HistoryEntry, myLoc: Location?, heading: Float, permission: Boolean,
    onAskPermission: () -> Unit, onClose: () -> Unit, modifier: Modifier,
) {
    val p = e.place ?: return
    val sp = e.predictions.firstOrNull()?.let { SpeciesCatalog.find(it.label) }
    Card(
        modifier.fillMaxWidth().padding(12.dp).padding(bottom = 14.dp),
        colors = CardDefaults.cardColors(containerColor = Color(0xFF1F4A28)),
        elevation = CardDefaults.cardElevation(6.dp),
    ) {
        Row(Modifier.padding(14.dp), verticalAlignment = Alignment.CenterVertically) {
            if (!permission) {
                Column(Modifier.weight(1f)) {
                    Text(t("Yön bulmak için konum izni gerekiyor."), color = Color.White)
                    Spacer(Modifier.height(6.dp))
                    Button(onClick = onAskPermission, colors = ButtonDefaults.buttonColors(containerColor = Color.White, contentColor = HGreen)) {
                        Text(t("İzin ver"))
                    }
                }
            } else if (myLoc == null) {
                Text(t("Konumunuz bulunuyor… Açık alanda GPS daha hızlı bulur."), color = Color.White, modifier = Modifier.weight(1f))
            } else {
                val r = FloatArray(2)
                Location.distanceBetween(myLoc.latitude, myLoc.longitude, p.lat, p.lon, r)
                val arrow = r[1] - heading
                Icon(
                    Icons.Filled.Navigation, null, tint = Color.White,
                    modifier = Modifier.size(64.dp).rotate(arrow),
                )
                Spacer(Modifier.width(14.dp))
                Column(Modifier.weight(1f)) {
                    Text(distanceText(r[0]), color = Color.White, fontSize = 28.sp, fontWeight = FontWeight.ExtraBold)
                    Text(sp?.latinName ?: "", color = Color(0xFFD6F0BE), fontStyle = FontStyle.Italic, fontSize = 14.sp)
                    Text(t("Telefonu yere paralel tutun; ok hedefi gösterir."), color = Color(0xFFD6F0BE), fontSize = 12.sp)
                }
            }
            IconButton(onClick = onClose) { Icon(Icons.Filled.Close, t("Kapat"), tint = Color.White) }
        }
    }
}
