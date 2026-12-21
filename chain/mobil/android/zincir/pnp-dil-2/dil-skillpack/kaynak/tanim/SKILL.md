---
name: skillpack-dil-tanim
description: "Türkçe ya da İngilizce bir sözcüğün tanımını Leibniz dil hafızasından verir; etiketini, özellik adlarını ve Leibniz sayısını da verir. Paket çağırmaz; bir sözcüğün sözlük tanımı gerektiğinde seçilir."
---

# skillpack-dil-tanim

## Görev

Bir sözcüğün hafızadaki tanımını verir. Tek işi budur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `dil`: `tr` ya da `en`. `sozcuk`: tek sözcük; baş/son boşluk atılır, NFC, o dilin küçük harf kuralı (tr: I -> ı, İ -> i).
- `kesin`: `etiket`, `leibniz`, `tanim` (`tanimlar[etiket][dil]`), `ozellikler` (özellik adları, hafıza sırası).
- `bilmiyorum`: `neden` = `sozlukte-yok` | `tanim-yok`.

## Kural

Sözcük -> etiket (`sozcukler[dil]`), etiket -> tanım (`tanimlar[etiket][dil]`) ve özellikler (`etiketler[etiket]`). Leibniz sayısı özellik asallarının çarpımıdır.

## Sınırlar

Tanımlar yalnız tr ve en'de; hafızada 52 kavram var. Çekimli biçimleri tanımaz (tam eşleşme). Tanımlar onay bekleyen hafızadan gelir.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı, tr/en dışı dil), `INTERNAL_ERROR`.
