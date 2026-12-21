---
name: skillpack-dil-es-anlamli
description: "Bir sözcüğün eş anlamlılarını Leibniz dil hafızasından verir: aynı dilde aynı etiketi (anlamı) taşıyan öteki sözcükler. 50 dil. Paket çağırmaz; bir sözcüğün eş anlamlısı gerektiğinde seçilir."
---

# skillpack-dil-es-anlamli

## Görev

Verilen dilde, verilen sözcükle aynı etiketi taşıyan öteki sözcükleri verir. Tek işi budur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `dil`: hafızanın 50 dilinden biri (`_diller`).
- `sozcuk`: tek sözcük. Baş/son boşluğu atılır, NFC'ye çevrilir, o dilin küçük harf kuralıyla küçültülür (tr/az: I -> ı, İ -> i; ötekiler: Unicode küçültme).
- `durum`: `kesin` ya da `bilmiyorum`. `kesin` ise `etiket`, `leibniz` (etiketin özellik asallarının çarpımı), `es_anlamlilar` (kod noktası sırası; eşi yoksa boş liste). `bilmiyorum` ise `neden`: `sozlukte-yok`.

## Kural

Anlam = etiket. Hafızada `sozcukler[dil][sözcük]` etiketi bulunur; aynı dilde aynı etiketi taşıyan öteki sözcükler eş anlamlıdır.

## Hafıza

`assets/diller/<dil>.json (dil başına ayrı küme)` (Leibniz biçimi). Sözcük hafızada yoksa paket tahmin etmez, ekleme yapmaz: `bilmiyorum`.

## Sınırlar

Yalnız hafızadaki sözcükleri bilir; çekimli biçimleri tanımaz (tam eşleşme). Eş anlamlılık hafızanın etiketlemesi kadar doğrudur (hafıza onay bekliyor).

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı, 50 dil dışı dil), `INTERNAL_ERROR`.
