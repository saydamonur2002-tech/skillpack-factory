# Sektör 15: Enerji yoğun sanayi (çimento, cam)

Tarih: 2026-12-13. Dal: katalog-100-sektor. Roller: Tasarım → KUDÜS ve BABİL (birbirini görmeden) → YAHVE hakem. Usta onayı ayrıca (Sektör 1–13 onayı bu sektörü kapsamaz).

## Yeni beceriler (0.1.0, hakem PASS, `uret.py --denetle` ayni)

| Beceri | Vektör | Not |
|---|---|---|
| power-factor-correction | 40 | Qc = P·(tan φ1 − tan φ2), tan φ = kök(1 − pf²)/pf; Decimal prec 50 adımları, son adımda half_up; pf2 < pf1 geçersiz |
| heat-recovery-potential | 40 | Q = ṁ·cp·ΔT·η/100 kW; isteğe bağlı yıllık saatle E (MWh) yuvarlanmamış Q'dan; T_çıkış > T_giriş geçersiz |
| motor-replacement-payback | 40 | kWh tasarrufu = P·yük·saat·(1/η_eski − 1/η_yeni), para ve geri ödeme; tasarruf ≤ 0 ise geri ödeme boş |
| u-value-calc | 40 | Eleman başına R = Rsi + Σd/λ + Rse, U = 1/R; Rsi/Rse istekte; carry_columns ile sütun taşıma |
| boiler-efficiency-indirect | 40 | qA = (tA − tL)·(A1/(21 − O2) + B), η = 100 − qA − diğer kayıplar; katsayılar istekte, yakıt tablosu gömülü değil |
| steam-properties | 39 | Yalnız istekte verilen doyma tablosundan doğrusal aradeğerleme; IAPWS gömülü değil; tablo dışı → boş hücreler |
| linear-regression-baseline | 38 | En küçük kareler a, b, R², satır başına ŷ ve kalıntı; kesin kesir; y sabitse R² boş |

linear-regression-baseline ilk hakem koşusunda 39'dan 1 FAIL verdi. Neden testteydi: `decimals: 2.0` vektörü JCS'de `2` olarak yazılıyor ve geçerli girdiye dönüşüyor. Tasarım kararıyla KUDÜS'e gönderildi, vektör çıkarıldı. Yeniden kilit sonrası 38/38 PASS. Kod değişmedi.

## Zincirler (hepsi GEÇERLİ, completed, xlsx beklenenle ESIT)

015-01 özgül enerji, 015-02 güç faktörü, 015-03 kazan verimi, 015-04 atık ısı, 015-05 enerji izleme (ISO hafta),
015-06 klinker faktörü, 015-07 ısı kaybı, 015-08 buhar tablosu, 015-09 motor verimliliği, 015-10 enerji referans doğrusu.

Taramadan sapma: 015-07'de iki çarpma adımı (U·A, sonra ·ΔT); 015-08'de doyma tablosu için ikinci csv-table-read.

## Bozuk veri durdurma

- 015-02 güç faktörü 1.2 → `kompanzasyon`.
- 015-03 O2 = 21 → `verim`.
- 015-10 tek kayıtlı tesis (n = 1) → `regresyon`.

Kalite kapısı GECTI: 015-02, 015-07, 015-08.

## Açık noktalar

- 015-03 A1/B katsayıları, 015-08 doyma tablosu ve 015-07 Rsi/Rse örnek değerdir; gerçek değerler kullanıcıdan ya da lisanslı kaynaktan gelmeli.
- power-factor-correction 50 basamaklı ara değerde tam yarıyı kaçırabilir (P = 6, pf 0.6 → 0.8: kesin 3.5, yazılan 3). chvorinov'daki durumla aynı; belirlenimli ve sözleşmeye uygun, usta görmeli.
- 015-07: çarpma 4 basamağa yuvarlanmış U'yu kullanıyor (kesin 1246.6052…, yazılan 1246.6).
- Boş metin hücreleri (geri ödeme, R², tablo dışı buhar) table-xlsx-write'ta sayı sütunu olamıyor.
- Siegert/BImSchV kaynağı ve NIST bölüm numaraları ağsız doğrulanamadı.
