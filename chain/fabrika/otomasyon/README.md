# Otomasyon fabrikası — ikinci hat (pilot)

Bu katman mevcut SP03 atomik beceri fabrikasını, Skillpack 3.0.0 standardını,
`skillchain-plan/0.1` şemasını, Runner'ı veya Hakem'i değiştirmez.
İşlev paketleri yeni baştan yazılmaz; kod yürütmeyen zincir planları üretilir.
Linear P-PAT-6 projesindeki 9 koordinatör (PAT-252–PAT-260) ve 17 kategori,
241 tekil görev numarasına eşlenmiştir. Görev numaraları mevcut SP03 kataloğuyla
birebir karşılaştırılır. Bu numaralar RAR için sabit görev tanıtıcısı olarak
kullanılabilir; yeni geometrik RAR koordinatı tanımlanmaz.

## Akış

1. Linear'dan okunan kimlik indeksi (`linear-index.json`).
2. Mevcut `sp03-katalog.json`: göreve izin verilen atomik işlemler.
3. Açık reçete: hangi işlem, hangi sırada, hangi girdi/çıktı bağlantısıyla;
   kesin sürüm ve arşiv SHA-256.
4. Var olan `Catalog` ve `validate_plan`: arşiv, şema ve bağlantı doğrulaması.
5. Deterministik plan ve rapor. Yürütme ayrı olarak mevcut Skillchain/Runner'da.

Linear anlık görüntüsü kaynak bağlantılarının kimliklerinden çıkarılmıştır;
özel doküman metinleri, kullanıcı adları, Linear UUID'leri ve kimlik bilgileri
alana alınmaz. Canlı API senkronizasyonu bu pilotun parçası değildir.
Yenilenen dış indeks `--linear-index` ile verilebilir; biçim ve kapsam uyuşmazsa
üretim durur.

## Çalıştırma (chain/ içinde, mevcut kilitli runtime ortamı ile)

    python -m fabrika.otomasyon.uret --output /tmp/otomasyon-yeni
    python -m skillchain.validate /tmp/otomasyon-yeni/sp03-1-10.plan.json
    python -m unittest fabrika.otomasyon.test_uret -v
    python -m fabrika.otomasyon.test_uret --real-runner

Çıktı dizini mevcut olmamalıdır. Aynı girdilerle iki ayrı dizinde aynı baytlar
üretilir. `--strict` tamamlanmamış reçeteleri de hata çıkışına çevirir.
`report.json` görevlerin koordinatörlerini, işlem izin listesini ve durumunu
içerir; koordinatör, görev kimliğinden ilgili satırı seçebilir.
Üretici işçi çalıştırmaz, ortam işlemlerini işlev gibi paketlemez.
Reçete yoksa `recipe_required`, geçersiz reçete/eksik arşiv varsa `blocked`,
mevcut plan doğrulayıcısı geçerse `plan_validated` üretir.
Bu son durum teknik/üretim yayını veya SP09 onayı değildir.

## Kabul (gerçek Runner kafesi)

    python -m fabrika.otomasyon.kabul --report /tmp/otomasyon-kabul.json

`kabul.json` her reçete için bir geçerli girdi, bağımsız yazılmış beklenen çıktılar ve bir
geçersiz girdi taşır. `kabul.py` reçeteyi mevcut plan doğrulayıcısıyla derler, 19/19
yalıtım denetiminden sonra gerçek Runner kafesinde iki kez koşturur, çıktı dosyalarını
beklenenle ve birbirleriyle bayt bayt karşılaştırır. Geçersiz girdide zincir belirtilen
adımda durmalı, sonraki adımlar çalışmamalı, çıktı yazılmamalıdır. İşlemin girdi şeması
sözleşmesinin tamamını kapsıyorsa geçersiz örnek `stopped_at: "inputs"` ile verilir:
girdi başlangıç denetiminde reddedilmeli ve hiçbir adım çalışmamalıdır. Kafes yoksa
kabul koşmaz. Son koşunun raporu `kabul-raporu.json` dosyasındadır.

Beklenen değerler koşudan önce, paketlerin kilitli kabul vektörlerinden ya da sözleşmeden
elle hesapla yazılmıştır; koşu çıktısı beklenen yapılmamıştır.

## Reçeteler (27 Aralık 2026)

