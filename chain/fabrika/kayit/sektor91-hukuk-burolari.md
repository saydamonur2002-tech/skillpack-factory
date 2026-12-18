# Sektör 91: Hukuk büroları

- Tarih: 2026-12-18
- Dal: katalog-100-sektor
- Roller: Tasarım (sözleşme), KUDÜS (vektör, perform görmeden), BABİL (perform, tanım görmeden), hakem, zincir yazarı (iki ayrı ajan: 01–05, 06–10), kapı.
- Paketler imzasız (usta-1 kararı).

## Yeni beceriler (0.1.0, hakem PASS ilk koşuda, üretim 0, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| legal-deadline-calc | 40 | İstek alanları table, start_column, amount_column, unit_column, holidays, judicial_recess, deadline_column, extension_column (yedisi zorunlu). Birim satırda: gun, hafta, ay, yil (birebir). Miktar baştaki sıfırsız pozitif tamsayı. Gün süresinde başlangıç günü sayılmaz; ay ve yılda karşılık gelen gün, yoksa ayın son günü (bir kerede, ay ay ilerlenmez). Sıra: ham son gün → adli tatil (judicial_recess true ve 20 Temmuz–31 Ağustos içinde biterse 7 Eylül) → cumartesi, pazar ve holidays listesine düşerse izleyen iş günü; tek geçiş. Resmî tatil takvimi gömülü değil, istekte verilir; yinelenen tatil tarihi geçersiz; arife yok. Tek bozuk hücre ya da 9999-12-31'i aşan gün bütün girdiyi geçersiz yapar. Çıktı son gün ve uzatma gün sayısı. Kaynak: 6100 sayılı HMK m. 92–93, 102–104 (atıf bellekten, doğrulanmadı). |

## Zincirler

| Uygulama | Zincir | Sonuç |
|---|---|---|
| 091-01 Gecikme faizi | oku → date-diff-days → late-interest-simple (0.18, 365 gün, 2 basamak) → xlsx | ESIT |
| 091-02 Süre hesabı | oku → legal-deadline-calc (adli tatil açık, 10 uydurma tatil) → xlsx | ESIT |
| 091-03 Faiz hesaplayıcı | oku → late-interest-simple (0.30, 360 gün) → xlsx | ESIT |
| 091-04 Kıdem tazminatı | oku → severance-pay (uydurma tavan istekte) → xlsx | ESIT |
| 091-05 Avukatlık ücreti | oku → tiered-rate-apply (4 dilim, artan oranlı) → xlsx | ESIT |
| 091-06 Duruşma takvimi | oku → schedule-conflict-check [avukat] → xlsx | ESIT |
| 091-07 Saatlik faturalama | oku ×2 → join [avukat] → multiply (2 basamak) → group-sum [dosya] → xlsx | ESIT |
| 091-08 Büro tahsilat | oku → group-sum [muvekkil] → filter (bekleyen gt 25000) → xlsx | ESIT |
| 091-09 Harç tahmini | oku → multiply (4 basamak) → round (2 basamak, half_up) → xlsx | ESIT |
| 091-10 Dava takip | oku → date-diff-days (sabit bugün) → filter (gun gt 90) → xlsx | ESIT |

Sapma ve veri notları:
- 091-01: late-interest-simple tarih değil hazır gün sütunu alıyor; date-diff-days bu yüzden gerekli (vade günü sayılmıyor).
- 091-03: oran satırda değil çağrı başına tek sabit; "farklı oranlar" tek planda kurulamıyor, tek oran kullanıldı (ayrı koşu gerekir). Sıfır oran satırla verilemedi.
- 091-04: hizmet günü CSV'de hazır (sözleşme örneği araya date-diff-days koyuyor, katalog koymuyor). Yıl kesri doğrudan gün/365; bir yıldan az hizmette hak false ve tutarlar 0.00.
- 091-06: beceri tarih ve saati tek sütunda ("YYYY-MM-DD HH:MM") istiyor; birleştirme becerisi yok, veri baştan tek sütun yazıldı. Uç uca değen duruşmalar çakışma sayılmıyor.
- 091-07: ücret tablosunda olmayan avukat iç birleşimde düşüyor (o saat faturaya girmiyor).
- 091-08: eşiğe tam eşit bekleyen (25000.00) gt süzmede düşüyor.
- 091-09: iki yuvarlama etkileşiyor: kesin 820.36496 doğrudan 820.36 olurdu, multiply'ın 4 basamağı 820.3650 yaptığı için zincir 820.37 veriyor.
- Veriler uydurma; oran, tavan, damga oranı, harç oranı, ücret dilimleri ve tatil listesi gerçek ya da resmî değer değil. Çıktılar hukuki görüş, avukatlık hizmeti, resmî süre, faiz ya da harç hesabı değildir; sonucu yetkili kişi denetlemelidir.

## Bozuk veri durdurma

| Uygulama | Bozulan hücre | Durduğu adım |
|---|---|---|
| 091-02 | DS-41 birim gun → gün | sure (legal-deadline-calc) |
| 091-02 | DS-42 tebliğ 2026-03-07 → 2026-02-30 | sure (legal-deadline-calc) |

Kapı: GECTI, orta açık 4 (taban: titration-calc ×2, benford-first-digit ×2), yeni bulgu yok.

## Açık noktalar (usta kararı)

- legal-deadline-calc kaynakları bellekten, doğrulanmadı; tebliğ tarihinin belirlenmesi, saat, sürenin durması ve öteki usul kanunları kapsam dışı; tatil listesinin yılı kapsayıp kapsamadığı denetlenmiyor. Tek geçiş kuralı (kaydırmadan sonra adli tatil yeniden uygulanmıyor) usta onayı ister.
- late-interest-simple: oran çağrı başına tek; satır başına oran yok.
- Join sessiz düşürme 091-07'de faturadan saat düşürüyor; dış birleşim yok.
- İki adımlı yuvarlama (091-09) kesin sonuçtan farklı sonuç verebiliyor.
- Vektör yazarı notu: skillchain/redact.py "card" deseni 16 haneli her sayıyı yakalıyor; kapı bunu işaretlemiyor (iki desen kümesi farklı).
- group-sum kesir basamağı kuralının sütun başına mı grup geneli mi olduğu yine belirsiz.
