---
name: skillpack-dil-sayi-okuma
description: "Yazıyla yazılmış Türkçe ya da İngilizce sayıyı (0 .. 999.999.999.999) rakama çevirir: yüz yirmi üç -> 123, two thousand and five -> 2005. Paket çağırmaz; metindeki yazılı sayının değeri gerektiğinde seçilir."
---

# skillpack-dil-sayi-okuma

## Görev

Yazıyla yazılmış bir sayıyı tamsayıya çevirir. Tek işi budur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `dil`: `tr` ya da `en`.
- `metin`: yalnız sayı sözcükleri, boşlukla ayrılmış (en çok 512 karakter). O dilin küçük harf kuralıyla küçültülür.
- `durum`: `kesin` ya da `bilmiyorum`. `kesin` ise `sayi` (0 .. 999999999999); `bilmiyorum` ise `neden` (`taninmayan-sozcuk`, `kurala-aykiri`).

## Kural

- Sayı = [grup milyar] [grup milyon] [grup bin] [grup]; ölçekler büyükten küçüğe, her biri en çok bir kez. Grup (1..999) = [yüzler] [onlar] [birler].
- tr sözcükleri: sıfır, bir..dokuz, on..doksan, yüz, bin, milyon, milyar. "yüz" önüne "bir" konmaz ("bir yüz" kurala aykırı); "bin" tek başına 1000'dir, "bir bin" kurala aykırı; milyon ve milyar önünde grup ister ("bir milyon").
- en sözcükleri: zero..nineteen, twenty..ninety, hundred, thousand, million, billion, and. "twenty-three" ve "twenty three" ikisi de olur; her ölçek ve "hundred" önünde grup gerekir ("one hundred", "one thousand"). "and" yalnız "hundred"den sonra ya da bir ölçekten sonra, ardından 1..99 gelecekse.
- "sıfır"/"zero" yalnız tek başına.
- Tanınmayan sözcük `taninmayan-sozcuk`; tanınan sözcüklerin kurala aykırı dizilimi (ör. "yüz yüz", "on iki yüz", "thousand") `kurala-aykiri`.

## Sınırlar

Bitişik yazım (yüzyirmiüç), rakamla karışık yazım (3 bin), kesirler, sıra sayıları (yüzüncü, third), ekli biçimler (yüze), "a hundred", virgüllü İngilizce yazım ve trilyon/trillion yok.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı, `tr`/`en` dışı dil), `INTERNAL_ERROR`.
