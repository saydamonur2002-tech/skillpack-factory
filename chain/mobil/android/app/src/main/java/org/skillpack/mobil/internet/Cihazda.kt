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
 * Sunucuya ulaşılamadığında (telefonda) mesaj cihazda karşılanır: hafızada olmayan ilk sözcük paketin 6 katmanlı kaynak
 * listesiyle internetten eşlenir. 1-5. katmanda bulunmazsa 6. katman genel internettir: sözcük, Google aramasıyla
 * genel internette açılacak bir bağlantı olarak verilir (gündelik).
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
                b.setRequestProperty("User-Agent", "skillpack-dil-internet-esle/0.2.0")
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

    /** Mesajın sözcükleri: boşlukla bölünür, Türkçe küçük harf, baştaki ve sondaki harf/rakam dışı işaretler atılır. */
    fun sozcukler(mesaj: String): List<String> = mesaj.split(Regex("\\s+"))
        .map { it.lowercase(Locale.forLanguageTag("tr")).trim { c -> !c.isLetterOrDigit() } }
        .filter { it.isNotEmpty() && it.none { c -> c in " /?#&" } }
        .map { s -> if (s.codePointCount(0, s.length) > 64) s.substring(0, s.offsetByCodePoints(0, 64)) else s }

    /**
     * Sunucudaki lk ve ie adımlarının sırası: sözcükler önce cihazdaki Leibniz hafızasında aranır; hafızada olmayan ilk
     * sözcük internetten eşlenir. Hepsi hafızadaysa internete çıkılmaz.
     */
    suspend fun cevap(context: Context, mesaj: String): String = withContext(Dispatchers.IO) {
        val sozler = sozcukler(mesaj)
        if (sozler.isEmpty()) return@withContext "Bilmiyorum: mesajda sözcük yok."
        val hafiza = Hafiza.yukle(context)
        val bilinen = sozler.filter { it in hafiza }
        val ilkYok = sozler.firstOrNull { it !in hafiza }
        val satirlar = bilinen.distinct().map { w ->
            val k = hafiza.getValue(w).distinctBy { it.dil to it.kume }
            "$w: hafızada var (" + k.joinToString("; ") { "Leibniz ${it.dil}, küme ${it.kume}, koordinat ${it.koordinat ?: "yok"}" } + ")"
        }
        if (ilkYok == null) return@withContext satirlar.joinToString("\n")
        val liste = context.assets.open("internet-esle/kaynak-katmanlari.txt").use {
            InternetEsle.kaynaklariOku(it.readBytes().toString(Charsets.UTF_8))
        }
        (satirlar + "$ilkYok: hafızada yok, internetten eşlendi." + metin(InternetEsle.ara(ilkYok, null, liste, getirici), liste))
            .joinToString("\n")
    }

    /** liste: aramaya verilen satırlar (dil süzülmeden); denenen dizisi bu sırayla gider, satırın dili oradan okunur. */
    fun metin(sonuc: JsonObject, liste: List<InternetEsle.Satir>): String {
        val s = sonuc.getValue("sozcuk").jsonPrimitive.content
        val durum = sonuc.getValue("durum").jsonPrimitive.content
        val denenen = sonuc.getValue("denenen").jsonArray.mapIndexed { i, e ->
            val o = e.jsonObject
            val dil = liste.getOrNull(i)?.dil ?: "?"
            "  katman ${o.getValue("katman").jsonPrimitive.content} ($dil): ${o.getValue("sonuc").jsonPrimitive.content}"
        }.joinToString("\n")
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
