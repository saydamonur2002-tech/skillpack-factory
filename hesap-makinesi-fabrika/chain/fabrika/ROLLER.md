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
