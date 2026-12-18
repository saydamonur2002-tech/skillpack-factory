# dora-metrics 0.1.0 sözleşmesi

Görev: dağıtım kayıtları tablosundan, verilen dönem için dört DORA metriğini (dağıtım sıklığı, değişiklik süresi, değişiklik hata oranı, geri dönüş süresi) birlikte hesaplar ve tek satırlık yeni tablo döndürür. Kaynak: DORA (DevOps Research and Assessment) programının kamuya açık dört anahtar metrik tanımı; Forsgren, Humble, Kim, Accelerate (2018) (atıf bellekten, doğrulanmadı; metin ve kod kopyalanmaz, yalnız tanımlar uygulanır).

Girdi: `{"table": ortak tablo, "deployed_at_column": ad, "committed_at_column": ad, "status_column": ad, "restored_at_column": ad, "status_labels": {"failed": metin, "succeeded": metin}, "period_start": "YYYY-MM-DD", "period_end": "YYYY-MM-DD", "decimals": 0–8 tam sayı}`; hepsi zorunlu; başka alan yok; `status_labels` nesnesinde tam bu iki alan; dört sütun adı birbirinden farklıdır.

Not: Hiçbir çıktı hukuki lisans görüşü, sözleşme taahhüdü ya da performans değerlendirmesi değildir.

Çıktı ekip ya da kişi değerlendirmesinde kullanılmak için değildir; DORA performans bandı (elit, yüksek, orta, düşük) verilmez, kapsam dışıdır.

Satırlar ve zaman:

- Bir satır = bir üretim dağıtımı. Aynı zamanlı ya da aynı içerikli satırlar ayrı dağıtımlardır; tekilleştirme yapılmaz.
- Zaman hücresi biçimi tam olarak `YYYY-MM-DD HH:MM` (`^[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}$`, tek boşluk, saniye ve saat dilimi yok): yıl 0001–9999, geçerli Gregoryen tarih (artık yıl kuralıyla), saat 00–23, dakika iki basamaklı ve en çok 59. Bütün zamanlar tek saat diliminde varsayılır; dönüşüm ve yaz saati düzeltmesi yapılmaz. Biçime uymayan hücre geçersizdir.
- Dakika farkı = (gün sayısı farkı × 1440) + saat ve dakika farkı, tamsayı olarak kesin hesaplanır.
- `deployed_at_column` ve `committed_at_column` her satırda geçerli zamandır. commit > dağıtım geçersizdir (eşitlik kabul: 0 dakika).
- `status_column` hücresi `status_labels.failed` ya da `status_labels.succeeded` değerine birebir (harf duyarlı, kırpmasız) eşittir; başka değer geçersizdir. İki etiket boş olmayan, yalnız boşluktan oluşmayan ve birbirinden farklı metinlerdir.
- `restored_at_column`: başarısız dağıtımda geçerli zamandır ve geri gelme < dağıtım geçersizdir (eşitlik kabul: 0 dakika); başarısız dağıtımda boş hücre geçersizdir (açık, kapanmamış olay kapsam dışı). Başarılı dağıtımda hücre tam olarak `""` olmalıdır; yalnız boşluklu ya da dolu hücre geçersizdir.
- Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Bu denetim dönem dışındaki satırlara da uygulanır.

Dönem:

- `period_start` ve `period_end` tam `YYYY-MM-DD` biçiminde geçerli tarihlerdir, `period_end` ≥ `period_start`; satır olmasa da doğrulanır. Dönem iki ucu dahil kapalı aralıktır; gün sayısı D = (period_end − period_start) + 1.
- Dağıtım zamanının tarih kısmı dönem içindeyse satır sayılır. Dönem dışı satır geçersiz değildir, yok sayılır (gerekçe: dağıtım kaydı dışa aktarımları genelde dönemden geniştir; ayrı süzme adımı gerekmesin). Dönem yalnız dağıtım zamanına bakar: commit ya da geri gelme zamanı dönem dışında olabilir.

Hesap (dönem içi N dağıtım, bunların F'si başarısız):

- `deployment_frequency` = N / D (gün başına dağıtım).
- `lead_time_minutes` = N dağıtımın (başarısızlar dahil) commit → dağıtım dakika farklarının ortancası.
- `change_failure_rate` = F / N (0–1 arası oran, yüzde değil).
- `time_to_restore_minutes` = F başarısız dağıtımın dağıtım → geri gelme dakika farklarının ortancası.
- Ortanca: değerler artan sıralanır; tek sayıda ortadaki değer, çift sayıda iki ortadakinin kesin ortalaması (`45` ve `60` → `52.5`).
- Her değer kesin kesirle hesaplanır (kayan nokta yok), `decimals` kesir basamağına `half_up` ile yuvarlanır (tam yarıda sıfırdan uzağa: `0.25`, `decimals` 1 → `0.3`) ve her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yazılmaz). Aynı `decimals` dört metriğe de uygulanır. `-0` yazılmaz.
- F = 0 ise `time_to_restore_minutes` boş (`""`). N = 0 ise (satırsız tablo ya da bütün satırlar dönem dışı) `deployment_frequency` sıfırdır (`decimals` 2 ile `0.00`), diğer üç değer `""` (0/0 tanımsız).
- Sonuç 32 tam basamağı aşarsa girdi geçersizdir (bu alanda oluşmaz; yine de bağlıdır).
- `decimals` JSON tam sayısıdır (`2.0`, `"2"`, `true` geçersiz), 0–8 aralığındadır ve satır olmasa da doğrulanır.

