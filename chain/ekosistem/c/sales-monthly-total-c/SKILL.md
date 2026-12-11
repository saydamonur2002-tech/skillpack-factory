---
name: sales-monthly-total-c
description: "Sum sales by calendar month using exact decimal arithmetic; experimental native C build of sales-monthly-total 0.1.0, outside Skillpack Standard v3.0.0."
---

# sales-monthly-total-c

DENEYSEL. Standart v3.0.0 yalnız Linux üzerinde Python 3 paketlerini kapsar; bu paket kapsam dışıdır ve yayın kaydı alamaz. Yalnız zincir çalıştırıcısının deneysel kataloğundan, yerel ELF adaptörüyle çalışır.

Görev `sales-monthly-total` 0.1.0 ile aynıdır: satırlar takvim ayına göre kesin ondalık aritmetikle toplanır. Tarih sırası sonucu değiştirmez. Para birimi girdi tarafından belirtilir. Toplamlar ay sırasıyla ondalık dize olarak çıkar. Şemalar ve test vektörleri Python paketinden bayt bayt aynı kopyalanmıştır.

[Girdi şeması](schema/input.schema.json) ve [çıktı şeması](schema/output.schema.json).

## Önkoşul

linux-x86_64. Çalışma zamanı bağımlılığı yoktur: `tool/main` statik, kütüphanesiz bir ELF dosyasıdır. Kaynak `tool/main.c` ve `tool/sinirlar.h`.

## Örnekler

Geçerli çağrı, `sum` vektörü. Çıkış kodu 0.

```sh
printf '%s' '{"currency":"TRY","sales_rows":[{"amount":"0.1","date":"2026-01-01"},{"amount":"0.2","date":"2026-01-31"}]}' | ./tool/main
echo "$?"
```

Eksik zorunlu alanlar. `INVALID_INPUT`, çıkış kodu 2.

```sh
printf '%s' '{}' | ./tool/main
echo "$?"
```

## Hata davranışı

Girdi 65536 baytı aşarsa `INPUT_TOO_LARGE`, JSON geçersizse `INVALID_JSON`, şemaya ya da takvime uymazsa `INVALID_INPUT`; çıkış kodu 2. İç hata `INTERNAL_ERROR`, çıkış kodu 3. Metinler §5.2'deki sabit metinlerdir.

## Kapsam kimlikleri

- `one-month` — sum
- `empty` — empty
