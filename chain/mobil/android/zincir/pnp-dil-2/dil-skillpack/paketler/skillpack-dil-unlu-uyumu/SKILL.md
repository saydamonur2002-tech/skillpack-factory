---
name: skillpack-dil-unlu-uyumu
description: "Türkçe bir sözcüğün büyük ünlü uyumuna (hep kalın ya da hep ince) ve küçük ünlü uyumuna (düzden sonra düz; yuvarlaktan sonra dar-yuvarlak ya da düz-geniş) uyup uymadığını söyler. Paket çağırmaz; bir sözcüğün ünlü uyumunu denetlemek gerektiğinde seçilir."
---

# skillpack-dil-unlu-uyumu

## Görev

Türkçe tek bir sözcüğün büyük ve küçük ünlü uyumuna uyup uymadığını söyler. Tek işi budur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `dil`: yalnız `tr`.
- `sozcuk`: tek sözcük. Türkçe küçük harf kuralıyla küçültülür (I -> ı, İ -> i).
- `durum`: `kesin` ya da `bilmiyorum`. `kesin` ise `unluler` (sözcükteki ünlüler, sırayla), `kalin_ince` (her ünlünün kalın/ince türü), `buyuk_uyum` ve `kucuk_uyum` (true/false) verilir; `bilmiyorum` ise `neden` (`harf-disi`, `unlu-yok`).

## Kural

- Kalın ünlüler a ı o u; ince ünlüler e i ö ü. Düz: a e ı i; yuvarlak: o ö u ü. Geniş: a e o ö; dar: ı i u ü.
- Büyük ünlü uyumu: bütün ünlüler kalın ya da bütün ünlüler ince.
- Küçük ünlü uyumu: ardışık her ünlü çiftinde, düz ünlüden sonra düz ünlü gelir; yuvarlak ünlüden sonra dar-yuvarlak (u ü) ya da düz-geniş (a e) gelir.
- Tek ünlülü sözcük iki uyuma da uyar. â, î, û sırasıyla a, i, u özellikleriyle sayılır.

## Sınırlar

Paket kuralın sonucunu verir; sözcüğün uyuma uymamasının doğal olup olmadığını (alıntı sözcük, birleşik sözcük, -yor, -ken, -leyin, -ki gibi uyuma girmeyen ekler) bilmez. Sözcüğün Türkçede var olup olmadığını denetlemez.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı, `tr` dışı dil), `INTERNAL_ERROR`.
