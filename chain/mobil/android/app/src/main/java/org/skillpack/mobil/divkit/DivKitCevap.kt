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

package org.skillpack.mobil.divkit

import android.content.Context
import android.view.ContextThemeWrapper
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.viewinterop.AndroidView
import com.yandex.div.DivDataTag
import com.yandex.div.core.Div2Context
import com.yandex.div.core.DivConfiguration
import com.yandex.div.core.images.DivImageDownloadCallback
import com.yandex.div.core.images.DivImageLoader
import com.yandex.div.core.images.LoadReference
import com.yandex.div.core.view2.Div2View
import com.yandex.div.data.DivParsingEnvironment
import com.yandex.div.json.ParsingErrorLogger
import com.yandex.div2.DivData
import org.json.JSONObject

/** Şablonlarımızda resim yok; resim yükleyici boş döner. */
private object ResimsizYukleyici : DivImageLoader {
    override fun loadImage(imageUrl: String, callback: DivImageDownloadCallback): LoadReference = LoadReference { }
}

private fun yapilandirma(): DivConfiguration = DivConfiguration.Builder(ResimsizYukleyici).build()

/** Sunucudan gelen DivKit belgesini ({"templates": ..., "card": ...}) çizer. */
@Composable
fun DivKitCevap(belge: String, modifier: Modifier = Modifier) {
    val context: Context = LocalContext.current
    AndroidView(
        modifier = modifier,
        factory = { Div2View(Div2Context(baseContext = context as ContextThemeWrapper, configuration = yapilandirma())) },
        update = { gorunum ->
            val json = JSONObject(belge)
            val ortam = DivParsingEnvironment(ParsingErrorLogger.LOG)
            ortam.parseTemplates(json.getJSONObject("templates"))
            gorunum.setData(DivData(ortam, json.getJSONObject("card")), DivDataTag("cevap"))
        },
    )
}
