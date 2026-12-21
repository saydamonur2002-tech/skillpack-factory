---
name: skillpack-dil-sayi-yazma
description: "Rakamla verilen tamsayıyı (0 .. 999.999.999.999) Türkçe ya da İngilizce yazıya çevirir: 1234 -> bin iki yüz otuz dört, 123 -> one hundred twenty-three. Paket çağırmaz; bir sayının yazıyla yazılışı gerektiğinde seçilir."
---

# skillpack-dil-sayi-yazma

## Görev

Bir tamsayıyı yazıya çevirir. Tek işi budur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `dil`: `tr` ya da `en`.
- `sayi`: eksi olmayan tamsayı (şema üst sınırı 9007199254740991).
- `durum`: `kesin` ya da `bilmiyorum`. `kesin` ise `metin`; `bilmiyorum` ise `neden` (`aralik-disi`: sayı 999.999.999.999'dan büyük).

## Kural

- Sayı üçerli gruplara ayrılır (milyar, milyon, bin, birler); sıfır olan grup yazılmaz. Grup = [yüzler] [onlar] [birler].
- tr: "yüz" önüne "bir" konmaz (100 "yüz"); "bin" önüne "bir" konmaz (1000 "bin", 1200 "bin iki yüz"); milyon ve milyar önüne "bir" konur ("bir milyon"). Sözcükler boşlukla ayrılır. 0 "sıfır".
- en: "one hundred twenty-three" biçimi, "and" yok; 21-99 arası onlar ve birler tireyle ("twenty-three"). 0 "zero".

## Sınırlar

Trilyon ve üstü, eksi sayılar, kesirli sayılar, sıra sayıları (birinci, first) ve İngiliz "and"li biçimi yok. Türkçe bitişik yazım (yüzyirmi) üretilmez.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı, eksi sayı, `tr`/`en` dışı dil), `INTERNAL_ERROR`.
