---
name: grist-sum
description: "Grist SUM işleviyle bir dizi değerin toplamını verir: sayıları, mantıksal değerleri ve dizileri alır, sayı olmayan öğeleri 0 sayar. Değerlerin Grist SUM kurallarıyla toplanması gerektiğinde seçilir."
---

# grist-sum

## Görev

Grist hesap işlevi `SUM` çağrılır ve toplam döndürülür. Paket yalnız bu işi yapar.

## Girdi ve çıktı

- Girdi şeması: [schema/input.schema.json](schema/input.schema.json)
- Çıktı şeması: [schema/output.schema.json](schema/output.schema.json)

Girdi tek alanlı bir JSON nesnesidir. `values`, `SUM` işlevine sırayla verilen argümanların dizisidir ve en az bir öğe taşır.
Her argüman bir sayı, bir mantıksal değer ya da bir dizidir. Dizinin öğeleri sayı, mantıksal değer, metin ya da `null` olabilir.
Başka alan ve başka tür kabul edilmez.

Sonuç `result` alanında tek sayıdır. Değerler birimsizdir. Yuvarlama yapılmaz. Sayılar ikili64 olarak okunur ve
RFC 8785 ile yazılır; bu yazımda `52.0` ile `52` aynı sayıdır. Varsayılan değer yoktur. Saat dilimi ve yerel ayar kullanılmaz.

## Önkoşullar

Linux ve Python 3.12. Kurulum gerekmez: girdi denetimi ve sayı yazımı kitaplıkları `vendor/` altındaki arşivlerden yüklenir.
Ağ kullanılmaz.

## Girdi sınıfları, sınırlar ve uç durumlar

| Kimlik | Tür | Anlam ve giriş kuralı |
| --- | --- | --- |
| `tek-dizi` | girdi sınıfı | `values` tek bir sayı dizisi taşır. Dizinin öğeleri toplanır. |
| `dizi-ve-sayi` | girdi sınıfı | `values` dizileri ve tek sayıları birlikte taşır. Hepsi sırayla toplanır. |
| `sonuc-araligi` | sınır | Toplam sonlu olmalı ve tamsayıysa mutlak değeri 2^53−1'i aşmamalıdır. Aşan girdi `INVALID_INPUT` alır. |
| `mantiksal-deger` | uç durum | `true` 1, `false` 0 sayılır. |
| `sayi-olmayan-oge` | uç durum | Dizideki metin ve `null` öğeleri 0 sayılır. Sayı gibi görünen metin de (`"3"`) 0 sayılır. |

## Hata davranışı

Yanıt stdout'a tek satır JSON olarak yazılır; çıkış kodu yanıtla birlikte okunur.

| Çıkış kodu | `error.code` | Koşul |
| --- | --- | --- |
| 0 | — | Başarı: `{"ok":true,"result":…}` |
| 2 | `INPUT_TOO_LARGE` | Girdi 65.536 baytı aştı. |
| 2 | `INVALID_JSON` | Girdi geçerli UTF-8 JSON değil, BOM ya da yinelenen anahtar var, ya da bir sayı desteklenen aralıkta değil. |
| 2 | `INVALID_INPUT` | Girdi şemaya uymuyor ya da `sonuc-araligi` sınırı aşıldı. |
| 3 | `INTERNAL_ERROR` | İşlev tamamlanamadı. |

## Örnekler

Paket kökünden çalıştırılır. Girdi stdin'e verilir, çıkış kodu `$?` ile okunur.

Geçerli çağrı (`tests/vectors.json` içindeki `ornek-1`):

```sh
printf '%s' '{"values":[[5,15,30]]}' | python3.12 -B tool/main.py; echo "cikis=$?"
```

```text
{"ok":true,"result":50}
cikis=0
```

Geçersiz çağrı (`tests/vectors.json` içindeki `gecersiz-1`, zorunlu alan yok):

```sh
printf '%s' '{}' | python3.12 -B tool/main.py; echo "cikis=$?"
```

```text
{"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."},"ok":false}
cikis=2
```

## Doğruluk düzeyi

`sozlesme`: beklenen değerler kaynak deposundaki `SUM` işlevinin doğrudan çağrısından alınmıştır. Bağımsız kıyas yoktur;
bu yüzden hiçbir sınıf bağımsız kıyasla kapsanmaz. Ayrıntı [SOURCE.md](SOURCE.md) ve [TEACHING.md](TEACHING.md) içindedir.
