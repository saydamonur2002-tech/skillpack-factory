---
name: skillpack-dil-zit-anlamli
description: "Bir sözcüğün zıt anlamlısını Leibniz dil hafızasından verir: kutup (ve varsa duygu) özelliği ters çevrilmiş kavramı Leibniz sayısıyla bulur, o dildeki sözcüklerini verir. 50 dil. Paket çağırmaz; bir sözcüğün karşıtı gerektiğinde seçilir."
---

# skillpack-dil-zit-anlamli

## Görev

Verilen dilde, verilen sözcüğün karşıt etiketini ve o etiketi taşıyan sözcükleri verir. Tek işi budur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `dil`: hafızanın 50 dilinden biri. `sozcuk`: tek sözcük; baş/son boşluk atılır, NFC, o dilin küçük harf kuralı (tr/az: I -> ı, İ -> i).
- `kesin`: `etiket`, `leibniz`, `karsit_etiket`, `karsit_leibniz`, `karsit_sozcukler` (kod noktası sırası).
- `bilmiyorum`: `neden` = `sozlukte-yok` | `kutup-yok` | `karsit-yok` | `karsit-belirsiz` | `dilde-karsilik-yok`; bulunabilen alanlar (etiket, leibniz, karşıt etiket/leibniz, adaylar) yine verilir.

## Kural

Karşıt kavram, özellik kümesi aynı olup yalnız `kutup_arti` <-> `kutup_eksi` (varsa `duygu_olumlu` <-> `duygu_olumsuz` da) yer değiştirmiş kavramdır:

    leibniz(karşıt) = leibniz(k) / asal(kutup_arti) × asal(kutup_eksi)   (ya da tersi)
    duygu özelliği varsa: / asal(duygu_olumlu) × asal(duygu_olumsuz)     (ya da tersi)

Hafızada Leibniz sayısı bu hedefe eşit olan kavram karşıttır. Kutup özelliği yoksa, hedefi taşıyan kavram yoksa ya da birden çoksa: `bilmiyorum`. Karşıt kavram var ama o dilde sözcüğü yoksa: `bilmiyorum` (`dilde-karsilik-yok`), karşıt etiket yine verilir.

## Sınırlar

Yalnız kutup özelliği taşıyan kavramların karşıtını bulur; çekimli biçimleri tanımaz. Çoğu dilde hafıza yalnız 10 temel sözcük taşıdığından karşıtın sözcüğü çoğu zaman eksiktir.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı), `INTERNAL_ERROR`.
