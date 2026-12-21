---
name: skillpack-dil-metin-karsilastirma
description: "İki metni sözcük düzeyinde karşılaştırır: en uzun ortak altdiziyle (LCS) hangi sözcüklerin aynı kaldığını, silindiğini, eklendiğini sırayla ve sayılarıyla verir. Dilden bağımsız, paket çağırmaz."
---

# skillpack-dil-metin-karsilastirma

## Görev

İki metnin farkını sözcük düzeyinde gösterir. Tek işi budur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `metin_a`, `metin_b`: her biri en çok 3.000 karakter ve en çok 400 sözcük.
- `durum`: `kesin` ise `islemler` (sırayla `{tur, sozcuk}`, tur `ayni`, `silinen`, `eklenen`) ve `sayilar`. `bilmiyorum` ise `neden`: `sozcuk-yok`.

## Kural

- Sözcükler boşluğa (boşluk, sekme, satır sonu) göre ayrılır; büyük/küçük harf ve noktalama sözcüğün parçasıdır.
- LCS dinamik programlamayla: U[i][j] = a[i:] ile b[j:] sonlarının LCS uzunluğu. Baştan yürünür: eşit sözcük `ayni`; değilse U[i+1][j] >= U[i][j+1] ise `silinen`, yoksa `eklenen`. Eşitlikte silinen önce gelir (belirlenimli).

## Sınırlar

- Sözcük sayısı sınırı 400 (her metin), karakter sınırı 3.000: en kötü durumda yanıt 65.536 bayta sığsın diye. Aşım `INVALID_INPUT`.
- Birden çok eşit uzunlukta LCS varsa yalnız eşitlik kuralının seçtiği verilir; anlam ya da benzer sözcük (geldi/gelir) karşılaştırılmaz.
- Metinlerden biri boşsa (sözcük yok) `bilmiyorum`.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı alan ya da değer, 400 sözcük aşımı), `INTERNAL_ERROR`.
