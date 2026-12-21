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

import kotlinx.serialization.json.Json
import kotlinx.serialization.json.JsonArray
import kotlinx.serialization.json.JsonElement
import kotlinx.serialization.json.JsonNull
import kotlinx.serialization.json.JsonObject
import kotlinx.serialization.json.JsonPrimitive
import kotlinx.serialization.json.buildJsonArray
import kotlinx.serialization.json.buildJsonObject
import kotlinx.serialization.json.put

/**
 * Cihazda koşan internet eşleme: skillpack-dil-internet-esle 0.2.0'ın (tool/main.py, islev_cagri) işlevi, aynı
 * girdi ve aynı çıktı biçimiyle. Kaynak listesi paketin kendi assets/kaynak-katmanlari.txt dosyasıdır; uygulama onu
 * değiştirmeden assets klasöründe taşır. Satırlar önce katmana, aynı katmanda dosyadaki sıraya göre denenir; bulunan
 * ilk kayıt kullanılır. Okuyucusu "-" olan satır ağa çıkmadan "okuyucu-yok" olarak geçilir.
 */
object InternetEsle {
    const val AZAMI_GOVDE = 8_388_608 // paket 0.2.0
    const val SATIR_SINIRI = 2048
    const val HAM_SINIRI = 60_000
    private val GUVEN = setOf("kesin", "zanni", "gundelik")

    data class Satir(val sira: Int, val dil: String, val katman: Int, val guven: String, val okuyucu: String, val adres: String)

    /** Adrese HTTPS GET. Dönen: durum kodu ve gövde; ulaşılamazsa null. */
    fun interface Getirici {
        fun getir(adres: String): Pair<Int, ByteArray>?
    }

    fun kaynaklariOku(metin: String): List<Satir> {
        val satirlar = mutableListOf<Satir>()
        metin.split("\n").forEachIndexed { i, s ->
            val no = i + 1
            if (s.isEmpty() || s.startsWith("#")) return@forEachIndexed
            require(s.toByteArray(Charsets.UTF_8).size + 1 <= SATIR_SINIRI) { "satır $no 2.048 baytı aşıyor" }
            val p = s.split(" ")
            require(p.size == 6 && p[0] == "alansoz" && p[2].startsWith("kaynak-katman-") && p[3] in GUVEN) { "satır $no biçim dışı" }
            val katman = p[2].removePrefix("kaynak-katman-").toInt()
            require(katman in 1..6) { "satır $no katman 1-6 dışında" }
            satirlar.add(Satir(no, p[1], katman, p[3], p[4], p[5]))
        }
        return satirlar.sortedWith(compareBy({ it.katman }, { it.sira }))
    }

    /** Python urllib.request.quote ile aynı: harf, rakam, _.-~ ve / olduğu gibi; gerisi UTF-8 baytlarıyla %XX. */
    fun quote(s: String): String {
        val b = StringBuilder()
        for (x in s.toByteArray(Charsets.UTF_8)) {
            val c = x.toInt() and 0xff
            val ch = c.toChar()
            if (c < 0x80 && (ch.isLetterOrDigit() || ch in "_.-~/")) b.append(ch) else b.append("%%%02X".format(c))
        }
        return b.toString()
    }

    private fun adres(kalip: String, sozcuk: String): String? {
        val ilk = sozcuk.substring(0, sozcuk.offsetByCodePoints(0, 1))
        if ("{h}" in kalip && !(ilk.length == 1 && ilk[0] in 'a'..'z')) return null
        return kalip.replace("{h}", ilk).replace("{s}", quote(sozcuk))
    }

    private val json = Json { isLenient = false }

    /** wordset-json okuyucusu: sözcüğün kaydı, ilk anlam, sözcük türü; kayıt yoksa null. */
    private fun wordsetJson(govde: ByteArray, sozcuk: String): Triple<JsonElement, String, String?>? {
        val nesne = json.parseToJsonElement(String(govde, Charsets.UTF_8))
        if (nesne !is JsonObject || sozcuk !in nesne) return null
        val kayit = nesne.getValue(sozcuk)
        val anlamlar = (kayit as? JsonObject)?.get("meanings") as? JsonArray
        val ilk = anlamlar?.firstOrNull() as? JsonObject ?: return null
        val tanim = (ilk["def"] as? JsonPrimitive)?.takeIf { it.isString }?.content ?: return null
        val tur = (ilk["speech_part"] as? JsonPrimitive)?.takeIf { it.isString }?.content
        return Triple(kayit, tanim, tur)
    }