Çıkış:

- Yeni tablo, tek satır, sütun sırası sabit: `deployment_frequency`, `lead_time_minutes`, `change_failure_rate`, `time_to_restore_minutes`. Girdi sütunları taşınmaz; sabit adların girdi tablosunda bulunması sorun değildir.
- Sütun adları birebir dizgi eşitliğiyle ve harf duyarlı eşleşir, kırpma yapılmaz. İstekteki her sütun adı boş olmayan ve en az bir boşluk dışı karakter içeren metindir; yalnız boşluk (U+0020), sekme, U+000A ya da U+000D karakterlerinden oluşan ad geçersizdir. Adı geçen sütunlar tabloda vardır.
- Adı geçmeyen sütunların hücreleri denetlenmez (ortak tablo kuralı gereği her hücre JSON metnidir).
- Her satır başlık genişliğindedir.
- Başarı: `{"ok":true,"result":{"table":{"columns":[...],"rows":[...]}}}`, çıkış 0.
- Hata: şemaya ya da bu koşullara uymayan girdi `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2.
- Belirlenimli: gerçek saat, saat dilimi ve yerel ayar kullanılmaz; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.

## Elle hesaplanmış örnekler

Bütün örneklerde tablo sütunları `["kod","dagitim","commit","durum","geri_gelme"]`; istek alanları `"deployed_at_column":"dagitim","committed_at_column":"commit","status_column":"durum","restored_at_column":"geri_gelme","status_labels":{"failed":"basarisiz","succeeded":"basarili"}`.

1. Tek sayıda değişiklik süresi ortancası; dönem 2026-11-02 – 2026-11-08 (D = 7), `decimals` 2.
   Hesap: süreler DG-1 120, DG-2 1440, DG-3 30 dakika → sıralı 30, 120, 1440 → ortanca 120. N = 3, F = 1. Sıklık 3/7 = 0.4285… → `0.43`; hata oranı 1/3 = 0.3333… → `0.33`; DG-2 geri dönüş 15:30 − 14:00 = 90 → `90.00`.
   Girdi: `{"table":{"columns":["kod","dagitim","commit","durum","geri_gelme"],"rows":[["DG-1","2026-11-02 10:00","2026-11-02 08:00","basarili",""],["DG-2","2026-11-03 14:00","2026-11-02 14:00","basarisiz","2026-11-03 15:30"],["DG-3","2026-11-04 09:00","2026-11-04 08:30","basarili",""]]},"deployed_at_column":"dagitim","committed_at_column":"commit","status_column":"durum","restored_at_column":"geri_gelme","status_labels":{"failed":"basarisiz","succeeded":"basarili"},"period_start":"2026-11-02","period_end":"2026-11-08","decimals":2}`
   Çıktı: `{"ok":true,"result":{"table":{"columns":["deployment_frequency","lead_time_minutes","change_failure_rate","time_to_restore_minutes"],"rows":[["0.43","120.00","0.33","90.00"]]}}}`

2. Çift sayıda değişiklik süresi ortancası; dönem 2026-11-09 – 2026-11-10 (D = 2), `decimals` 1.
   Hesap: süreler DG-11 60, DG-12 45, DG-13 90, DG-14 30 → sıralı 30, 45, 60, 90 → (45 + 60)/2 = 52.5 → `52.5`. N = 4, F = 1. Sıklık 4/2 = 2 → `2.0`; hata oranı 1/4 = 0.25 → `half_up` → `0.3`; DG-12 geri dönüş 16:20 − 16:00 = 20 → `20.0`.
   Girdi: `{"table":{"columns":["kod","dagitim","commit","durum","geri_gelme"],"rows":[["DG-11","2026-11-09 12:00","2026-11-09 11:00","basarili",""],["DG-12","2026-11-09 16:00","2026-11-09 15:15","basarisiz","2026-11-09 16:20"],["DG-13","2026-11-10 10:00","2026-11-10 08:30","basarili",""],["DG-14","2026-11-10 18:00","2026-11-10 17:30","basarili",""]]},"deployed_at_column":"dagitim","committed_at_column":"commit","status_column":"durum","restored_at_column":"geri_gelme","status_labels":{"failed":"basarisiz","succeeded":"basarili"},"period_start":"2026-11-09","period_end":"2026-11-10","decimals":1}`
   Çıktı: `{"ok":true,"result":{"table":{"columns":["deployment_frequency","lead_time_minutes","change_failure_rate","time_to_restore_minutes"],"rows":[["2.0","52.5","0.3","20.0"]]}}}`

3. Başarısız dağıtımı olmayan; dönem tek gün 2026-11-16 (D = 1), `decimals` 2.
   Hesap: DG-21 commit 2026-11-13 09:00 → dağıtım 2026-11-16 09:00 = 3 × 1440 = 4320; DG-22 40 → ortanca (40 + 4320)/2 = 2180 → `2180.00`. N = 2, F = 0: sıklık 2/1 → `2.00`; hata oranı 0/2 → `0.00`; geri dönüş `""`.
   Girdi: `{"table":{"columns":["kod","dagitim","commit","durum","geri_gelme"],"rows":[["DG-21","2026-11-16 09:00","2026-11-13 09:00","basarili",""],["DG-22","2026-11-16 13:00","2026-11-16 12:20","basarili",""]]},"deployed_at_column":"dagitim","committed_at_column":"commit","status_column":"durum","restored_at_column":"geri_gelme","status_labels":{"failed":"basarisiz","succeeded":"basarili"},"period_start":"2026-11-16","period_end":"2026-11-16","decimals":2}`
   Çıktı: `{"ok":true,"result":{"table":{"columns":["deployment_frequency","lead_time_minutes","change_failure_rate","time_to_restore_minutes"],"rows":[["2.00","2180.00","0.00",""]]}}}`

4. Dönem dışı satırlar; dönem 2026-11-23 – 2026-11-29 (D = 7), `decimals` 2.
   Hesap: DG-31 (22 Kasım) ve DG-33 (30 Kasım) yok sayılır. DG-32 dönem içi: commit 2026-11-22 23:00 dönem dışı olsa da sayılır; süre 23:00 → ertesi gün 00:10 = 70; geri dönüş 00:10 → 01:00 = 50. N = 1, F = 1: sıklık 1/7 = 0.1428… → `0.14`; süre `70.00`; hata oranı 1/1 → `1.00`; geri dönüş `50.00`.
   Girdi: `{"table":{"columns":["kod","dagitim","commit","durum","geri_gelme"],"rows":[["DG-31","2026-11-22 23:40","2026-11-22 22:00","basarili",""],["DG-32","2026-11-23 00:10","2026-11-22 23:00","basarisiz","2026-11-23 01:00"],["DG-33","2026-11-30 08:00","2026-11-30 07:00","basarili",""]]},"deployed_at_column":"dagitim","committed_at_column":"commit","status_column":"durum","restored_at_column":"geri_gelme","status_labels":{"failed":"basarisiz","succeeded":"basarili"},"period_start":"2026-11-23","period_end":"2026-11-29","decimals":2}`
   Çıktı: `{"ok":true,"result":{"table":{"columns":["deployment_frequency","lead_time_minutes","change_failure_rate","time_to_restore_minutes"],"rows":[["0.14","70.00","1.00","50.00"]]}}}`

5. Geçersiz sıra (commit > dağıtım).
   Girdi: `{"table":{"columns":["kod","dagitim","commit","durum","geri_gelme"],"rows":[["DG-41","2026-11-02 10:00","2026-11-02 10:30","basarili",""]]},"deployed_at_column":"dagitim","committed_at_column":"commit","status_column":"durum","restored_at_column":"geri_gelme","status_labels":{"failed":"basarisiz","succeeded":"basarili"},"period_start":"2026-11-02","period_end":"2026-11-08","decimals":2}`
   Çıktı: `{"ok":false,"error":{"code":"INVALID_INPUT","message":"Girdi koşulları karşılanmadı."}}`, çıkış 2. Aynı sonuç geri gelme < dağıtım (ör. dağıtım `2026-11-02 10:00`, geri gelme `2026-11-02 09:40`) ve dönem dışı bir satırdaki aynı ihlal için de geçerlidir.

6. Satırsız tablo (N = 0); dönem 2026-11-16 – 2026-11-16, `decimals` 2.
   Girdi: `{"table":{"columns":["kod","dagitim","commit","durum","geri_gelme"],"rows":[]},"deployed_at_column":"dagitim","committed_at_column":"commit","status_column":"durum","restored_at_column":"geri_gelme","status_labels":{"failed":"basarisiz","succeeded":"basarili"},"period_start":"2026-11-16","period_end":"2026-11-16","decimals":2}`
   Çıktı: `{"ok":true,"result":{"table":{"columns":["deployment_frequency","lead_time_minutes","change_failure_rate","time_to_restore_minutes"],"rows":[["0.00","","",""]]}}}`

7. Ters dönem (`"period_start":"2026-11-10","period_end":"2026-11-09"`) ya da başarılı satırda dolu geri gelme hücresi: `INVALID_INPUT`, çıkış 2.
