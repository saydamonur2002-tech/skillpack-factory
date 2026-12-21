---
name: skillpack-dil-duygu-yonu
description: "Türkçe ya da İngilizce metnin duygu yönünü (olumlu, olumsuz, nötr) söyler: Leibniz hafızasında duygu_olumlu / duygu_olumsuz özelliği taşıyan sözcükleri sayar, tr'de sonraki 'değil', en'de önceki not/never/no ile yönü çevirir. Paket çağırmaz; metnin duygu yönü gerektiğinde seçilir."
---

# skillpack-dil-duygu-yonu

## Görev

Metnin duygu yönünü söyler. Tek işi budur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `dil`: `tr` ya da `en`. `metin`: 1-10.000 karakter.
- `kesin`: `olumlu`, `olumsuz` (sayılar), `yon` (`olumlu` | `olumsuz` | `notr`), `isaretler` [{sozcuk, konum, etiket, leibniz, yon, olumsuzlandi}].
- `bilmiyorum`: `neden` = `duygu-sozcugu-yok`.

## Kural

1. Sözcükler: harf dizileri (kesme sözcükte kalır; tr'de kesme sonrası ek, en'de 's atılır), o dilin küçük harf kuralıyla küçültülür (tr: I -> ı, İ -> i).
2. Eşleşme: yalnız TAM eşleşme. Soldan, hafızadaki en uzun girdi (çok sözcüklü girdiler, ör. "nefret etmek", dahil) aranır. Türkçe çekimli biçimler (mutluyum, sevdim) kabul edilmez: kök + ek kuralı hafızada yok, tahmin yapılmaz.
3. Etiketi `duygu_olumlu` taşıyan sözcük olumlu, `duygu_olumsuz` taşıyan olumsuz.
4. Olumsuzlama: tr'de duygu sözcüğünden hemen sonraki sözcük "değil"; en'de hemen önceki sözcük `not`, `never` ya da `no` ise yön çevrilir (`olumsuzlandi: true`).
5. Yön: olumlu > olumsuz -> olumlu; olumlu < olumsuz -> olumsuz; eşit -> notr.

## Sınırlar

Hafızada duygu özelliği taşıyan 8 kavram var (guzel, iyi, mutlu, sevmek / cirkin, kotu, uzgun, nefret_etmek). Çekimli biçimler, "don't", "değilim", ironi ve yoğunluk (çok, biraz) hesaba katılmaz.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı, tr/en dışı dil), `INTERNAL_ERROR`.
