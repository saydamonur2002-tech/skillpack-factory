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

/**
 * Cihazdaki Leibniz hafızası: pnp-dil-2/leibniz-tr-en kümeleri (MASSIVE 1.1, CC BY 4.0; bkz. assets/leibniz/NOTICE.md)
 * değiştirilmeden assets/leibniz altında. Sunucudaki lk adımı sözcüğü Leibniz okuyucusuyla (sor_leibniz) arar; burada o
 * okuyucu yok, yalnız küme dosyalarındaki "soz <dil> <kök> <biçim>" satırlarına bakılır ve kökün "koordinat" satırı
 * verilir. Bu basitleştirme prototipin kararıdır.
 */
object Hafiza {
    data class Kayit(val dil: String, val kume: String, val kok: String, val koordinat: String?)

    @Volatile private var dizin: Map<String, List<Kayit>>? = null

    fun yukle(context: Context): Map<String, List<Kayit>> {
        dizin?.let { return it }
        synchronized(this) {
            dizin?.let { return it }
            val d = HashMap<String, MutableList<Kayit>>()
            for (klasor in listOf("tr", "en")) {
                val dosyalar = context.assets.list("leibniz/$klasor")?.sorted() ?: emptyList()
                for (ad in dosyalar) {
                    if (!ad.endsWith(".txt")) continue
                    val satirlar = context.assets.open("leibniz/$klasor/$ad").bufferedReader(Charsets.UTF_8).readLines()
                    val koordinat = HashMap<String, String>()
                    for (s in satirlar) {
                        if (s.startsWith("koordinat ")) {
                            val p = s.split(" ")
                            if (p.size == 3) koordinat[p[1]] = p[2]
                        }
                    }
                    val kume = "$klasor/" + ad.removeSuffix(".txt")
                    for (s in satirlar) {
                        if (!s.startsWith("soz ")) continue
                        val p = s.split(" ")
                        if (p.size != 4) continue
                        d.getOrPut(p[3]) { mutableListOf() }.add(Kayit(p[1], kume, p[2], koordinat[p[2]]))
                    }
                }
            }
            dizin = d
            return d
        }
    }
}
