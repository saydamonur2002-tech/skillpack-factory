# g711-encode 0.1.0

8 kHz, tek kanallı, 16 bit PCM ses örneklerini G.711 ile sıkıştırır ve 20 ms'lik çerçevelere böler. Sesli görüşmenin "sesi pakete hazırla" adımıdır; mikrofona ya da ağa erişmez.

Girdi: `samples` (−32768..32767 tam sayı dizisi, 160..8000 öğe, sayısı 160'ın katı) ve `law` (`pcmu` = μ-law, `pcma` = A-law).

Çıktı: `payloads_base64` (her öğe 160 bayt = 20 ms), `law`, `payload_type` (RFC 3551: PCMU 0, PCMA 8), `timestamp_step` (160; ardışık çerçevelerin RTP zaman farkı) ve `marker` (`first`; konuşma başındaki ilk paket işaretlenir).

Örnek sayısı 160'ın katı değilse girdi geçersizdir; eksik çerçeve sessizce doldurulmaz. Kodlama kayıplıdır.
