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
 * Deney (22 Ara): uygulamanın tek işi paket çağırmak. Her çağrı depodaki Skill Runner'dan geçer
 * (chain/skillchain/runner.py, değiştirilmeden): `python3 -B -m skillchain.runner run <ad> <sürüm> <arşiv sha256>`,
 * girdi stdin'den, çıktı stdout'tan, çıkış kodu olduğu gibi (§5.3). Katalog: zincir/catalog.
 */
class Kopru(private val webView: WebView) {

    /** Sayfanın POST /api/turn_response isteği: mesaj eşleştiriciye Runner ile gider; Runner'ın ham çıktısı döner. */
    @JavascriptInterface
    fun tur(govde: String) {
        GlobalScope.launch(Dispatchers.Main) {
            val mesajlar = JSONObject(govde).getJSONArray("messages")
            val mesaj = mesajlar.getJSONObject(mesajlar.length() - 1).optString("content")
            val girdi = JSONObject().put("sohbet", JSONArray().put("-:$mesaj")).put("oturum", "tarayici").toString()
            val (kod, cikti) = withContext(Dispatchers.IO) {
                try { kos(webView.context.applicationContext, ESLESTIRICI, girdi) } catch (e: Throwable) { Pair(-1, e.toString()) }
            }
            val metin = "Runner çıkış $kod\n$cikti"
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
        val ESLESTIRICI = arrayOf("skillpack-eslestirici", "1.1.0", "30d53b64a5b352c63bc8cfbe54c1d2e2e1f77d70fdc5f1db4b41f834a6d2651f")

        /** Sayfa: ekran paketi Runner ile çağrılır. Runner başarı vermezse null döner ve APK'daki sayfa açılır. */
        fun sayfa(c: Context): WebResourceResponse? {
            val (kod, cikti) = try { kos(c, EKRAN, "{\"chatMessages\":[]}") } catch (e: Throwable) {
                Log.i("Runner", "ekran: $e"); return null
            }
            if (kod != 0) return null
            val html = JSONObject(cikti).getJSONObject("result").getString("html")
            return WebResourceResponse("text/html", "utf-8", html.byteInputStream(Charsets.UTF_8))
        }

        fun kos(c: Context, paket: Array<String>, girdi: String): Pair<Int, String> {
            runBlocking { Zincir.hazirla(c) }
            val k = File(c.filesDir, "zincir")
            val python = File(k, "bin/python3").path
            val pb = ProcessBuilder(python, "-B", "-m", "skillchain.runner", "run", paket[0], paket[1], paket[2]).directory(k)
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
            val hata = File(k, "runner-hata.txt")
            val p = pb.redirectError(hata).start()
            p.outputStream.use { it.write(girdi.toByteArray(Charsets.UTF_8)) }
            val cikti = p.inputStream.bufferedReader(Charsets.UTF_8).readText()
            val kod = p.waitFor()
            val sonuc = cikti.trim().ifEmpty { hata.readText(Charsets.UTF_8).takeLast(1500) }
            Log.i("Runner", "${paket[0]} ${paket[1]} girdi: $girdi\nçıkış $kod\nstdout: $cikti\nstderr: ${hata.readText(Charsets.UTF_8).takeLast(1500)}")
            return Pair(kod, sonuc)
        }

        /** fetch("/api/turn_response") çağrısını Kopru.tur'a yönlendirir; öteki istekler olduğu gibi gider. */
        const val SHIM = "(function(){if(window.__kopru)return;window.__kopru=1;var f=window.fetch;" +
            "window.fetch=function(u,o){if(String(u).indexOf('/api/turn_response')>=0){return new Promise(function(r){" +
            "window.__kopruCevap=function(t){r(new Response(t,{status:200,headers:{'Content-Type':'text/event-stream'}}))};" +
            "Kopru.tur(o.body)})}return f.apply(this,arguments)}})()"
    }
}
