---
name: skillpack-dil-baglam-surekliligi-klon
description: "Konuşmada bu turun istenen nesnesi 3. kişi zamiriyse (o, onu, onlar) nesneyi önceki turun doğrulanmış bağlamından alır; bağlam yoksa ya da doğrulanmamışsa açıklama ister; başka bir nesne gelirse onu yeni bağlam yapar. skillpack-dil-metin-karsilastirma klonu; işlev bu dosyada tanımlı."
---

# skillpack-dil-baglam-surekliligi-klon

Onay bekliyor (usta onayı yok). Usta (21 Ara 2026): "Metin karşılaştırma yeterli. Klonla, yeni işlev tanımla, yeter."
İşlev, değerler, şemalar ve hafıza skillpack-dil-baglam-surekliligi 0.1.0'dan değiştirilmeden alındı.

## Görev

Usta (21 Ara 2026): "6. Konuşma sürekliliğini doğrulanmış bağlam üzerinden sağla." "Belirsizlik durumunda açıklama istenecek."

Tek işi: bu turun nesnesini doğrulanmış bağlamla sürdürmek.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json). `dil`: `tr` ya da `en`. `nesne`: {kavram, sozcuk} ya da null. `baglam`: {nesne, dogrulandi} ya da null.
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json).

## Kural

1. `nesne` null ise: `{durum: "aciklama-gerekli", neden: "nesne-yok", soru: SORU[dil]}`.
2. Hafızada (`assets/diller/<dil>.json`) `etiketler[nesne.kavram]` listesi `zamir` ve `kisi_3` içeriyorsa:
   - `baglam` null ise: `{durum: "aciklama-gerekli", neden: "baglam-yok", soru: SORU[dil]}`.
   - `baglam.dogrulandi` false ise: `{durum: "aciklama-gerekli", neden: "baglam-dogrulanmadi", soru: SORU[dil]}`.
   - yoksa: `{durum: "kesin", kaynak: "onceki-tur", nesne: baglam.nesne, zamir: nesne.sozcuk, baglam: {nesne: baglam.nesne, dogrulandi: true}}`.
3. Değilse: `{durum: "kesin", kaynak: "bu-tur", nesne: nesne, baglam: {nesne: nesne, dogrulandi: false}}`.

## Değerler

- `SORU`: tr = "Neyi kastediyorsun?", en = "What do you mean?".
- Hafıza: `assets/diller/` (skillpack-dil-baglam-surekliligi'nin hafızasının bayt bayt kopyası; dil başına ayrı Leibniz kümesi; sözcükleri Claude yazdı, onay bekliyor).

## Sınırlar

Bağlamı kendisi doğrulamaz; doğrulandı bilgisini çağırandan alır.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı), `INTERNAL_ERROR`.
