# Sektör 83: Seyahat acentesi

- Tarih: 2026-12-18
- Dal: katalog-100-sektor
- Roller: Tasarım (sözleşme), KUDÜS (vektör, perform görmeden), BABİL (perform, tanım görmeden), hakem, zincir yazarı (iki ayrı ajan: 01–05, 06–10), kapı.
- Paketler imzasız (usta-1 kararı).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| timezone-convert | 40 | Yerel `YYYY-MM-DD HH:MM` zamanı iki sabit dilim arasında çevirir; isteğe bağlı hedef ofset sütunu (`±HH:MM`). Sistem saat dilimi verisi (zoneinfo, tzdata, TZ) kullanılmaz; 8 dilimin kuralı becerinin kendi sabit tablosu, hesap tamsayı dakika. Kapsam: UTC, Europe/Istanbul, Europe/London, Europe/Berlin, Europe/Paris, America/New_York, Asia/Tokyo, Asia/Dubai; yıl 2017–2099. Yaz saati boşluğundaki var olmayan saat bütün girdiyi geçersiz yapar; belirsiz saat zorunlu `ambiguous` (earlier/later) ile çözülür. Saniye kabul edilmez. Kaynak: IANA tz veritabanı bugünkü kuralları, ABD Energy Policy Act §110, AB 2000/84/EC (atıf bellekten, doğrulanmadı; gelecekteki yasal değişiklikler yansımaz). |

Katalog metni "IANA saat dilimleri" diyor; beceri yalnız 8 dilimi kapsıyor (belirlenimlilik için bilinçli daraltma).

## Zincirler

| Uygulama | Zincir | Sonuç |
|---|---|---|
| 083-01 Kişi başı tur fiyatı | oku → group-sum [tur, kisi] → divide (tutar/kisi) → multiply (×1.18) → xlsx | ESIT |
| 083-02 Seyahat masrafı | oku → group-sum [personel] → xlsx | ESIT |
| 083-03 Vize başvuru takvimi | oku → date-add-days (eksi gün) → filter (date ge) → sort (metin) → xlsx | ESIT |
| 083-04 Uçuş mesafesi | oku → great-circle-distance (6371.0088) → xlsx | ESIT |
| 083-05 Komisyon tablosu | oku → tiered-rate-apply (%2/%3/%4) → xlsx | ESIT |
| 083-06 Uçuş arama | oku → filter (aktarma le 1) → sort (fiyat) → xlsx | ESIT |
| 083-07 Seyahat planlayıcı | oku → great-circle-distance (6 ayak) → xlsx | ESIT |
| 083-08 Tur doluluk oranı | oku ×2 → group-count → join → divide → xlsx | ESIT |
| 083-09 Erken ödeme taksit planı | oku → loan-amortization-schedule → xlsx | ESIT |
| 083-10 Saat dilimi dönüşümü | oku → timezone-convert (İstanbul → New York) → xlsx | ESIT |

Sapma ve veri notları:
- 083-01: kişi sayısı payda olarak taşınsın diye group-sum'a ikinci anahtar yapıldı; iki aşamalı yuvarlama (bölme sonra çarpma).
- 083-03: sort-rows tarih türü yok; ISO metin sırasına dayanıldı. Eşiğe eşit iki satır ge ile kaldı.
- 083-08: kapasite tablosu için ikinci okuma. Kapasitede olmayan tur join'de düşüyor, rezervasyonu olmayan tur görünmüyor.
- 083-09: oran CSV'de doğrudan dönem (aylık) oranı; tur sütunu çıkışa taşınmıyor (sözleşme gereği).
- 083-10: İstanbul'da yaz saati yok, belirsizlik oluşmuyor; ABD 2027 geçişlerinin iki yanı ve yıl değiştiren çevirme var. New York kış ofseti -05:00 çıktıda doğal olarak görünüyor.
- Veriler uydurma; çıktılar resmî uçuş saati, bilet, vize kararı, seyahat belgesi, fatura ya da kredi teklifi değildir.

## Bozuk veri durdurma

| Uygulama | Bozulan hücre | Durduğu adım |
|---|---|---|
| 083-10 | UC-32 kalkış 09:59 → 09:59:30 (saniyeli) | cevir (timezone-convert) |

Kapı: GECTI, orta açık 4 (taban: titration-calc ×2, benford-first-digit ×2), yeni bulgu yok.

## Açık noktalar (usta kararı)

- timezone-convert kaynağı bellekten, doğrulanmadı; yalnız 8 dilim; satır başına dilim yok; kurallar ülkeler değiştirirse elle güncellenmeli.
- Sonda satır sonu (`\n`) olan zaman hücresi geçersiz sayıldı (KUDÜS yorumu, sözleşme açıkça söylemiyor); sekme ve bölünmez boşluk sınanmadı.
- join sessiz düşürme ve group-count sıfır sayılı grubu göstermeme (083-08).
- group-sum anahtar dışı sütunları düşürüyor; payda sütunu anahtar yapılarak taşındı (083-01). Anahtar metin karşılaştırması ("12" ≠ "12.0").
- İki aşamalı yuvarlama (083-01); sort-rows tarih türü yok; table-xlsx-write sayı hücresi normalizasyonu tanımsız.
- loan-amortization-schedule yıllık orandan dönem oranına çevirmiyor.
