# Sektör 45: Otomotiv galeri

Tarih: 2026-12-18. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, pytest geçti, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| depreciation-schedule | 40 | SL ve DB (db_factor 1–3, istek düzeyinde, her zaman zorunlu); hesap yazılmış maliyet ve hurdayla; yıllık tutar hurdanın altına inemez; son yıl kalan farkı alır; çıkış altı sabit sütun; en çok 10.000 satır. Kaynak: IRS Pub. 946 ve FASAB SFFAS 6 (kamu malı), MACRS ve yarı yıl kuralı yok |
| sales-comparison-adjust | 40 | Emsal fiyatına toplamsal yüzde düzeltme (1–10 sütun, her biri −100 < d ≤ 100, toplam > −100); isteğe bağlı miktarla birim değer, yuvarlanmamış düzeltilmiş fiyattan. Kaynak: IRS Pub. 561 |
| vin-check-digit | 34 | 49 CFR 565.15 kontrol hanesi; hücre girdiyi hiç geçersiz yapmaz, format/check/ok işareti; model yılı 7. konuma göre (rakam 1980–2009, harf 2010–2039), U/Z/0 boş. ISO 3779 ve ticari çözücü yok; check işareti sahtelik anlamına gelmez |

Tasarım kararı: hurda sınırı yalnız DB'ye değil SL'ye de uygulandı. Gerekçe: SL'de yukarı yuvarlama kapanışı hurdanın altına düşürüp son yıl amortismanını eksi yapabiliyor (sözleşme örneği 4).

## Zincirler

045-01 stok yaşlandırma, 045-02 taşıt kredisi, 045-03 amortisman, 045-04 fiyat tahmini, 045-05 galeri stok, 045-06 VIN doğrulama,
045-07 satış analizi, 045-08 ikinci el değerleme, 045-09 konsinye komisyon, 045-10 test sürüşü dönüşümü: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

Taramadan sapma:
- 045-10: table-group-count yerine table-group-sum. Her kayıtta surus=1 ve satis=0/1 sütunu var; satıcı başına toplanıp table-column-divide ile oranlanıyor. group-count yalnız tek sayım verdiği için iki sayımı yan yana getiremiyordu.
- 045-02: yıllık orandan aylık orana çeviren adım yok; girdi doğrudan aylık dönem oranını veriyor (açıklamada yazılı).

## Bozuk veri durdurma

- 045-01 takvimde olmayan giriş tarihi 2026-11-31 → `gun` (date-diff-days).
- 045-03 ömür 0 → `amortisman` (depreciation-schedule).
- 045-08 emsal fiyatı 0 → `duzelt` (sales-comparison-adjust).

045-06 (VIN) bozuk veride durmaz, işaret koyar; tasarım böyle.

Kalite kapısı GECTI (runs/045-kapi). Açık iki orta bulgu (titration-calc telefon deseni) önceki sektörden.

## Açık noktalar (usta kararı)

- SL'ye hurda sınırı uygulanması (yukarıdaki tasarım kararı) onaya sunulur.
- vin-check-digit 7. konum kuralını araç türüne bakmadan uygular; 30 yıllık kayma mümkün (sözleşmede uyarı var). 10. konumu U/Z/0 olan VIN "ok" alabilir, yıl boş kalır.
- 045-08 miktar sütunu kullanmıyor (her emsal tek araç), birim değer yok.
- table-group-sum'da kesir basamağı kuralının sütun başına mı ortak mı olduğu zincir yazarınca belirsiz bulundu; 045-05 tam sayılarla yazıldı.
- Kimlikte U+000B/U+000C boşluk sayılmaz (sözleşme dört karakter sayıyor); iki rol de harfiyen okudu.
- Bütün araç, VIN, kredi, fiyat ve oran verileri uydurmadır; marka ve kişi adı yoktur.
