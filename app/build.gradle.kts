plugins {
    alias(libs.plugins.android.application)
    alias(libs.plugins.kotlin.android)
    alias(libs.plugins.kotlin.compose)
}

android {
    namespace = "com.burakbaybas.mantartanima"
    compileSdk = 36

    defaultConfig {
        applicationId = "com.fungilens.app"  // Play paket adı (kalıcı); kod paketi (namespace) aynı kalır
        minSdk = 26
        targetSdk = 36  // Google Play: yeni uygulamalar 31 Ağustos 2026'dan beri API 36 hedeflemeli
        // Play'e her yüklemede artmalı: CI'da GitHub çalışma numarası kullanılır
        versionCode = (System.getenv("VERSION_CODE") ?: "1").toInt()
        versionName = System.getenv("VERSION_NAME") ?: "1.0.0"
    }

    // Play yükleme anahtarı yalnızca GitHub gizli değişkenlerinden gelir (depoda anahtar yok)
    val uploadStore = System.getenv("UPLOAD_KEYSTORE_PATH")
    signingConfigs {
        if (uploadStore != null) {
            create("upload") {
                storeFile = file(uploadStore)
                storePassword = System.getenv("UPLOAD_KEYSTORE_PASSWORD")
                keyAlias = "fungilens-upload"
                keyPassword = System.getenv("UPLOAD_KEYSTORE_PASSWORD")
            }
        }
    }

    // Örnek fotoğraflar ornekler_pack modülünde. Play paketi (AAB, -PassetPack) bunları ayrı varlık paketi
    // olarak taşır; doğrudan APK derlemelerinde aynı klasör uygulamanın assets'ine eklenir.
    if (project.hasProperty("assetPack")) {
        assetPacks += listOf(":ornekler_pack")
    } else {
        sourceSets["main"].assets.srcDir("../ornekler_pack/src/main/assets")
    }

    buildTypes {
        release {
            if (uploadStore != null) signingConfig = signingConfigs.getByName("upload")
            // R8: kod küçültme ve karartma (Play "DEX kodu optimizasyonu" uyarısı)
            isMinifyEnabled = true
            proguardFiles(
                getDefaultProguardFile("proguard-android-optimize.txt"),
                "proguard-rules.pro"
            )
        }
        // Yayın sürümüyle aynı R8 ayarları, hata ayıklama anahtarıyla imzalı: telefonda denemek için
        create("kucultulmus") {
            initWith(getByName("release"))
            signingConfig = signingConfigs.getByName("debug")
            applicationIdSuffix = ".kucuk"
            matchingFallbacks += listOf("release")
        }
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    kotlinOptions {
        jvmTarget = "17"
    }
    buildFeatures {
        compose = true
    }
    testOptions {
        // Birim testlerde Android sınıflarının boş gövdeleri hata vermesin (testler Android'e dokunmaz)
        unitTests.isReturnDefaultValues = true
    }
    androidResources {
        // TFLite modeli sıkıştırılmamalı, yoksa belleğe eşlenemez
        noCompress += "tflite"
    }
}

dependencies {
    implementation(libs.androidx.core.ktx)
    implementation(libs.androidx.lifecycle.runtime.ktx)
    implementation(libs.androidx.lifecycle.viewmodel.compose)
    implementation(libs.androidx.activity.compose)
    implementation(platform(libs.androidx.compose.bom))
    implementation(libs.androidx.ui)
    implementation(libs.androidx.ui.graphics)
    implementation(libs.androidx.ui.tooling.preview)
    implementation(libs.androidx.material3)
    implementation(libs.androidx.material.icons.extended)
    implementation(libs.coil.compose)
    implementation(libs.tensorflow.lite)
    // Bulgu haritası: OpenStreetMap tabanlı, API anahtarı gerektirmez
    implementation("org.osmdroid:osmdroid-android:6.1.20")
    debugImplementation(libs.androidx.ui.tooling)
    testImplementation("junit:junit:4.13.2")
}
