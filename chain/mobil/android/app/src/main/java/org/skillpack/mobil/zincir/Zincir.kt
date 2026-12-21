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

package org.skillpack.mobil.zincir

import android.content.Context
import android.os.Build
import android.system.Os
import java.io.BufferedInputStream
import java.io.File
import java.io.InputStream
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.sync.Mutex
import kotlinx.coroutines.sync.withLock
import kotlinx.coroutines.withContext
import org.json.JSONObject

/**
 * Telefonda tam zincir: pnp-dil-2 (dil-skillpack: paketler, eşleştirici, zincir doğrulayıcı, bagla.sh, sohbet planı;
 * Leibniz kümeleri ve okuyucusu) APK'nın assets/zincir.tar dosyasında, paketlere dokunulmadan. İlk açılışta
 * uygulamanın klasörüne açılır; her mesaj, sunucudaki gibi `sh bagla.sh --sohbet <oturum> - <mesaj>` ile koşar.
 * Uygulamanın eklediği yalnız çalışma ortamıdır (assets/ortam/<abi>/python.tar ve jniLibs): Python 3.13.18,
 * jq 1.7 ve Leibniz okuyucusu sor_leibniz, Android için derlenmiş. sh ve küçük araçlar (sed, sha256sum, …)
 * telefonun kendi /system/bin araçlarıdır. Zincirde yalnız iki dosyadaki /home/user/pnp-dil-2 yolu telefondaki
 * yolla değiştirilir (bag/leibniz-kimlik.sh, bag/sohbet-plani.json).
 */
object Zincir {
    private const val SURUM = "5"
    private val kilit = Mutex()

    private fun kok(c: Context) = File(c.filesDir, "zincir")
    private fun pnp(c: Context) = File(kok(c), "pnp-dil-2")

    private fun abi(): String = Build.SUPPORTED_ABIS.first { it == "arm64-v8a" || it == "x86_64" }

    fun hazirMi(c: Context) = File(kok(c), ".hazir").readTextOrNull() == SURUM

    suspend fun hazirla(c: Context) = withContext(Dispatchers.IO) {
        kilit.withLock {
            if (hazirMi(c)) return@withLock
            try {
                ac(c)
            } catch (e: Throwable) {
                File(c.filesDir, "zincir-hazirlik-hata.txt").writeText(e.stackTraceToString())
                throw e
            }
        }
    }

    private fun ac(c: Context) {
        run {
            val k = kok(c)
            k.deleteRecursively()
            k.mkdirs()
            c.assets.open("zincir.tar").use { tarAc(it, k) }
            c.assets.open("ortam/${abi()}/python.tar").use { tarAc(it, File(k, "python")) }
            val eski = "/home/user/pnp-dil-2"
            val yeni = pnp(c).absolutePath
            for (ad in listOf("dil-skillpack/bag/leibniz-kimlik.sh", "dil-skillpack/bag/sohbet-plani.json")) {
                val f = File(pnp(c), ad)
                f.writeText(f.readText(Charsets.UTF_8).replace(eski, yeni), Charsets.UTF_8)
            }
            val lib = c.applicationInfo.nativeLibraryDir
            val bin = File(k, "bin").apply { mkdirs() }
            Os.symlink("$lib/libpyexe.so", File(bin, "python3").path)
            Os.symlink("$lib/libpyexe.so", File(bin, "python3.13").path)
            val okuyucu = File(k, "leibniz-cikti").apply { mkdirs() }
            Os.symlink("$lib/libsor_leibniz.so", File(okuyucu, "sor_leibniz").path)
            File(k, "tmp").mkdirs()
            File(k, "oturum").mkdirs()
            File(k, ".hazir").writeText(SURUM)
        }
    }

