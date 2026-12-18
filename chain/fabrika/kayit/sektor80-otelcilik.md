# Sektör 80: Otelcilik

- Tarih: 2026-12-18
- Dal: katalog-100-sektor
- Roller: Tasarım (sözleşme), KUDÜS (vektör, perform görmeden), BABİL (perform, tanım görmeden), hakem, zincir yazarı (iki ayrı ajan: 01–05, 06–10), kapı.
- Paketler imzasız (usta-1 kararı).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| overbooking-level | 40 | Geçmiş günlerin gelmeyen sayılarından eşit ağırlıklı dağılım; her aday b = 0…max_overbook için beklenen boş oda, beklenen geri çevrilen, beklenen maliyet ve en iyi işareti; en iyi b kesin maliyetle, eşitlikte küçük b. Kapasite ve gelen rezervasyon modelde yok. Kaynak: statik fazla rezervasyon modeli, Beckmann 1958 (atıf bellekten, doğrulanmadı). |

Katalog metni "kârı en yüksek" diyor; beceri beklenen maliyeti en küçükleyen b'yi veriyor (aynı karar, maliyet biçiminde).

## Zincirler

| Uygulama | Zincir | Sonuç |
|---|---|---|
| 080-01 Doluluk, ADR, RevPAR | oku → group-sum [tarih] → divide ×3 (ADR, RevPAR /20, doluluk /0.2) → xlsx | ESIT |
| 080-02 Gece sayısı | oku → date-diff-days → group-sum [oda_tipi] → xlsx | ESIT |
| 080-03 Departman geliri | oku → group-sum → filter (gt 20000) → xlsx | ESIT |
| 080-04 Rezervasyon çakışması | oku → schedule-conflict-check → xlsx | ESIT |
| 080-05 Oda ataması çakışması | oku → schedule-conflict-check → xlsx | ESIT |
| 080-06 Konaklama vergisi | oku → multiply (0.02, uydurma oran) → round → xlsx | ESIT |
| 080-07 İptal oranı | oku → group-count ×2 → join → divide → xlsx | ESIT |
| 080-08 Housekeeping iş yükü | oku → group-count → divide (/12 sabit) → round → xlsx | ESIT |
| 080-09 Geliş takvimi | oku → filter (date ge) → sort (metin) → xlsx | ESIT |
| 080-10 Fazla rezervasyon | oku → overbooking-level (180/420, en çok 6) → xlsx | ESIT |

Sapma ve veri notları:
- 080-01: divide üç kez; mevcut oda sayısı sabit (20); doluluk yüzdesi 0.2'ye bölmeyle. Güne göre değişen oda sayısı bu zincirde yok.
- 080-04: schedule-conflict-check saat istiyor; uydurma giriş 14:00, çıkış 12:00 eklendi. Aralık [başlangıç, bitiş), uç uca değme çakışma değil.
- 080-07: toplam için ikinci group-count ve join eklendi; iptali olmayan kanalda iptal satırı hiç oluşmuyor (0 görünmüyor).
- 080-08: bölen veriden değil sabit 12; iki aşamalı yuvarlama (4 sonra 1 basamak) bu veride doğrudan yuvarlamayla aynı.
- 080-09: sort-rows tarih türü yok; YYYY-MM-DD ve sıfır dolgulu saat metin olarak sıralandı.
- 080-10: en iyi b = 2 (C = 345), kritik oran 3/10 ile çapraz denetlendi.
- Veriler uydurma; çıktılar resmî fatura, vergi beyanı ya da ticari karar değildir.

## Bozuk veri durdurma

| Uygulama | Bozulan hücre | Durduğu adım |
|---|---|---|
| 080-10 | GN-12 gelmeyen 4 → 4.5 | seviye (overbooking-level) |

Kapı: GECTI, orta açık 4 (taban: titration-calc ×2, benford-first-digit ×2), yeni bulgu yok.

## Açık noktalar (usta kararı)

- overbooking-level kaynağı bellekten, doğrulanmadı; kapasiteye bağlı gelmeme ve gelir tarafı modelde yok.
- group-count sıfır sayılı grubu göstermiyor (080-07); join sessiz düşürme.
- table-column-divide sabit paydası tek değer; gün başına mevcut oda için sütun paydası gerekiyor, group-sum anahtar dışı sütunları düşürdüğü için bu zincirde yok.
- İki aşamalı yuvarlama (divide sonra round) doğrudan yuvarlamadan farklı sonuç verebilir; sözleşmeler sessiz.
- schedule-conflict-check yalnız tarihli girdiyi almıyor.
- sort-rows tarih ve saat türü yok; table-xlsx-write sayı hücresi normalizasyonu tanımsız.
