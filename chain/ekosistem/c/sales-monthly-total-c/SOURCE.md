# Kaynak

Özgün Skillpack uygulaması; `sales-monthly-total` 0.1.0 (Python, `tool/main.py`, `perform`) paketinin C uyarlamasıdır. Çalışan sembol: `islev`, `tool/main.c`. Kütüphane, libgcc ve üçüncü taraf kod kullanılmaz; ikiliye yalnız `tool/main.c` ve `tool/sinirlar.h` girer.
Doğruluk referansı: [beklenen sonuçlar](references/expected-results.md) (Python paketiyle aynı dosya).

## Derleme

`chain/ekosistem/c/paketle.py` ikiliyi iki kez derler ve iki SHA-256 aynı değilse durur. Derleyici ve bayraklar künyede `runtime.native.toolchain` altında kayıtlıdır. Glibc ile statik bağlama, ikiliye LGPL kodu katar (lisans izin listesinde yok); bu yüzden program bağımsız (freestanding) yazıldı.

## Bilinen farklar ve bilerek izlenen davranışlar

Amaç Python başvurusuyla bayt bayt aynı yanıttır. Başvurunun şu kenar davranışları aynen izlenir:

- Desenler Python `re.search` anlamıyla okunur: `$` metnin sonunda ya da sondaki tek LF'den önce tutar. `"TRY\n"` para birimi ve `"100\n"` tutarı kabul edilir; LF'li tarih takvim denetiminde `INVALID_INPUT` olur.
- JSON iç içelik sınırı başvurudaki `rfc8785.dumps` özyinelemesinin Python yığın sınırıdır; sınırı aşan girdi `INVALID_JSON` olur. C sürümü aynı eşiği bir bedel modeliyle hesaplar (`deger_oku`).
- Kayan sayılar hesaplanmaz; ikili64'e yuvarlanınca sonsuz mu, sıfır mı olduğu `sinirlar.h`'deki iki ondalık eşikle karşılaştırılır.

## Denetim alanı

`denetim` sürümleri F3 üreticisini değil, bu paketi kuran `paketle.py` 0.1.0 ile `chain/tests/test_f7.py` 0.1.0'ı gösterir.
