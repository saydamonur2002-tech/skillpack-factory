# Sektör 39: Toptan ticaret

Tarih: 2026-12-17. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, pytest 40 passed, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| chain-discount | 40 | Liste fiyatına sıralı iskontolar: Net = P × Π(1 − dᵢ/100); isteğe bağlı etkin iskonto E = (1 − Π) × 100; 1–10 iskonto sütunu, oran 0–100; girdi sütunları korunur, yeni sütunlar sona; kesin Fraction, son adımda half_up; ticari aritmetikteki genel tanım |
| fifo-cost-layers | 40 | Stok hareketlerinden (IN/OUT) ürün başına FIFO: in_quantity, out_quantity, out_cost, remaining_quantity, remaining_value; satır sırasıyla işlenir; kalandan fazla çıkış geçersiz; çıktı yeni tablo; kaynak ABD IRS Publication 538 (kamu malı) |

Katalogdaki moving-average-cost bu sektörün uygulamalarında kullanılmıyor; üretilmedi.

## Zincirler

039-01 yeniden sipariş noktası, 039-02 satış analizi, 039-03 zincir iskonto, 039-04 temsilci performansı, 039-05 müşteri kredi riski,
039-06 FIFO stok maliyeti, 039-07 vade farkı, 039-08 brüt kâr marjı, 039-09 sevkiyat termin, 039-10 bölge satışı: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

Taramadan sapma: 039-05'te kullanım oranı için table-column-divide eklendi; 039-05, 039-08 ve 039-10'da iki girdi iki okuma adımıyla verildi. 039-01'de table-column-subtract gerekmedi (reorder-point stock_gap sütununu kendisi yazıyor).

## Bozuk veri durdurma

- 039-03 iskonto 120 → `iskonto`.
- 039-06 stoktan fazla çıkış (10 giriş, 11 çıkış) → `fifo`.
- 039-07 ödeme vadeden önce (negatif gün) → `faiz`.

Kalite kapısı GECTI (runs/039-kapi). Açık iki orta bulgu (titration-calc telefon deseni) önceki sektörden.

## Açık noktalar (usta kararı)

- Yalnız boşluktan oluşan sütun ve ürün adları iki yeni beceride geçerli sayılıyor (tablo kuralıyla uyumlu, ama ayrıca bakılabilir).
- fifo-cost-layers çıktısında ilk sütun adı sabit `item` (item_column adı taşınmıyor).
- fifo-cost-layers: 32 basamak sınırı yalnız yazılan beş değere uygulanıyor; yazılmayan ara toplamlar sınırsız.
- late-interest-simple erken ödemede (negatif gün) bütün girdiyi geçersiz sayıyor; ayıklamak için table-filter-rows gerekir, tarama 039-07'de bunu öngörmüyor.
- table-threshold-flag yuvarlanmış metni karşılaştırıyor; eşiğe çok yakın kesin değerler yuvarlamayla taraf değiştirebilir (veride dayanılmadı).
- Bütün müşteri, ürün, temsilci, bölge ve tutar verileri uydurma örnektir.
