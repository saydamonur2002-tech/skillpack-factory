# uue-coz 0.1.0 sözleşmesi

Görev: UUE (uuencode) metnini çözer ve dosya adını, izin kipini ve içeriği verir. Kaynak: Linear belgesi "Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları (19 Ara 2026)", işlev 49. Özgün uygulama.

Girdi: `{"uue_text": metin}`; tek alan, zorunlu.

- Satırlar `\n` ile ayrılır; her satırın sonundaki tek `\r` atılır. `begin` satırından önceki satırlar ve `end` satırından sonraki her şey yok sayılır.
- İlk `begin ` ile başlayan satır: `begin <kip> <ad>`; kip tam 3 sekizlik rakam (`000`–`777`); kipten sonra tek boşluk ve ad (satırın geri kalanı). Ad uue-kodla ad kuralına uymalıdır (UTF-8, 1–255 bayt, boşlukla başlamaz ve bitmez, denetim karakteri, `/`, `\` yok). `begin` satırı yoksa geçersizdir.
- Sonraki satırlar veri satırıdır, `end` satırına kadar: ilk karakter uzunluk n = (kod − 32) & 63 (``` ve boşluk 0 sayılır), n 0–45; satırda en az 4·⌈n/3⌉ karakter daha olmalı, her karakter U+0020–U+0060 aralığında; fazladan karakterler yok sayılır. Her karakter (kod − 32) & 63 değerini verir. n = 0 olan satır veri sonudur; ondan sonra gelen ilk satır tam `end` olmalıdır.
- `end` satırı yoksa ya da sıfır uzunluk satırı olmadan `end` gelirse geçersizdir.

Çıktı: `{"ok":true,"result":{"name": ad, "mode": "644", "content_base64": Base64}}` (kip olduğu gibi 3 hane metin).

- Kurala uymayan tek bir alan ya da üye bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Başka alan yok.
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt girdi sınırı) standart §5.2’ye göredir. Çıktı sınırı künyenin `limits.output_bytes` değeridir (524.288 bayt).
- Belirlenimlilik: zaman, saat dilimi, kullanıcı, izin ya da sistem bilgisi çıktıya girmez; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnek

`begin 644 a.txt\n":&D`\n`\nend\n` → `{"name":"a.txt","mode":"644","content_base64":"aGk="}`. Boşluklu eski biçim `begin 644 a.txt\n":&D \n \nend\n` de aynı sonucu verir (boşluk 0).

Geçersiz: `begin` yok; kip `64` ya da `888`; kısa veri satırı; `end` yok → INVALID_INPUT, çıkış 2.
