---
name: skillpack-dil-internet-esle
description: "Hafızada (Leibniz kümelerinde) olmayan bir sözcüğü, paketin 6 katmanlı kaynak listesinde katman sırasıyla (1 en güvenilir) arar; okuyabildiği ve erişebildiği ilk kaynakta sözcüğün kaydını bulursa anlamını, katmanını, güvenini (1-3 kesin, 4-5 zannî, 6 gündelik) ve ham kaydı verir, bulamazsa bilmiyorum der. Paket çağırmaz; hafızada olmayan sözcük internetten eşlenecekse seçilir."
---

# skillpack-dil-internet-esle

## Görev

Tek işi: hafızada olmayan sözcüğü internetteki güvenli kaynaktan eşlemek.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json), çıktı şeması: [schema/output.schema.json](schema/output.schema.json)
- `sozcuk`: küçük harfle, boşluksuz, en çok 64 kod noktası.
- `dil`: isteğe bağlı, `tr` ya da `en`. Verilmezse her dilin satırı denenir (sözcük hafızada olmadığı için dili de bilinmeyebilir).
- `kayitli_yanitlar`: isteğe bağlı, adres -> {status, body}. Verilirse ağa çıkılmaz; test içindir.
- Çıktı `durum`: kaynağın güveni (`kesin`, `zanni`, `gundelik`) ya da `bilmiyorum`. Bulunduysa `katman`, `kaynak` (adres ve listedeki satır no), `anlam` (ilk anlam), `sozcuk_turu`, `ham` (kaynaktaki kaydın JCS metni). Her durumda `denenen`: sırayla denenen her satır ve sonucu (`okuyucu-yok`, `adres-kurulamadi`, `erisilemedi`, `http-<kod>`, `sinir-asildi`, `okunamadi`, `yok`, `bulundu`).

## Kaynak listesi

[assets/kaynak-katmanlari.txt](assets/kaynak-katmanlari.txt). Veri standardının (21 Ara) satır biçimi, var olan `alansoz` türü:
`alansoz <dil> kaynak-katman-<N> <kesin|zanni|gundelik> <okuyucu> <adres>`. Dosya usta onaylı değil (ilk satır `onaylandi` değil).

## Kurallar

- Satırlar önce katmana (1, 2, … 6), aynı katmanda dosyadaki sıraya göre denenir. Bulunan ilk kayıt kullanılır, sonrası denenmez.
- Güven, satırın kendi alanından gelir; paket güveni yükseltmez.
- Okuyucusu `-` olan satır ağa çıkmadan `okuyucu-yok` olarak geçilir. Bugün tek okuyucu `wordset-json`.
- Ağ: yalnız satırdaki adrese HTTPS GET, yönlendirme izlenmez, en çok 8.388.608 bayt (8 MiB), 8 sn. Sınırı aşan gövde ya da 60.000 baytı aşan kayıt `sinir-asildi` olur; hiçbir veri sessizce düşmez.
- Bir kayıt satırı 2.048 baytı aşarsa liste okunmaz (INTERNAL_ERROR).

## Önkoşullar

Linux x86_64 üzerinde Python 3.13.18. Çalışma zamanı ve test bağımlılığı yoktur (yalnız standart kitaplık). Canlı çağrı ağ ister; testler ağsız koşar.

## Hata davranışı

| Çıkış | `error.code` | Koşul |
| --- | --- | --- |
| 0 | — | Başarı (bilmiyorum da başarıdır) |
| 2 | `INPUT_TOO_LARGE` | Girdi 65.536 baytı aştı. |
| 2 | `INVALID_JSON` | UTF-8/JSON bozuk, BOM, yinelenen anahtar veya desteklenmeyen sayı. |
| 2 | `INVALID_INPUT` | Şema sağlanmadı. |
| 3 | `INTERNAL_ERROR` | Kaynak listesi bozuk ya da işlev tamamlanamadı. |

## Örnek (ağsız, vektör `zephyr-katman-3`)

```sh
python3 -B -m unittest discover -s tests -v
```
