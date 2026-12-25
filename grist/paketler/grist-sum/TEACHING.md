# grist-sum öğretim kaydı

Kural sürümü: 1.0.1

## Uygulanan kurallar

| Kural | Açıklama | Vektör |
| --- | --- | --- |
| K1 | Dizi argümanının öğeleri toplanır. | `ornek-1` |
| K2 | Diziler ve tek sayılar birlikte verilebilir; hepsi sırayla toplanır. | `ornek-2`, `ornek-3` |
| K3 | Dizideki metin ve `null` öğeleri 0 sayılır. Sayı gibi görünen metin de 0 sayılır. | `ornek-4`, `ornek-5` |
| K4 | `true` 1, `false` 0 sayılır. | `ornek-4`, `ornek-5` |
| K5 | Toplam sonlu olmalı, tamsayıysa mutlak değeri 2^53−1'i aşmamalıdır; aşan girdi `INVALID_INPUT` alır. | `sinir-1`, `sinir-2`, `sinir-3`, `sinir-4` |
| K6 | `values` zorunludur, en az bir öğe taşır, başka alan kabul edilmez. | `gecersiz-1`, `gecersiz-2`, `gecersiz-3`, `gecersiz-4` |

## Sınırlar

- Yuvarlama yapılmaz; sonuç ikili64 toplama sırasına göre oluşur.
- K1–K4 kaynak işlevin davranışıdır; `ornek-1` … `ornek-5` girdileri kaynak dosyadaki örneklerdir.
- K5 ve K6 çağrı sözleşmesinden gelir; kaynak dosyada bunlara ait örnek yoktur.
- Dizi içinde dizi ve nesne kabul edilmez.
