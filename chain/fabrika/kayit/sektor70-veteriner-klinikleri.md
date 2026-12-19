# Sektör 70: Veteriner klinikleri

Tarih: 2026-12-18. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| pet-rer-calc | 40 (pytest 40 passed) | RER = 70 × kilo^0.75 ve günlük enerji = RER × satırdaki yaşam evresi katsayısı; iki yeni sütun en sona. Kayan nokta ve Decimal kuvvet işlemi yok: sonuç tam sayı dördüncü kök ve kesin yarı karşılaştırmasıyla (2k+1)^4 ≤ 16X ise yukarı) `decimals` (JSON tam sayı 0–8) basamağa half_up yuvarlanır. Günlük enerji yuvarlanmış RER'den değil, kesin değerden yuvarlanır. Sınırlar 0 < kilo ≤ 1000, 0 < katsayı ≤ 10; türe göre ayrım yok, katsayı tablosu beceride yok. Doğrusal 30 × kilo + 70 formülü kapsam dışı. Kaynak: veteriner beslenmesinde yaygın RER tanımı (Kleiber metabolik ağırlık yaklaşımı); atıf bellekten, doğrulanmadı |

Katalogda bu sektöre yazılı fluid-therapy-rate ve microchip-iso11784 hiçbir uygulamada kullanılmadığı için üretilmedi.

## Zincirler

070-01 aşı hatırlatma takvimi, 070-02 kiloya göre doz, 070-03 randevu çakışması, 070-04 evcil hayvan kalori hesabı, 070-05 tedavi faturası, 070-06 barınak bölme doluluğu, 070-07 ilaç dozu, 070-08 randevuya gelmeme oranı, 070-09 stok takibi, 070-10 kilo takibi: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

Taramadan sapma: 070-05 ve 070-10'da iki girdi için ikinci csv-table-read eklendi. 070-05'te ücret tablosunda eşi olmayan kalem (P-047) join'de düşer, o hayvanın toplamı eksik kalır. 070-08'de toplam ve gelmeyen sayımı için filtre, ikinci table-group-count ve table-join eklendi; gelmemesi olmayan hekim (VH-02) join'de düşer, sonuçta 0 olarak da görünmez. 070-10'da ikinci ölçümü olmayan hayvan düşer; table-threshold-flag yuvarlanmış oranı karşılaştırır (kesin -0.1004 "-0.100" eşiğe eşit, ok). 070-01'de table-sort-rows'ta tarih türü yok, YYYY-MM-DD metin sırası kullanıldı.

## Bozuk veri durdurma

Yeni beceri yalnız 070-04'te kullanıldığı için üç bozuk veri denemesi bu zincirde yapıldı:
- kilo "0" (sınır dışı) → `kalori` (pet-rer-calc).
- katsayı "10.1" (en çok 10) → `kalori` (pet-rer-calc).
- kilo "10kg" (ondalık değil) → `kalori` (pet-rer-calc).

Kalite kapısı GECTI (runs/070-kapi; yeni dosyalar git dizinine eklendikten sonra). Açık dört orta bulgu önceki sektörlerden; yeni bulgu yok.

## Açık noktalar (usta kararı)

- Kullanılmayan katalog becerileri (fluid-therapy-rate, microchip-iso11784): katalogda kalsın mı, bir uygulamaya bağlansın mı.
- pet-rer-calc sözleşmesi boşluk karakterlerini dört karakterle sınırlıyor (U+0020, U+0009, U+000A, U+000D); yalnız U+00A0'dan oluşan ad geçerli. Öteki beceriler `isspace()` kullanıyor; tutarsız.
- İç birleştirmede sessiz düşme 070-05, 070-08 ve 070-10'da da sürüyor.
- RER kaynak atfı bellekten; yayınla karşılaştırılmadı.
- Hiçbir çıktı veteriner tanısı, tedavi, doz önerisi ya da diyet reçetesi değildir; doz, aşı aralığı, katsayı ve ücretler uydurma örnektir.
