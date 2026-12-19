# uue-kodla 0.1.0 sözleşmesi

Görev: verilen bir dosyayı UUE (uuencode) metnine kodlar. Kaynak: Linear belgesi "Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları (19 Ara 2026)", işlev 49 ("UUE kodla / çöz", CPython binascii, PSF-2.0). Özgün uygulama; biçim POSIX `uuencode` geleneksel biçimidir.

Girdi: `{"name": ad, "content_base64": Base64}`; iki alan zorunlu.

- Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı (çözülüp yeniden kodlanınca aynı metin). Değilse girdi geçersizdir. Boş metin `""` 0 baytlık içeriktir.
- Ad: UTF-8 ile 1–255 bayt; boşluk karakteri (U+0020) olabilir ama ad boşlukla başlayamaz ve bitemez; NUL, denetim karakterleri (U+0000–U+001F, U+007F), `/` ve `\` yok.

Çıktı: `{"ok":true,"result":{"uue_text": metin}}`. Metin tam olarak:
- `begin 644 <ad>\n`
- İçerik 45 baytlık parçalara bölünür (sonuncusu kısa olabilir); her parça için bir satır: uzunluk karakteri `chr(32 + n)`, sonra 3’er baytlık gruplar (son grup sıfır baytla 3’e tamamlanır) 4 karaktere çevrilir: her 6 bitlik değer v için `chr(32 + v)`, ancak v = 0 ve uzunluk 0 için ters tırnak ``` (U+0060) yazılır; satır `\n` ile biter. (binascii.b2a_uu(parça, backtick=True) ile aynı.)
- Ardından bir satır ```\n` (sıfır uzunluk) ve `end\n`.
- Boş içerikte yalnız `begin` satırı, ```\n` ve `end\n`.

- Kurala uymayan tek bir alan ya da üye bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt girdi sınırı) standart §5.2’ye göredir. Çıktı sınırı künyenin `limits.output_bytes` değeridir (524.288 bayt).
- Belirlenimlilik: zaman, saat dilimi, kullanıcı, izin ya da sistem bilgisi çıktıya girmez; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnek

`{"name":"a.txt","content_base64":"aGk="}` (`hi`) → `begin 644 a.txt\n":&D`\n`\nend\n`: uzunluk 2 → `"`; `h i 0` = 0x68 0x69 0x00 → 6 bitlik 26, 6, 36, 0 → `:`, `&`, `D`, ```.

Geçersiz: ad boş, `a/b`, satır sonlu ad; dolgusuz Base64 → INVALID_INPUT, çıkış 2.
