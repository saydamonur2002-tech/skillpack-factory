# Sektör 96: Çağrı merkezi

- Tarih: 2026-12-18
- Dal: katalog-100-sektor
- Roller: zincir yazarı (iki ayrı ajan: 01–05, 06–10), kapı. Yeni beceri yok; Tasarım, KUDÜS, BABİL ve hakem bu sektörde çalışmadı.
- Paketler imzasız (usta-1 kararı).

## Yeni beceriler

Yok. Bütün zincirler katalogdaki becerilerle kuruldu.

## Zincirler

| Uygulama | Zincir | Sonuç |
|---|---|---|
| 096-01 Erlang C personel ihtiyacı | oku → erlang-c-staffing (1800 sn, hedef 0.80 / 20 sn) → xlsx | ESIT |
| 096-02 Servis seviyesi | oku → (group-count ∥ filter cevaplandi → filter bekleme ≤ 20 → group-count) → join → divide (4 basamak) → threshold (alt 0.80) → xlsx | ESIT |
| 096-03 Ortalama görüşme süresi | oku → column-stats [temsilci] (1 basamak) → xlsx | ESIT |
| 096-04 Çağrı hacmi tahmini | oku → exponential-smoothing (alfa 0.3, aralık başına seri) → xlsx | ESIT |
| 096-05 Vardiya ve fazla mesai | oku → overtime-hours (haftalık 45) → group-sum [temsilci] → xlsx | ESIT |
| 096-06 İlk temasta çözüm | oku → (group-count ∥ filter evet → group-count) → join → divide → xlsx | ESIT |
| 096-07 Temsilci kalite puanı | oku ×2 → join [temsilci] → group-sum → divide (adet) → sort → xlsx | ESIT |
| 096-08 Saatlik çağrı yoğunluğu | oku → timestamp-to-shift (dört saatlik dilim, S20-08 gece yarısını aşar) → group-count [gün, dilim] → xlsx | ESIT |
| 096-09 Shrinkage oranı | oku → group-sum [temsilci] → divide (4 basamak) → xlsx | ESIT |
| 096-10 Terk edilen çağrı oranı | oku → (group-count ∥ filter terk → group-count) → join → divide → threshold (üst 0.25) → xlsx | ESIT |

Sapma ve veri notları:
- 096-02: tek group-count pay ve paydayı birlikte veremiyor; iki dal, iki süzme ve join eklendi. Yalnız servis seviyesi hesaplandı; cevaplanma oranı için ayrı dal gerekirdi, eklenmedi.
- 096-03: date-diff-days takvim günü verir, katalogda saat farkı becerisi yok; date-diff-days çıkarıldı, süre CSV'de saniye olarak hazır. Tek görüşmeli temsilcinin stdev hücresi boş, xlsx'te metin sütunu.
- 096-04: her serinin ilk tahmin hücresi boş, xlsx'te metin sütunu.
- 096-05: overtime-hours haftalık toplam saat alır; gece yarısını geçen vardiya kurulamadı.
- 096-06 ve 096-10: hiç çözümü ya da terki olmayan grup join'de düşer ve 0 olarak görünmez (096-06'da TM-23 düşüyor).
- 096-07: takım tablosunda olmayan temsilci join'de düşüyor (TM-44).
- 096-09: planlı ve plan dışı kayıp ayrı satır; tür ayrımı çıktıda görünmüyor.
- 096-01: e^(−x) irrasyonel olduğundan hedefe tam eşit servis seviyesi kurulamaz; yazılan değeri 0.80 olan ama hedefin altındaki durum konuldu.
- Veriler uydurma. Çıktılar resmî personel planı, iş sözleşmesi, performans değerlendirmesi ya da hizmet seviyesi taahhüdü değildir.

## Bozuk veri durdurma

| Uygulama | Bozulan hücre | Durduğu adım |
|---|---|---|
| 096-01 | KY-1 08:30 çağrı 62 → -62 | personel (erlang-c-staffing) |
| 096-05 | TM-14 W49 saat 47.25 → 47.2.5 | ayir (overtime-hours) |
| 096-08 | CG-42 damga 09:17 → 25:17 | dilim (timestamp-to-shift) |

Not: 096-05 için ilk denenen "47,25" bozulması satıra fazladan alan ekledi ve csv-table-read (oku) adımında durdu; bozulma bu yüzden beceriye ulaşan biçimle değiştirildi.

Kapı: GECTI, orta açık 4 (taban: titration-calc ×2, benford-first-digit ×2), yeni bulgu yok.

## Açık noktalar (usta kararı)

- Join sessiz düşürme ve group-count'un sıfır sayılı grubu göstermemesi oranlarda en kötü değeri (0) gizliyor (096-06, 096-10).
- Katalogda saat ya da saniye farkı becerisi yok; görüşme süresi tarih damgalarından hesaplanamıyor.
- table-threshold-flag yuvarlanmış metinle karşılaştırıyor; eşiğe çok yakın oranda yuvarlama kararı değiştirebilir, sözleşme sessiz.
- table-xlsx-write sayı sütununda boş hücre kuralı tanımsız (stdev, tahmin).
- table-group-sum kesir basamağı kuralının sütun başına mı ortak mı olduğu tanımsız.
