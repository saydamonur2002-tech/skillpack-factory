# Sektör 64: Döviz büroları

Tarih: 2026-12-18. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| cross-rate | 40 (pytest 40 passed) | Her satırda A/X ve B/X kuru (ortak birim X); çapraz kur A/B = r1 / r2, kesin Fraction, half_up. Kurlar > 0. Tek kotasyon yönü; ters kotasyon, kip alanı (§3) ve alış-satış makası yok (yalnız orta kur). Kaynak: genel kambiyo aritmetiği; Federal Reserve H.10 kotasyon düzeni (kamu malı) |
| moving-average-cost | 40 (pytest 40 passed) | Kalem başına hareketli ağırlıklı ortalama maliyet: giriş ortalamayı günceller, çıkış değiştirmez; çıkışta gerçekleşen kâr = (fiyat − önceki ortalama) × miktar. Açığa satış geçersiz; kalan miktar 0'a inince ortalama 0. Kesin değerler zincirlenir, yalnız yazılanlar yuvarlanır. Giriş ve çıkış etiketleri istekte verilir. FIFO/LIFO, komisyon, vergi, kur farkı kapsam dışı. Kaynak: genel maliyet muhasebesi; FASAB SFFAS 3 (kamu malı; atıf doğrulanmadı) |

KUDÜS özetine S63'ten çıkan ek kural eklendi: girdi şemasında ortak tablonun satır sayısına sınır konmaz (zincirde TYPE_MISMATCH olmasın diye).

## Zincirler

064-01 kur çevrimi, 064-02 döviz çevirici, 064-03 kur takibi, 064-04 kur alarmı, 064-05 çapraz kur,
064-06 işlem eşiği bildirimi, 064-07 ortalama maliyetle kâr, 064-08 işlem adedi, 064-09 kur değişim istatistiği, 064-10 komisyon tarifesi: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

Taramadan sapma: 064-01 ve 064-02'de iki girdi için iki csv-table-read; table-join kuru olmayan işlemi ve işlemi olmayan kuru düşürür. 064-01'de table-column-multiply yuvarlamasız çalışamadığı için decimals 6 (kesin çarpım), tek yuvarlama table-column-round'da. 064-03'te table-column-stats ay sütununu grup olarak kullanır (ay başına bir satır); tek günlü ayın stdev hücresi boş olduğundan stdev number_columns dışında, metin olarak yazılır. 064-08'de date-to-period gün dönemi desteklemediği için aylık adet sayıldı (uygulama adı "günlük işlem adedi"; plan adı 064-08-islem-adedi).

## Bozuk veri durdurma

- 064-05 usd_try "0" → `capraz` (cross-rate).
- 064-07 hareket türü "alis" (etiket dışı) → `maliyet` (moving-average-cost).
- 064-10 tutar "2500TL" → `komisyon` (tiered-rate-apply). İlk denenen "2.500,00" CSV'de sütun sayısını bozduğu için `oku`'da durdu; becerinin kendisini sınamak için "2500TL" kullanıldı.

Kalite kapısı GECTI (runs/064-kapi; yeni dosyalar git dizinine eklendikten sonra). Açık dört orta bulgu önceki sektörlerden; yeni bulgu yok.

## Açık noktalar (usta kararı)

- 064-08 "günlük işlem adedi" katalogda gün ister; date-to-period gün dönemi vermez. Ya uygulama adı "aylık" olur ya da tarih sütunu doğrudan table-group-count ile sayılır (kurulmadı).
- table-column-stats n = 1 grubunda stdev boş hücre veriyor; table-xlsx-write number_columns'a konursa zincir durur, sözleşmede uyarı yok.
- table-column-multiply'da decimals ve rounding zorunlu; "yuvarlamasız çarpım" için büyük decimals vermek gerekiyor.
- table-join'in ondalık desen satırı hangi hücrelere uygulanır, sözleşmede belirsiz; sağ tabloda yinelenen anahtar bu veride sınanmadı.
- moving-average-cost: kalan miktar da decimals'a yuvarlanarak yazılır; yalnız boşluktan oluşan giriş/çıkış etiketi geçerli sayıldı (iki rol aynı okudu).
- cross-rate: kur hücresinde sondaki satır sonunun ("1\n") geçersizliği sözleşmede açık değil (KUDÜS notu).
- FASAB SFFAS 3 atfı bellekten yapıldı, doğrulanmadı.
- Hiçbir beceri kur kotasyonu, alım-satım işlemi, yasal bildirim ya da vergi hesabı değildir; sözleşmelerde yazılı. Eşikler ve tarifeler uydurmadır.
