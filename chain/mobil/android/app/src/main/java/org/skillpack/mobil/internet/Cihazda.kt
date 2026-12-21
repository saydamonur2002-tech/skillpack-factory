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

package org.skillpack.mobil.internet

import android.content.Context
import java.io.ByteArrayOutputStream
import java.net.HttpURLConnection
import java.net.URL
import java.net.URLEncoder
import java.util.Locale
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import kotlinx.serialization.json.JsonObject
import kotlinx.serialization.json.jsonArray
import kotlinx.serialization.json.jsonObject
import kotlinx.serialization.json.jsonPrimitive

/**
 * Sunucuya ulaşılamadığında (telefonda) mesaj cihazda karşılanır: mesajın ilk sözcüğü paketin 6 katmanlı kaynak
 * listesiyle internetten eşlenir. 1-5. katmanda bulunmazsa 6. katman genel internettir: sözcük, Google aramasıyla
 * genel internette açılacak bir bağlantı olarak verilir (gündelik). Sözcük seçimi (ilk sözcük) prototipin kararıdır.
 */
object Cihazda {
    private const val SURE_MS = 8000

    private val getirici = InternetEsle.Getirici { adres ->
        try {
            val b = URL(adres).openConnection() as HttpURLConnection
            try {
                b.instanceFollowRedirects = false
                b.connectTimeout = SURE_MS
                b.readTimeout = SURE_MS
                b.setRequestProperty("User-Agent", "skillpack-dil-internet-esle/0.1.0")
                val kod = b.responseCode
                if (kod != 200) return@Getirici kod to ByteArray(0)
                val cikis = ByteArrayOutputStream()
                b.inputStream.use { giris ->
                    val tampon = ByteArray(8192)
                    while (cikis.size() <= InternetEsle.AZAMI_GOVDE) {
                        val n = giris.read(tampon)
                        if (n < 0) break
                        cikis.write(tampon, 0, n)
                    }
                }
                kod to cikis.toByteArray()
            } finally {
                b.disconnect()
            }
        } catch (e: Exception) {
            null
        }
    }

    /** Mesajın ilk sözcüğü: küçük harf, baştaki ve sondaki harf/rakam dışı işaretler atılır, en çok 64 kod noktası. */
    fun sozcuk(mesaj: String): String? = mesaj.split(Regex("\\s+"))
        .map { it.lowercase(Locale.ROOT).trim { c -> !c.isLetterOrDigit() } }
        .firstOrNull { it.isNotEmpty() && it.none { c -> c in " /?#&" } }
        ?.let { s -> if (s.codePointCount(0, s.length) > 64) s.substring(0, s.offsetByCodePoints(0, 64)) else s }

    suspend fun cevap(context: Context, mesaj: String): String = withContext(Dispatchers.IO) {
        val s = sozcuk(mesaj) ?: return@withContext "Bilmiyorum: mesajda sözcük yok."
        val liste = context.assets.open("internet-esle/kaynak-katmanlari.txt").use {
            InternetEsle.kaynaklariOku(it.readBytes().toString(Charsets.UTF_8))
        }
        metin(InternetEsle.ara(s, null, liste, getirici))
    }

    fun metin(sonuc: JsonObject): String {
        val s = sonuc.getValue("sozcuk").jsonPrimitive.content
        val durum = sonuc.getValue("durum").jsonPrimitive.content
        val denenen = sonuc.getValue("denenen").jsonArray.joinToString("\n") {
            val o = it.jsonObject
            "  katman ${o.getValue("katman").jsonPrimitive.content}: ${o.getValue("sonuc").jsonPrimitive.content}"
        }
        if (durum != "bilmiyorum") {
            val katman = sonuc.getValue("katman").jsonPrimitive.content
            val adres = sonuc.getValue("kaynak").jsonObject.getValue("adres").jsonPrimitive.content
            val anlam = sonuc.getValue("anlam").jsonPrimitive.content
            return "$s: $anlam\n(katman $katman, $durum) $adres\nDenenen:\n$denenen"
        }
        val genel = "https://www.google.com/search?q=" + URLEncoder.encode(s, "UTF-8")
        return "$s: 1-5. katmanda bulunamadı.\nDenenen:\n$denenen\n" +
            "6. katman, genel internet (gündelik): $genel"
    }
}
