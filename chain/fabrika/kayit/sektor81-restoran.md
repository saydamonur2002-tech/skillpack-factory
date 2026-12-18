# Sektör 81: Restoran

- Tarih: 2026-12-18
- Dal: katalog-100-sektor
- Roller: Tasarım (sözleşme), KUDÜS (vektör, perform görmeden), BABİL (perform, tanım görmeden), hakem, zincir yazarı (iki ayrı ajan: 01–05, 06–10), kapı.
- Paketler imzasız (usta-1 kararı).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| menu-engineering | 40 | Popülerlik eşiği k/n, katkı eşiği ağırlıklı ortalama katkı; eşitlik yüksek sayılır; kesin çapraz çarpımla karşılaştırma; pay yüzde; dört etiket istekte; eşikler tabloya yazılmaz; tek kalem her zaman yıldız. Kaynak: Kasavana ve Smith 1982 (atıf bellekten, doğrulanmadı). |

## Zincirler

| Uygulama | Zincir | Sonuç |
|---|---|---|
| 081-01 Reçete maliyeti | oku ×3 → join (malzeme) → multiply → group-sum [yemek] → join (fiyat) → divide → xlsx | ESIT |
| 081-02 Menü mühendisliği | oku → menu-engineering (k 0.80) → xlsx | ESIT |
| 081-03 Günlük satış | oku → group-sum [tarih] → filter (gt 3000) → xlsx | ESIT |
| 081-04 Fire oranı | oku ×2 → join → subtract → divide → xlsx | ESIT |
| 081-05 Bahşiş dağıtımı | oku → allocate-by-weight (1500.00) → xlsx | ESIT |
| 081-06 Saatlik satış | oku → timestamp-to-shift (5 dilim, GECE 23–07) → group-sum → xlsx | ESIT |
| 081-07 Restoran sipariş | oku → group-count ve group-sum (iki dal) → join → xlsx | ESIT |
| 081-08 Hesap bölme | oku → allocate-by-weight (1000.00) → xlsx | ESIT |
| 081-09 Masa rezervasyon | oku → schedule-conflict-check → xlsx | ESIT |
| 081-10 POS | oku → group-sum [odeme_turu] → xlsx | ESIT |

Sapma ve veri notları:
- 081-01: fiyat için üçüncü okuma ve group-sum sonrası ikinci join eklendi; oran yüzde değil kesir (0.3138). Malzeme tablosunda olmayan malzeme ve reçetesi olmayan yemek join'de düşüyor; maliyet eksik hesaplanır.
- 081-04: sayımı olmayan malzeme join'de düşüyor; eksi fire (sayım fazlası) olduğu gibi yazılıyor.
- 081-07: group-count anahtar dışı sütunları düşürdüğü için iki dal ve join eklendi.
- 081-05: eşit saatli iki garsona artık kuruş tablo sırasıyla gidiyor (348.22 ve 348.21).
- 081-06: "saatlik" yerine 5 satış dilimi; gece yarısından sonraki siparişler önceki güne yazılıyor.
- 081-09: schedule-conflict-check saniyeli zamanı reddediyor; veri saniyesiz.
- Veriler uydurma; çıktılar resmî fatura, bordro, vergi belgesi ya da ticari karar değildir.

## Bozuk veri durdurma

| Uygulama | Bozulan hücre | Durduğu adım |
|---|---|---|
| 081-02 | GR-07 adet 40 → 40.5 | sinifla (menu-engineering) |

Kapı: GECTI, orta açık 4 (taban: titration-calc ×2, benford-first-digit ×2), yeni bulgu yok.

## Açık noktalar (usta kararı)

- menu-engineering kaynağı bellekten, doğrulanmadı; eşitliğin yüksek sayılması bir tasarım kararı.
- table-join iç birleştirme sessiz düşürme (081-01 maliyeti eksik gösterebilir, 081-04).
- group-count ile group-sum tek zincirde art arda kullanılamıyor (081-07).
- table-group-sum ve table-group-count boş anahtar hücresi davranışı tanımsız.
- table-xlsx-write sayı hücresi normalizasyonu tanımsız.
