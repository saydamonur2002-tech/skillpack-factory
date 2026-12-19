# Sektör 63: Portföy yönetimi

Tarih: 2026-12-18. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz). Paketler imzasız (usta kararı, 2026-12-15).

## Yeni beceriler (0.1.0, hakem PASS, üretim 0, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| portfolio-return-twr | 40 (pytest 40 passed) | Alt dönem getirisi r = (son − (baş + akış)) / (baş + akış), payda ≤ 0 geçersiz; kümülatif Π(1 + r) − 1 kesin r'lerden (yuvarlanmış r'lerden değil). E = 0 (tam kayıp) geçerli. Dietz, yıllıklandırma ve ücret kapsam dışı. Kaynak: genel yatırım matematiğinin zaman ağırlıklı getiri tanımı |
| xirr-calc | 40 (pytest 40 passed) | Düzensiz aralıklı iç verim oranı; t = gün / 365. Kesirli üs kesin hesaplanamadığı için yerel Decimal bağlamı (prec 60, ln/exp); ızgaranın yarım noktalarında işaret testi ve ikiye bölme, sonuç half_up. Aralık uçlarında işaret değişimi zorunlu; birden çok kökte ikiye bölmenin bulduğu yazılır. Yarım noktaya çok yakın kökte teorik risk sözleşmede yazılı. Çıkış tek satır (akış sayısı, ilk tarih, son tarih, oran). Kaynak: NIST Handbook 135, OMB Circular A-94 (kamu malı; doğrulanmadı) |
| sharpe-ratio | 40 (pytest 40 passed) | Aritmetik ortalama, örneklem sd (n − 1), yıllık oynaklık = sd·√p, Sharpe = (ortalama − rf)·√p / sd; karekökler isqrt ile kesin yuvarlanır. En az 2 satır, sd = 0 geçersiz. Çıkış tek satır. Sortino ve geometrik ortalama kapsam dışı. Kaynak: Sharpe oranının genel tanımı |
| rebalance-trades | 40 (pytest 40 passed) | Toplam = Σ mevcut + katkı; hedef = ağırlık × toplam; işlem = hedef − mevcut; yön (al/sat/tut) yuvarlanmış işlemden. Ağırlık toplamı tam 1 olmalı. Her değer ayrı yuvarlanır; yuvarlanmış işlemler toplamı katkıdan birkaç birim sapabilir. Emir vermez; komisyon, vergi, lot kapsam dışı. Kaynak: genel portföy aritmetiği |
| bond-ytm | 40 (pytest 40 passed) | Kupon tarihinde değerleme; P(y) = Σ kupon/(1+y/f)^k + F/(1+y/f)^n, frequency 1/2/4/12 istek düzeyinde. Kök tektir; ızgara yarım noktalarında kesin tam sayı işaret testi ve ikiye bölme; aralıkta kök yoksa geçersiz. Birikmiş faiz, kirli fiyat, gün sayım kuralı kapsam dışı. Kaynak: genel tahvil matematiği; 31 CFR Part 356 Ek B (kamu malı; doğrulanmadı) |
| bond-duration | 40 (pytest 40 passed) | Fiyat, Macaulay süresi (yıl) ve düzeltilmiş süre (kesin Macaulay / (1 + y/f)); hepsi kesin rasyonel, ortak payda ile tam sayı toplamı. Konveksite, etkin süre ve opsiyonlu tahvil kapsam dışı. Kaynak: genel tahvil matematiği; Fed el kitabı (doğrulanmadı) |
| historical-var | 40 (pytest 40 passed) | Ampirik, enterpolasyonsuz: k = ⌈n(1 − c)⌉ kesin kesirle; VaR = −r_(k), CVaR = en küçük k getirinin ortalamasının eksisi; tutarlar kesin getiriden. Çıkış güven düzeyi başına bir satır. Parametrik, Monte Carlo ve √t ölçekleme kapsam dışı. Kaynak: 12 CFR Part 3 Subpart F (kamu malı; doğrulanmadı) |
| max-drawdown | 40 (pytest 40 passed) | Koşan tepe (yalnız kesin büyük değerde yenilenir, tepe hücresi kaynak metnin kopyası) ve düşüş = (değer − tepe) / tepe; en büyük düşüş düşüş sütununun en küçüğü (ayrı özet yok). Toparlanma süresi kapsam dışı. Kaynak: 17 CFR 4.10(k) (kamu malı; doğrulanmadı) |