    private val okuyucular: Map<String, (ByteArray, String) -> Triple<JsonElement, String, String?>?> =
        mapOf("wordset-json" to ::wordsetJson)

    /** islev_cagri: sonuç nesnesi (paketin çıktı şemasındaki "result"). */
    fun ara(sozcuk: String, dil: String?, liste: List<Satir>, getirici: Getirici): JsonObject {
        val denenen = mutableListOf<JsonObject>()
        fun iz(r: Satir, adres: String, sonuc: String) = buildJsonObject {
            put("adres", adres)
            put("katman", r.katman)
            put("sonuc", sonuc)
        }
        for (r in liste) {
            if (dil != null && r.dil != dil) continue
            val okuyucu = okuyucular[r.okuyucu]
            if (okuyucu == null) {
                denenen.add(iz(r, r.adres, "okuyucu-yok"))
                continue
            }
            val a = adres(r.adres, sozcuk)
            if (a == null) {
                denenen.add(iz(r, r.adres, "adres-kurulamadi"))
                continue
            }
            val yanit = getirici.getir(a)
            if (yanit == null) {
                denenen.add(iz(r, a, "erisilemedi"))
                continue
            }
            val (kod, govde) = yanit
            if (kod != 200) {
                denenen.add(iz(r, a, "http-$kod"))
                continue
            }
            if (govde.size > AZAMI_GOVDE) {
                denenen.add(iz(r, a, "sinir-asildi"))
                continue
            }
            val bulunan = try {
                okuyucu(govde, sozcuk)
            } catch (e: Exception) {
                denenen.add(iz(r, a, "okunamadi"))
                continue
            }
            if (bulunan == null) {
                denenen.add(iz(r, a, "yok"))
                continue
            }
            val (kayit, anlam, tur) = bulunan
            val ham = jcs(kayit)
            if (ham.toByteArray(Charsets.UTF_8).size > HAM_SINIRI) {
                denenen.add(iz(r, a, "sinir-asildi"))
                continue
            }
            denenen.add(iz(r, a, "bulundu"))
            return buildJsonObject {
                put("anlam", anlam)
                put("denenen", JsonArray(denenen))
                put("dil", r.dil)
                put("durum", r.guven)
                put("ham", ham)
                put("katman", r.katman)
                put("kaynak", buildJsonObject {
                    put("adres", a)
                    put("satir", r.sira)
                })
                put("sozcuk", sozcuk)
                if (tur != null) put("sozcuk_turu", tur)
            }
        }
        return buildJsonObject {
            put("denenen", buildJsonArray { denenen.forEach { add(it) } })
            put("durum", "bilmiyorum")
            put("sozcuk", sozcuk)
        }
    }

    /** JCS (RFC 8785), paketteki jcs() ile aynı: anahtarlar UTF-16 sırasıyla, dizeler ensure_ascii=False kaçışıyla. */
    fun jcs(v: JsonElement): String = when (v) {
        is JsonNull -> "null"
        is JsonPrimitive -> if (v.isString) dize(v.content) else v.content
        is JsonArray -> v.joinToString(",", "[", "]") { jcs(it) }
        is JsonObject -> v.keys.sorted().joinToString(",", "{", "}") { dize(it) + ":" + jcs(v.getValue(it)) }
    }

    private fun dize(s: String): String {
        val b = StringBuilder("\"")
        for (c in s) {
            when (c) {
                '"' -> b.append("\\\"")
                '\\' -> b.append("\\\\")
                '\n' -> b.append("\\n")
                '\r' -> b.append("\\r")
                '\t' -> b.append("\\t")
                '\b' -> b.append("\\b")
                '\u000c' -> b.append("\\f")
                else -> if (c < ' ') b.append("\\u%04x".format(c.code)) else b.append(c)
            }
        }
        return b.append('"').toString()
    }
}
