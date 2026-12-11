# F7 — Dil ve ekosistem adaptörleri (11 Aralık 2026)

Standarda kural eklenmedi; Standart v3.0.0 değiştirilmedi. Plan şeması (`schema/plan.schema.json`) değişmedi.
İkinci ortam **deneysel** ve **standart dışıdır**: v3.0.0 §1 yalnız Linux üzerindeki Python 3 paketlerini kapsar.

## Seçim notu (PAT-105)

İkinci ortam: **C, kütüphanesiz statik linux-x86_64 ELF** (`native-elf`).

- Modelsiz, belirlenimli, yalnız işlemci. Çalışma zamanı bağımlılığı yok; ikili yalnız kendi kaynağından derlenir.
- Kök skillpack de C programıdır; aynı araç zinciri (gcc 13.3.0) makinede zaten kurulu, **hiçbir kurulum yapılmadı**.
- Node 22, Go, Rust, Java da makinede vardı. Seçilmedi: her biri ya bir çalışma zamanı (Node, Java) ya da büyük bir
  standart kütüphane getiriyor; ortak sözleşmenin dil bağımsız olduğunu göstermek için en az ortak payda C idi.
- **Lisans bulgusu:** glibc ile statik bağlama, ikiliye LGPL kod katar; LGPL §4.4 izin listesinde yok. Bu yüzden program
  `-nostdlib -ffreestanding` ile, kendi `_start`'ı ve üç sistem çağrısıyla (read, write, exit_group) yazıldı.

Destek sınırı: yalnız `linux-x86_64`, yalnız işlev profili, yalnız `--deneysel-katalog` ile.

## Adaptör arayüzü (PAT-113)

`skillchain/adapters.py`. Runner'ın çağrı sırası (§5.3) aynı kaldı; ortama göre değişen üç şey adaptöre taşındı:
künyenin `runtime` denetimi, işçi ortamının ölçümü, işçi komutu.

| Adaptör | Katalog | `runtime` | İşçi komutu | Ortam denetimi |
| --- | --- | --- | --- | --- |
| `python` | `catalog/` (standart) | `python`, `platform`, `dependencies` (Ek A) | `python -B tool/main.py` | Python ana.alt sürümü, bağımlılık sürümleri, ağ kapalı, uid ≠ 0 |
| `native-elf` | `catalog-deneysel/` | `native`, `platform`, `dependencies: []` | `tool/main` | mimari eşleşmesi, ağ kapalı, uid ≠ 0; ELF statik mi (PT_INTERP yok) |

Adaptör künyeden değil **paketin geldiği katalogdan** seçilir. Standart katalogdaki bir C paketi ve deneysel katalogdaki bir
Python paketi `PACKAGE_REJECTED` alır; bir paket künyesini değiştirerek ortam seçemez. Deneysel katalog varsayılan kapalıdır.

```
$PY -m skillchain.validate --deneysel-katalog catalog-deneysel plans/satis-aylik-xlsx-karma.plan.json
$PY -m skillchain.execute plans/satis-aylik-xlsx-karma.plan.json --input csv_text=@fixture/sales.csv \
    --out runs/ornek --worker-python $PY --deneysel-katalog catalog-deneysel
```

**Raporda belirtilmesi gereken iki yeni alan:**

1. Deneysel künyede `runtime.native` (Ek A dışında): `format: elf64-x86_64-static`, `entry: tool/main`, `sources`,
   `toolchain` (derleyici, sürüm, bayraklar). Künyenin geri kalanı Ek A alanlarını taşır. Bu paket yayın kaydı alamaz.
2. Koşu kaydında her adıma ve denemeye isteğe bağlı `runtime` alanı (`python-3.12.14`, `native-elf-linux-x86_64`).
   `log_format` değişmedi (`skillchain-run/0.2`); eski kayıtlar okunur.

## İki ortamda ortak sözleşme (PAT-118)

`sales-monthly-total-c` 0.1.0, `sales-monthly-total` 0.1.0'ın C uyarlamasıdır. Şemalar, test vektörleri, LICENSE ve beklenen
sonuçlar Python arşivinden bayt bayt kopyalanır (`ekosistem/c/paketle.py`). Kanıt:

