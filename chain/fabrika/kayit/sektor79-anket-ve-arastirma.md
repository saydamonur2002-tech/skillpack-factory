# Sektör 79: Anket ve araştırma

- Tarih: 2026-12-18
- Dal: katalog-100-sektor
- Roller: Tasarım (sözleşme), KUDÜS (vektör, perform görmeden), BABİL (perform, tanım görmeden), hakem, zincir yazarı (iki ayrı ajan: 01–05, 06–10), kapı.
- Paketler imzasız (usta-1 kararı).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| survey-margin-of-error | 40 | Oran ve hata payı yüzde; z istekte; isteğe bağlı sonlu evren düzeltmesi (N tek parametre); kök isqrt ile kesin yuvarlanır. Kaynak: normal yaklaşımlı hata payı (atıf bellekten, doğrulanmadı). |
| sample-size-calc | 37 | Cochran n0 = z²p(1−p)/e², isteğe bağlı evren düzeltmesi; sonuç tavan; p = 0 ya da 1 ise 1. Kaynak: Cochran (atıf bellekten, doğrulanmadı). |
| nps-calc | 40 | 9–10 / 7–8 / 0–6; NPS kesin değerden; gruplar ilk görülme sırasıyla. Kaynak: Reichheld 2003 (atıf bellekten, doğrulanmadı); "Net Promoter" ticari marka. |
| cronbach-alpha | 40 | Tek satır items, respondents, alfa; negatif alfa yazılır; boş hücre geçersiz. Kaynak: Cronbach 1951 (atıf bellekten, doğrulanmadı). |
| chi-square-test | 40 | χ², sd, en küçük beklenen frekans, karar (χ² ≥ kritik değer). Kaynak: Pearson 1900 (atıf bellekten, doğrulanmadı). |
| survey-raking | 39 | Tam verilen tur sayısı, erken durma yok; iç hassasiyet 8 basamak half_up; toplam başlangıç toplamında tutulur. Kaynak: Deming ve Stephan 1940 (atıf bellekten, doğrulanmadı). |

Katalogdan sapma: chi-square-test p değeri hesaplamıyor (aşkın sayı gerektirir); kullanıcı kritik değeri verir. Ters normal (güven düzeyinden z) da hesaplanmıyor; z istekte verilir.

## Zincirler

| Uygulama | Zincir | Sonuç |
|---|---|---|
| 079-01 Oran ve hata payı | oku → group-count → survey-margin-of-error (z 1.96, N 240) → xlsx | ESIT |
| 079-02 Örneklem büyüklüğü | oku → sample-size-calc → xlsx | ESIT |
| 079-03 Ağırlıklandırma | oku → survey-raking (2 marjin, 2 tur) → xlsx | ESIT |
| 079-04 Ki-kare | oku → chi-square-test (2×3) → xlsx | ESIT |
| 079-05 Likert ortalaması | oku → column-stats → xlsx | ESIT |
| 079-06 Cronbach alfa | oku → cronbach-alpha → xlsx | ESIT |
| 079-07 NPS | oku → nps-calc (iki grup) → xlsx | ESIT |
| 079-08 Saha kotası | oku ×2 → group-count → join → divide → threshold-flag → xlsx | ESIT |
| 079-09 Yanıt oranı | oku ×2 → group-count → join → divide → xlsx | ESIT |
| 079-10 Anket analizi | oku → group-count → column-stats → xlsx | ESIT |

Sapma ve veri notları:
- 079-08: kota tablosu ikinci girdi; ikinci okuma eklendi. Görüşmesi olmayan bölge iç birleştirmede düşüyor.
- 079-09: taramada join yoktu; davet sayısı için ikinci okuma ve join eklendi. Yanıtı olmayan grup düşüyor.
- 079-03: iki turda bölge marjini tam uymuyor (K1 3.21799939, hedef 3.2) ve 8 basamaklı toplam 7.99999999; yakınsama garanti değil.
- 079-04: en küçük beklenen frekans 1.500; beceri 5 altı için uyarı vermez, yorum kullanıcıda.
- Veriler uydurma; çıktılar bilimsel ya da resmî sonuç, karar veya tavsiye değildir.

## Bozuk veri durdurma

| Uygulama | Bozulan veri | Durduğu adım |
|---|---|---|
| 079-01 | 241 yanıt, N = 240 (n > N) | hata (survey-margin-of-error) |
| 079-02 | SN-2 hata payı 0.04 → 1.2 | hesapla (sample-size-calc) |
| 079-03 | AN-11 bölge K1 → K4 (hedefi yok) | agirlik (survey-raking) |
| 079-04 | bütün tercihler A (tek sütun) | test (chi-square-test) |
| 079-06 | KT-12 m2 hücresi x | alfa (cronbach-alpha) |
| 079-07 | KT-11 puan 11 | nps (nps-calc) |

Kapı: GECTI, orta açık 4 (taban: titration-calc ×2, benford-first-digit ×2), yeni bulgu yok.

## Açık noktalar (usta kararı)

- Kaynakların hepsi bellekten, doğrulanmadı.
- chi-square-test p değeri yok; survey-margin-of-error güven düzeyinden z türetmiyor.
- survey-margin-of-error'da N tek istek parametresi; satır başına evren yok.
- survey-raking: erken durma yok, yakınsama garanti değil; iç yuvarlama toplamı sapıtabiliyor; ara ağırlıkların 32 basamak sınırı denetlenmiyor, yalnız son değer.
- sample-size-calc ve survey-margin-of-error baştaki sıfırı (012, 01.96) kabul ediyor.
- Ara değerlerde 32 basamak sınırı (chi-square R, C, T; sample-size n0) yalnız yazılan sonuca uygulanıyor; KUDÜS ve BABİL aynı yorumu yaptı.
- table-join iç birleştirme sessiz düşürme (079-08, 079-09); table-threshold-flag yuvarlanmış hücreyle karşılaştırıyor.
