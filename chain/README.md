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
| `catalog/` | Üç paketin özgün 0.1.0 arşivleri (bayt bayt, registry arşivinden) ve uygunluk düzeltmesi sonrası 0.1.1 arşivleri. |
| `fixture/` | PAT-123 test CSV'si (SHA-256 2c7a63b1…) ve beklenen aylık TRY toplamları. |
| `tests/test_chain.py` | Plan, bağlantı, tam koşu, belirlenimlilik, hata sonrası durma ve runner sözleşmesi testleri. |
| `skillchain/redact.py` | F6: kayıt ve raporda gizli değer ve sır/kişisel veri deseni maskeleme. |
| `skillchain/report.py` | F6: koşu raporu, olay zaman çizelgesi ve sızıntı denetimi (yerel hata inceleme). |
| `tests/test_f6.py` | F6: koşu kimliği ve olaylar, adım raporu, dört hata türü, iptal, yeniden deneme, maskeleme. |
| `tests/testpack.py`, `tests/f6_kosular.py` | F6: yalnız testte kullanılan deneme paketi ve kanıt koşularını üreten betik. |
| `skillchain/adapters.py`, `skillchain/errors.py` | F7: ekosistem adaptörleri (Python; deneysel yerel ELF). |
| `ekosistem/` | F7: seçim notu, destek matrisi, kenar durumlar raporu, kurulum; C paketinin kaynağı, `paketle.py`, `fark_tarama.py`. |
| `catalog-deneysel/` | F7: standart dışı `sales-monthly-total-c` 0.1.1 (ve geçmiş 0.1.0; yalnız `--deneysel-katalog` ile). |
| `skillchain/sozlesme.py` | Ortak sözleşme katmanı: özyinelemesiz JSON ayrıştırma ve JCS, ECMA-262 desenli Draft 2020-12 doğrulayıcı. Runner ve paket sarmalayıcısı aynı metni kullanır. |
| `sarmalayici/` | 0.1.1 paketlerini 0.1.0'dan üreten `yenile.py` ve sarmalayıcının `main` bölümü `ana.py`. |
| `tests/test_sozlesme.py` | Uygunluk düzeltmesi: Node ECMA-262 tablosu, json.loads/rfc8785 eşdeğerliği, derinlik, 0.1.1 paketleri. |
| `plans/satis-aylik-xlsx-karma.plan.json` | F7: Python → C → Python karma zincir. |
| `tests/test_f7.py` | F7: adaptör seçimi, ELF denetimi, iki ortamda vektör ve kenar durum eşitliği, karma zincir, yeniden üretilebilir derleme. |
| `skillchain/kafes.py` | F8: işçi kafesi (ad alanları, salt okunur kök, seccomp, cgroup sınırları) ve 19 denetimli zararsız ölçüm programı. |
| `skillchain/sunucu.py`, `sunucu/` | F8: yalnız geri döngüde dinleyen HTTP API, anahtar ve kapsam denetimi, iş listesi, tehdit modeli. |
| `tests/test_f8.py`, `tests/kacispack.py`, `tests/f8_kanit.py` | F8: ölçüm, kaçış denemeleri, kabul kapısı ve sunucu testleri; yalnız testte kurulan kaçış paketi; kanıt betiği. |
| `skillchain/servis.py`, `servis/` | F9: servis adaptörü (izin listesi, anahtar, kota, harcama tavanı, zaman aşımı, 429, iptal), örnek yapılandırma, belge. |
| `tests/test_f9.py`, `tests/sahte_servis.py`, `tests/f9_kanit.py`, `tests/f9_github.py`, `tests/f9_github_acik.py` | F9: adaptör ve zincir testleri; yalnız 127.0.0.1'de çalışan sahte servis; kanıt betikleri (sahte servis, gerçek GitHub). |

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

İşçi ortamının yeri önemlidir. Sanal ortamı `/home` altına kurun (ör. `/home/py312`):

