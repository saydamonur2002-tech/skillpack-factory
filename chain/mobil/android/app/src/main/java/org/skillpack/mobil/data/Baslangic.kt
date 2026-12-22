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


package org.skillpack.mobil.data

import org.skillpack.mobil.R
import org.skillpack.mobil.conversation.ConversationUiState
import org.skillpack.mobil.conversation.Message
import org.skillpack.mobil.profile.ProfileScreenState

// Örnek konuşma yok: sohbet boş başlar, cevaplar sunucudan DivKit belgesi olarak gelir.
val initialMessages = emptyList<Message>()

val unreadMessages = initialMessages.filter { it.author != "me" }

val exampleUiState = ConversationUiState(
    initialMessages = initialMessages,
    channelName = "#skillpack",
    channelMembers = 1,
)

val colleagueProfile = ProfileScreenState(
    userId = "skillpack",
    photo = R.drawable.ic_baseline_person_24,
    name = "Skillpack",
    status = "Sunucu",
    displayName = "skillpack",
    position = "Beceri sunucusu",
    timeZone = null,
    commonChannels = "1",
)

val meProfile = ProfileScreenState(
    userId = "me",
    photo = R.drawable.ic_baseline_person_24,
    name = "Ben",
    status = "Çevrimiçi",
    displayName = "ben",
    position = "",
    timeZone = "Yerel saat",
    commonChannels = null,
)
