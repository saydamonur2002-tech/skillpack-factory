# Sektör 38: Perakende

Tarih: 2026-12-16. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceri (0.1.0, hakem PASS ilk koşuda, paket kurulumu başarılı, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| market-basket-pairs | 40 | Fiş × ürün satırlarından ürün çiftleri: pair_count, support, confidence_a_b, confidence_b_a, lift (Agrawal ve diğerleri 1993; lift Brin ve diğerleri 1997); kesin Fraction; min_count tam sayı ≥ 1; en çok 10 000 çift; sıra pair_count azalan, sonra item_a, item_b artan (kod noktası) |

Katalogda bu sektöre yazılan sales-csv-read, sales-monthly-total ve sales-xlsx-write zaten katalogdaydı; yeniden üretilmedi.

## Zincirler

038-02 mağaza satış analizi, 038-03 pazar sepeti, 038-04 kampanya önce-sonra etkisi, 038-05 KDV dahil etiket fiyatı, 038-06 stok devir hızı,
038-07 personel satış primi, 038-08 kasa farkı mutabakatı, 038-09 sadakat puanı, 038-10 iade oranı: GEÇERLİ, completed, xlsx beklenenle ESIT.

038-01 aylık satış raporu: çalıştırılamadı. Plan GEÇERLİ; oku ve topla adımları başarılı, `yaz` adımı (sales-xlsx-write 0.1.2) RUNNER_UNAVAILABLE ile durdu. Neden: paketin manifesti çalışma zamanı bağımlılığı olarak xlsxwriter 3.2.9 istiyor, bu ortamdaki /home/py312 yorumlayıcısında xlsxwriter kurulu değil (ortam yeniden kurulmuş; pip de yok). Onaylı 0.1.1 de aynı bağımlılığı istiyor. Kod ya da kapı değiştirilmedi. Kurulum paket dosyasında listeli bir kurulum olduğu için usta onayı bekliyor. 038-01'in beklenen dosyası bu yüzden koşuyla karşılaştırılamadı.

Not: zincir ajanları kota sınırıyla yarıda kesildi; dosyalar yazılmıştı. 038-02..10 dosyaları koşu çıktısıyla ESIT çıktığı için kullanıldı.

Taramadan sapma: 038-04, 038-06, 038-08 ve 038-10'da birleştirilecek iki tablo iki ayrı girdiyle verildi.

## Bozuk veri durdurma

- 038-03 yalnız boşluklu ürün → `sepet`.
- 038-05 fiyat "abc" → `carp`.
- 038-08 sayılan tutar "9870.5x" → `fark`.

Kalite kapısı GECTI (runs/038-kapi).

## Açık noktalar (usta kararı)

- 038-01: usta 16 Aralık'ta kurulum yerine dönüştürücü beceriyi seçti; aşağıdaki ek bölümde çözüldü. xlsxwriter kurulmadı.
- monthly-totals-table: başlıklarda denetim karakteri (ör. satır sonu) bu becerede kabul ediliyor, Excel kuralları table-xlsx-write'a bırakıldı; "en az 1 karakter" kod noktası mı UTF-16 birimi mi, sözleşmede yazmıyor.
- market-basket-pairs: çok büyük çıktıda (10 000 çift, uzun adlar, decimals 8) künyedeki çıkış bayt sınırı aşılabilir; sözleşmede bayt sınırı yok.
- 2^53'ü aşan min_count'un hata kodu sözleşmede tanımsız (sarmalayıcı INVALID_JSON verebilir).
- Bütün mağaza, fiş, ürün, personel, müşteri ve tutar verileri uydurma örnektir.

## Ek: 038-01 dönüştürücü beceriyle (17 Aralık)

Usta kararı (16 Aralık): xlsxwriter kurulmadı; aylık toplam listesini ortak tabloya çeviren yeni beceri yapıldı. Satış paketlerine dokunulmadı.

| Beceri | Vektör | Özet |
|---|---|---|
| monthly-totals-table | 40 | sales-monthly-total çıktısındaki `monthly_totals` listesini `{columns, rows}` tablosuna çevirir; değerler bayt bayt aynen kopyalanır, satır sırası girdi sırası; başlıklar isteğe bağlı (varsayılan month, total, currency), boş olmayan ve benzersiz; tek bozuk öğe bütün girdiyi geçersiz yapar |

Hat: sözleşme (Tasarım), tanim.py (KUDÜS) ve perform.py (BABİL) ayrı ajanlarca yazıldı. Kilitle → hakem 40 PASS, üretim 0, pytest 40 passed → `uret.py --denetle` aynı (31d79ed7…2100).

038-01 yeni zincir: sales-csv-read 0.1.1 → sales-monthly-total 0.1.1 → monthly-totals-table 0.1.0 (başlıklar Ay, Toplam, Para birimi) → table-xlsx-write 0.1.0 (sayfa "Aylık satış", Toplam sayı hücresi). Plan GEÇERLİ, completed, exit 0, xlsx beklenenle ESIT: 2026-11 2725.85 TRY, 2026-12 3406.15 TRY.

Kalite kapısı GECTI (runs/038-01b-kapi). Açık iki orta bulgu (titration-calc telefon deseni) önceki sektörden ve bu işten bağımsız.