    /**
     * Bir sohbet turu. Arayüz çalıştırıcıdır: zincir doğrulayıcı 6.2.2-b'nin "Kullanım akışı" adımlarını kendisi
     * yürütür, araya bagla.sh / jq girmez. Dört yuvanın her biri için: 1) eşleştirici (1.1.0) aday zincirleri verir,
     * 2) doğrulayıcı sırayı verir, 3) sıradaki aday paketi kendi giriş noktasıyla (python3 -B tool/main.py) çalışır,
     * 4) doğrulayıcı zincir çağrısı sonucu denetler; "gecti" ise değer ekrana gelir. Çok adımlı aday bu sürümde yok.
     */
    suspend fun tur(c: Context, mesaj: String, persona: String = "-"): String = withContext(Dispatchers.IO) {
        hazirla(c)
        val bag = File(pnp(c), "dil-skillpack/bag")
        val es = File(bag, "skillpack-eslestirici-dil")
        val dg = File(bag, "skillpack-zincir-dogrulayici-dil")
        val pk = File(pnp(c), "dil-skillpack/paketler")
        val dil = "tr"
        val ornek = JSONObject()
            .put("girdi", JSONObject().put("dil", dil).put("tumce", mesaj).put("metin", mesaj))
            .put("vektor", JSONObject(
                "{\"secim\":[\"esle\",\"a\",[\"adaylar\"],[\"al\",[\"ad\",\"a\"],\"sira\"]]," +
                    "\"yonerge\":[\"degil\",[\"esit\",[\"deger\"],null]]}"))
        val satirlar = mutableListOf<String>()
        for (yuva in listOf("dil-oyunu-listesi", "anlam-yonu", "istenen-nesne", "oznel-oneri")) {
            val sorgu = JSONObject().put("cikti", yuva)
                .put("girdiler", JSONObject().put("dil", "dil-kodu").put("tumce", "tumce").put("metin", "metin"))
                .put("kabul", "gelistirme").put("maks_derinlik", 1).put("uygulama", "dil")
            val (ek, esCikti) = py(c, es, sorgu.toString())
            val adaylar = try { JSONObject(esCikti).getJSONObject("result").getJSONArray("adaylar") } catch (e: Exception) {
                satirlar.add("$yuva: eşleştirici çıkış $ek ${esCikti.take(300)}"); continue
            }
            val siraGirdi = JSONObject().put("adaylar", adaylar).put("ornek", ornek).put("hafiza", JSONObject())
            val (sk, siraCikti) = py(c, dg, siraGirdi.toString())
            val sira = try { JSONObject(siraCikti).getJSONObject("result").getJSONArray("sira") } catch (e: Exception) {
                satirlar.add("$yuva: doğrulayıcı sıra çıkış $sk ${siraCikti.take(300)}"); continue
            }
            var sonucMetni = "$yuva: bilmiyorum"
            for (j in 0 until sira.length()) {
                val aday = adaylar.getJSONObject(sira.getInt(j))
                if (aday.optInt("adim_sayisi", 1) > 1) continue
                val adim = aday.getJSONObject("plan").getJSONObject("adim")
                val paket = File(pk, adim.getString("paket"))
                val alan = adim.getString("cikti_alani")
                var sonuc = JSONObject().put("durum", "hata")
                if (sha256(File(paket, "manifest.json")) == adim.optString("manifest_sha256")) {
                    val pg = JSONObject()
                    val gir = adim.getJSONObject("girdiler")
                    for (ad in gir.keys()) pg.put(ad, ornek.getJSONObject("girdi").opt(gir.getJSONObject(ad).getString("baslangic")))
                    val (_, pc) = py(c, paket, pg.toString())
                    try {
                        val o = JSONObject(pc)
                        if (o.optBoolean("ok") && o.getJSONObject("result").has(alan)) {
                            sonuc = JSONObject().put("durum", "cikti").put("deger", o.getJSONObject("result").get(alan))
                        }
                    } catch (_: Exception) {}
                }
                val zg = JSONObject().put("aday", aday).put("sonuc", sonuc).put("ornek", ornek).put("hafiza", JSONObject())
                val (_, zc) = py(c, dg, zg.toString())
                val durum = try { JSONObject(zc).getJSONObject("result").optString("durum", "hata") } catch (_: Exception) { "hata" }
                if (durum == "gecti") { sonucMetni = "$yuva (${paket.name}): ${sonuc.opt("deger")}"; break }
            }
            satirlar.add(sonucMetni)
        }
        satirlar.joinToString("\n")
    }

    /** Bir paketi kendi giriş noktasıyla çalıştırır: stdin JSON, stdout JSON. */
    private fun py(c: Context, klasor: File, girdi: String): Pair<Int, String> {
        val k = kok(c)
        val pb = ProcessBuilder(File(k, "bin/python3").path, "-B", "tool/main.py").directory(klasor)
        pb.environment().apply {
            put("PATH", "${File(k, "bin").path}:/system/bin")
            put("PYTHONHOME", File(k, "python").path)
            put("LD_LIBRARY_PATH", c.applicationInfo.nativeLibraryDir)
            put("TMPDIR", File(k, "tmp").path)
            put("HOME", k.path)
            put("LC_ALL", "C")
        }
        val p = pb.start()
        val hata = Thread { File(k, "son-hata.txt").outputStream().use { o -> p.errorStream.copyTo(o) } }.apply { start() }
        p.outputStream.use { it.write(girdi.toByteArray(Charsets.UTF_8)) }
        val cikti = p.inputStream.bufferedReader(Charsets.UTF_8).readText()
        val kod = p.waitFor()
        hata.join()
        return kod to (if (cikti.isBlank()) File(k, "son-hata.txt").readTextOrNull().orEmpty().takeLast(300) else cikti)
    }

