---
name: grist-if
description: "Grist IF hesap işlevini çağırır ve döndürdüğü değeri verir. Kaynak açıklaması: Returns one value if a logical expression is `True` and another if it is `False`. Bir değer için Grist IF sonucu gerektiğinde seçilir."
---

# grist-if

## Görev

Grist hesap işlevi `IF` çağrılır ve döndürdüğü değer verilir. Paket yalnız bu işi yapar; başka işlev, kip ya da komut yoktur.

Kaynak dosyadaki açıklama (İngilizce, değiştirilmeden): Returns one value if a logical expression is `True` and another if it is `False`.

## İşlev

1. `tool/main.py` stdin'den tek JSON nesnesini okur. Tek giriş noktası budur.
2. Girdi [schema/input.schema.json](schema/input.schema.json) ile denetlenir. Denetimi fastjsonschema 2.22.3 yapar.
3. `IF` çağrılır. Girdi alanları işlevin aynı adlı argümanlarıdır.
   Çalışan kod, Grist deposundan değiştirilmeden alınan dosyalardaki tanımlardır ([SOURCE.md](SOURCE.md)). Pakette başka hesap kodu yoktur.
4. Yanıt [schema/output.schema.json](schema/output.schema.json) biçiminde, RFC 8785 ile stdout'a yazılır. Yazımı rfc8785 0.1.4 yapar.

| Alan | Zorunlu | Kabul edilen türler |
| --- | --- | --- |
| `logical_expression` | evet | mantıksal değer, null, sayı |
| `value_if_true` | evet | sayı, metin |
| `value_if_false` | evet | sayı, metin |

Sonuç `result` alanındadır; türü: sayı, metin.

## Sınırlar

- Girdi en çok 65.536 bayttır. Tabloda olmayan alan ve tür kabul edilmez.
- Yanıt en çok 65.536 bayttır; daha uzun yanıt üreten çağrı Skill Runner tarafından `RESOURCE_LIMIT` ile kesilir.
- Kabul edilen türler, kaynak dosyadaki örneklerde görülen türlerle sınırlıdır; işlevin başka türlerle davranışı bu paketin kapsamında değildir.
- Girdideki sayılar sonlu olmalı, tamsayıların mutlak değeri 2^53−1'i aşmamalıdır. Sonuç bu aralığın dışındaysa ya da işlev girdiyi
  reddedip hata yükseltirse yanıt `INVALID_INPUT` olur.
- Değerler birimsizdir. Yuvarlama ve duyarlık kaynak işlevinkidir; paket ayrıca yuvarlama yapmaz. Yazımda `52.0` ile `52` aynı sayıdır.
- Varsayılan değerler kaynak işlevin kendi varsayılanlarıdır. Saat dilimi, yerel ayar, ağ, dosya ve ortam değişkeni kullanılmaz.
- Kaynak dosyalar modül olarak içe aktarılmaz; yalnız [SOURCE.md](SOURCE.md) içinde adı geçen tanımlar yürütülür.

## Önkoşullar

Linux ve Python 3.12. Çalışma ortamında fastjsonschema 2.22.3 ve rfc8785 0.1.4 kurulu olmalıdır. Bu iki kitaplık paketin
içinde değildir; künyede sürüm ve SHA-256 ile bildirilir ve ortam, bunlar için ayrılmış çevrimdışı depodan ağsız kurulur.
Kurulu değilse paket çalışmaz. Ağ kullanılmaz.

## Girdi sınıfları, sınırlar ve uç durumlar

| Kimlik | Tür | Anlam ve giriş kuralı |
| --- | --- | --- |
| `tur-bos-metin-metin` | girdi sınıfı | Argüman türleri bu örnekteki gibidir: `{"logical_expression":null,"value_if_false":"No","value_if_true":"Yes"}` (`ornek-2`). |
| `tur-mantik-sayi-sayi` | girdi sınıfı | Argüman türleri bu örnekteki gibidir: `{"logical_expression":true,"value_if_false":0,"value_if_true":0.85}` (`ornek-3`). |
| `tur-sayi-metin-metin` | girdi sınıfı | Argüman türleri bu örnekteki gibidir: `{"logical_expression":12,"value_if_false":"No","value_if_true":"Yes"}` (`ornek-1`). |

Sınır listesi (`boundaries`) boştur: kaynak dosya bu işlev için sınır ilan etmez; çağrı sözleşmesinin sınırları yukarıda yazılıdır.
Uç durum listesi (`known_edge_cases`) boştur: kaynaktaki bütün örnekler girdi sınıfı olarak kapsanır.

## Hata davranışı

Yanıt stdout'a tek satır JSON olarak yazılır; çıkış kodu yanıtla birlikte okunur.

| Çıkış kodu | `error.code` | Koşul |
| --- | --- | --- |
| 0 | — | Başarı: `{"ok":true,"result":…}` |
| 2 | `INPUT_TOO_LARGE` | Girdi 65.536 baytı aştı. |
| 2 | `INVALID_JSON` | Girdi geçerli UTF-8 JSON değil, BOM ya da yinelenen anahtar var, ya da bir sayı desteklenen aralıkta değil. |
| 2 | `INVALID_INPUT` | Girdi şemaya uymuyor, işlev girdiyi reddetti ya da sonuç yazılabilir aralıkta değil. |
| 3 | `INTERNAL_ERROR` | İşlev tamamlanamadı. |

## Örnekler

Paket kökünden çalıştırılır. Girdi stdin'e verilir, çıkış kodu `$?` ile okunur.

Geçerli çağrı (`tests/vectors.json` içindeki `ornek-1`):

```sh
python3.12 -B tool/main.py <<'GIRDI'; echo "cikis=$?"
{"logical_expression":12,"value_if_false":"No","value_if_true":"Yes"}
GIRDI
```

```text
{"ok":true,"result":"Yes"}
cikis=0
```

Geçersiz çağrı (`tests/vectors.json` içindeki `gecersiz-fazla-alan`, tanımsız alan):

```sh
python3.12 -B tool/main.py <<'GIRDI'; echo "cikis=$?"
{"ek_alan":1,"logical_expression":12,"value_if_false":"No","value_if_true":"Yes"}
GIRDI
```

```text
{"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."},"ok":false}
cikis=2
```

## Doğruluk düzeyi

`sozlesme`: beklenen değerler kaynak deposundaki `IF` işlevinin doğrudan çağrısından alınmıştır. Bağımsız kıyas yoktur;
bu yüzden hiçbir sınıf bağımsız kıyasla kapsanmaz. Ayrıntı [SOURCE.md](SOURCE.md) ve [TEACHING.md](TEACHING.md) içindedir.
