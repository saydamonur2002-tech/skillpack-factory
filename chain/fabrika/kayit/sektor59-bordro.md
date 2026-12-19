# Sektör 59: Bordro

Tarih: 2026-12-18. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| payroll-gross-to-net | 40 (pytest 40 passed) | Brütten nete: tavanlı oran kesintileri (oran × min(brüt, tavan)), önceki kümülatif matrahla dilimli artan oranlı vergi, damga; her kalem ayrı yuvarlanır, net yuvarlanmış kalemlerden. Net eksi olabilir. Ülke tarifesi gömülü değil, oranlar ve dilimler istekte. Kaynak: genel bordro aritmetiği; IRS Publication 15 ve 15-T (kamu malı) |
| payroll-net-to-gross | 40 (pytest 40 passed) | Hedef netten brüte: payroll-gross-to-net ile aynı hesap üzerinde ikiye bölme; üst sınır hi = ⌈(H + (n+2)·a)/(D·a)⌉. Sonuç bağlayıcı ama her zaman en küçük brüt değil; hesaplanan net hedefi aşabilir. Kaynak: gross-up tanımı; IRS Publication 15-A (kamu malı, alıntı bellekten, doğrulanmadı) |
| severance-pay | 40 (pytest 40 passed) | Hizmet süresi (giriş–çıkış gün), en az gün koşulu, esas = min(ücret, tavan), her tam yıl için bir esas, yıl kesri gün oranıyla; brüt kesin esastan. Kaynak: ILO 158 sayılı Sözleşme md. 12; 5 U.S.C. §5595 (kamu malı) |

## Zincirler

059-01 brütten nete bordro, 059-02 netten brüte, 059-03 kıdem tazminatı, 059-04 izin hakkı bantları, 059-05 haftalık fazla mesai,
059-06 kıdem bandı, 059-07 devamsızlık eşikleri, 059-08 aylık bordro dökümü, 059-09 vardiya fazla mesai, 059-10 bordro özeti: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

Taramadan sapma: overtime-hours haftalık çalıştığı için 059-05 csv-table-read → table-group-sum (çalışan, hafta) → overtime-hours (haftalık sınır 45) → table-column-multiply → table-group-sum (çalışan) → xlsx; table-group-sum iki kez. 059-09 günlük değil (sicil, hafta) gruplu, haftalık sınır 42. 059-10'un adında PDF var ama zincir xlsx üretir; PDF kapsam dışı. Eşikler: 059-04 180/540/1080, 059-06 365/1800/5400, 059-07 alt 20 üst 30.

## Bozuk veri durdurma

- 059-02 hedef net "22877.12 TL" → `brut` (payroll-net-to-gross).
- 059-03 son brüt "52000.00TL" → `tazminat` (severance-pay).
- 059-08 brüt "25000.005" (kesir basamağı fazla) → `bordro` (payroll-gross-to-net).

Kalite kapısı GECTI (runs/059-kapi), yeni dosyalar git dizinine eklendikten sonra koşuldu. Açık dört orta bulgu: ikisi önceki titration-calc telefon deseni, ikisi Sektör 58'de gönderilen benford-first-digit/sozlesme.md içindeki sayı örneklerinde telefon deseni (aşağıda).

## Açık noktalar (usta kararı)

- Süreç açığı: kapi.py yalnızca git dizinindeki dosyaları tarıyor (`git ls-files`); önceki sektörlerde kapı `git add`'den önce koşulduğu için o sektörün yeni dosyaları kendi kapısında taranmadı. Sektör 59'dan itibaren kapı eklemeden sonra koşuluyor. Bu yoldan görünen iki yeni orta bulgu benford-first-digit/sozlesme.md'deki sayı tablolarında (büyük olasılıkla yanlış pozitif); istisna eklenmedi, karar ustanın.
- payroll-net-to-gross ikiye bölme sonucunu veriyor; yerel çukurlar yüzünden her zaman en küçük brüt değil (sözleşme örneği 2: en küçük 66, sonuç 69). Hesaplanan net hedefi aşabilir.
- payroll-gross-to-net net eksi çıkabiliyor (kesintiler brütü aşarsa); hata vermiyor.
- Aylar arası önceki kümülatif matrahın tutarlılığı denetlenmiyor (her satır bağımsız).
- İstek alanlarında `-0` sessizce kabul ediliyor.
- table-group-sum kesir basamağı gruba göre değişiyor (059-05'te "45" ve "69.0").
- table-group-count sözleşmesinde ondalık deseni satırı yanlış yerde (önceki sektörden).
- IRS Publication 15-A alıntısı bellekten, ağsız doğrulanmadı.
- Bütün bordro, oran, dilim, tavan ve çalışan verileri uydurmadır, mevzuattan alınmadı; hiçbir çıktı hukuki, vergi ya da SGK görüşü değildir.
