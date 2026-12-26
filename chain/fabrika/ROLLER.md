# Ajanlı üretim hattı (Babil Protokolü rollerine göre)

Kural: hiçbir rol kendi sonucunu onaylamaz. Her rol ayrı ajandır; ajanlar birbirinin çıktısını görmeden çalışır.

| Rol | Kim | Girdi | Çıktı | Yapamaz |
| --- | --- | --- | --- | --- |
| Tasarım | yürütücü oturum | katalog satırı | `beceriler/<ad>/sozlesme.md` | test ya da kod yazmak |
| KUDÜS (test tasarımı) | ayrı ajan | sozlesme.md, standart | `tanim.py` (elle hesaplı vektörler), ayrı dizinde | perform.py görmek |
| BABİL (yürütme) | ayrı ajan | sozlesme.md, tablo.py | `perform.py` | tanim.py ve beklenenleri görmek |
| YAHVE (hakem) | `hat.py hakem` (kod) | kilit, tanim, perform | `kayit/<ad>/hukum.json`: PASS / FAIL / UNDETERMINED | testi ya da kodu değiştirmek |
| İSA (sonuç doğrulama) | `hat.py zincir` + ayrı XLSX okuyucu | plan, fixture, elle beklenen | gözlenen çıktı ve fark | hükmü değiştirmek |
| Usta | kullanıcı | hüküm, gerçek çıktı | onay kaydı, main'e birleştirme | — |

Akış: sözleşme → KUDÜS ve BABİL paralel → `hat.py kilitle` (tanim.py özeti, kodla karşılaşmadan önce) →
`hat.py hakem`. FAIL olursa ne test ne kod kendiliğinden düzeltilir: fark yürütücüye gelir, sözleşmeye göre hangi
tarafın yanlış olduğu yazılır, düzeltme yeni kilitle yapılır, eski hüküm silinmez.

Sınır: ayrım ajan talimatı ve ayrı dizinlerle sağlanır; işletim sistemi düzeyinde zorlanmaz.

Sektör 1 (csv-table-read, table-column-multiply, table-group-sum, oee-calc, table-xlsx-write) bu hattan önce
yazıldı: testi ve kodu aynı oturum yazdı, kilit sonradan alındı. Sözleşmesi tanim.py GOVDE alanındadır; boş
sozlesme.md dosyaları yalnız kilit kaydı içindir.

## SP03 katalog kuyruğu

`sp03-katalog.json` 241 Linear görevini ortak atomik işlem kimliklerine bağlar. Bir işlev
birden çok göreve bağlanabilir. `environment` türündekiler ortam/servis yeteneği gerektirir.
Katalogdaki kaynak adları ve lisanslar keşif başlangıcıdır, paket kabul kaydı değildir.

Depo kökünden, fabrika ortamında:

```sh
python chain/fabrika/sp03_kuyruk.py --build --output /tmp/sp03-candidates \
  --report /tmp/sp03-report.json
```

Sabitlenmiş wheel önbelleği hazırsa `--offline --wheels <dizin>` eklenir.
Yeni rol çıktıları ayrı bir çalışma dizinindeyse `--stage-dir <dizin>` eklenir. Dizinin yapısı
`design/<ad>/sozlesme.md`, `kudus/<ad>/tanim.py`, `babil/<ad>/perform.py` biçimindedir.
Kuyruk üç çıktı mevcutsa sözleşmeyi alır, test kaydını kilitler, ardından uygulamayı alır.
Aday derlenir, ikinci üretimle bayt eşitliği ve kalite kapısı kontrol edilir, hakem koşturulur.
Önceki hüküm korunur; hatalı hüküm yeni bir düzeltme turu gerektirir.

İzole Linux Runner ortamında `--isolated` eklenir. 19 izolasyon kontrolünden sonra hazır
paketlerin tüm kabul vektörleri Runner üzerinden çalıştırılır; kafes kullanılamıyorsa rapor
`blocked` olur ve komut sıfır olmayan çıkış kodu verir.

`verified_definition` mevcut içeriğe uyan PASS hakem kaydıdır. `design_required` eksik rol
çıktılarını, `environment_required` ortam yeteneğini, diğer durumlar test kilidi veya hakem
ihtiyacını gösterir. İzole Runner kanıtı ve Usta onayı standarttaki ayrı kabul aşamalarıdır.

## Toplu ve ekranda etkileşim gerektirmeyen üretim

`--stage-dir` birden çok kez verilebilir. `--stage-only --jobs 4` yalnız yeni rol çıktılarını
dört bağımsız paket işçisiyle üretip hakeme gönderir. Diğer adayların durumları raporda korunur.

`sp03_rol_uret.py` eksik işlevler için rol iş listesini hazırlayıp ayrı çalışma dizinlerine aktarır.
`--execute` açıkça verildiğinde yerel, kimlik doğrulaması yapılmış Codex CLI üzerinden Tasarım,
KUDÜS ve BABİL oturumlarını başlatır. Test tasarımı ve uygulamanın çalışma dizinleri ayrıdır.
İstemci bir rolü tamamlayamazsa mevcut çıktı ve günlük korunur, eksik çıktı kabul edilmez.

```sh
python chain/fabrika/sp03_rol_uret.py --stage-dir /tmp/sp03-roles --batch-size 20 \
  --output /tmp/sp03-candidates --report /tmp/sp03-report.json
```

Komut iş listesini oluşturur. Hazırlanan grubu üretmek için `--execute` seçeneği kullanılır.
İzole Runner kabulü için depodaki SP03 izole Runner GitHub Actions akışı aynı arşivleri
gerçek Linux kafesinde çalıştırır.
