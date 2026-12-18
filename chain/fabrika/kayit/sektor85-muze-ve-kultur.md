# Sektör 85: Müze ve kültür

- Tarih: 2026-12-18
- Dal: katalog-100-sektor
- Roller: zincir yazarı (iki ayrı ajan: 01–05, 06–10), kapı.
- Paketler imzasız (usta-1 kararı).

## Yeni beceriler

Yok. Zincirler katalogdaki mevcut becerilerle kuruldu.

## Zincirler

| Uygulama | Zincir | Sonuç |
|---|---|---|
| 085-01 Ziyaretçi analizi | oku → date-to-period (ay) → group-count → xlsx | ESIT |
| 085-02 Ödünç verme takibi | oku → date-diff-days (sabit 2028-03-01'e) → filter (gt 90) → xlsx | ESIT |
| 085-03 Sergi planlama | oku → schedule-conflict-check → xlsx | ESIT |
| 085-04 Kütüphane yönetimi | oku → date-diff-days → filter (gt 0) → xlsx | ESIT |
| 085-05 Ortam sıcaklık sapması | oku → temperature-excursion-duration (18.0–22.0) → xlsx | ESIT |
| 085-06 Sesli rehber | oku → group-count [dil] → xlsx | ESIT |
| 085-07 Sanat eseri envanteri | oku → filter (yil ge 1900) → xlsx | ESIT |
| 085-08 Tarihi eser kataloğu | oku → filter (malzeme eq bronz, metin) → xlsx | ESIT |
| 085-09 Koruma durum raporu | oku → threshold-flag (üst 6.5) → group-count → xlsx | ESIT |
| 085-10 Müze bileti | oku → [group-count, group-sum] → join → xlsx | ESIT |

Sapma ve veri notları:
- 085-03: schedule-conflict-check saat istiyor; uydurma 10:00 açılış ve 18:00 kapanış eklendi.
- 085-05: yalnız sıcaklık; nem için ikinci sapma adımı ve join gerekirdi, zincirde yok. Son ölçümde başlayan sapma süreye 0 katıyor.
- 085-06: "TR" ve "tr" ayrı grup.
- 085-08: metin eşitliği harf duyarlı; "Bronz" elendi.
- 085-09: 6.51 üst eşik 6.5'i aşıyor (high); 6.5 eşit, ok.
- 085-10: group-count tutar sütununu düşürdüğü için arkasına group-sum bağlanamıyor; iki dal ve join.
- Eşikler uydurma örnektir, koruma standardı değildir. Veriler uydurma; çıktılar resmî envanter, sigorta değerlemesi, koruma raporu, fatura ya da ticari karar değildir.

## Bozuk veri durdurma

| Uygulama | Bozulan hücre | Durduğu adım |
|---|---|---|
| 085-05 | V-1 23:00 ölçümü 22.6 → 22.6C | sapma (temperature-excursion-duration) |

Kapı: GECTI, orta açık 4 (taban: titration-calc ×2, benford-first-digit ×2), yeni bulgu yok.

## Açık noktalar (usta kararı)

- temperature-excursion-duration tek değer sütunu alıyor (sıcaklık ve nem birlikte yok); ölçümler arası en uzun aralık ve son ölçüm kuralı sözleşmede sessiz; eşik karşılaştırmasının sayısal olduğu açık yazılmamış.
- group-count → group-sum bağlanamıyor (085-10); group-count sıfır sayılı grubu göstermiyor.
- schedule-conflict-check yalnız tarihli girdiyi almıyor.
- table-xlsx-write'ta boş number_columns davranışı yazılmamış.
