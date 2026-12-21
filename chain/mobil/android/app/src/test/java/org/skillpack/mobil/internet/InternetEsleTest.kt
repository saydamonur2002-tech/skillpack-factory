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
import kotlinx.serialization.json.JsonPrimitive
import kotlinx.serialization.json.jsonArray
import kotlinx.serialization.json.jsonObject
import kotlinx.serialization.json.jsonPrimitive
import kotlinx.serialization.json.intOrNull
import org.junit.Assert.assertEquals
import org.junit.Test

/**
 * Paketin kendi test vektörlerinin girdileri (skillpack-dil-internet-esle 0.1.0, tests/vectors.json), ağsız: kayıtlı
 * yanıtlarla cihazdaki işlevin sonucu, paketin kendi tool/main.py'sinin aynı girdiyle verdiği sonuçla (paket-cikti.txt,
 * 21 Ara 2026'da paketten alındı) aynı mı. Vektörlerdeki "expected" alanı kullanılmaz: paketin kaynak listesine bir
 * satır eklenince satır numarası 14'ten 15'e kaydı, paketin kendi testleri de bu yüzden 3 yerde düşüyor. Çıkışı 2 olan
 * vektör girdi doğrulamasıdır (paketin main'i); uygulama sözcüğü küçük harfe çevirdiği için o vektör burada koşmaz.
 */
class InternetEsleTest {
    private fun kaynak(ad: String) = javaClass.classLoader!!.getResource("internet-esle/$ad")!!.readText()

    @Test
    fun paketVektorleri() {
        val liste = InternetEsle.kaynaklariOku(kaynak("kaynak-katmanlari.txt"))
        val vektorler = Json.parseToJsonElement(kaynak("vectors.json")).jsonArray
        val paket = kaynak("paket-cikti.txt").lines().filter { it.isNotEmpty() }.associate {
            it.substringBefore(": ") to it.substringAfter(": ")
        }
        var kosan = 0
        for (v in vektorler) {
            val o = v.jsonObject
            if (o.getValue("expected_exit").jsonPrimitive.intOrNull != 0) continue
            val girdi = o.getValue("input").jsonObject
            val kayitli = girdi["kayitli_yanitlar"]?.jsonObject
            val getirici = InternetEsle.Getirici { adres ->
                val k = kayitli?.get(adres)?.jsonObject ?: return@Getirici null
                val govde = (k["body"] as? JsonPrimitive)?.takeIf { it.isString }?.content ?: ""
                k.getValue("status").jsonPrimitive.intOrNull!! to govde.toByteArray(Charsets.UTF_8)
            }
            val sonuc = InternetEsle.ara(
                girdi.getValue("sozcuk").jsonPrimitive.content,
                girdi["dil"]?.jsonPrimitive?.content,
                liste,
                getirici,
            )
            val id = o.getValue("id").jsonPrimitive.content
            println("$id: ${InternetEsle.jcs(sonuc)}")
            assertEquals(id, paket.getValue(id), InternetEsle.jcs(sonuc))
            kosan++
        }
        assertEquals(7, kosan)
    }
}
