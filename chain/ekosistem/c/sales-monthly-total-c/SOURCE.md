# Kaynak

Özgün Skillpack uygulaması; `sales-monthly-total` 0.1.1 (Python, `tool/main.py`, `perform`) paketinin C uyarlamasıdır. Çalışan sembol: `islev`, `tool/main.c`. Kütüphane, libgcc ve üçüncü taraf kod kullanılmaz; ikiliye yalnız `tool/main.c` ve `tool/sinirlar.h` girer.
Doğruluk referansı: [beklenen sonuçlar](references/expected-results.md) (Python paketiyle aynı dosya).

## Derleme

`chain/ekosistem/c/paketle.py` ikiliyi iki kez derler ve iki SHA-256 aynı değilse durur. Derleyici ve bayraklar künyede `runtime.native.toolchain` altında kayıtlıdır. Glibc ile statik bağlama, ikiliye LGPL kodu katar (lisans izin listesinde yok); bu yüzden program bağımsız (freestanding) yazıldı.

## Kenar davranışları

Amaç Python başvurusuyla bayt bayt aynı yanıttır. Başvuru 0.1.1 sürümünde standarda uydurulduğu için C sürümü de aynı kuralı uygular:

- Desenler ECMA-262 anlamıyla okunur: `$` yalnız metnin sonunda tutar. `"TRY\n"` para birimi, `"100\n"` tutarı ve LF'li tarih `INVALID_INPUT` olur.
- JSON iç içeliğinin sınırı yoktur: 65536 bayta sığan her geçerli JSON ayrıştırılır ve şemaya gider (§5.2). Şemaya uymayan derin değer `INVALID_INPUT` olur.
- Kayan sayılar hesaplanmaz; ikili64'e yuvarlanınca sonsuz olup olmadığı `sinirlar.h`'deki ondalık eşikle karşılaştırılır.

## Denetim alanı

`denetim` sürümleri F3 üreticisini değil, bu paketi kuran `paketle.py` 0.1.1 ile `chain/tests/test_f7.py` 0.1.1'i gösterir.