Kategori 2–17 için reçeteler kategori başına ayrı bir tasarım oturumunda, Kategori 1'in
kalan 16 reçetesi ile 4.13, 4.14, 15.4 ve 16.3 sonradan yazıldı. 241 görevin hepsinde
reçete var; 241'i plan doğrulamasından ve gerçek kafes kabulünden geçti. 31'i çok adımlı
zincir, 210'u tek adımlı plandır.

| Kategori | Görev | Reçete | Çok adımlı | Başlangıçta reddedilen geçersiz örnek | Reçetesiz |
| --- | --- | --- | --- | --- | --- |
| 1 | 18 | 18 | 4 | 1 | — |
| 2 | 16 | 16 | 2 | 4 | — |
| 3 | 14 | 14 | 0 | 5 | — |
| 4 | 15 | 15 | 3 | 4 | — |
| 5 | 15 | 15 | 1 | 3 | — |
| 6 | 16 | 16 | 2 | 6 | — |
| 7 | 15 | 15 | 6 | 4 | — |
| 8 | 18 | 18 | 1 | 7 | — |
| 9 | 15 | 15 | 3 | 2 | — |
| 10 | 12 | 12 | 1 | 1 | — |
| 11 | 15 | 15 | 2 | 3 | — |
| 12 | 12 | 12 | 0 | 2 | — |
| 13 | 16 | 16 | 1 | 6 | — |
| 14 | 12 | 12 | 2 | 2 | — |
| 15 | 14 | 14 | 3 | 5 | — |
| 16 | 10 | 10 | 0 | 1 | — |
| 17 | 8 | 8 | 0 | 5 | — |

Son dört plan, Linear'da adı geçen kaynak projelerden üretilen altı beceriyi kullanır:

- 4.13 Sesli görüşme: `g711-encode` (baresip/re) → `rtp-packetize` (aiortc).
- 4.14 Görüntülü görüşme: `vp8-packetize` → `rtp-packetize` (aiortc).
- 15.4 Uzak masaüstü: `guacamole-instruction-parse` → `guacamole-handshake-build` (Apache Guacamole).
- 16.3 Konum belirleme: `nmea-position-parse` (pynmea2).

Bu planlar yalnız veriyi hazırlar ya da okur. Mikrofon, kamera, çağrı, uzak oturum ve GPS
alıcısı bağlantısı `sp03-katalog.json` içinde `environment` işlemi olarak durur ve yapılmadı.
Beklenen değerler özgün C, Java ve Python kodundan, 16.3'te elle hesaptan alındı. Bu altı
becerinin testi ve kodu aynı oturumda yazıldı; test tanımları uygulama kodu yokken kilitlendi.
`nmea-position-parse` ilk hükmü (`hukum-1.json`) FAIL: iki uzunluk vektörü sözleşmedeki 120
sınırına göre yanlış kurulmuştu; test düzeltilip yeniden kilitlendi, kod değişmedi.
16.3 eşlemesindeki `utm-parse` ad çakışmasıdır ve planda kullanılmaz.

Daha önce eklenen dört plan, `sp03-katalog.json` içinde göreve katalogdaki hazır bir işlevin
eşlenmesiyle kuruldu (yeni beceri üretilmedi; ortam verisi başlangıç girdisidir):

- 4.15 Ekran paylaşımı: `video-encode` (7.12 ile aynı işlev; kareleri ortam katmanı verir).
- 8.3 Kod yorumlama: `expression-evaluate`.
- 14.8 Ekran büyütme: `image-crop` → `image-resize`.
- 16.2 Harita düzenleme: `geojson-geometry-edit`. Bunun için `skillchain/validate.py`
  birebir aynı şemayı uyumlu sayar; `oneOf` şemalı alan artık aynı şemayla bildirilen
  başlangıç girdisine bağlanabilir.

Bu eşlemeler katalog kararıdır ve Usta onayı görmemiştir.

Kategori 1'in çok adımlı planları ve beklenen değerlerinin kaynağı:

- 1.6: `pdf-birlestir` → `pdf-sayfa-sec` → `pdf-sayfa-numarasi` → `pdf-metin-cikar`. Beklenen
  PDF, paketlerin `references/upstream-oracle.py` betikleri sırayla çalıştırılarak yazıldı;
  sayfa metinleri elle yazıldı.
