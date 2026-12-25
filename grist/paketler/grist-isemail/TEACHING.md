# grist-isemail öğretim kaydı

Kural sürümü: 1.0.0

## Uygulanan kurallar

| Kural | Açıklama | Vektör |
| --- | --- | --- |
| K1 | Sonuç, kaynak `ISEMAIL` işlevinin aynı argümanlarla döndürdüğü değerdir. | `ornek-1`, `ornek-2`, `ornek-3`, `ornek-4`, `ornek-5`, `ornek-6`, `ornek-7`, `ornek-8`, `ornek-9`, `ornek-10`, `ornek-11`, `ornek-12`, `ornek-13`, `ornek-14`, `ornek-15`, `ornek-16`, `ornek-17`, `ornek-18`, `ornek-19`, `ornek-20`, `ornek-21`, `ornek-22`, `ornek-23`, `ornek-24`, `ornek-25`, `ornek-26`, `ornek-27`, `ornek-28`, `ornek-29`, `ornek-30`, `ornek-31`, `ornek-32`, `ornek-33`, `ornek-34`, `ornek-35`, `ornek-36`, `ornek-37`, `ornek-38`, `ornek-39`, `ornek-40`, `ornek-41`, `ornek-42`, `ornek-43`, `ornek-44`, `ornek-45`, `ornek-46` |
| K2 | İşlevin reddettiği girdi `INVALID_INPUT` alır. | kaynakta örneği yok |
| K3 | Yalnız girdi şemasındaki alanlar ve türler kabul edilir. | `gecersiz-fazla-alan`, `gecersiz-eksik-alan`, `gecersiz-yanlis-tur` |

## Sınırlar

- K1 ve K2 kaynak işlevin davranışıdır; `ornek-…` girdileri kaynak dosyadaki örneklerdir.
- K3 çağrı sözleşmesinden gelir; `gecersiz-…` girdileri kaynaktan gelmez, girdi şemasından türetilmiştir.
- Kabul edilen türler kaynak örneklerinde görülenlerle sınırlıdır.
