/*
 * Copyright 2026 The Android Open Source Project
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *     https://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */

package org.skillpack.mobil.sunucu

import android.util.Base64
import java.net.HttpURLConnection
import java.net.URL
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.delay
import kotlinx.coroutines.withContext
import org.json.JSONArray
import org.json.JSONObject
import org.skillpack.mobil.BuildConfig

/**
 * Skillpack sunucusunun HTTP API'si (skillchain/sunucu.py). Sunucu yalnız bilgisayarın geri döngü
 * adresinde dinler; emülatörde bu adres 10.0.2.2'dir. Uygulama sunucuyu dışarı açmaz.
 */
object SkillpackSunucu {
    private val adres = BuildConfig.SKILLPACK_SUNUCU
    private val anahtar = BuildConfig.SKILLPACK_ANAHTAR

    /** divkit-cevap işini koşturur ve DivKit belgesini (templates + card) metin olarak döndürür. */
    suspend fun divkitCevap(
        sablon: String,
        guven: String,
        baslik: String? = null,
        metin: String? = null,
        satirlar: List<String>? = null,
    ): String = withContext(Dispatchers.IO) {
        val girdiler = JSONObject()
            .put("sablon", sablon)
            .put("baslik", baslik ?: JSONObject.NULL)
            .put("metin", metin ?: JSONObject.NULL)
            .put("satirlar", satirlar?.let { JSONArray(it) } ?: JSONObject.NULL)
            .put("guven", guven)
        val govde = JSONObject().put("is", "divkit-cevap").put("girdiler", girdiler)
        belgeyiBekle(istek("POST", "/v1/kosular", govde.toString()).getString("kosu_id"))
    }

    /**
     * Mesajı dil katmanına verir (POST /v1/dil). Zinciri dil katmanı seçer; cevabı sunucu K/Z/B etiketiyle
     * DivKit şablonuna yerleştirir.
     */
    suspend fun dilCevap(mesaj: String): String = withContext(Dispatchers.IO) {
        val govde = JSONObject().put("mesaj", mesaj)
        belgeyiBekle(istek("POST", "/v1/dil", govde.toString()).getString("kosu_id"))
    }

    private suspend fun belgeyiBekle(kosuId: String): String {
        var durum = "kuyrukta"
        for (i in 0 until 60) {
            durum = istek("GET", "/v1/kosular/$kosuId", null).getString("durum")
            if (durum != "kuyrukta" && durum != "calisiyor") break
            delay(500)
        }
        check(durum == "tamamlandi") { "koşu durumu: $durum" }
        val cikti = istek("GET", "/v1/kosular/$kosuId/sonuc", null)
            .getJSONObject("ciktilar").getJSONObject("divkit")
        return String(Base64.decode(cikti.getString("icerik_base64"), Base64.DEFAULT), Charsets.UTF_8)
    }

    private fun istek(yontem: String, yol: String, govde: String?): JSONObject {
        val baglanti = URL(adres + yol).openConnection() as HttpURLConnection
        try {
            baglanti.requestMethod = yontem
            // Telefonda sunucu yoksa beklemeden cihazdaki eşlemeye geçilsin.
            baglanti.connectTimeout = 3000
            baglanti.setRequestProperty("Authorization", "Bearer $anahtar")
            if (govde != null) {
                baglanti.doOutput = true
                baglanti.setRequestProperty("Content-Type", "application/json")
                baglanti.outputStream.use { it.write(govde.toByteArray(Charsets.UTF_8)) }
            }
            val kod = baglanti.responseCode
            val akis = if (kod in 200..299) baglanti.inputStream else baglanti.errorStream
            val metin = akis?.bufferedReader(Charsets.UTF_8)?.use { it.readText() } ?: ""
            check(kod in 200..299) { "sunucu $kod: $metin" }
            return JSONObject(metin)
        } finally {
            baglanti.disconnect()
        }
    }
}