xirr-calc ilk kilitte PASS'tı; zincir aşamasında girdi şemasındaki satır sayısı sınırı (minItems 2, maxItems 1000) csv-table-read → xirr-calc bağlantısını TYPE_MISMATCH ile reddettirdi. KUDÜS'e geri gönderildi: sınır şemadan kaldırıldı (kural sözleşmede ve becerinin ValueError'unda kaldı), vektörler değişmedi; yeniden kilitlendi, hakem PASS 40/40, denetim ayni.

## Zincirler

063-01 TWR, 063-02 XIRR, 063-03 oynaklık ve Sharpe, 063-04 varlık dağılımı, 063-05 yeniden dengeleme,
063-06 tahvil VKG, 063-07 tahvil süresi, 063-08 tarihsel VaR, 063-09 en büyük düşüş, 063-10 ölçüte göre fazla getiri: GEÇERLİ, completed, xlsx beklenenle ESIT (10/10).

Taramadan sapma: 063-10'da iki girdi için iki csv-table-read; table-join eşi olmayan dönemleri iki taraftan da düşürür (portföyde 2025-Q2, ölçütte 2026-Q1), sonuç 7 satır. 063-04'te portföy toplamı veride hazır sütun olarak gelir ve group-sum'da ikinci anahtar olarak taşınır (yoksa düşer); zincir bu toplamın değerler toplamına eşit olduğunu denetlemez. 063-02 ilk kurulumda csv-table-read'siz (JSON girdi) yazılmıştı; xirr-calc düzeltmesinden sonra taramadaki gibi CSV ile yeniden kuruldu.

## Bozuk veri durdurma

- 063-02 tarih "2025-02-30" → `xirr` (xirr-calc).
- 063-05 değer "9123.40TL" → `dengele` (rebalance-trades).
- 063-08 getiri "%0.42" → `var` (historical-var).

Kalite kapısı GECTI (runs/063-kapi; yeni dosyalar git dizinine eklendikten sonra). Açık dört orta bulgu önceki sektörlerden (titration-calc ve benford-first-digit telefon deseni); yeni bulgu yok.

## Açık noktalar (usta kararı)

- xirr-calc 2–1000 satır kuralı artık yalnız sözleşmede: satırsız CSV bağlantı doğrulamasından geçer, çalışmada INVALID_INPUT verir. Hakem şemanın zincirlenebilirliğini denetlemiyor; bu açık zincir aşamasında yakalandı.
- xirr-calc yazılan sonuç −1 olabilir (alt sınır > −1 olsa da yuvarlama sonucu); sözleşme yalnız |sonuç| ≤ 100 diyor.
- max-drawdown: yuvarlanmış düşüş "-1.00000000" yazılabilir (kesin değer > −1); sözleşmede "beş alan" yazıp altı alan saymak gibi küçük bir metin çelişkisi var.
- rebalance-trades: T için 32 basamak sınırı yok (yalnız yazılan değerler); KUDÜS ve BABİL aynı okudu.
- portfolio-return-twr: B + A ara değeri 33 basamak olabilir, sınır yalnız yazılan r ve c için; iki rol aynı okudu.
- 063-08: n = 20 ile 0.95 ve 0.99'da k = 1, VaR = CVaR; CVaR > VaR durumu bu veride görünmez.
- table-xlsx-write sayı hücresine metnin nasıl yazıldığını ("104.00" / 104) tanımlamıyor; table-join'in ondalık desen satırı belirsiz.
- Kaynaklar (NIST HB 135, OMB A-94, 31 CFR 356, 12 CFR 3, 17 CFR 4.10(k)) doğrulanmadı.
- Hiçbir beceri yatırım tavsiyesi, emir ya da SPK lisanslı danışmanlık değildir; sözleşmelerde yazılı.
