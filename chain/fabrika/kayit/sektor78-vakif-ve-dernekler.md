# Sektör 78: Vakıf ve dernekler

- Tarih: 2026-12-18
- Dal: katalog-100-sektor
- Roller: Tasarım yok (yeni beceri yok), KUDÜS zincir yazarı (iki ayrı ajan: 01–05, 06–10), kapı.
- Paketler imzasız (usta-1 kararı).

## Yeni beceriler

Yok. Sektörün on uygulaması mevcut katalogla kuruldu.

## Zincirler

| Uygulama | Zincir | Sonuç |
|---|---|---|
| 078-01 Bağış özeti | oku → date-to-period (ay) → group-sum [ay, kampanya] → xlsx | ESIT |
| 078-02 Bağışçı RFM | oku → rfm-score → xlsx | ESIT |
| 078-03 Bağışçı elde tutma | oku → date-to-period (ay) → cohort-retention → xlsx | ESIT |
| 078-04 Bağış makbuz sayısı | oku → group-count [bagisci] → xlsx | ESIT |
| 078-05 Etkinlik kayıt | oku → group-count [etkinlik, katilimci_turu] → xlsx | ESIT |
| 078-06 Hibe yönetimi | oku → date-diff-days → group-sum [program] → xlsx | ESIT |
| 078-07 Yardım dağıtımı | oku → table-allocate-by-weight (24000.30, 2 basamak) → xlsx | ESIT |
| 078-08 CRM | oku → filter (tutar ≥ 250) → sort (tarih desc) | ESIT |
| 078-09 Burs yönetimi | oku → sort (puan desc) → filter (puan ≥ 70) | ESIT |
| 078-10 Aidat takibi | oku → join [uye, donem] → subtract | ESIT |

Sapma ve veri notları:
- 078-03: taramada yoktu, date-to-period eklendi; cohort-retention tarih değil YYYY-MM dönem etiketi alıyor (041-07 ile aynı).
- 078-08: table-sort-rows'ta tarih türü yok; YYYY-MM-DD metin olarak sıralandı (sabit genişlik, sıra takvimle aynı).
- 078-09: "eşiğin üstü" ge olarak okundu, eşiğe eşit değer kalıyor.
- 078-10: iç join sessiz düşürüyor: ödemesi olmayan üye (UY-04), dönemi eşleşmeyen ödeme (UY-08) ve tahakkuku olmayan ödeme (UY-09) tabloya girmiyor. Borçlu üye raporda görünmüyor.
- 078-07: artık kuruşlar büyük kalana, eşitlikte tablo sırasına gidiyor; sıfır ağırlıklı hane 0.00.
- Veriler uydurma; çıktılar resmî makbuz, vergi belgesi ya da karar değildir.

## Bozuk veri durdurma

| Uygulama | Bozulan hücre | Durduğu adım |
|---|---|---|
| 078-07 | YA-02 ağırlık 2 → -2 | dagit (table-allocate-by-weight) |

Kapı: GECTI, orta açık 4 (taban: titration-calc ×2, benford-first-digit ×2), yeni bulgu yok.

## Açık noktalar (usta kararı)

- table-join sol/dış birleştirme yok; 078-10'da borçlu üye kayboluyor (önceki sektörlerdeki not ile aynı).
- table-sort-rows tarih türü yok.
- table-group-count sözleşmesi kısa: output_column zorunluluğu, boş anahtar hücresi davranışı yazmıyor.
- table-xlsx-write sayı hücresi normalizasyonu (250.00 / 250) tanımsız.
- csv-table-read dosya sonu boş satır davranışı tanımsız.
