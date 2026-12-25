---
name: grist-sum
description: "Grist SUM işleviyle bir dizi değerin toplamını verir: sayıları, mantıksal değerleri ve dizileri alır, sayı olmayan öğeleri 0 sayar. Değerlerin Grist SUM kurallarıyla toplanması gerektiğinde seçilir."
---

# grist-sum

## Görev

Bir dizi değerin toplamını Grist hesap işlevi `SUM` ile verir. Paket yalnız bu işi yapar; başka işlev, kip ya da komut yoktur.

## İşlev

Kodun yaptığı iş sırasıyla şudur:

1. `tool/main.py` stdin'den tek JSON nesnesini okur. Tek giriş noktası budur.
2. Girdi [schema/input.schema.json](schema/input.schema.json) ile denetlenir. Denetimi fastjsonschema 2.22.3 yapar.
3. `SUM(*values)` çağrılır. Çalışan kod, Grist deposundan değiştirilmeden alınan
   `references/upstream/sandbox/grist/functions/math.py` dosyasındaki `SUM`, `_chain`, `_chain_numeric_a` ve
   `info.py` dosyasındaki `ISNUMBER`, `ISLOGICAL` tanımlarıdır. Pakette başka hesap kodu yoktur.
4. Yanıt [schema/output.schema.json](schema/output.schema.json) biçiminde, RFC 8785 ile stdout'a yazılır. Yazımı rfc8785 0.1.4 yapar.

`values`, `SUM` işlevine sırayla verilen argümanların dizisidir. Her argüman bir sayı, bir mantıksal değer ya da bir dizidir.
Dizinin öğeleri sayı, mantıksal değer, metin ya da `null` olabilir. Sonuç `result` alanında tek sayıdır.

## Sınırlar

Kodun yapmadığı ve kabul etmediği şeyler:

- Girdi en çok 65.536 bayttır ve en az bir argüman taşır. Başka alan kabul edilmez.
- Argüman olarak metin, `null` ya da nesne kabul edilmez. Dizi içinde dizi ve nesne kabul edilmez.
- Girdideki sayılar sonlu olmalı, tamsayıların mutlak değeri 2^53−1'i aşmamalıdır. Aynı sınır sonuç için de geçerlidir.
- Değerler birimsizdir. Yuvarlama yapılmaz; toplam, ikili64 sayıların verilen sırayla toplanmasıdır.
- Yazımda `52.0` ile `52` aynı sayıdır; tamsayı ile ondalık ayrımı sonuçta taşınmaz.
- Varsayılan değer yoktur. Saat dilimi, yerel ayar, ağ, dosya ve ortam değişkeni kullanılmaz.
- `math.py` ve `info.py` modül olarak içe aktarılmaz; yalnız yukarıda adı geçen beş tanım yürütülür. Aynı dosyalardaki
  öteki işlevler bu paketle çağrılamaz.

## Önkoşullar

Linux ve Python 3.12. Doğrudan çağrıda kurulum gerekmez: fastjsonschema ve rfc8785 `vendor/` altındaki arşivlerden yüklenir.
Skill Runner ile çağrıda Runner bu iki kitaplığın işçi ortamında kurulu olmasını ister; `vendor/` altındaki iki arşiv
ağsız kurulur. Kurulu değilse Runner `RUNNER_UNAVAILABLE` verir ve paket çalıştırılmaz.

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
