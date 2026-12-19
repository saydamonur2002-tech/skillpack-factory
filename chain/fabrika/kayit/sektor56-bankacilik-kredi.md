# Sektör 56: Bankacılık (kredi)

Tarih: 2026-12-18. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceriler (0.1.0, üretim 0, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| apr-calc | 40 (pytest 40 passed) | Eşit taksitli kredide peşin masraftan sonra net tutardan iç verim ile dönem oranı (ikiye bölme, kesin Fraction), yıllık nominal (dönem oranı × yıldaki dönem) ve efektif oran. İlk hakemde FAIL 1: KUDÜS'ün exact-names vektöründe beklenen, net tutar yerine anaparadan hesaplanmıştı (0.1000/1.2000/2.1384). Düzeltme KUDÜS'e gönderildi, beklenen 0.1371/1.6448/3.6714 oldu; yeniden kilitlemede PASS 40. Kaynak: anüite bugünkü değer denklemi ve iç verim tanımı; nominal oran biçimi 12 CFR Part 1026 Ek J'deki aktüeryal yöntem tanımına dayanır (kamu malı); metin alınmadı |
| day-count-accrual | 40 (pytest 40 passed) | ACT/360, ACT/365F, 30E/360 gün sayımı ve basit faiz tahakkuku; yıl kesri 10 kesirli. Kaynak: kamuya açık gün sayım kuralı tanımları; ISDA ve ICMA metinleri alınmadı |
| iban-validate | 38 (pytest 38 passed) | Biçim, ülke uzunluğu (tablo istekte) ve mod 97 denetimi; gerekçe format → country → length → checksum. Ülke uzunluk tablosu kodda yok. Kaynak: IBAN'ın kamuya açık genel yapısı; ISO 13616 ve ISO/IEC 7064 metinleri alınmadı |
| loan-prepayment | 40 (pytest 40 passed) | Erken kapama = kalan anapara + işlemiş faiz + komisyon (kalan anapara × oran). Kısmi erken ödeme seçeneği Tasarım notunda kapsam dışı bırakıldı. Kaynak: kamuya açık erken kapama tanımı; CFPB tüketici açıklamaları (kamu malı); metin alınmadı |

## Zincirler

056-01 kredi ödeme planı, 056-02 erken kapama tutarı, 056-03 yıllık maliyet oranı, 056-04 borç/gelir oranı, 056-05 temerrüt taban çizgisi,
056-06 skor kartı puanı, 056-07 kredi skorlama, 056-08 faiz tahakkuku, 056-09 IBAN doğrulama, 056-10 kredi kartı asgari ödeme: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

Taramadan sapma: 056-06 ve 056-07'de iki girdi için iki csv-table-read adımı. 056-08'de yil_kesri 10 kesirli olduğu için xlsx'te metin hücresi (table-xlsx-write sayı deseni en çok 8 kesir). 056-10'da tiered-rate-apply oran seçmediği için kademe tablosu dar dilimlerle kuruldu (0–0.00000001 dilimi 0.15, 30000 ve 80000 sınırlarında 0.10 ekleyen dar dilimler); sonuç limit ≤ 30000 → 0.15, ≤ 80000 → 0.25, üstü → 0.35, limit 0 → 0.00.

## Bozuk veri durdurma

- 056-03 masraf "750TL" → `oran` (apr-calc).
- 056-08 takvimde olmayan tarih 2026-02-30 → `tahakkuk` (day-count-accrual).
- 056-10 limit "30.000.00" → `oran` (tiered-rate-apply).

Kalite kapısı GECTI (runs/056-kapi). Açık iki orta bulgu (titration-calc telefon deseni) önceki sektörden.

## Açık noktalar (usta kararı)

- apr-calc hatası hakemde yakalandı ve rol yoluyla düzeltildi; bu, beklenen değerlerin elle hesabında KUDÜS'ün de yanılabildiğini gösteriyor (hakem işini yaptı).
- apr-calc'ta 600 taksitli bir satır yaklaşık 20 ms sürüyor (BABİL ölçümü); 64 KB'lık büyük bir girdide toplam 40–50 saniyeyi bulabilir, zaman aşımı riski.
- Sözleşmelerdeki AMB (ACT/360) ve CFPB atıfları Tasarım'ın hafızasından; çevrimdışı doğrulanmadı.
- 30E/360'ta Şubat düzeltmesi yok (28 Şubat → 31 Mart 32 gün sayılıyor); 30/360 US ya da ISDA kuralı kapsam dışı.
- iban-validate kontrol hanelerini aralık olarak (02–98) denetlemiyor; örneklerde yalnız uydurma ülke kodları (QZ, ZY, XQ) var, çünkü TR IBAN deseni kapı tarafından gizli bilgi sayılıyor.
- Yalnız boşluktan oluşan kimlikler ve "-0" oran kabul ediliyor (sözleşmelerde sessiz).
- table-join iç birleştirme: 056-06'da BŞ-4'ün puan tablosunda olmayan yanıtı düşüyor ve toplam 75 kalıyor (051-04, 052-06, 053-08, 054 ile aynı konu). Bütün yanıtları eşleşmeyen bir başvuru tablodan tümüyle kaybolur.
- day-count-accrual yıl kesrini 10 kesir yazıyor, table-xlsx-write sayı deseni 8 kesirle sınırlı; iki sözleşme zincirde uyumsuz.
- tiered-rate-apply'da kademe başına oran seçme kipi yok; 056-10'daki dar dilim kurgusu bunun yerine geçiyor.
- table-group-sum'da kesir basamağı kuralı sütun başına mı grup başına mı, sözleşme açık değil (056-04 bütün değerleri 2 kesirle yazarak buna dayanmıyor).
- Bütün kredi, başvuru, puan, oran, eşik ve tutar verileri uydurmadır, BDDK ya da TCMB'den alınmadı; hiçbir çıktı kredi kararı, kredi notu, yatırım ya da hukuki görüş değildir.
