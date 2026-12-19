# text-extract-amounts 0.1.0 sözleşmesi

Görev: metindeki para tutarlarını (sayı ve para birimi birlikte) bulur, tutarı ondalık metne, birimi ISO 4217 koduna çevirip ortak tablo olarak verir. Kaynak: ISO 4217 kodları; özgün uygulama. Kur çevrimi yapılmaz.

Girdi: `{"text": metin}`; tek alan, zorunlu, boş olabilir.

- Para birimleri: `₺`, `TL`, `TRY` → `TRY`; `$`, `USD` → `USD`; `€`, `EUR` → `EUR`; `£`, `GBP` → `GBP`. Harfli kodlar büyük harfle ve tam sözcük olarak (hemen öncesinde ve sonrasında ASCII harf yok) tanınır.
- Sayı adayı: `[0-9]+(?:[.,][0-9]+)*` kalıbının en uzun eşleşmesi; hemen öncesi ve sonrası ASCII rakam, `.` ya da `,` ardından rakam olamaz (yani aday bütün sayı dizisidir).
- Sayının okunuşu:
  - Hem `.` hem `,` varsa: en sağdaki ayırıcının türü ondalık işaretidir ve yalnız bir kez geçer; öteki tür binlik ayırıcıdır.
  - Tek tür ayırıcı iki ya da daha çok kez geçiyorsa binlik ayırıcıdır.
  - Tek tür ayırıcı bir kez geçiyorsa: öncesinde 1–3 rakam ve sonrasında tam 3 rakam varsa binlik ayırıcıdır (`1.500` = 1500, `1,500` = 1500), değilse ondalık işaretidir (`2,5` = 2.5, `12.50` = 12.50, `1234,567` = 1234.567).
  - Binlik ayırıcılı sayıda ilk grup 1–3, sonraki her grup tam 3 rakamdır; uymayan aday yazılmaz.
- Tutar: sayı ile para birimi arasında en çok bir U+0020 ya da U+00A0 olabilir. Önce sayının ardındaki birim aranır (`100 TL`, `12,50€`), yoksa önündeki (`$1,234.56`, `TL 50`). Birimi olmayan sayı yazılmaz. İşaret yoktur: `-` tutara girmez.
- `amount`: ondalık işareti `.`, binlik ayırıcı yok, rakamlar olduğu gibi (baştaki ve sondaki sıfırlar korunur: `0,50` → `0.50`).
- `text`: birim ve sayıyı aradaki boşlukla birlikte kapsayan metin; `start` bunun ilk karakteridir.
- Çıktı: `{"ok":true,"result":{"table":{"columns":["text","amount","currency","start"],"rows":[[metin, tutar, kod, start], ...]}}}`.
- `start`: bulgunun metindeki ilk karakterinin 0’dan sayılan Unicode kod noktası konumu, ondalık metin (`"0"`, `"17"`). Satırlar metindeki sırayla yazılır; aynı değer birden çok kez geçerse her biri ayrı satırdır.

- Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar. Başka alan yok. Bulgu yoksa tablo satırsızdır (hata değildir).
- Hata: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. JSON düzeyindeki hatalar (bozuk JSON, yinelenen anahtar, 65.536 bayt sınırı) standart §5.2’ye göredir.
- Belirlenimlilik: aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat ve ortam kullanılmaz.

## Elle hesaplanmış örnek

`{"text":"Fiyat 1.250,75 TL, kargo $12.50; 3 adet ve 2,5€."}` → `1.250,75 TL` 6’da (`,` en sağda: ondalık) → 1250.75 TRY; `$12.50` 25’te → 12.50 USD; `3` birimsiz; `2,5€` 43’te → 2.5 EUR →
`{"table":{"columns":["text","amount","currency","start"],"rows":[["1.250,75 TL","1250.75","TRY","6"],["$12.50","12.50","USD","25"],["2,5€","2.5","EUR","43"]]}}`.

Geçersiz: `text` metin değil (`5`); `text` alanı yok → INVALID_INPUT, çıkış 2.
