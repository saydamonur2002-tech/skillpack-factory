---
name: skillpack-dil-tumce-dizme
description: "Rolleriyle verilen çekimli öğeleri (özne, belirteç, tamlayan, nesne, yüklem) dilin temel öğe sırasına dizip tümce kurar: tr yüklem sonda, en özne-yüklem-nesne. Yüklem ya da tamlanan yoksa açıklama ister. Paket çağırmaz; çekimli öğelerden tümce kurmak gerektiğinde seçilir."
---

# skillpack-dil-tumce-dizme

Onay bekliyor (usta onayı yok).

## Görev

Usta (21 Ara 2026): "5. Şemaları birleştirerek yeni tümceler üret." "Belirsizlik durumunda açıklama istenecek."

Tek işi: verilen öğeleri dilin öğe sırasına dizmek.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)
- `ogeler`: `rol` (ozne, belirtec, tamlayan, nesne, yuklem) ve çekimli `sozcuk`.
- `kesin`: `tumce` ve kullanılan `sira`. `aciklama-gerekli`: `neden` ve `soru`. `bilmiyorum`: rol o dilde yok.

## Kodun yaptığı (ustanın kuralı değil)

- 0.2.0 (21 Ara): `selam` ve `isaret` rolleri tümcenin başına gelir, virgülle ayrılır; yalnız bu rollerden kurulan tümcede yüklem aranmaz.
- tr sırası: özne, belirteç, tamlayan, nesne, yüklem. en sırası: özne, yüklem, nesne, belirteç (en'de tamlayan yok).
- Aynı rolden birden çok öğe "ve" / "and" ile bağlanır. İlk harf büyür (tr: i -> İ, ı -> I); bitirme işareti yoksa nokta.
- Sözcük eklenmez, çekim yapılmaz. Yüklem yoksa ya da tamlayan var ama nesne yoksa açıklama istenir.

## Sınırlar

Öğelerin anlamını okumaz, çekimi denetlemez; sıra yalnız temel öğe sırasıdır.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı), `INTERNAL_ERROR`.
