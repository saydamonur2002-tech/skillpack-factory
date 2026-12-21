---
name: skillpack-dil-komut-okuma
description: "Türkçe ya da İngilizce bir buyruğu iş (fiil) ve nesne olarak ayırır; ikisini de dil hafızasındaki kavram adıyla verir (dosyayı sil -> iş silmek, nesne dosya). Paket çağırmaz; bir komutun ne yapılmasını istediğini bilmek gerektiğinde seçilir."
---

# skillpack-dil-komut-okuma

## Görev

Bir buyruğu iş ve nesne olarak ayırır. Tek işi budur.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

- `dil`: `tr` ya da `en`. `komut`: tek buyruk (en çok 300 karakter).
- `durum`: `kesin` ise `is` (kavram adı), `is_sozcuk`, `nesne` (kavram adı ya da `null`), `nesne_sozcuk` (komuttaki öbek ya da `null`). `bilmiyorum` ise `neden`: `bilinmeyen-sozcuk` (sözcükler `bilinmeyen` alanında), `fiil-yok`, `kalip-disi`.

## Kural

- tr: son sözcük hafızadaki fiilin buyruk biçimi: yalın gövde (sil, aç, oku, git, ye ...), gövde + -(y)In (silin, okuyun, gidin, yiyin) ya da -(y)InIz (siliniz). Nesne önündeki öbek: baş sözcük kökü hafızada ad, eksiz ya da -(y)I belirtme ekli; önünde yalnız sıfat ya da bu/şu/o/bir/her.
- en: ilk sözcük (please atılır) hafızadaki fiilin yalın biçimi; kalan öbek (the/a/an/this atılır) sıfat* + ad.
- Hafızada olmayan sözcük varsa `bilmiyorum`.

## Sınırlar

- Yönelme, bulunma, ayrılma ekli tümleç (okula git, eve gel) ve edatlı öbek (go to school) `kalip-disi`; olumsuz buyruk (silme) ve çok fiilli buyruk tanınmaz.
- Zamir nesne (open it) `kalip-disi`; sondaki please ve "lütfen" hafızada yok.
- Nesne öbeğinde yalnız baş sözcüğün kavramı verilir; sıfatlar yalnız `nesne_sozcuk` içinde kalır.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı alan ya da değer), `INTERNAL_ERROR`.
