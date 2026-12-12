# Sektör 8: Mobilya

Tarih: 2026-12-12. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı toplu, en sonda.

## Yeni beceriler (0.1.0, ilk hakem koşusunda PASS, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| panel-sheet-requirement | 39 | N = ⌈alan·(100+fire)/(100·boy·en)⌉; alan bazlı tahmin, yerleşim değil |
| edge-banding-length | 40 | boy/en kenar sayısı 0–2, isteğe bağlı kenar başı pay; metre |
| volumetric-weight | 40 | V = adet·L·W·H/bölen; faturalanan = max(V, gerçek) |
| coating-consumption | 40 | yayılım = 10·katı%/DFT µm; kuru ya da yaş film; verim |
| cutting-stock-1d | 38 | First-Fit Decreasing; optimum DEĞİL; kerf yalnız parçalar arası |

## Zincirler (hepsi GEÇERLİ, completed, xlsx beklenenle ESIT)

008-01 levha ihtiyacı, 008-02 kesim listesi, 008-03 kenar bandı, 008-04 masif kereste m³, 008-05 boya-vernik,
008-06 sipariş maliyeti, 008-07 profil kesim, 008-08 hacim ağırlığı, 008-09 fiyat teklifi, 008-10 kereste nem.

Taramadan sapma: 008-01 ve 008-04'te table-column-multiply birden çok kez kullanıldı (iki değer çarpar). 008-08'de adet toplamdan çıkarıldı.

## Bozuk veri durdurma

- 008-07 stoktan uzun parça (6500 > 6000) → `kes`.
- 008-03 kenar sayısı 3 → `bant`.
- 008-05 katı oranı %140 → `sarfiyat`.

Kalite kapısı GECTI: 008-07, 008-02, 008-08.

## Açık noktalar

- cutting-stock-1d sezgiseldir; sözleşme örneğinde FFD 3 çubuk kullanıyor, 2 yeterdi.
- 008-08: zincir satır başına faturalanan ağırlıkları toplar; sevkiyat düzeyinde max(ΣV, ΣG) vermez (SV-02: 212.00 / 211.2).
- 008-02: ara montajlar (Gövde, Çekmece grubu) listede kalıyor; filtre adımı yok.
- table-group-sum kesir basamağı kuralı (sütun başına mı) ve table-xlsx-write boş hücre yazımı sözleşmede (boş) açık değil.
- Kaynaklar (NIST SP 811, USACE EM 1110-2-3400, 40 CFR 60.391, Gilmore-Gomory 1961, NIST DADS) ağsız ortamda bellekten yazıldı.
