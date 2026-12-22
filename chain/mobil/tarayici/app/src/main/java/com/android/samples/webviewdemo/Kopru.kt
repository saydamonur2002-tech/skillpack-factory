package com.android.samples.webviewdemo

import android.util.Log
import android.webkit.JavascriptInterface
import android.webkit.WebView
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.GlobalScope
import kotlinx.coroutines.launch
import org.json.JSONArray
import org.json.JSONObject
import org.skillpack.mobil.zincir.Zincir

/**
 * Sayfanın POST /api/turn_response isteğini eşleştiriciye verir (Zincir.tur, paketin kendi giriş noktası,
 * JSON stdin/stdout). Eşleştiricinin ham çıktısı değiştirilmeden sayfanın beklediği data: olaylarıyla döner.
 */
class Kopru(private val webView: WebView) {

    @JavascriptInterface
    fun tur(govde: String) {
        GlobalScope.launch(Dispatchers.Main) {
            val mesajlar = JSONObject(govde).getJSONArray("messages")
            val mesaj = mesajlar.getJSONObject(mesajlar.length() - 1).optString("content")
            val cikti = try {
                Zincir.tur(webView.context.applicationContext, mesaj)
            } catch (e: Throwable) {
                e.toString()
            }
            Log.i("Kopru", "mesaj: $mesaj\neslestirici:\n$cikti")
            val oge = JSONObject().put("type", "message").put("role", "assistant").put("id", "m")
                .put("content", JSONArray().put(JSONObject().put("type", "output_text").put("text", cikti)))
            val delta = JSONObject().put("event", "response.output_text.delta")
                .put("data", JSONObject().put("delta", cikti).put("item_id", "m"))
            val bitti = JSONObject().put("event", "response.output_item.done").put("data", JSONObject().put("item", oge))
            val olaylar = "data: $delta\n\ndata: $bitti\n\ndata: [DONE]\n\n"
            webView.evaluateJavascript("window.__kopruCevap(" + JSONObject.quote(olaylar) + ")", null)
        }
    }

    companion object {
        /** fetch("/api/turn_response") çağrısını Kopru.tur'a yönlendirir; öteki istekler olduğu gibi gider. */
        const val SHIM = "(function(){if(window.__kopru)return;window.__kopru=1;var f=window.fetch;" +
            "window.fetch=function(u,o){if(String(u).indexOf('/api/turn_response')>=0){return new Promise(function(r){" +
            "window.__kopruCevap=function(t){r(new Response(t,{status:200,headers:{'Content-Type':'text/event-stream'}}))};" +
            "Kopru.tur(o.body)})}return f.apply(this,arguments)}})()"
    }
}