- `/tmp` altında olursa kafes `/tmp`'yi kendi boş alanıyla örter, işçi Python'u içeriden göremez ve çağrılar
  `RUNNER_UNAVAILABLE` ile düşer.
- `/opt` altında olursa kaçış denemeleri yine engellenir, ama `test_f8` kafes kökünde yalnız izinli dizinleri
  (artı `home`) beklediği için bir test düşer.
- `/home/py312` ile bütün testler geçti (11 Aralık 2026, 124 test).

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
üretti; 1524 girdilik fark taramasında fark 0 (`runs/f7-capraz/`). Yeni alanlar: deneysel künyede `runtime.native`,
koşu kaydında adım/deneme başına `runtime`.

## Uygunluk düzeltmesi: paketler 0.1.1 (11 Aralık 2026)

Standart değişmedi, kural eklenmedi. Düzeltilen iki uyulmama, Standart v3.0.0'ın kendisi değil, uygulamadaki ortak
katmandı (runner ve üç paketin aynı sarmalayıcısı). Becerilerin iş kodu (`perform`) bayt bayt aynı kaldı.

| Bulgu (0.1.0) | Standart | Düzeltme |
| --- | --- | --- |
| `pattern` Python `re.search` ile; `"TRY\n"` `^[A-Z]{3}$`'e uyuyor | §5.1 Draft 2020-12 → ECMA-262 | Desenler ECMA-262 (u bayrağı) anlamıyla eşlenir: `$` yalnız sonda, `\d`/`\w` ASCII, `.` ve `\s` ECMA kümeleri. Node 22 ile 90 desen × 323 dize, fark 0. |
| Derin ama geçerli JSON `INVALID_JSON` (eşik Python yığınına bağlı) | §5.2 kod tablosu, §6 aynı girdi aynı bayt | JSON ayrıştırma ve JCS denetimi özyinelemesiz; 65536 bayta sığan her geçerli JSON şemaya gider. json.loads ve rfc8785 ile 200 000 rastgele girdide fark 0. |

- Runner (`runner.py`), plan doğrulaması (`validate.py`) ve başlangıç girdisi denetimi (`execute.py`) aynı doğrulayıcıyı kullanır.
- Paketler: `tool/main.py`'nin ortak bölümü, künye `version` ve `files_sha256`, `TEACHING.md` kural sürümü (§9.2 paket sürümüyle aynı olmalı) ve vektörlerdeki `@0.1.1` başvuruları değişti. Künyenin geri kalanı (bağımlılıklar, `denetim`, sınırlar) aynı.

| Paket | 0.1.1 arşiv SHA-256 |
| --- | --- |
| `sales-csv-read` | `51db7266d444544c04264ab9b4dd6d9d08fbe6f1908c3f6d2bb5ece3f3f48a4b` |
| `sales-monthly-total` | `96f5e28550cc5d666dde51c85a2667062d0eabaf38b9151a40f3cef1f0a1b2e4` |
| `sales-xlsx-write` | `3f209ed473891099b083cdb4bbec29bcb72c66d160d659535bc131cdfe96d933` |
| `sales-monthly-total-c` (deneysel) | `9b05da54d8af8cb78ee13e026abbdc2a2e5d950e895ba390c959729c3aca68c1` |

