---
name: skillpack-dil-heceleme
description: "Türkçe bir sözcüğü hecelerine böler (her hecede bir ünlü; iki ünlü arasındaki ünsüzlerden yalnız sonuncusu sonraki heceye geçer). Paket çağırmaz; bir sözcüğün hecelerini bilmek gerektiğinde seçilir."
---

# skillpack-dil-heceleme

## Görev

Türkçe tek bir sözcüğü hecelerine böler. Tek işi budur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `dil`: yalnız `tr`.
- `sozcuk`: tek sözcük. Türkçe küçük harf kuralıyla küçültülür (I -> ı, İ -> i).
- `durum`: `kesin` ya da `bilmiyorum`. `kesin` ise `heceler` verilir; `bilmiyorum` ise `neden` (`harf-disi`, `unlu-yok`).

## Kural

Her hecede bir ünlü vardır. İki ünlü arasında ünsüz yoksa ikinci ünlü yeni hece başlatır; ünsüz varsa yalnız son ünsüz sonraki heceye geçer.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı, `tr` dışı dil), `INTERNAL_ERROR`.
