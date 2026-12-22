package com.android.samples.webviewdemo

import android.content.Context
import android.util.Log
import android.webkit.JavascriptInterface
import android.webkit.WebResourceResponse
import android.webkit.WebView
import java.io.File
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.GlobalScope
import kotlinx.coroutines.launch
import kotlinx.coroutines.runBlocking
import kotlinx.coroutines.withContext
import org.json.JSONArray
import org.json.JSONObject
import org.skillpack.mobil.zincir.Zincir

/**
 * Uygulama çağırandır (tarifname 10): mesajı yürütücüye (50) verir, çıktıyı (80) ya da "bilmiyorum"u (81) gösterir.
 * Yürütücü (zincir/yurutucu.py) eşleştiriciyi, doğrulayıcıyı ve zincirin her adımını beceri çalıştırıcısıyla (210,
 * chain/skillchain/runner.py) çağırır; çalıştırıcı Android'de işçiyi kafes_android ile yalıtır. Katalog: zincir/catalog.
 * Sayfa da çalıştırıcıyla çağrılan ekran paketinin çıktısıdır.
 */
class Kopru(private val webView: WebView) {

    /** Sayfanın POST /api/turn_response isteği: son mesaj yürütücüye gider; yürütücünün özeti cevap olarak döner. */
    @JavascriptInterface
    fun tur(govde: String) {
        GlobalScope.launch(Dispatchers.Main) {
            val mesajlar = JSONObject(govde).getJSONArray("messages")
            val son = mesajlar.getJSONObject(mesajlar.length() - 1).opt("content")
            // Ekran, içeriği düz metin ya da [{type, text}] listesi olarak yollar.
            val mesaj = if (son is JSONArray) (0 until son.length()).joinToString("") { son.getJSONObject(it).optString("text") }
                        else son?.toString() ?: ""
            val metin = withContext(Dispatchers.IO) {
                try { yurut(webView.context.applicationContext, mesaj) } catch (e: Throwable) { "Yürütücü çalışmadı: $e" }
            }
            val oge = JSONObject().put("type", "message").put("role", "assistant").put("id", "m")
                .put("content", JSONArray().put(JSONObject().put("type", "output_text").put("text", metin)))
            val delta = JSONObject().put("event", "response.output_text.delta")
                .put("data", JSONObject().put("delta", metin).put("item_id", "m"))
            val bitti = JSONObject().put("event", "response.output_item.done").put("data", JSONObject().put("item", oge))
            val olaylar = "data: $delta\n\ndata: $bitti\n\ndata: [DONE]\n\n"
            webView.evaluateJavascript("window.__kopruCevap(" + JSONObject.quote(olaylar) + ")", null)
        }
    }

