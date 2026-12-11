# F5 — Zincir yürütme ve plan tanımı

Bu klasör sales-* örneklemindeki üç beceriyi (modelsiz varyant) bir plan dosyasıyla zincirler:
CSV oku → aylık toplam → XLSX yaz. Standart v3.0.0 §5.3 ve §10'a dayanır; standarda kural eklemez.

| Yol | İçerik |
| --- | --- |
| `schema/plan.schema.json` | Plan şeması (PAT-37): adım kimliği, beceri sürümü ve arşiv özeti, sabit parametreler, bağlantılar, çıktı eşlemesi. |
| `plans/satis-aylik-xlsx.plan.json` | Geçerli zincir. |
| `plans/bozuk/` | 17 bozuk plan: 4'ü şema seviyesinde, 13'ü bağlantı doğrulamasında reddedilir. |
| `skillchain/validate.py` | Çalıştırmadan önce bağlantı ve tür denetimi (PAT-38). İşçi başlatmaz. |
| `skillchain/runner.py` | Asgari Skill Runner (§5.3): katalogdan ad+sürüm+özetle paket, bütünlük, girdi/çıktı şeması, ağsız ve yetkisiz işçi. |
| `skillchain/execute.py` | Zincir yürütücüsü (§10): hata, eksik girdi veya geçersiz başvuruda sonraki adımı çalıştırmaz. |
| `skillchain/xlsx_check.py` | XLSX'i beceri kodundan bağımsız, standart kütüphaneyle okuyup beklenen sonuçla karşılaştırır. |
| `catalog/` | Usta onaylı üç paketin özgün arşivleri (bayt bayt, registry arşivinden). |
| `fixture/` | PAT-123 test CSV'si (SHA-256 2c7a63b1…) ve beklenen aylık TRY toplamları. |
| `tests/test_chain.py` | Plan, bağlantı, tam koşu, belirlenimlilik, hata sonrası durma ve runner sözleşmesi testleri. |

## Doğrulanan bağlantı kuralları

Yinelenen adım, döngü, adım sırası, bilinmeyen adım/girdi/sonuç alanı, katalogda olmayan paket,
zorunlu alanın verilmemesi, becerinin tanımadığı alan, sabit değerin girdi şemasına uymaması,
aynı alanın hem sabit hem bağlantı olması ve üretici/tüketici şema uyumsuzluğu
(tür, desen, sınırlar, dizi öğeleri, nesne alanları).

## Çalıştırma

İşçi ortamı Python 3.12 ve paketlerin `runtime` bağımlılıklarıdır (jsonschema 4.26.0, rfc8785 0.1.4,
xlsxwriter 3.2.9 ve bunların bağımlılıkları). Yürütücü de aynı ortamda çalışır. Sürümler ve özetler
künyeden alındı (`requirements-runtime.txt`).

```
uv venv --python python3.12 /yol/venv312
uv pip install --python /yol/venv312/bin/python --require-hashes --no-deps -r requirements-runtime.txt
PY=/yol/venv312/bin/python   # işçi `nobody` olarak çalıştığı için herkesçe okunabilir bir yerde olmalı
$PY -m skillchain.validate plans/*.plan.json plans/bozuk/*.plan.json   # chain/ içinden
$PY -m skillchain.execute plans/satis-aylik-xlsx.plan.json --input csv_text=@fixture/sales.csv --out runs/ornek --worker-python $PY
$PY skillchain/xlsx_check.py runs/ornek/aylik-satis.xlsx fixture/expected_monthly_totals.json
SKILLCHAIN_WORKER_PYTHON=$PY $PY tests/test_chain.py
```

## İlk koşu (11 Aralık 2026)

`runs/` altında üç koşunun kaydı var (Python 3.12.3; künye 3.12.14 istiyor, runner yalnız ana.alt sürümü denetler):

- `tam-kosu`: üç adım tamamlandı, 3 işçi. `aylik-satis.xlsx` beklenen tabloyla eşleşti (xlsx_check ve openpyxl ile ayrıca okundu); iki koşu bayt düzeyinde aynı.
- `hata-sonrasi-dur`: 2026-02-30 tarihli CSV ile `oku` adımı INVALID_INPUT (çıkış 2) verdi; `topla` ve `yaz` çalışmadı, 1 işçi.
- `bozuk-plan-red`: `tur-uyumsuz` planı 5 TYPE_MISMATCH ile çalıştırılmadan reddedildi, 0 işçi.

## Bilinen sınırlar

- Runner, F3'teki skill-runner prototipinin yerine geçmez; iki uygulama birleştirilmeli.
- Çalışma kopyası salt okunur dosya izinleriyle korunur ve işçi `nobody` olarak çalışır; tam bağlama (mount) yalıtımı yok.
- İşçi Python'u künyedeki 3.12.14 değil 3.12.3; yama farkı denetlenmiyor.
- `usta_onayi` künyede hâlâ `pending`; §9.2 yayın kaydı yok. Katalog aday kaydı olarak kullanılıyor.
- `fixture/expected_monthly_totals.json` PAT-123 yorumundaki tablodan yeniden yazıldı; özgün dosyanın özeti (72c15a16…) ile aynı bayt değil. Değerler testte tam sayı kuruşla bağımsız olarak yeniden hesaplanıyor.
