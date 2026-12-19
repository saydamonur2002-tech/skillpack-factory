# Sektör 98: Özel güvenlik

- Tarih: 2026-12-18
- Dal: katalog-100-sektor
- Roller: zincir yazarı (iki ayrı ajan: 01–05, 06–10), kapı. Yeni beceri yok; Tasarım, KUDÜS, BABİL ve hakem bu sektörde çalışmadı.
- Paketler imzasız (usta-1 kararı).

## Yeni beceriler

Yok. Bütün zincirler katalogdaki becerilerle kuruldu.

## Zincirler

| Uygulama | Zincir | Sonuç |
|---|---|---|
| 098-01 Vardiya ve fazla mesai | oku → overtime-hours (haftalık 45) → group-sum [gorevli] → xlsx | ESIT |
| 098-02 Vardiya planlama | oku → schedule-conflict-check [nokta] → xlsx | ESIT |
| 098-03 Olay türü özeti | oku → date-to-period (ay) → group-count [ay, tur] → xlsx | ESIT |
| 098-04 Olay raporlama | oku → group-count [nokta] → sort (sayı desc, nokta asc) → xlsx | ESIT |
| 098-05 Gece vardiyası oranı | oku → timestamp-to-shift → divide (saat/1, kopya sütun) → (group-sum [gorevli, vardiya] ∥ group-sum [gorevli]) → join → divide (4 basamak) → xlsx | ESIT |
| 098-06 Ziyaretçi giriş listesi | oku → timestamp-to-shift (07–15, 15–23, 23–07) → group-count [gün, dilim] → xlsx | ESIT |
| 098-07 Ziyaretçi yönetimi | oku → group-count [birim] → xlsx | ESIT |
| 098-08 Vardiya çakışması | oku → schedule-conflict-check [gorevli] → xlsx | ESIT |
| 098-09 Alarm müdahale süresi | oku → column-stats [nokta] (2 basamak) → threshold (ortalama, üst 8) → xlsx | ESIT |
| 098-10 Personel puantaj | oku → overtime-hours (haftalık 45) → xlsx | ESIT |

Sapma ve veri notları:
- 098-05: group-sum tek başına payda vermiyor; iki dal ve join gerekti. İki dalda da "saat" sütunu kalacağı ve join anahtar dışı aynı adı reddettiği için, katalogda yeniden adlandırma becerisi olmadığından saat 1'e bölünerek "toplam_saat" kopya sütunu açıldı (girdi en çok 2 kesir basamaklı, kayıpsız). Gece kaydı olmayan görevlinin gece satırı oluşmuyor, 0 olarak görünmüyor.
- 098-09: date-diff-days dakika vermiyor; çıkarıldı, süre CSV'de dakika olarak hazır. Tek alarmlı noktanın stdev hücresi boş olduğu için stdev xlsx'te metin sütunu.
- 098-07: harf büyüklüğü farklı birim adları ayrı grup.
- 098-10: "W50,52" CSV'de yasak deseni oluşturduğu için W48 ve W49 kullanıldı.
- Veriler uydurma. Çıktılar resmî puantaj, bordro, olay tutanağı, kolluk bildirimi ya da hukuki görüş değildir.

## Bozuk veri durdurma

Bozuk dosyalar `--input ad=@dosya` ile verildi.

| Uygulama | Bozulan hücre | Durduğu adım |
|---|---|---|
| 098-02 | VR-12 bitişi 2026-12-15 00:00 → 2026-12-14 12:00 (başlangıçtan önce) | cakisma (schedule-conflict-check) |
| 098-03 | OL-22 tarihi 2026-11-30 → 2026-11-31 | donem (date-to-period) |
| 098-06 | ZY-2 giriş saati 09:42 → 9:42 | dilim (timestamp-to-shift) |

Kapı: GECTI, orta açık 4 (taban: titration-calc ×2, benford-first-digit ×2), yeni bulgu yok.

## Açık noktalar (usta kararı)

- Katalogda sütun yeniden adlandırma becerisi yok; join öncesi aynı adlı sütunlar 1'e bölme hilesiyle ayrılıyor (098-05).
- Katalogda dakika ya da saat farkı becerisi yok (S96 ile aynı açık).
- table-column-stats n=1 grubunda boş stdev ile table-xlsx-write sayı sütunu uyuşmuyor.
- timestamp-to-shift bitişi 00:00 olan dilimin gün kuralını açıkça yazmıyor.
- table-group-sum kesir basamağı kuralının sütun başına mı ortak mı olduğu tanımsız.
