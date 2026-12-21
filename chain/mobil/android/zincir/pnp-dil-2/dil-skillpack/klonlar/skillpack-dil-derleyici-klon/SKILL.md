---
name: skillpack-dil-derleyici-klon
description: "Arayüzün derleyicisi: bir paketin işini yalnız o paketin skill dosyasından (SKILL.md) okur; koda bakmaz. skillpack-dil-metin-karsilastirma klonu; işlev bu dosyada tanımlı."
---

# skillpack-dil-derleyici-klon

Onay bekliyor (usta onayı yok).

## Görev

Usta (21 Ara 2026): "arayüzü => derleyici yap"; "Arayüz? koda değil => sadece skill dosyasına bakacak"; "Bir kod => bir skill => bir de lisans"; "Derleyici => agent skill okuyacak", "Agent skill => skill dosyası demek"; "kod yazma sakın. skill.md okusun yeter"; "Metin karşılaştırma? yeterli? klonla yeni işlev tanımla yeter".

Tek işi: istenen paketin skill dosyasını okuyup o paketin işini skill dosyasında yazdığı gibi yapmak.

## Girdi ve çıktı

- Girdi: çalıştırılacak paketin adı ve o paketin girdisi.
- Çıktı: o paketin skill dosyasında tanımlı çıktısı.

## Kural

1. Paket üç parçadır: kod, skill dosyası (SKILL.md, schema/), lisans (LICENSE, NOTICE).
2. Derleyici yalnız skill dosyasını okur: Girdi ve çıktı, Kural ve Değerler bölümleri ile schema/ dosyaları. Koda bakmaz.
3. Lisans paketle birlikte olduğu gibi taşınır.

## Sınırlar

Skill dosyasında yazmayan bir değeri ya da kuralı kendisi eklemez.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı), `INTERNAL_ERROR`.
