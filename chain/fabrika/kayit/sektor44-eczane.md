# Sektör 44: Eczane

Tarih: 2026-12-17. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, pytest 40 passed, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| weight-based-dose | 40 | Hesap makinesi, tıbbi öneri değil; ilaç verisi ve varsayılan doz yok. Tek doz = kg × mg/kg, günlük doz = yuvarlanmamış tek doz × günlük sayı (1–24); kesin tek doz üst sınırı aşarsa "over" (eşitlik ok), doz kırpılmaz; kilo 0 < w ≤ 500 |
| gs1-element-string-parse | 40 | Yalnız AI 01 (14 rakam, mod-10 kontrol), 17 (YYAAGG, GG=00 ayın son günü), 10 ve 21 (1–20 karakter, 82 karakter kümesi); ayırıcı ve yüzyıl istekte (saate bağlı kayan pencere yok); baştaki ]d2 atılır; bilinmeyen/yinelenen tanımlayıcı ya da bozuk alan bütün girdiyi geçersiz yapar |

Tasarım kararı: notta ayırıcı için "GS1 kümesinden karakter içeremez" yazıyordu, ama aynı notun "<GS>" örneği kümedeki karakterleri istiyor. Kural "ayırıcı ASCII rakam içeremez; değişken alan ayırıcının ilk geçtiği yerde biter" olarak bağlandı.

Katalogdaki bonus-unit-cost bu sektörün uygulamalarında kullanılmıyor; üretilmedi.

## Zincirler

044-01 miad takibi, 044-02 eczane satışı, 044-03 ilaç stoku, 044-04 kiloya göre doz, 044-05 karekod ayrıştırma, 044-06 depo iskontosu,
044-07 satış analizi, 044-08 nöbet çizelgesi, 044-09 reçete sayısı, 044-10 etkileşim eşleştirme: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

Taramadan sapma: yok. 044-03'te giriş ve çıkış ayrı sütunlarda verildi.

## Bozuk veri durdurma

- 044-04 kilo 0 → `doz` (weight-based-dose).
- 044-05 yanlış GTIN kontrol hanesi → `ayristir` (gs1-element-string-parse).
- 044-08 takvimde olmayan tarih 2027-02-30 → `bitis` (date-add-days).

Kalite kapısı GECTI (runs/044-kapi). Açık iki orta bulgu (titration-calc telefon deseni) önceki sektörden. 044-05'teki uydurma 14 haneli GTIN'ler yeni bulgu doğurmadı.

## Açık noktalar (usta kararı)

- 044-10 etkileşim zinciri yalnız hastanın ürününü listede arıyor; eş ürünün de hastada olup olmadığını denetlemiyor (sütun yeniden adlandırma becerisi yok). Klinik karar için kullanılamaz; açıklamada yazılı.
- 044-06 "marj" etkin iskonto yüzdesi olarak gösterildi; fiyat cinsinden marj için ayrı çıkarma adımı yok.
- 044-09 boş ay (reçetesiz ay) satır olarak çıkmıyor; sayım yalnız var olan anahtarları gösterir.
- Hücre sonundaki satır sonu ("20\n") sözleşmede açıkça anılmıyor; iki rol de tam eşleşme okudu (geçersiz).
- Bütün ürün, hasta, GTIN, doz, fiyat ve etkileşim verileri uydurmadır; ilaç adı yoktur.