- **Ortak fixture'lar:** paketteki 6 vektör runner üzerinden iki ortamda aynı çıkış kodu ve aynı yanıt baytları.
- **Karma zincir:** `plans/satis-aylik-xlsx-karma.plan.json`: `oku` (Python) → `topla` (C) → `yaz` (Python).
  `runs/f7-karma` ve `runs/f7-python`: her adımın istek ve yanıt özetleri aynı; `aylik-satis.xlsx` ve
  `aylik_toplamlar.json` bayt bayt aynı (F6 tam koşusunun XLSX'iyle de aynı, SHA-256 bc9bdcf2…); `xlsx_check` eşleşti.
- **Geniş fark taraması:** `ekosistem/c/fark_tarama.py`, 1497 girdi, **fark 0** (`runs/f7-capraz/fark-tarama.json`).
- **Yeniden üretilebilir derleme:** iki derleme aynı ikiliyi verir; `paketle.py --denetle` kayıtlı arşivle bayt bayt aynı.

## Kenar durumlar raporu (PAT-121)

Aşağıdakiler iki ortamda aynı sonucu verir; ilk üçü **başvurunun kendi davranışıdır** ve C sürümü onları bilerek izler.

| Konu | Davranış | Not |
| --- | --- | --- |
| Desen ve sondaki LF | `"TRY\n"` para birimi, `"100\n"` tutarı kabul edilir; çıktıda para birimi `"TRY\n"` olur | jsonschema `pattern` Python `re.search` kullanır; `$` sondaki tek LF'den önce de tutar. Sözleşme açığı: düzeltmek şemanın değişmesi demektir, karar sizin. |
| İç içelik sınırı | Derin JSON `INVALID_JSON` | Eşik, `rfc8785.dumps`'ın Python yığın sınırıdır (1000). Kök diziyse ilk dolu nesnede `utf-16be` kodeki içe aktarılır ve eşik 12 kademe düşer. **Python sürümüne bağlı**; sözleşmenin değil ortamın özelliği. C sürümü Python 3.12.3'teki değerleri izler. |
| Sayılar | `|tamsayı| ≤ 2^53−1`; ikili64'e yuvarlanınca sonsuz olan kayan sayı reddedilir; `NaN`, `Infinity`, `01`, `1.` reddedilir | Eşikler `sinirlar.h`'de ondalık olarak; test Python ile yeniden hesaplar. |
| Unicode | Geçersiz UTF-8, aşırı uzun kodlama, UTF-8 vekil, U+10FFFF üstü, BOM, eşlenmemiş `\ud800` → `INVALID_JSON`; çözülmüş biçimi aynı yinelenen anahtar → `INVALID_JSON` | Para biriminde `Ü` gibi harf `INVALID_INPUT`. |
| Tarih | 0000 yılı, 13. ay, 31 Nisan, 29 Şubat 1900 → `INVALID_INPUT`; 29 Şubat 2000/2024 geçerli | `date.fromisoformat` ile aynı. |
| Tutar | 24 tam + 8 kesir basamak; `-0` toplamı `"0"` (eksi sıfır yok); kesir basamağı en ince satırınki | `Decimal` ile aynı; C tarafında 10^9 tabanlı tam sayı haneleri. |
| Boyut | 65536 bayt kabul, 65537 `INPUT_TOO_LARGE` | |

## Destek matrisi ve kapsam kararı (PAT-102)

| Ortam | Durum | Nerede | Not |
| --- | --- | --- | --- |
| Python 3.12, linux-x86_64 | **Desteklenen** (Standart v3.0.0) | `catalog/` | F5/F6 davranışı aynı. |
| C (kütüphanesiz statik ELF), linux-x86_64 | **Deneysel**, standart dışı | `catalog-deneysel/` | Tek paket: `sales-monthly-total-c`. Yayın kaydı yok. |
| C, linux-aarch64 | Desteklenmiyor | | Adaptör mimariyi denetliyor; paket yok. |
| Node, Go, Rust, Java, dinamik ELF | Desteklenmiyor | | Dinamik ELF adaptörce reddedilir. |

**Ölçülen fark (11 Aralık 2026, aynı makine, ortanca, 30 çağrı, yalıtımsız doğrudan çağrı):**

| Girdi | Python 3.12 | C | Yanıt baytları |
| --- | --- | --- | --- |
| 2 satır (110 bayt) | 84 ms | 0,24 ms | aynı |
| 1400 satır (57 KB) | 110 ms | 0,75 ms | aynı |

Bellek (en yüksek RSS, boş girdi): Python 19 MB, C 8,8 MB. Çalışma ortamı: Python ortamı 4,3 MB + yorumlayıcı, C ikilisi 19 KB.
Zincir içinde fark küçülür (`topla` adımı 190 ms → 88 ms), çünkü runner'ın yalıtım ve ortam denetimi süresi baskındır.

**Öneri (kabul kapısı "gerçek fayda yoksa çok dilli hedef küçültülür"):** *kapsamı daralt.* Ortak sözleşme dil bağımsız
çalışıyor ve iki ortam yan yana bayt bayt aynı sonucu verdi; C çağrı başına yaklaşık 100 kat hızlı. Ama bu fayda bugünkü
zincirde runner yükü yüzünden görünmüyor ve C'yi standarda almak Ek A `runtime`, §5.2 ve §5.3 adım 4'ün değişmesi demektir.
Python standart ortam olarak kalsın; C deneysel katalogda dursun. Standart değişikliği kararı sizindir.

## Sorun standartta mı, uygulamada mı?

| Bulgu | Kaynak | Açıklama |
| --- | --- | --- |
| C paketi standarda uygun olamaz | Standardın kapsamı (bilinçli) | §1 yalnız Python 3; §5.2 ve §5.3 adım 4 komutu `python -B tool/main.py` olarak sabitler; Ek A `runtime.python` zorunlu. Kusur değil, kapsam kararı. |
| Glibc statik bağlama LGPL kod katar | Benim derleme seçimim | §4.4 izin listesi pakete giren bileşene uygulanır, §4.6 paket dışı ortama uygulanmaz. Standart doğru; kütüphanesiz yazımla çözüldü. |
| `"TRY\n"` kabul ediliyor | **Uyulmaması** (Python `jsonschema`) | §5.1 Draft 2020-12 der; Draft 2020-12 `pattern` için ECMA-262 ister. ECMA-262'de `^[A-Z]{3}$` `"TRY\n"`'i reddeder (Node 22 ile denendi); Python `re.search` kabul eder. Runner da aynı kütüphaneyi kullandığı için girdi ve çıktı doğrulaması aynı açığı taşır. Katalogdaki üç paketin 11 deseni etkilenir. C paketi bu davranışı bilerek kopyalar; yani o da Draft 2020-12'ye uymaz. |
| Derin ama geçerli JSON `INVALID_JSON` alıyor | **Uyulmaması** + standartta küçük boşluk | §5.2 `INVALID_JSON` koşulları iç içelik saymaz; geçerli JSON için doğru kod `INVALID_INPUT`'tur. Python paketi ve runner `RecursionError`'ı `INVALID_JSON`'a bağlar, sonuç Python sürümüne göre değişir (§6 ile çelişir). Standart bir iç içelik sınırı da koymaz; sınır koymak kural eklemektir, karar sizindir. |
| İşçi Python'u 3.12.3, künye 3.12.14 | **Uyulmaması** (ortam) | F5'ten beri bilinen sınır. |

## Kurulum yönergesi (PAT-104)

Sürümler: gcc 13.3.0 (Ubuntu 13.3.0-6ubuntu2~24.04.1), Python 3.12 + `requirements-runtime.txt` (yeni bağımlılık yok).

```
cd chain
$PY ekosistem/c/paketle.py              # ikiliyi iki kez derler, aynı değilse durur; catalog-deneysel/ altına yazar
$PY ekosistem/c/paketle.py --denetle    # kayıtlı arşivle bayt bayt karşılaştırır
SKILLCHAIN_WORKER_PYTHON=$PY $PY tests/test_f7.py     # 17 test (~1 dk)
$PY ekosistem/c/fark_tarama.py --cikti runs/f7-capraz/fark-tarama.json   # 1497 girdi (~4 dk)
```

Farklı gcc sürümü farklı ikili ve farklı arşiv özeti verir; bu durumda planlardaki `archive_sha256` de değişir.
`test_f7.py` yeniden üretilebilirlik testini o zaman atlar.

## Bilinen sınırlar

- Deneysel katalogda tek paket var; CSV okuma ve XLSX yazma C'ye taşınmadı.
- Yerel işçinin bellek sınırı runner'ın Python işçisiyle aynı yoldan uygulanır; C ikilisinin 16 MB sabit bölgesi bunun altında.
- İç içelik eşiği Python sürümüne bağlı olduğu için C sürümünün eşiği yalnız ölçüldüğü ortamda (3.12.3) birebir doğrudur.