- 1.7: `pdf-signature-prepare` → `pdf-private-key-sign` → `pdf-signature-verify`. Beklenen
  imzalı PDF, `asn1crypto` ve `openssl dgst` ile paket kodundan ayrı kuruldu; aynı kurucu
  paketin beş kilitli başarı vektörünü bayt bayt üretti. Özel anahtar girdisi
  `sensitive: true` olduğu için koşu kaydına yazılmaz. Örnekteki anahtar ve sertifika,
  paketin tek kullanımlık test vektöründendir. Doğrulama adımı güvenilen sertifika olarak
  imzalayan sertifikayı alır: belge bütünlüğünü gösterir, imzacının kimliğini kanıtlamaz.
- 1.14: `form-field-schema` → `form-response-validate`. İkinci adım yalnız zorunlu alanların
  dolu olduğunu denetler, yanıtın türünü denetlemez.

DOCX ve slayt işlemleri tam `.docx`/`.pptx` dosyası değil, içindeki XML parçasını (en çok
8192 karakter) alıp verir. Çıktı şemaları üst sınır taşımadığı için birbirine bağlanamıyor;
1.1, 1.2, 1.5, 1.12 ve 1.16 bu yüzden tek adımlıdır.

SP03 işlem listesi çalışma sırası değildir (çoğu işlem alternatiftir). Çok adımlı zincir
yalnız bir adımın çıktısı sonrakinin girdisini anlam ve birim olarak beslediğinde kuruldu;
diğer görevlerde başlığı en iyi karşılayan tek işlemle tek adımlı plan yazıldı.

Bilinen kısıtlar:

- Bileşik (`oneOf`/`anyOf`) şemalı alanlar başlangıç girdisine bağlanamadığı için sabit
  parametre oldu: 5.12 (`source_unit`), 10.7 (`projects`, `tags`), 10.10 (`bac`),
  13.5 (`vin`, `r1`, `r2`).
- Anlamca doğal bazı zincirler paket şemalarındaki sınır ya da tür farkı yüzünden
  derlenmiyor (üreticinin çıktı aralığı tüketicinin girdi aralığından geniş). Örnekler:
  `srt-parse` → `srt-time-shift`, `video-concat` → `video-trim`, `log-line-parse` →
  `log-event-aggregate`, `source-claims-extract` → `source-evidence-compare`,
  `image-create` → `image-shape-draw`, `graph-layout` → `svg-diagram-render`,
  `mesh-slice` → `gcode-export`, `extractive-summary` → `markdown-render`.
  Paketlere dokunulmadı; bu görevler tek adımlı kaldı.
- Plan doğrulayıcısı `uniqueItems` kısıtını karşılaştırmıyor.
- Sonunda satır sonu olan bir metin, paket şema denetiminden geçip yürütücünün başlangıç
  denetiminde reddedilebiliyor (`monthly-totals-table`, `record-query-build` vektörleri).

`plan_validated` ve kabul raporu teknik/üretim yayını ya da SP09 onayı değildir; reçeteler
için Hakem ya da Usta onayı verilmedi. Ortam işlemleri mevcut yetkili servis/ortam
katmanında tasarlanmalı ve ayrıca doğrulanmalıdır; bu hat onları çalıştırmaz.
Reçete sürümü anlam veya bağlama değiştiğinde artırılmalıdır.

## Bu dalın test sonucu

Kaynak: `codex/linear-automation-factory-v1` (5bfb60d), ana kaynak commit 7c2cdf9.
Sabit işçi ortamı (`/home/py312`, `requirements-runtime.txt`) kuruldu; `demo.py doktor`
hepsi TAMAM, kafes 19/19 (cgroup v1).

1.4 ve 1.6 için işçi ortamına `requirements-pdf.txt` (pypdf 6.17.0) da kurulmalıdır; yoksa bu
planlar `RUNNER_UNAVAILABLE` ile durur.

- `uret`: 237 `plan_validated`, 4 `recipe_required`; iki üretim bayt bayt eşit.
- `kabul`: 237/237 geçti (dört paralel parçada koşuldu, rapor birleştirildi).
- `unittest fabrika.otomasyon.test_uret`: 13 test geçti.
- `pytest tests/test_sozlesme.py tests/test_kapi.py tests/test_vendor.py tests/test_chain.py`: 58 geçti.

Tam regresyon (`kalite/regresyon.py`) ve GitHub Actions izole Runner akışı bu dalda
çalıştırılmadı.
