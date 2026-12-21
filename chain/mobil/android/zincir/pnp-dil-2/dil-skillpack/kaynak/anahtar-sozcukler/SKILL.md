---
name: skillpack-dil-anahtar-sozcukler
description: "Türkçe ya da İngilizce bir metinde en sık geçen içerikli sözcükleri verir: hafızanın durak sözcüklerini atar, sıklığa göre sıralar (eşitse ilk geçiş). Hafızadaki sözcüklerin etiket ve Leibniz sayısını da verir. Paket çağırmaz; metnin anahtar sözcükleri gerektiğinde seçilir."
---

# skillpack-dil-anahtar-sozcukler

## Görev

Metnin en sık geçen içerikli sözcüklerini verir. Tek işi budur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `dil`: `tr` ya da `en`. `metin`: 1-10.000 karakter. `sayi`: 1-50.
- `kesin`: `anahtar_sozcukler` [{sozcuk, siklik, etiket?, leibniz?}] (etiket ve leibniz yalnız sözcük hafızadaysa). İstenenden az içerikli sözcük varsa hepsi.
- `bilmiyorum`: `neden` = `icerikli-sozcuk-yok`.

## Kural

1. Sözcükler: harf dizileri; noktalama ve rakam sözcük değildir; sözcük içindeki kesme işareti sözcükte kalır.
2. tr: kesmeden sonraki ek atılır (İstanbul'a -> istanbul). en: sondaki 's / ’s atılır.
3. O dilin küçük harf kuralıyla küçültülür (tr: I -> ı, İ -> i).
4. `durak_sozcukler[dil]` listesindekiler atılır.
5. Sıklığa göre büyükten küçüğe; eşitse metinde ilk geçiş sırası. İlk `sayi` tanesi.

## Sınırlar

Kök bulmaz: çekimli biçimler ayrı sözcük sayılır (kedi / kediyi). Durak listesi hafızadaki 31'er sözcükle sınırlı.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı, sayi 1-50 dışı), `INTERNAL_ERROR`.
