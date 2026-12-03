package com.burakbaybas.mantartanima

import com.burakbaybas.mantartanima.data.EmergencyNumbers
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Test

/** Ülkeye göre acil ve zehir danışma numaraları (EmergencyNumbers.kt). */
class EmergencyNumbersTest {
    @Test fun turkeyHas112And114() {
        val n = EmergencyNumbers.numbersFor("tr")
        assertEquals("TR", n.country)
        assertEquals("112", n.emergency)
        assertEquals("114", n.poison)
    }

    @Test fun knownCountries() {
        assertEquals("911", EmergencyNumbers.numbersFor("US").emergency)
        assertEquals("999", EmergencyNumbers.numbersFor("GB").emergency)
        assertEquals("144", EmergencyNumbers.numbersFor("CH").emergency)
        assertEquals("145", EmergencyNumbers.numbersFor("CH").poison)
        assertEquals("000", EmergencyNumbers.numbersFor("AU").emergency)
        assertEquals("119", EmergencyNumbers.numbersFor("JP").emergency)
    }

    @Test fun noPoisonLineWhereThereIsNoNationalOne() {
        assertEquals("112", EmergencyNumbers.numbersFor("DE").emergency)
        assertNull(EmergencyNumbers.numbersFor("DE").poison)
    }

    @Test fun unknownCountryFallsBackTo112() {
        assertEquals("112", EmergencyNumbers.numbersFor("ZZ").emergency)
        assertEquals("112", EmergencyNumbers.numbersFor("").emergency)
        assertNull(EmergencyNumbers.numbersFor("ZZ").poison)
    }

    // Ülke seçimi uygulama dilinden bağımsızdır; yalnızca konum, şebeke, SIM ve bölge ayarına bakılır.
    @Test fun freshLocationWinsOverEverything() {
        assertEquals("DE", EmergencyNumbers.chooseCountry("de", "tr", "tr", "TR"))
    }

    @Test fun travellerWithoutLocationGetsTheNetworkCountry() {
        // Türk SIM'li telefon Almanya'da dolaşımda, konum izni yok: Almanya
        assertEquals("DE", EmergencyNumbers.chooseCountry(null, "de", "tr", "TR"))
    }

    @Test fun fallsBackToSimThenRegion() {
        assertEquals("TR", EmergencyNumbers.chooseCountry(null, "", "tr", "US"))
        assertEquals("US", EmergencyNumbers.chooseCountry(null, null, null, "US"))
        assertEquals(null, EmergencyNumbers.chooseCountry(null, "", " ", "1"))
    }
}
