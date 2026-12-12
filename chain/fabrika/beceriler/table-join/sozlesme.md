# table-join 0.1.0 sözleşmesi

Görev: iki ortak tabloyu ortak adlı anahtar sütunlarla iç birleşimle birleştirir.

Girdi: `{"left": ortak tablo, "right": ortak tablo, "keys": [ad, ...]}`; başka alan yok. `keys` en az 1 ad, tekrar yok; her ad iki tabloda da vardır.

- Eşleşme: anahtar hücrelerinin hepsi birebir dizgi eşitse (kırpma, büyük/küçük harf dönüşümü yok).
- Çıkış sütunları: `left` sütunları kendi sırasıyla, ardından `right` sütunlarından anahtar olmayanlar kendi sırasıyla. Anahtar olmayan bir `right` sütun adı `left`'te de varsa girdi geçersizdir.
- Çıkış satırları: `left` satır sırasıyla; her `left` satırı için eşleşen `right` satırları `right` sırasıyla (çoğa çok eşleşme izinli). Eşleşmeyen satırlar düşer; hiç eşleşme yoksa satırsız tablo.
- Hücreler değiştirilmeden aynen taşınır.
- Ondalık metin deseni `^-?[0-9]{1,32}(\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır).
- Her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır, yeni yazılacak sütun tabloda yoktur.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