    companion object {
        /** Ad, sürüm, arşiv SHA-256 (katalogdaki ZIP'ler). */
        val EKRAN = arrayOf("skillpack-sohbet-ekrani", "0.4.0", "9abeb9d8cfca790ca3a4aabb65e1b019d1b688a77fa3df8511417b55ebc336a7")

        /** Sayfa: ekran paketi Runner ile çağrılır. Runner başarı vermezse null döner ve APK'daki sayfa açılır. */
        fun sayfa(c: Context): WebResourceResponse? {
            val (kod, cikti) = try { kos(c, EKRAN, "{\"chatMessages\":[]}") } catch (e: Throwable) {
                Log.i("Runner", "ekran: $e"); return null
            }
            if (kod != 0) return null
            // Eski WebView'larda (ör. Android 11 emülatörü, Chrome 83) eksik olan üç işlev sayfadan önce tanımlanır.
            val html = JSONObject(cikti).getJSONObject("result").getString("html").replaceFirst("<head>", "<head><script>$ESKI_WEBVIEW</script>")
            return WebResourceResponse("text/html", "utf-8", html.byteInputStream(Charsets.UTF_8))
        }

        private fun ortam(pb: ProcessBuilder, c: Context, k: File, python: String) {
            pb.environment().apply {
                put("PATH", "${File(k, "bin").path}:/system/bin")
                put("PYTHONHOME", File(k, "python").path)
                put("PYTHONPATH", File(k, "site").path)
                put("LD_LIBRARY_PATH", c.applicationInfo.nativeLibraryDir)
                put("TMPDIR", File(k, "tmp").path)
                put("HOME", k.path)
                put("LC_ALL", "C")
                put("SKILLCHAIN_WORKER_PYTHON", python)
            }
        }

        private val kilit = Any()
        private var surec: Process? = null
        private var surecOku: java.io.BufferedReader? = null

        private fun surecYasiyor(): Boolean = try { surec?.exitValue(); false } catch (e: IllegalThreadStateException) { true }

        /**
         * Bir tur. Yürütücü ayrı süreçte, sürekli kipte çalışır (yurutucu.py --surekli): ilk mesajda başlar, sonraki
         * mesajlarda aynı süreç kullanılır; her mesaj bir satır istek, yanıt bir satırdır. Böylece paket arşivleri her
         * mesajda yeniden doğrulanıp açılmaz. Süreç yoksa ya da ölmüşse yeniden başlatılır. Küme hafızaları uygulamanın
         * files/hafiza klasöründe kalıcıdır; ilk turda zincirle gelen hafıza (bag/hafiza) oraya kopyalanır. Yürütücünün
         * tam çıktısı files/son-tur.json'a yazılır.
         */
        fun yurut(c: Context, mesaj: String): String = synchronized(kilit) {
            runBlocking { Zincir.hazirla(c) }
            val k = File(c.filesDir, "zincir")
            val bag = File(k, "pnp-dil-2/dil-skillpack/bag")
            val hafiza = File(c.filesDir, "hafiza")
            if (!hafiza.isDirectory) {
                hafiza.mkdirs()
                File(bag, "hafiza").listFiles { f -> f.name.endsWith(".json") }?.forEach { it.copyTo(File(hafiza, it.name)) }
            }
            val hata = File(k, "yurutucu-hata.txt")
            var cikti: String? = null
            try {
                if (!surecYasiyor()) {
                    val python = File(k, "bin/python3").path
                    val pb = ProcessBuilder(python, "-B", "yurutucu.py", "--surekli", File(k, "catalog").path, bag.path, hafiza.path).directory(k)
                    ortam(pb, c, k, python)
                    val p = pb.redirectError(hata).start()
                    surec = p
                    surecOku = p.inputStream.bufferedReader(Charsets.UTF_8)
                }
                val yaz = surec!!.outputStream
                yaz.write((JSONObject().put("mesaj", mesaj).toString() + "\n").toByteArray(Charsets.UTF_8))
                yaz.flush()
                cikti = surecOku!!.readLine()
            } catch (e: java.io.IOException) {
                Log.i("Yurutucu", "süreç hatası: $e")
            }
            val hataMetni = if (hata.isFile) hata.readText(Charsets.UTF_8).takeLast(1500) else ""
            val yanit = cikti ?: ""
            if (yanit.isBlank()) {
                surec?.destroy()
                surec = null
                return@synchronized "Yürütücü yanıt vermedi\n$hataMetni"
            }
            File(c.filesDir, "son-tur.json").writeText(yanit + "\n", Charsets.UTF_8)
            Log.i("Yurutucu", "mesaj: $mesaj\n${yanit.take(3000)}\nstderr: $hataMetni")
            JSONObject(yanit).getString("metin")
        }

        fun kos(c: Context, paket: Array<String>, girdi: String): Pair<Int, String> {
            runBlocking { Zincir.hazirla(c) }
            val k = File(c.filesDir, "zincir")
            val python = File(k, "bin/python3").path
            val pb = ProcessBuilder(python, "-B", "-m", "skillchain.runner", "run", paket[0], paket[1], paket[2]).directory(k)
            ortam(pb, c, k, python)
            val hata = File(k, "runner-hata.txt")
            val p = pb.redirectError(hata).start()
            p.outputStream.use { it.write(girdi.toByteArray(Charsets.UTF_8)) }
            val cikti = p.inputStream.bufferedReader(Charsets.UTF_8).readText()
            val kod = p.waitFor()
            val sonuc = cikti.trim().ifEmpty { hata.readText(Charsets.UTF_8).takeLast(1500) }
            Log.i("Runner", "${paket[0]} ${paket[1]} girdi: $girdi\nçıkış $kod\nstdout: $cikti\nstderr: ${hata.readText(Charsets.UTF_8).takeLast(1500)}")
            return Pair(kod, sonuc)
        }

        const val ESKI_WEBVIEW = "if(!Object.hasOwn)Object.hasOwn=function(o,k){return Object.prototype.hasOwnProperty.call(o,k)};" +
            "if(!Array.prototype.at)Array.prototype.at=function(i){i=Math.trunc(i)||0;if(i<0)i+=this.length;return this[i]};" +
            "if(!window.structuredClone)window.structuredClone=function(v){return JSON.parse(JSON.stringify(v))};"

        /** fetch("/api/turn_response") çağrısını Kopru.tur'a yönlendirir; öteki istekler olduğu gibi gider. */
        const val SHIM = "(function(){if(window.__kopru)return;window.__kopru=1;var f=window.fetch;" +
            "window.fetch=function(u,o){if(String(u).indexOf('/api/turn_response')>=0){return new Promise(function(r){" +
            "window.__kopruCevap=function(t){r(new Response(t,{status:200,headers:{'Content-Type':'text/event-stream'}}))};" +
            "Kopru.tur(o.body)})}return f.apply(this,arguments)}})()"
    }
}
