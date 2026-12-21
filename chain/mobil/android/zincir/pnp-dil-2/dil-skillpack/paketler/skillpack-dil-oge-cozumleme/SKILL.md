---
name: skillpack-dil-oge-cozumleme
description: "Türkçe ya da İngilizce bir tümcenin öznesini, yüklemini ve belirtili nesnesini bulur (tr SOV, en SVO kuralı; sözcük bilgisi dil hafızasından). Paket çağırmaz; tümcenin ögelerini bilmek gerektiğinde seçilir."
---

# skillpack-dil-oge-cozumleme

## Görev

Bir tümcede özneyi, yüklemi ve belirtili nesneyi bulur. Tek işi budur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `dil`: `tr` ya da `en`. `tumce`: tek tümce (en çok 500 karakter).
- `durum`: `kesin` ise `ozne`, `yuklem`, `nesne` verilir (bulunamayan öge `null`). `bilmiyorum` ise `neden`: `bilinmeyen-sozcuk` (sözcükler `bilinmeyen` alanında) ya da `oge-yok`.

## Kural

- tr (SOV): yüklem son sözcüktür (çekimli fiil ya da yalın/-DIr ekli ad, sıfat). Belirtili nesne: yüklemden önce, kökü hafızada ad olan ve -(y)I belirtme eki taşıyan, yükleme en yakın sözcük. Ünsüzle biten adda belirtme ile 3. kişi iyelik aynı yazılır (kitabı); önceki sözcük -(n)In ilgi eki taşıyorsa iyelik sayılır. Özne: ilk sözcük eksiz ad, zamir ya da özel adsa; "o"dan sonra ad gelirse o gösterme sıfatıdır.
- en (SVO): yüklem hafızadaki fiilin ilk biçimi (önündeki yardımcı fiil ve not öbeğe girer); özne öncesindeki, nesne sonrasındaki ad öbeği (the/a/an atılır); edatla başlayan öbek nesne değildir.
- Sözcükler hafızadaki sözcüklerden kuralla üretilen biçimlerle tanınır. Hafızada olmayan sözcük varsa `bilmiyorum`.

## Sınırlar

- Özne öbeği tek sözcüktür (tr); sıfatlı ya da çoğul özne, tamlama özne bulunmaz (`null`).
- "O kitabı okudu" gibi o'nun zamir mi gösterme sıfatı mı olduğu belirsiz tümcede özne `null`.
- Ad yüklemli İngilizce tümce (The cat is small) yüklem fiil olmadığı için `bilmiyorum`.
- Çekim yalnız dört zaman (geçmiş -dI, şimdiki -Iyor, gelecek -AcAk, geniş) ve altı kişi; başka ekler (ettirgen, -mIş, soru eki) tanınmaz.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı, `tr`/`en` dışı dil), `INTERNAL_ERROR`.
