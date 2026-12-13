# Sektör 14: Kalite kontrol (SPC)

Tarih: 2026-12-13. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz).

## Yeni beceriler (0.1.0, ilk hakem koşusunda PASS, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| spc-xbar-r-limits | 40 | n = 2..10 ölçüm sütunu, k ≥ 2 alt grup; x̄, R, X̄ ve R kartı limitleri; A2/D3/D4 tablosu gömülü (3 ondalık, kesin sayı); xbar_out/r_out 0/1 kesin karşılaştırmadan, limite eşit içeride |
| spc-p-chart-limits | 39 | p, p̄, satır başına UCL/LCL; kök Decimal prec 50, son adımda half_up; UCL 1'e, LCL 0'a kırpılır |
| dpmo-calc | 40 | DPU (4), DPO (8), DPMO (2 kesir basamağı) kesin kesirden; sigma düzeyi yok |
| date-to-period | 40 | month/quarter/year/iso_week etiketi; ISO hafta algoritması sözleşmede adım adım |
| uncertainty-budget | 40 | GUM: u_i = abs(c)·a/bölen, u_c = kök(Σu_i²), U = k·u_c; özet çıkış ya da per_component bütçe çıkışı (katkı = varyans payı) |
| normality-test | 40 | Anderson-Darling A², A*², D'Agostino-Stephens parçalı p; Φ için erf serisi / erfc sürekli kesir (prec 50); 8 ≤ n ≤ 5000; isteğe bağlı alpha ile normal yes/no |

## Zincirler (hepsi GEÇERLİ, completed, xlsx beklenenle ESIT)

014-01 X̄-R, 014-02 p kartı, 014-03 Pareto, 014-04 Cpk, 014-05 DPMO, 014-06 belirsizlik özeti, 014-07 hata türü Pareto,
014-08 şikâyet trendi, 014-09 belirsizlik bütçesi, 014-10 normallik testi.

Taramadan sapma yok. 014-01'de yalnız X̄ kartı işaretlenir (xbar_out, upper 0); R kartı için ikinci işaret adımı gerekir. 014-07'de birikimli yüzde için payda veriye bağlı sabit (toplam/100).

## Bozuk veri durdurma

- 014-01 ölçüm hücresi "abc" → `limit`.
- 014-02 hatalı > muayene → `limit`.
- 014-10 7 ölçüm (n < 8) → `normallik`.

Kalite kapısı GECTI: 014-01, 014-06, 014-10.

## Açık noktalar

- A2/D3/D4 tablosu kaynakta hane hane doğrulanamadı; sayısal integral D4(3) için 2.5746, D4(5) için 2.1145 veriyor, sözleşme basılı 2.574 ve 2.114'ü bağlayıcı aldı.
- normality-test p formülü katsayıları ve A*² düzeltmesi D'Agostino-Stephens 1986'dan bellekten yazıldı, doğrulanmadı; A*² ≥ 10 için p = 0 kesimi sözleşme kararı.
- dpmo-calc için kamu malı kaynak doğrulanamadı (genel tanım).
- 014-04: H3'ün kesin Cpk değeri 1.32998…, 1.3300 yazılır ve 1.33 eşiğinde "ok" işaretlenir; eşik yuvarlanmış değere bakar.
- Pareto yüzdesi için toplamı satırlara taşıyan beceri yok (014-07 sabit payda).
- table-group-count boş dönemleri (0 sayı) yazmaz; trendde boş ay görünmez.
- decimals `2.0` şema/sözleşme farkı burada da var (vektörle sınanamıyor).
