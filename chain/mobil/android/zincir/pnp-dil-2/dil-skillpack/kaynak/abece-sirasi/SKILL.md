---
name: skillpack-dil-abece-sirasi
description: "Sözcükleri Türkçe (a b c ç d e f g ğ h ı i j k l m n o ö p r s ş t u ü v y z) ya da İngilizce (a-z) abece sırasına dizer; büyük-küçük harf eşit sayılır. Paket çağırmaz; bir sözcük listesini dilin abecesine göre sıralamak gerektiğinde seçilir."
---

# skillpack-dil-abece-sirasi

## Görev

Sözcükleri o dilin abece sırasına dizer. Tek işi budur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `dil`: `tr` ya da `en`.
- `sozcukler`: 1-1000 sözcük, her biri 1-64 karakter.
- `durum`: `kesin` ya da `bilmiyorum`. `kesin` ise `sirali` (sözcükler özgün yazılışlarıyla, sıralı); `bilmiyorum` ise `neden` (`abece-disi`) ve `sozcuk` (abece dışı karakter içeren ilk sözcük).

## Kural

- tr abecesi: a b c ç d e f g ğ h ı i j k l m n o ö p r s ş t u ü v y z. en abecesi: a-z.
- Karşılaştırma harf harf, abecedeki yere göre; biri ötekinin başıysa kısa olan önce gelir.
- Büyük ve küçük harf eşittir; tr'de Türkçe küçültme kullanılır (I -> ı, İ -> i). Anahtarı eşit sözcükler girdideki sıralarını korur.
- Karar: boşluk, kesme ('), tire (-), rakam, düzeltme işaretli harfler (â î û) ve abecede olmayan her karakter abece dışıdır. Listede böyle bir karakter varsa sıralama yapılmaz, `bilmiyorum` denir.

## Sınırlar

Birden çok sözcüklü adları (New York), kesmeli ekli adları (İstanbul'a), düzeltme işaretli sözcükleri (kâğıt) ve rakamlı dizeleri sıralamaz. Sözlük sırasındaki ek kuralları (ör. düzeltme işaretinin eşitlikte sayılması) uygulamaz.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı, boş liste, `tr`/`en` dışı dil), `INTERNAL_ERROR`.
