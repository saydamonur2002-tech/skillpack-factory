# Sektör 94: İnsan kaynakları

- Tarih: 2026-12-18
- Dal: katalog-100-sektor
- Roller: zincir yazarı (iki ayrı ajan: 01–05, 06–10), kapı. Yeni beceri yok; Tasarım, KUDÜS, BABİL ve hakem bu sektörde çalışmadı.
- Paketler imzasız (usta-1 kararı).

## Yeni beceriler

Yok. Bütün zincirler katalogdaki becerilerle kuruldu. Katalogdaki anniversary-list bu sektörde kullanılmadı.

## Zincirler

| Uygulama | Zincir | Sonuç |
|---|---|---|
| 094-01 Yıllık izin hakkı | oku → date-diff-days (bitiş 2026-12-31) → bucketize (365, 1825, 5475) → xlsx | ESIT |
| 094-02 Personel devir oranı | oku → date-to-period (ay) → group-count [donem] → divide (sabit 160, 4 basamak) → xlsx | ESIT |
| 094-03 Fazla mesai | oku → group-sum [departman] → filter (gt 40) → xlsx | ESIT |
| 094-04 Brütten nete | oku → payroll-gross-to-net → xlsx | ESIT |
| 094-05 Netten brüte | oku → payroll-net-to-gross → xlsx | ESIT |
| 094-06 Kıdem tazminatı | oku → severance-pay → xlsx | ESIT |
| 094-07 İşe alım süresi | oku → date-diff-days → column-stats [departman] (2 basamak) → xlsx | ESIT |
| 094-08 Organizasyon şeması | oku → group-count [departman, pozisyon] → xlsx | ESIT |
| 094-09 Eğitim saati özeti | oku → group-sum [departman] → divide (egitim_saat / adet) → xlsx | ESIT |
| 094-10 Bordro yönetimi | oku → payroll-gross-to-net (3 çalışan × 3 ay) → xlsx | ESIT |

Sapma ve veri notları:
- 094-01: izin günü sütunu üreten beceri yok; uydurma izin günleri (0/12/18/24) kova etiketine yazıldı. Kovalar 365 günlük yıl yaklaşımıyla kuruldu; takvim yıl dönümü kıdemi zincirde yok.
- 094-02: group-count sonrasında payda sütunu kalmıyor; her dönem aynı sabit ortalama çalışan sayısıyla bölündü. Çıkışı olmayan dönemler tabloda görünmüyor.
- 094-06: CSV gün sayısını doğrudan taşıyor, date-diff-days adımı gerekmedi.
- 094-09: çalışan sayısı için CSV'ye adet=1 sütunu eklendi; group-sum bunu da topluyor, divide egitim_saat'i adet'e bölüyor.
- 094-10: kümülatif matrah aylar arasında zincirle bağlanmıyor; önceki ayın değeri girdiye elle yazıldı. Sözleşme bunu kapsam dışı sayıyor.
- 094-05: CL-74 hedefinde iki brüt aynı nete gidiyor; sözleşmedeki ikiye bölme izlendi, bağlayıcı sonuç 2007.27.
- Kapı deseni yüzünden birkaç değer değiştirildi (CL-67 brütü, CL-44 gün sayısı, iki kabul tarihi, iki brüt ve bir tavan).
- Bütün oranlar, tavanlar ve dilimler uydurma. Çıktılar bordro, kıdem tazminatı hesabı, resmî izin hesabı, işe alım kararı ya da hukuki görüş değildir.

## Bozuk veri durdurma

| Uygulama | Bozulan hücre | Durduğu adım |
|---|---|---|
| 094-04 | CL-62 brüt 34000 → 34O00 (harf O) | net (payroll-gross-to-net) |
| 094-06 | CL-23 hizmet günü 365 → -365 | tazminat (severance-pay) |
| 094-02 | CL-32 çıkış tarihi 2026-02-01 → 2026-02-30 | donem (date-to-period) |

Düzeltme (2026-12-18, sektör 96 sırasında): bu tablonun ilk koşusunda bozuk dosya `--input ad=@dosya` yerine `--input ad=dosya` ile verilmişti; zincir dosya içeriğini değil yolun metnini okumuştu ve durma adımı bu yüzden anlamsızdı. Üç koşu `@` ile yeniden yapıldı, aynı adımlarda durdular (oku adımının istek boyutu içeriğe uyuyor). Tablodaki sonuçlar yeniden koşuya aittir.

Kapı: GECTI, orta açık 4 (taban: titration-calc ×2, benford-first-digit ×2), yeni bulgu yok.

## Açık noktalar (usta kararı)

- table-xlsx-write sayı hücresinde sondaki sıfırların ("41.70", "150000.00") korunup korunmadığı tanımsız.
- group-count sıfır sayılı grupları göstermiyor; devir oranında çıkışsız ay kayboluyor.
- Dönem başına değişen payda (ortalama çalışan) zincirle kurulamıyor.
- payroll-gross-to-net aylar arası kümülatif matrah tutarlılığını denetlemiyor.
- table-group-count ve table-group-sum anahtar dışı sütunları denetleyip denetlemediğini yazmıyor.
