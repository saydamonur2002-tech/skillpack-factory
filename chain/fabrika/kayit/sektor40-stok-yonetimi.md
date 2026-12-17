# Sektör 40: Stok yönetimi

Tarih: 2026-12-17. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, pytest 40 passed, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| eoq-calc | 40 | EOQ = √(2·D·S / H) (F. W. Harris 1913, kamu malı); q kesin Fraction, bölme ve karekök Decimal prec 50 ROUND_HALF_EVEN, half_up yalnız 50 basamaklı değere son adımda; H > 0, D ve S ≥ 0 (sıfır EOQ 0 verir); yeni sütun sona |
| safety-stock-service-level | 40 | SS = z · σ · √L; z doğrudan verilir (ters normal kapsam dışı); √L prec 50, z·σ kesin, çarpım prec 50, half_up son adımda; üç değer ≥ 0; yeni sütun sona |

Katalogdaki coefficient-of-variation bu sektörün uygulamalarında kullanılmıyor; üretilmedi.

## Zincirler

040-01 EOQ, 040-02 stok takibi, 040-03 emniyet stoku, 040-04 sayım farkı, 040-05 hareketsiz stok, 040-06 stok gün sayısı,
040-07 üstel düzeltme, 040-08 FEFO çıkış listesi, 040-09 min-max denetimi, 040-10 FIFO değerleme: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

Taramadan sapma: 040-04 ve 040-06'da iki girdi iki okuma adımıyla verildi; 040-09'da satıra bağlı sınır için table-column-subtract eklendi; 040-08'de tarih sıralaması text türüyle yapıldı (table-sort-rows'ta tarih türü yok, ISO biçimde kod noktası sırası tarih sırasıdır).

## Bozuk veri durdurma

- 040-01 elde tutma maliyeti 0 → `hesapla` (eoq-calc).
- 040-03 z = -1.3 → `hesapla` (safety-stock-service-level).
- 040-10 OUT satırında birim maliyet dolu → `fifo`.

Kalite kapısı GECTI (runs/040-kapi). Açık iki orta bulgu (titration-calc telefon deseni) önceki sektörden.

## Açık noktalar (usta kararı)

- Kaynaklar (Harris 1913, NIST/SEMATECH e-Handbook) ağ olmadığı için kaynağından yeniden doğrulanamadı; sözleşmedeki formül ve işlem sırası bağlayıcı.
- safety-stock-service-level: z'nin üst sınırı yok; yüzde olarak yazılmış z (ör. 95) fark edilemez.
- exponential-smoothing'in tahmin sütunu her serinin ilk satırında boş olduğu için table-xlsx-write number_columns ile kullanılamıyor (040-07'de metin hücresi yazıldı).
- table-join sözleşmesindeki "ondalık metin deseni" satırının hangi hücreye uygulandığı belirsiz; anahtarlar metin olarak kullanıldı.
- Bütün depo, ürün, lot, talep ve maliyet verileri uydurma örnektir.
