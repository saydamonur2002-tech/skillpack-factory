---
name: skillpack-dil-baglam-surekliligi
description: "Konuşmada bu turun istenen nesnesi 3. kişi zamiriyse (o, onu, onlar) nesneyi önceki turun doğrulanmış bağlamından alır; bağlam yoksa ya da doğrulanmamışsa açıklama ister; başka bir nesne gelirse onu yeni bağlam yapar. Paket çağırmaz; çok turlu konuşmada zamirin neyi gösterdiği gerektiğinde seçilir."
---

# skillpack-dil-baglam-surekliligi

Onay bekliyor (usta onayı yok).

## Görev

Usta (21 Ara 2026): "6. Konuşma sürekliliğini doğrulanmış bağlam üzerinden sağla." "Belirsizlik durumunda açıklama istenecek."

Tek işi: bu turun nesnesini doğrulanmış bağlamla sürdürmek.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)
- `nesne`: Heidegger yuvasının bu turdaki nesnesi (kavram, sozcuk) ya da null. `baglam`: önceki turun nesnesi ve `dogrulandi`, ya da null.
- `kesin`: `nesne`, `kaynak` (bu-tur ya da onceki-tur) ve sonraki tura geçecek `baglam`. `aciklama-gerekli`: `neden` ve `soru`.

## Kodun yaptığı (ustanın kuralı değil)

- Zamir, hafızada (assets/diller) etiketi `zamir` ve `kisi_3` olan kavramdır.
- Zamir + doğrulanmış bağlam: nesne bağlamdan gelir. Zamir + bağlam yok ya da doğrulanmamış: açıklama istenir.
- Başka bir nesne: o kullanılır ve yeni bağlam olur, `dogrulandi` false (doğrulama dört yuvadan yeniden geçişindir).
- Nesne yoksa önceki bağlam kendiliğinden eklenmez, açıklama istenir.

## Sınırlar

Bağlamı kendisi doğrulamaz; doğrulandı bilgisini çağırandan alır.

## Hatalar

`INPUT_TOO_LARGE` (65.536 bayt), `INVALID_JSON`, `INVALID_INPUT` (şema dışı), `INTERNAL_ERROR`.
