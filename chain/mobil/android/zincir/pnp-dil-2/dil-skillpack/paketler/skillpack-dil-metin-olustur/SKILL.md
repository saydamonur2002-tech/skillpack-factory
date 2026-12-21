---
name: skillpack-dil-metin-olustur
description: "Dil arayüzünün aktardığı parçaları (satırlar ve başlık) değiştirmeden giriş, gelişme, sonuç sırasıyla tek paragrafa dizer. Paket çağırmaz; arayüzün aktardığı metinden paragraf gerektiğinde seçilir."
---

# skillpack-dil-metin-olustur

Onay bekliyor (usta onayı yok).

## Görev

Usta (20 Ara 2026 14:43): "metin olusturucu diye bir skilpqck yapalım". 14:45: "Arayüzden alsın. aktarma görevi var."
Chat şablon standardı (usta): "giriş/gelişme /sonuc. basit görev=>girdi çıktı sonuc".

Tek işi: arayüzün aktardığı parçalardan paragraf dizmek.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)
- `baslik`: arayüzün kararı (metin ya da null). `satirlar`: arayüzün aktardığı satırlar (dizi ya da null).
- `durum` `kesin` ise `paragraf` ve `bolumler` (giris, gelisme, sonuc); `bilmiyorum` ise `neden` ve boş `paragraf`.

## Kodun yaptığı (ustanın kuralı değil)

- Giriş = ilk satır, gelişme = kalan satırlar, sonuç = başlık.
- Sonunda `.`, `?` ya da `!` olmayan parçaya nokta konur; boş parça atlanır; parçalar tek boşlukla birleşir.
- Yeni sözcük, bilgi ya da yorum eklenmez. Parça yoksa `bilmiyorum` (`aktarilan-parca-yok`); paragraf 4.000 karakteri aşarsa `bilmiyorum` (`paragraf-uzun`), kısaltılmaz.

## Sınırlar

Aktarılan metnin anlamını okumaz, içerik üretmez; paragraf yalnız arayüzün taşıdığı kadardır.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı), `INTERNAL_ERROR`.
