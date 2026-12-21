---
name: skillpack-dil-tumce-dizme-klon
description: "Verilen öğeleri değiştirmeden dilin temel öğe sırasına dizip tümce kurar; yüklem ya da tamlanan yoksa açıklama ister. skillpack-dil-metin-karsilastirma klonu; işlev bu dosyada tanımlı."
---

# skillpack-dil-tumce-dizme-klon

Onay bekliyor (usta onayı yok). Usta (21 Ara 2026): "Metin karşılaştırma yeterli. Klonla, yeni işlev tanımla, yeter."
İşlev, değerler ve şemalar skillpack-dil-tumce-dizme 0.2.0'dan değiştirilmeden alındı.

## Görev

Usta (21 Ara 2026): "5. Şemaları birleştirerek yeni tümceler üret." "Belirsizlik durumunda açıklama istenecek." "Arayüz yeni bilgi uydurmayacak."

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json). `dil`, `ogeler` ([{rol, sozcuk}]).
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json).

## Kural

1. Öğeler sırayla okunur. Rolü `SIRA[dil]` ve `BAS` dışındaysa: `{durum: "bilmiyorum", neden: "rol-bu-dilde-yok", rol}`. Sözcüğün baş/son boşluğu atılır; boş değilse rolünün grubuna eklenir.
2. `BAS` dışında en az bir grup varken `yuklem` grubu yoksa: `{durum: "aciklama-gerekli", neden: "yuklem-yok", soru: SORU[dil]["yuklem-yok"]}`.
3. `tamlayan` grubu varken `nesne` grubu yoksa: `{durum: "aciklama-gerekli", neden: "tamlanan-yok", soru: SORU[dil]["tamlanan-yok"]}`.
4. Hiç grup yoksa: `{durum: "aciklama-gerekli", neden: "yuklem-yok", soru: SORU[dil]["yuklem-yok"]}`.
5. Baş parçaları: `BAS` sırasıyla var olan her grup, öğeleri ", " ile birleşmiş. Gövde: `SIRA[dil]` sırasıyla var olan her grup, öğeleri `BAG[dil]` ile birleşmiş, gruplar " " ile. Tümce = baş parçaları ve (varsa) gövde ", " ile birleşmiş.
6. İlk harf büyütülür (tr: i -> İ, ı -> I; ötekiler Unicode büyük harf). Son karakter `.` `?` `!` değilse sona `.` konur.
7. `{durum: "kesin", tumce, sira}`; `sira` = var olan `BAS` rolleri, sonra var olan `SIRA[dil]` rolleri.

## Değerler

- `SIRA`: tr = ozne, belirtec, tamlayan, nesne, yuklem; en = ozne, yuklem, nesne, belirtec.
- `BAS`: selam, isaret. `BAG`: tr = " ve ", en = " and ".
- `SORU` tr: yuklem-yok = "Ne yapılsın? Tümcenin yüklemi yok.", tamlanan-yok = "Tamlayan neyi niteliyor? Tümcede nesne yok."
- `SORU` en: yuklem-yok = "What should be done? The sentence has no verb.", tamlanan-yok = "What does the modifier belong to? The sentence has no object."

## Sınırlar

Öğelerin anlamını okumaz, çekimi denetlemez; sıra yalnız temel öğe sırasıdır.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı), `INTERNAL_ERROR`.
