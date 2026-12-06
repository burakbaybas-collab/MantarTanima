// Türlerin örnek fotoğrafları (Atlas, benzer türler, tarama ekranı). Play'de "kurulumla gelen" (install-time)
// varlık paketi olarak dağıtılır: uygulamayla birlikte tek seferde iner, internetsiz çalışır ve AAB'nin
// 200 MB'lık temel modül sınırına sayılmaz. Uygulama dosyalara yine context.assets ile erişir.
plugins {
    id("com.android.asset-pack")
}

assetPack {
    packName.set("ornekler_pack")
    dynamicDelivery {
        deliveryType.set("install-time")
    }
}
