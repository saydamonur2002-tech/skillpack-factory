/*
 * Copyright 2020 The Android Open Source Project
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

package org.skillpack.mobil.conversation

import androidx.compose.runtime.Immutable
import androidx.compose.runtime.toMutableStateList
import androidx.compose.ui.text.AnnotatedString
import org.skillpack.mobil.R

class ConversationUiState(val channelName: String, val channelMembers: Int, initialMessages: List<Message>) {
    private val _messages: MutableList<Message> = initialMessages.toMutableStateList()
    val messages: List<Message> = _messages

    fun addMessage(msg: Message) {
        _messages.add(0, msg) // Add to the beginning of the list
    }

    fun toggleLike(messageId: String) {
        val index = _messages.indexOfFirst { it.id == messageId }
        if (index != -1) {
            val message = _messages[index]
            _messages[index] = message.copy(isLiked = !message.isLiked)
        }
    }
}

@Immutable
data class Message(
    val author: String,
    val content: String,
    val timestamp: String,
    val image: Int? = null,
    val authorImage: Int = if (author == "me") R.drawable.ic_baseline_person_24 else R.drawable.ic_baseline_person_24,
    val videoUri: String? = null,
    // Aynı saatte aynı metinli iki mesaj olabilir (ör. iki hata satırı); anahtar tekil olsun.
    val id: String = "$author-$timestamp-$content-${java.util.UUID.randomUUID()}",
    val isLiked: Boolean = false,
    val annotatedContent: AnnotatedString? = null,
    // Sunucudan gelen DivKit belgesi (templates + card); varsa balon yerine bu çizilir.
    val divkit: String? = null,
)
