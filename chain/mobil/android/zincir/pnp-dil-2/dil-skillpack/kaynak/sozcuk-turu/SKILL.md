---
name: skillpack-dil-sozcuk-turu
description: "Bir sözcüğün ad mı, fiil mi, sıfat mı olduğunu bulur: önce Leibniz dil hafızasındaki etiketin tür özelliğinden, yoksa Türkçe ek kuralından (-mak/-mek fiil; -lI, -sIz sıfat; -lIk ad). Paket çağırmaz; bir sözcüğün türünü bilmek gerektiğinde seçilir."
---

# skillpack-dil-sozcuk-turu

## Görev

Sözcüğün türünü (ad, fiil, sıfat) söyler. Tek işi budur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `dil`: `tr` ya da `en`.
- `sozcuk`: tek sözcük; tr Türkçe küçük harf kuralıyla (I -> ı, İ -> i), en küçük harfe çevrilir.
- `durum`: `kesin` ya da `bilmiyorum`. `kesin` ise `tur` (`ad`, `fiil`, `sifat`) ve `kaynak` (`hafiza`, `kural`). `bilmiyorum` ise `neden`: `hafizada-yok-kural-tutmadi`.

## Kural

1. Sözcük hafızada (`sozcukler[dil]`) varsa etiketinin `tur_ad` / `tur_fiil` / `tur_sifat` özelliği kesin sonuçtur (`kaynak: hafiza`). Hafıza ek kuralından önce gelir (ekmek: ad).
2. Yoksa, yalnız tr ve yalnız Türkçe harflerden oluşan sözcükte ek kuralı (`kaynak: kural`): -mak/-mek -> fiil; -lık/-lik/-luk/-lük -> ad; -sız/-siz/-suz/-süz ve -lı/-li/-lu/-lü -> sifat. Ekten önce en az bir ünlü kalmalıdır.
3. Hiçbiri değilse `bilmiyorum`.

## Hafıza

`assets/diller/<dil>.json (dil başına ayrı küme)` (Leibniz biçimi). Hafızaya ekleme yapılmaz.

## Sınırlar

- Ek kuralı yalnız biçime bakar: o ekle biten ama o eki taşımayan sözcükte yanılır ("ekmek" hafızada olmasaydı fiil derdi; "deli" sıfat çıkar ama -lI eki taşımaz). Çekimli sözcük (kitaplar, geldi) türlenmez.
- Bir sözcüğün birden çok türü (yazmak/yaz) ayrılmaz; hafızadaki tek etiket geçerlidir.
- en için ek kuralı yok.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı, `tr`/`en` dışı dil), `INTERNAL_ERROR`.
