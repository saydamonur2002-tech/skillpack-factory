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
| `skillchain/redact.py` | F6: kayıt ve raporda gizli değer ve sır/kişisel veri deseni maskeleme. |
| `skillchain/report.py` | F6: koşu raporu, olay zaman çizelgesi ve sızıntı denetimi (yerel hata inceleme). |
| `tests/test_f6.py` | F6: koşu kimliği ve olaylar, adım raporu, dört hata türü, iptal, yeniden deneme, maskeleme. |
| `tests/testpack.py`, `tests/f6_kosular.py` | F6: yalnız testte kullanılan deneme paketi ve kanıt koşularını üreten betik. |
| `skillchain/adapters.py`, `skillchain/errors.py` | F7: ekosistem adaptörleri (Python; deneysel yerel ELF). |
| `ekosistem/` | F7: seçim notu, destek matrisi, kenar durumlar raporu, kurulum; C paketinin kaynağı, `paketle.py`, `fark_tarama.py`. |
| `catalog-deneysel/` | F7: standart dışı `sales-monthly-total-c` 0.1.0 (yalnız `--deneysel-katalog` ile). |
| `plans/satis-aylik-xlsx-karma.plan.json` | F7: Python → C → Python karma zincir. |
| `tests/test_f7.py` | F7: adaptör seçimi, ELF denetimi, iki ortamda vektör ve kenar durum eşitliği, karma zincir, yeniden üretilebilir derleme. |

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

## F6 — Hata yönetimi ve izlenebilirlik (11 Aralık 2026)

Standarda kural eklenmedi; §5.2/§5.3 hata kodları, sabit metinler ve çıkış kodları aynen kullanılır.
Aşağıdakiler yalnız yürütücünün kayıt ve rapor biçimidir (`skillchain-run/0.2`).

- **Koşu kimliği ve olaylar (PAT-41):** her koşu `run-<UTC zaman>-<8 hex>` kimliği alır. `events` listesindeki
  her olay (`run_started`, `step_started`, `attempt_started`, `attempt_finished`, `step_finished`,
  `step_skipped`, `output_written`, `run_finished`) aynı kimliği, sıra numarasını ve UTC zaman damgasını
  taşır; adım olayları beceri adı, sürümü ve arşiv özetini içerir.
- **Adım raporu (PAT-117):** `report` her plan adımı için `basarili` / `basarisiz` / `atlandi` / `iptal`
  durumunu, deneme sayısını, süreyi ve toplam süreyi verir; `failed_step` başarısız adımı gösterir.
  `python -m skillchain.report runs/<koşu>/run-log.json` okunur tablo ve kök neden yazar, `--olaylar`
  zaman çizelgesini, `--sizinti` sır/kişisel veri desenlerini arar.
- **Hata sınıfları ve iptal (PAT-112):** hata kodu `girdi`, `sure`, `kaynak`, `beceri`, `altyapi`, `iptal`
  sınıfına bağlanır. Runner protokol yanıtını değiştirmeden bir neden etiketi bırakır: `wall_timeout`,
  `malformed_output`, `worker_crashed` (sinyal adıyla), `empty_output`, `output_schema_mismatch`,
  `skill_error` vb. Kullanıcı iptali (Ctrl-C/SIGTERM veya `cancel` olayı) işçi süreç grubunu öldürür,
  kalan adımları ve çıktı yazımını atlar, koşu `cancelled` olur.
- **Yeniden deneme (PAT-114):** varsayılan kapalı. Plan bir adıma `retry: {max_attempts ≤ 3, on: [...]}`
  verebilir; yalnız `TIMEOUT`, `INTERNAL_ERROR`, `RUNNER_UNAVAILABLE`. Girdi hataları (çıkış 2) hiç
  yeniden denenmez. Önceki adımlar tekrar çalışmaz; çıktı dosyaları bütün adımlar bitince bir kez yazılır.
- **Gizlilik (PAT-108, PAT-110, kabul kapısı):** plan girdisi `"sensitive": true` ile işaretlenir. Bu
  girdinin değeri ve özeti, ondan türeyen istek/yanıt/çıktı özetleri kayda yazılmaz. Kayıt diske
  yazılmadan önce gizli değerlerin tam eşleşmesine ve API anahtarı, e-posta, telefon, TC kimlik no,
  IBAN, kart deseni taramasına uğrar. Hata kaydında run kimliği, adım, sınıf, kod, neden ve yönlendirme
  kalır; girdi ve sonuç kalmaz. Beklenmeyen yürütücü hatasında yalnız istisna türü yazılır.

Kanıt koşuları `runs/f6-*` altında (her birinde `run-log.json` ve `rapor.txt`): `tam-kosu`, `girdi-hatasi`
(gerçek zincir, CLI), `zaman-asimi`, `bozuk-cikti`, `cokme`, `iptal`, `retry-sinirli`, `gizli-girdi`
(deneme paketi). Sekizi de `--sizinti` denetiminden temiz geçti. Testler:

```
SKILLCHAIN_WORKER_PYTHON=$PY $PY tests/test_f6.py       # 22 test
SKILLCHAIN_WORKER_PYTHON=$PY $PY tests/f6_kosular.py runs # kanıt koşularını yeniden üretir
```

## F7 — Dil ve ekosistem adaptörleri (11 Aralık 2026)

Ayrıntı: [ekosistem/README.md](ekosistem/README.md). Standarda kural eklenmedi, plan şeması değişmedi. Runner işçi komutunu
ve ortam denetimini adaptörden alır; Python yolu F5/F6 ile aynı (`test_chain` 10/10, `test_f6` 22/22). İkinci ortam deneysel
C (kütüphanesiz statik ELF). Karma zincir `runs/f7-karma`, yalnız Python zinciriyle (`runs/f7-python`) bayt bayt aynı XLSX
üretti; 1497 girdilik fark taramasında fark 0 (`runs/f7-capraz/`). Yeni alanlar: deneysel künyede `runtime.native`,
koşu kaydında adım/deneme başına `runtime`.

## Bilinen sınırlar

- Runner, F3'teki skill-runner prototipinin yerine geçmez; iki uygulama birleştirilmeli.
- Çalışma kopyası salt okunur dosya izinleriyle korunur ve işçi `nobody` olarak çalışır; tam bağlama (mount) yalıtımı yok.
- İşçi Python'u künyedeki 3.12.14 değil 3.12.3; yama farkı denetlenmiyor.
- `usta_onayi` künyede hâlâ `pending`; §9.2 yayın kaydı yok. Katalog aday kaydı olarak kullanılıyor.
- F6 desen maskelemesi bilinen biçimlerle sınırlı; gizli değerin güvenilir yolu planda `sensitive` işaretidir.
- Deneme paketi `f6-test-davranis` yalnız testte geçici katalogda kurulur; gerçek katalogda değildir.
- `retry` için yan etki denetimi künyedeki `profile: function` değerine dayanır; katalog zaten yalnız bu profili yüklediğinden
  `RETRY_NOT_ALLOWED` bugün tetiklenmez, ileride başka profil gelirse koruma olarak durur.
- `fixture/expected_monthly_totals.json` PAT-123 yorumundaki tablodan yeniden yazıldı; özgün dosyanın özeti (72c15a16…) ile aynı bayt değil. Değerler testte tam sayı kuruşla bağımsız olarak yeniden hesaplanıyor.
- F7 C paketi deneysel ve standart dışıdır; sınırları [ekosistem/README.md](ekosistem/README.md) içinde.