Kanıt: `sales-monthly-total` 0.1.0 ile 0.1.1 aynı 1524 girdide yalnız 214 girdide ayrıldı (3'ü sondaki LF: başarı →
`INVALID_INPUT`; 211'i derin JSON: `INVALID_JSON` → `INVALID_INPUT`); başka fark yok (`runs/duzeltme/eski-yeni.json`).
İki plan 0.1.1'e geçti; normal veride çıktı değişmedi (XLSX SHA-256 bc9bdcf2…, F6 tam koşusuyla aynı). 0.1.0 arşivleri
katalogda duruyor; bozuk plan örnekleri onlara bağlı.

```
$PY sarmalayici/yenile.py --denetle                             # 0.1.1 arşivlerini yeniden üretip karşılaştırır
SKILLCHAIN_WORKER_PYTHON=$PY $PY tests/test_sozlesme.py         # 11 test
```

Desteklenmeyen ECMA-262 yapıları (geri başvuru `\1`, `\k<ad>`, `\p{…}`, değişken uzunlukta geri bakış): runner bunları
taşıyan paketi yüklerken `PACKAGE_REJECTED` verir; anlamı farklı eşlemek yerine reddeder. Katalogdaki desenlerde yok.

## F8 — Sunucu ve izolasyon (11 Aralık 2026)

Ayrıntı: [sunucu/README.md](sunucu/README.md), tehdit modeli [sunucu/TEHDIT_MODELI.md](sunucu/TEHDIT_MODELI.md).
Standarda kural eklenmedi, plan şeması değişmedi. Runner işçiyi artık kafeste çalıştırır: işçi ana makine dosyalarını,
süreçlerini ve ağı görmez, paketi ve çalışma zamanını salt okunur görür, yalnız 16 MiB geçici alana yazar; süreç ve bellek
sınırı cgroup ile bütün süreç ağacına uygulanır. Kafes her paket hazırlığında 19 denetimle ölçülür; ölçüm geçmezse
`RUNNER_UNAVAILABLE` ve işçi başlamaz (§6: yalıtım sağlanamıyorsa güvenilmeyen kod çalışmaz). Testler: 85/85
(`test_chain` 10, `test_f6` 22, `test_f7` 17, `test_sozlesme` 11, `test_f8` 25). Sunucu demosunun XLSX çıktısı F6 tam
koşusuyla bayt bayt aynı. Standart alanı olmayan yeni öğeler: sunucu istek şeması (`is`, `girdiler`), `kimlikler.json`
ve `sunucu/isler.json` biçimleri, HTTP API, Runner teşhisinde yeni neden etiketleri (`process_limit`, `memory_limit`,
`sandbox_failed`, `sandbox_unavailable`).

## Bilinen sınırlar

- Runner, F3'teki skill-runner prototipinin yerine geçmez; iki uygulama birleştirilmeli.
- F8 kafesi ad alanı yalıtımıdır, sanal makine değildir (ortak çekirdek); kök yetkisi, cgroup v1 ya da v2 ve x86_64 ister. Artık riskler [sunucu/TEHDIT_MODELI.md](sunucu/TEHDIT_MODELI.md) içinde.
- İşçi Python'u künyedeki 3.12.14 değil 3.12.3; yama farkı denetlenmiyor. Düzeltmek kurulum ister.
- 0.1.1 paketlerini Sydm 11 Aralık 2026'da sohbette onayladı. §9.2'nin istediği dış usta kaydı ayrıca tutulmalı; künyelerde `usta_onayi` standarda göre `pending` kalır. Paket içi `tests/test_contract.py` pytest ister; pytest bu ortamda kurulu değil, vektörler aynı mantıkla `test_sozlesme.py` içinde koşuldu.
- API çağıran deney paketi `github-blob-read` 0.2.0 (`catalog-deney-ag/`, kaynak ve doğrulama `ekosistem/api/`, kanıt `runs/deney-api/`): Sydm 11 Aralık 2026'da sohbette onayladı; künyede `usta_onayi` yine `pending` kalır. Vektörler kayıtlı yanıtla ağsız koşar, gerçek GitHub koşusu ayrı kanıttır.
- `usta_onayi` künyede hâlâ `pending`; §9.2 yayın kaydı yok. Katalog aday kaydı olarak kullanılıyor.
- F6 desen maskelemesi bilinen biçimlerle sınırlı; gizli değerin güvenilir yolu planda `sensitive` işaretidir.
- Deneme paketi `f6-test-davranis` yalnız testte geçici katalogda kurulur; gerçek katalogda değildir.
- `retry` için yan etki denetimi künyedeki `profile: function` değerine dayanır; katalog zaten yalnız bu profili yüklediğinden
  `RETRY_NOT_ALLOWED` bugün tetiklenmez, ileride başka profil gelirse koruma olarak durur.
- `fixture/expected_monthly_totals.json` PAT-123 yorumundaki tablodan yeniden yazıldı; özgün dosyanın özeti (72c15a16…) ile aynı bayt değil. Değerler testte tam sayı kuruşla bağımsız olarak yeniden hesaplanıyor.
- F7 C paketi deneysel ve standart dışıdır; sınırları [ekosistem/README.md](ekosistem/README.md) içinde.

## F9 — API ve servis bağlantıları (11 Aralık 2026)

Ayrıntı: [servis/README.md](servis/README.md). Standarda kural eklenmedi, plan şeması değişmedi. Gerçek
servis olarak GitHub REST API'ye yalnız okuma (GET, HTTPS) bağlanıldı; satış CSV'si kullanıcının kendi
deposundan alınıp zincire verildi. Ayrıca açık `skillpack` deposundan anahtarsız okuma sınandı. Servis bağlantısı becerinin değil yürütücünün işidir (§6: işçi ağsız
kalır); servisten gelen veri açık başlangıç girdisi olarak zincire girer. Ücretli serviste kota ve harcama
tavanı yoksa yapılandırma yüklenmez (kabul kapısı). Testler: 118/118 (`test_f9` 33). Sahte servisten de GitHub'dan da gelen CSV ile
zincirin XLSX'i F6 tam koşusuyla bayt bayt aynı. Standart alanı olmayan yeni öğeler: `skillchain-servis/0.1`
yapılandırması, `skillchain-servis-defter/0.1` defteri, koşu kaydında `service` bölümü ve `service_failed`
durumu, `--servisler` / `--servis-girdisi` seçenekleri, `vekil` ve `kabul` alanları, kayıtta
`servis_kota_siniri` / `servis_kalan_kota`.

## F10 — Kalite, lisans ve güvenlik testleri (11 Aralık 2026)

Tek komut: `$PY kalite/regresyon.py --python $PY --cikti runs/<ad>` altın dosyaları (`kalite/altin.json`) ve uçtan uca
XLSX'i denetler, sekiz test takımını ayrı süreçlerde koşturur, lisans ve güvenlik kapısını çalıştırır; sonucu
`regresyon.json`, takım logları ve `kapi.md` olarak yazar. `--karsilastir A B` iki koşunun süre dışı her alanını kıyaslar.
Kabul maddelerinin test kimlikleri [kalite/TEST_MATRISI.md](kalite/TEST_MATRISI.md) içinde.

- Kanıt: 159/159 test, kapı GECTI. `runs/f10-regresyon-1` çalışma kopyasında, `runs/f10-regresyon-2` aynı commit'in
  temiz çalışma kopyasında koştu; `runs/f10-karsilastirma.json` iki koşuyu aynı buldu. `runs/f10-regresyon-ilk-deneme`
  kapının kendi test dosyasındaki ekilmiş örneği yakaladığı ilk koşudur (düzeltildi).
- Kötü girdi (`tests/test_f10.py`, 18 test): bozuk CSV/JSON/plan, aşırı boyut, zaman aşımı, eksik bağımlılık, bozuk
  arşiv, yarım kalan süreç. Bulunup düzeltilen açıklar: bozuk plan, UTF-8 olmayan girdi, olmayan dosya ve yazılamayan
  çıktı yolu Python izi veriyordu (artık `cli_rejected` ve belgelenmiş kod, çıkış 2/3); bildirilmemiş `--input` sessizce
  yok sayılıyordu (`UNKNOWN_START_INPUT`); planda yinelenen anahtar son değeri alıyordu (`PLAN_INVALID_JSON`);
  yürütücü SIGKILL ile ölünce işçi süre sınırsız yaşıyor, cgroup ve geçici dizin kalıyordu (kafes artık
  `PR_SET_PDEATHSIG` ile ölür, artıklar sonraki koşuda temizlenir); işçi Python'u yoksa yürütücü hatası
  (`RUNNER_UNAVAILABLE` oldu).
- Lisans ve güvenlik kapısı (`kalite/kapi.py`, `tests/test_kapi.py` 17 test): paket yolu ve kimliği, `files_sha256`,
  birinci taraf MIT ve LICENSE/NOTICE, §4.4 SPDX izin listesi ve OR dalı, köken, sabitlenmiş bağımlılık,
  paket kodunda ağ/süreç/yerel kod, `usta_onayi`, depo ve arşiv içinde sır ve kişisel veri, servis
  yapılandırması, kilit dosyası, dosya kipleri; isteğe bağlı `--ortam` kurulu dağıtımların lisans bildirimini künyeyle
  kıyaslar (7 dağıtım uyumlu). Her bulguda önem, sahip, karar (`duzelt`, `incele`, `istisna`) ve kanıt var; açık kritik
  veya yüksek bulgu kapıyı kapatır. Gerçek depoda açık bulgu yok, 12 bulgu gerekçeli istisna
  (`kalite/istisnalar.json`): F6'nın sahte sır örnekleri, XlsxWriter lisansındaki yazar adresi, `github-blob-read`
  ağ erişimi (11 Aralık onayı), deneysel C ikilisi.

F10 sınırları:

- Kapı desen tabanlıdır; bilinmeyen biçimde bir sırrı kaçırabilir. Değer rapora yazılmaz, yalnız özetinin ilk 16 hanesi.
- C ikilisi statik taranmıyor; güvence çalışma zamanındaki kafes yalıtımı.
- Lisans sinyali yalnız kurulu dağıtımların metadata'sından okunur; dağıtımın içindeki dosyaların lisansları taranmaz.
- Konteynerin ilk süreci zombi toplamıyorsa, öldürülen yürütücünün `unshare` süreci zombi olarak görünür (çalışmaz,
  kaynak tutmaz). `PR_SET_PDEATHSIG` iş parçacığına bağlıdır; Runner'ı başka bir iş parçacığından çağıran bir
  yürütücü o iş parçacığı bitince kafesi de bitirir (bugünkü yürütücü tek iş parçacıklıdır).

## F11 — İlk uçtan uca prototip (11 Aralık 2026)

Kurulum ve kullanım yönergesi depo kökünde: [DEMO.md](../DEMO.md). Standarda kural eklenmedi; plan şeması,
runner ve yürütücü değişmedi.

- Senaryolar (`demo/senaryolar.json`, PAT-55): `aylik-satis` (mevcut zincir), `erp-disa-aktarim` (yeni plan
  `plans/erp-aylik-xlsx.plan.json`: `csv-select-columns` → `sales-csv-read` → `sales-monthly-total` →
  `sales-xlsx-write`, noktalı virgüllü 7 sütunlu sentetik fatura dökümü), `virgullu-ondalik` (sınır gösterimi:
  beklenen durma), `github-satis` (isteğe bağlı; ağ ve `GITHUB_TOKEN`). Her senaryonun başlangıç verisi ve
  kesin kabul ölçütü var: durum, aylık toplamlar, XLSX içeriği ve SHA-256 özeti, işçi sayısı; durmada adım,
  hata kodu ve çalışmayan adımlar. Veri `demo/veri/` (sentetik; üretim betiği depoda değil, beklenen toplamlar
  `test_f11` içinde CSV'den bağımsız yeniden hesaplanır).
- Demo komutu (`demo/demo.py`, PAT-54/PAT-58): `doktor` (ortam denetimi ve her sorunda yapılacak iş; son denetim
  kafeste gerçek bir beceri çağrısı), `liste`, `calistir`, `surum` (commit, bağımlılıklar, arşiv özetleri).
  Her koşu `run-log.json`, `rapor.txt`, `rapor.html` (rapor ekranı) ve `sonuc.json` yazar.
- Yeni katalog paketi: `csv-select-columns` 0.1.0 (registry arşivinden bayt bayt) ve 0.1.1 (`sarmalayici/yenile.py`
  ile, diğer üç paketle aynı uygunluk düzeltmesi; `perform` bayt bayt aynı, 16 vektör geçti). Sydm 11 Aralık
  2026'da sohbette onayladı (bu iki paket ve `kalite/altin.json`'a eklenen 6 kayıt). §9.2'nin istediği dış usta
  kaydı ayrıca tutulmalı; künyede `usta_onayi` standarda göre `pending` kalır.
- Testler: `tests/test_f11.py` (18). Regresyon takımına eklendi; `kalite/altin.json` yeni arşivleri, planı ve
  demo verisini içerir. `test_kapi` taranan arşiv sayısı 9 → 11.
- Düzeltme: `kalite/regresyon.py` kirli dosya listesinde ilk yolun ilk harfini düşürüyordu (`git status`
  çıktısı bütün olarak strip ediliyordu).

- `demo.py calistir` kök olmayan kullanıcıyla hiçbir senaryoyu koşmadan durur ve ne yapılacağını yazar
  (önceden zincir `RUNNER_UNAVAILABLE` ile duruyordu).
- Ek denemeler (kullanıcının isteğiyle): `github-satis` gerçek GitHub API'ye karşı koştu ve eşleşti
  (`runs/f11-github/`); kurulum kök olmayan kullanıcıyla yapıldı (`runs/f11-rootsuz/`).

F11 sınırları: DEMO.md "Desteklenen sınırlar". Temiz kurulum denemesi aynı bulut makinesinde, yeni dizine
yeni klon ve önbelleksiz yeni Python ortamıyla yapıldı; farklı bir dağıtımda ya da cgroup v2'de denenmedi.

## Fabrika — Paket içi Python bağımlılıkları

Yeni beceri sürümlerinde `tanim.py` içindeki `EK_BAGIMLILIK` kayıtları otomatik olarak `vendor/` altına alınır.
Kayıt, dağıtımın kesin wheel adı, sürümü, SHA-256 özeti, SPDX lisansı ve `fabrika/lisanslar/` altındaki tam
lisans metnini içerir. Doğrudan ve geçişli bağımlılıklar aynı kilitte yer alır. Üretici wheel metadata'sındaki
`Requires-Dist` ile kilidi kıyaslar. Bir gereksinim eksikse adı ve sürüm koşulu bildirilir.

`python fabrika/bagimlilik.py kesfet paket==sürüm` doğrudan ve geçişli wheel adaylarını tek komutta
çözer, önbelleğe alır ve sürüm, SHA-256, lisans metadata ve metin yollarını JSON olarak listeler.
Bu aday listesinin kaynak/lisans doğrulamasından sonra `EK_BAGIMLILIK` kayıtları doldurulur.

`kesfet --kilit` tanınan tam lisans metni ve tek izinli SPDX dalı bulunan wheel'ler için
`EK_BAGIMLILIK` listesini ve tam lisans dosyalarını otomatik üretir. Belirsiz lisans veya izin dışı
dağıtım bütün kilidi durdurur. İşlev yalnız uygulamanın belirli bir kaynak modülünü kullanıyorsa,
uygulamanın tamamını çözmek yerine işlevin gerçekten kullandığı kök dağıtım çözümlenir. Örneğin
Watson zaman kayıtlarının filtrelenmesi için `arrow==1.4.0` ve onun geçişli bağımlılıkları yeterlidir.

```sh
python fabrika/bagimlilik.py kesfet arrow==1.4.0 --kilit --vendor-dir /yol/wheels
```

Kaynaktan uyarlanan çekirdeklerde `UPSTREAM.component` içinde `id`, `spdx`, `hak_sahibi` ve gerektiğinde
`declared_expression` / `effective_spdx` belirtilir; `UPSTREAM.files` tam kaynak ve lisans kanıtını,
`UPSTREAM.oracle_environment` ayrı kaynak kıyası ortamını tanımlar. Üretici kaynak bileşenini
`license.components`, `LICENSE`, `NOTICE` ve `SOURCE.md` ile bağlar, gerçek çalışma bağımlılıklarını
belgeler. Tam lisans kanıtı tanınmıyorsa aday durur. Mevcut wheel tabanlı PDF adayları önceki biçimde
yeniden üretilebilir.

Kalite kapısı yalnız doğrulanmış wheel metadata ve lisans/katkıcı dosyalarındaki tanınan atıf
satırlarını `upstream_atif_eposta` sayacında izler. Aynı baytları taşıyan paket lisans kopyaları da
bu kapsamda denetlenir. Diğer e-posta desenleri, kimlik bilgileri ve sırlar taranmaya devam eder.

Üretim için Python 3.12 ortamında pip de bulunmalıdır. `bagimlilik.py ortam` temel künyedeki çalışma
ve test bağımlılıklarını sabit özetle aynı ortama kurar; `--offline` ile yalnız önbellekten kurar.

```sh
uv venv --seed --python python3.12 /yol/fabrika-ortami
/yol/fabrika-ortami/bin/python fabrika/bagimlilik.py ortam
```

```sh
# Yeni beceri sürümü: gerektiğinde wheel'i indir, özeti doğrula, vendor/ içine koy.
python fabrika/uret.py <beceri-adi>

# Önceden sağlanmış wheel deposuyla, ağ olmadan aday oluştur.
python fabrika/uret.py --vendor-dir /yol/wheels --offline --cikti /yol/adaylar <beceri-adi>

# Aynı arşivi tekrar üret ve SHA-256 eşitliğini denetle.
python fabrika/uret.py --vendor-dir /yol/wheels --offline --cikti /yol/adaylar --denetle <beceri-adi>
```

Varsayılan yerel wheel önbelleği `fabrika/.wheelhouse/` dizinidir. Üretim ağ erişimi gerektirebilir;
Runner ağ erişimi açmaz ve yükleme sırasında pip çalıştırmaz. Wheel'i çalışan becerinin geçici çalışma
kopyasına açar, özel import yolunu işçiye verir ve çalışma kopyasını salt okunur yapar. `path: null`
olan mevcut ortam bağımlılıkları eski kurallarına göre denetlenir. Kaynak dağıtım derleme, wheel `.pth`
başlangıç betikleri ve `.data` altında `purelib`/`platlib` dışındaki kurulumlar desteklenmez.

Önceden üretilmiş paketler eski üretim biçimiyle yeniden üretilebilir. Gömülü bağımlılık kullanımına
geçerken beceri sürümünü artırın; mevcut katalogda aynı kimlikle farklı ZIP yazımı reddedilir.
Künye, lisans ve özetler otomatik bağlanır. Dış denetim, bağımsız kaynak ve usta/yayın onayı standarda göre sürer.

Üretici ve Runner, wheel'in gerçek lisans bildirimi ile künye lisansını ve arşivdeki tam lisans metni
baytlarını karşılaştırır. Belirsiz veya çelişkili metadata teknik kabul verilmeden durdurulur.
Temel ortamda zaten bulunan bağımlılık aynı sürüm, dağıtım, özet ve lisansla tekrar bildirildiğinde tek
kayıt halinde beceri kapsamına alınır. Farklı kilitler açıklamalı olarak reddedilir.
Şema meta-doğrulamasında da Runner'ın kullandığı ECMA-262 desen derleyicisi kullanılır.

`python fabrika/hat.py hakem <beceri-adi> [/yol/wheels]` aynı üretim yolunu kullanır.
Gömülü wheel adaylarında vektörler gerçek Runner ile, paket pytest testi ayrı kafeste sınanır.
Kafes veya test ortamı yoksa hakem `UNDETERMINED` kaydeder.
`python tests/test_vendor.py -v` yeni çalışma yolunun regresyonlarını sınar. Linux root ve çalışan kafes olan
ortamda `SKILLCHAIN_VENDOR_CAGE_TEST=1` aynı yapay beceriyi gerçek izole Runner üzerinden de çağırır.