    private fun sha256(f: File): String = java.security.MessageDigest.getInstance("SHA-256")
        .digest(f.readBytes()).joinToString("") { "%02x".format(it) }

    /** Ekranda: cevabın tümcesi, türü, varsa kaynağı. */
    fun metin(cikti: String): String = try {
        val o = JSONObject(cikti.trim())
        buildString {
            append(o.optString("tumce", "(tümce yok)"))
            append("\n\ntür: ").append(o.optString("tur"))
            o.optJSONObject("kaynak")?.let { kaynak ->
                append("\nkaynak: katman/seviye ")
                append(kaynak.opt("katman") ?: kaynak.opt("seviye"))
                append(", ").append(kaynak.optString("guven"))
                append("\n").append(kaynak.optString("adres"))
            }
            append("\nçalışan paket: ").append(o.optJSONArray("iz")?.length() ?: 0)
        }
    } catch (e: Exception) {
        cikti
    }

    private fun File.readTextOrNull() = if (exists()) readText(Charsets.UTF_8) else null

    /** tar açar (APK içindeki sıkıştırmayı derleme aracı yapar): düz dosya, klasör, sembolik bağ; GNU uzun ad (L) ve ustar önek alanı. */
    private fun tarAc(giris: InputStream, hedef: File) {
        hedef.mkdirs()
        val s = BufferedInputStream(giris, 1 shl 16)
        val baslik = ByteArray(512)
        var uzunAd: String? = null
        while (true) {
            if (!okuTam(s, baslik)) break
            if (baslik.all { it.toInt() == 0 }) break
            fun alan(bas: Int, boy: Int): String {
                var son = bas
                while (son < bas + boy && baslik[son].toInt() != 0) son++
                return String(baslik, bas, son - bas, Charsets.UTF_8)
            }
            val boyut = alan(124, 12).trim().ifEmpty { "0" }.toLong(8)
            val tur = baslik[156].toInt().toChar()
            val onek = alan(345, 155)
            var ad = uzunAd ?: (if (onek.isNotEmpty()) "$onek/" else "") + alan(0, 100)
            uzunAd = null
            val bag = alan(157, 100)
            val dolgu = (512 - boyut % 512) % 512
            if (tur == 'L') {
                val b = ByteArray(boyut.toInt())
                okuTam(s, b)
                s.skipTam(dolgu)
                uzunAd = String(b, Charsets.UTF_8).trimEnd('\u0000')
                continue
            }
            ad = ad.removePrefix("./")
            require(!ad.split('/').contains("..")) { "tar: $ad" }
            val f = File(hedef, ad)
            when (tur) {
                '5' -> f.mkdirs()
                '2' -> {
                    f.parentFile?.mkdirs()
                    f.delete()
                    Os.symlink(bag, f.path)
                }
                '0', '\u0000' -> {
                    f.parentFile?.mkdirs()
                    f.outputStream().use { o ->
                        var kalan = boyut
                        val tampon = ByteArray(1 shl 16)
                        while (kalan > 0) {
                            val n = s.read(tampon, 0, minOf(tampon.size.toLong(), kalan).toInt())
                            require(n > 0) { "tar kısa: $ad" }
                            o.write(tampon, 0, n)
                            kalan -= n
                        }
                    }
                    s.skipTam(dolgu)
                    continue
                }
            }
            s.skipTam(boyut + dolgu)
        }
    }

    private fun okuTam(s: InputStream, b: ByteArray): Boolean {
        var o = 0
        while (o < b.size) {
            val n = s.read(b, o, b.size - o)
            if (n < 0) return o > 0 && false
            o += n
        }
        return true
    }

    private fun InputStream.skipTam(n: Long) {
        var kalan = n
        val t = ByteArray(8192)
        while (kalan > 0) {
            val r = read(t, 0, minOf(t.size.toLong(), kalan).toInt())
            if (r < 0) break
            kalan -= r
        }
    }
}
