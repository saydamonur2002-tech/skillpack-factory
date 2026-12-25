# grist-substitute öğretim kaydı

Kural sürümü: 1.0.0

## Uygulanan kurallar

| Kural | Açıklama | Vektör |
| --- | --- | --- |
| K1 | Sonuç, kaynak `SUBSTITUTE` işlevinin aynı argümanlarla döndürdüğü değerdir. | `ornek-1`, `ornek-2`, `ornek-3`, `ornek-4`, `ornek-5`, `ornek-6`, `ornek-7`, `ornek-8`, `ornek-9`, `ornek-10`, `ornek-11`, `ornek-12`, `ornek-13`, `ornek-15` |
| K2 | İşlevin reddettiği girdi `INVALID_INPUT` alır. | `ornek-14` |
| K3 | Yalnız girdi şemasındaki alanlar ve türler kabul edilir. | `gecersiz-fazla-alan`, `gecersiz-eksik-alan`, `gecersiz-yanlis-tur` |

## Sınırlar

- K1 ve K2 kaynak işlevin davranışıdır; `ornek-…` girdileri kaynak dosyadaki örneklerdir.
- K3 çağrı sözleşmesinden gelir; `gecersiz-…` girdileri kaynaktan gelmez, girdi şemasından türetilmiştir.
- Kabul edilen türler kaynak örneklerinde görülenlerle sınırlıdır.
