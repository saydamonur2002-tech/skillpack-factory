from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "historical-var"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute historical (empirical, no interpolation) value at risk and expected shortfall from a return "
            "column for one to five confidence levels, as returns and amounts, in a new shared table.")
GOVDE = (
    "Bir getiri serisinden, istenen her güven düzeyi için tarihsel (ampirik, enterpolasyonsuz) yöntemle riske "
    "maruz değeri (VaR) ve beklenen kaybı (CVaR) getiri ve tutar olarak hesaplar; güven düzeyi başına bir "
    "satırlık yeni tablo döndürür. Kaynak: 12 CFR Part 3 Subpart F'deki VaR kavramı; eşik ampirik dağılımın alt "
    "yüzdeliğidir (sıra istatistiği, enterpolasyonsuz). Bu beceri yatırım tavsiyesi, alım-satım emri, yatırım "
    "danışmanlığı ya da yasal sermaye yeterliliği hesabı değildir; yalnız verilen seriyle aritmetik yapar.\n\n"
    "Girdi: `table`, `return_column`, `confidence_levels`, `portfolio_value`, `confidence_column`, "
    "`var_return_column`, `var_amount_column`, `cvar_return_column`, `cvar_amount_column`, "
    "`observations_column`, `decimals`; on bir alanın hepsi zorunludur, başka alan yoktur.\n\n"
    "- Bir satır bir dönem getirisidir, kesir olarak (`0.012` = %1,2). Satır sırası sonucu değiştirmez. Kayıp "
    "artı sayı olarak yazılır.\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; binlik ayraç, boşluk, `+`, üs yok; "
    "`-0` sıfırdır); getiri hücreleri, `confidence_levels` öğeleri ve `portfolio_value` buna uyar. Getiri eksi, "
    "sıfır ya da artı olabilir; −1'den küçük getiri de hesaba girer; aynı değer birden çok kez geçebilir.\n"
    "- `return_column` tabloda vardır (birebir dizgi, harf duyarlı; `\" \"` geçerli bir addır). Tablo en az 1 "
    "satırdır. Adı geçmeyen sütunlar denetlenmez ve çıkışa aktarılmaz.\n"
    "- `confidence_levels`: 1–5 öğe, her biri 1/2 ≤ c ≤ 0.9999 (iki uç dahil), sayısal değerce birbirinden farklı "
    "(`0.95` ile `0.950` aynıdır). `portfolio_value` > 0. `decimals` JSON tam sayısı, 0–8.\n"
    "- Altı yeni sütun adı boş olmayan ve birbirinden farklı metinlerdir; girdi tablosunda bulunmaları sorun "
    "değildir.\n\n"
    "Hesap (kesin kesirle): n gözlem, getiriler küçükten büyüğe r_(1) ≤ … ≤ r_(n). Her c için "
    "k = ⌈n × (1 − c)⌉. VaR getirisi = −r_(k); CVaR getirisi = −(r_(1) + … + r_(k)) / k. Tutarlar kesin "
    "getiri × `portfolio_value`. Dört değer ayrı ayrı kesin değerinden `decimals` basamağa `half_up` (tam "
    "yarıda sıfırdan uzağa) yuvarlanır ve tam `decimals` basamakla yazılır (`decimals` 0 ise nokta yok); `-0` "
    "yazılmaz. Güven düzeyi hücresi istekteki metnin aynısıdır; gözlem hücresi n'nin ondalıksız yazımıdır.\n\n"
    "Çıkış sütunları sırasıyla `confidence_column`, `var_return_column`, `var_amount_column`, "
    "`cvar_return_column`, `cvar_amount_column`, `observations_column`; satırlar `confidence_levels` istek "
    "sırasıyla. Yuvarlanmış dört değerden biri 32 tam basamağa sığmazsa ya da kurala uymayan tek bir hücre varsa "
    "bütün girdi INVALID_INPUT olur.\n\n"
    "Kapsam dışı: parametrik ve Monte Carlo yöntemleri, fiyattan getiri hesabı, ağırlıklı ya da filtrelenmiş "
    "tarihsel benzetim, yüzdelikte enterpolasyon, zaman ölçekleme, çok varlıklı toplulaştırma, geriye dönük test "
    "ve yasal çarpanlar.")
_ONDALIK = {"type": "string", "pattern": ONDALIK}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "return_column", "confidence_levels", "portfolio_value", "confidence_column",
                 "var_return_column", "var_amount_column", "cvar_return_column", "cvar_amount_column",
                 "observations_column", "decimals"],
    "description": "Getiri tablosu, getiri sütunu, 1-5 güven düzeyi, portföy değeri, altı yeni sütun adı ve "
                   "kesir basamağı.",
    "properties": {
        "table": TABLO, "return_column": SUTUN_ADI,
        "confidence_levels": {"type": "array", "minItems": 1, "maxItems": 5, "uniqueItems": True,
                              "items": _ONDALIK},
        "portfolio_value": _ONDALIK,
        "confidence_column": SUTUN_ADI, "var_return_column": SUTUN_ADI, "var_amount_column": SUTUN_ADI,
        "cvar_return_column": SUTUN_ADI, "cvar_amount_column": SUTUN_ADI, "observations_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["all-gains", "all-losses", "mixed-returns"]
SINIRLAR = ["confidence-range", "decimals-range", "fraction-digits-max", "integer-digits-max", "k-ceiling",
            "levels-count", "portfolio-positive", "rows-min"]
UCLAR = ["amount-from-exact", "below-minus-one", "cvar-k-only-ties", "duplicate-returns", "equal-decimal-forms",
         "exact-names", "half-up-tie", "negative-zero", "row-order-independent"]
KAPSAM = {
    "mixed-returns": "Eksi ve artı getirili 10 gözlem, üç güven düzeyi (sözleşme Örnek 1); `ay` sütunu aktarılmaz.",
    "all-gains": "Bütün getiriler artı: VaR ve CVaR eksi yazılır (sözleşme Örnek 2).",
    "all-losses": "Bütün getiriler eksi; c = 0.9 ve c = 0.5.",
    "confidence-range": "c = 0.5 ve c = 0.9999 geçerli; 0.49999999, 0.99990001 ve `1` INVALID_INPUT.",
    "levels-count": "1 ve 5 güven düzeyi geçerli; boş dizi ve 6 öğe INVALID_INPUT.",
    "rows-min": "Tek gözlem (n = 1, her c için k = 1) geçerli; satırsız tablo INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "portfolio-positive": "`portfolio_value` 0.00000001 geçerli; `0` ve `-100` INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı VaR ve tutar geçerli; çarpımla ya da yuvarlamayla 33 basamak "
                          "INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı getiriler kesin hesaplanır; 9 kesir basamaklı getiri INVALID_INPUT.",
    "k-ceiling": "n × (1 − c) tam sayıyken k artmaz (20 × 0.05 = 1, 20 × 0.1 = 2, 2 × 0.5 = 1); hemen üstünde "
                 "(20 × 0.0501, 20 × 0.1001) bir artar.",
    "amount-from-exact": "Tutar yuvarlanmış getiriden değil kesin getiriden: 0.104/3 × 10^6 = 34666.6667; "
                         "VaR `0.0000` yazılırken tutarı `-0.0001`.",
    "below-minus-one": "−1.5 getiri hesaba girer; VaR 1'den büyük olabilir.",
    "cvar-k-only-ties": "VaR eşiğinde eşit getiriler varken CVaR yalnız en küçük k getirinin ortalamasıdır.",
    "duplicate-returns": "Aynı getiri değeri birden çok kez geçer; her biri ayrı gözlemdir (`-0` ile `0` da).",
    "equal-decimal-forms": "`0.950`, `00.8`, `0.75000000`, `-00.031`, `01000000.00` sayısal değeriyle "
                           "hesaplanır; güven düzeyi hücresi istekteki metnin aynısıdır.",
    "exact-names": "`\" \"` getiri sütunu adı birebir eşleşir; yeni sütun adları girdi sütun adlarıyla aynı "
                   "olabilir.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 0.025 → 0.03, −0.015 → −0.02, 1.5 → 2, 0.000000005 → "
                   "0.00000001.",
    "negative-zero": "Sıfıra yuvarlanan eksi değer ve `-0` getiri `0.0000` / `0.00` yazılır, `-0.0000` değil.",
    "row-order-independent": "Aynı 20 getiri ters sırayla verildiğinde sonuç değişmez; satırlar istek sırasıyla.",
}
ORNEK_GECERLI = "mixed-returns"
ORNEK_GECERSIZ = "no-rows"
OGRETI = ("Getiriler küçükten büyüğe sıralanır; k = ⌈n × (1 − c)⌉ kesin kesirle bulunur. VaR k'ıncı en kötü "
          "getirinin eksisi, CVaR en kötü k getirinin ortalamasının eksisidir. Tutarlar kesin getiriden "
          "hesaplanır; dört değer yalnız sonda bir kez yarımda sıfırdan uzağa yuvarlanır. Tek bir bozuk hücre "
          "bütün girdiyi geçersiz kılar.")
KAYNAK = ("VaR kavramı: ABD piyasa riski sermaye kuralı 12 CFR Part 3 Subpart F (OCC, ABD hükümeti metni, kamu "
          "malı); eşik ampirik dağılım fonksiyonunun tersi (sıra istatistiği, enterpolasyonsuz) olarak alındı; "
          "beklenen kayıp sözleşmenin kendi tanımıdır (en küçük k getirinin ortalaması). Hiçbir metin, tablo ya "
          "da kod kopyalanmadı. Beklenen sonuçlar beceri koşusundan önce elle hesaplandı; ayrıca yalnız aritmetik "
          "denetimi için `fractions.Fraction` ile kesin sıra istatistiği, ortalama ve yarım farkı karşılaştırıldı "
          "(beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her güven düzeyi için: getiriler küçükten büyüğe sıralanır, k = ⌈n × (1 − c)⌉ kesin kesirle,
VaR = −r_(k), CVaR = −(r_(1) + … + r_(k)) / k, tutar = kesin getiri × portföy değeri. Dört değer `decimals`
basamağa half_up (tam yarıda sıfırdan uzağa) yuvarlanır; `-0` yazılmaz. Çıkış sütunları aksi yazılmadıkça
guven, var, var_tutar, cvar, cvar_tutar, gozlem; getiri sütunu `getiri`.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da şemaya yansımıyor):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- `confidence_levels` şemada `uniqueItems` taşır (bayt bayt aynı öğe zaten sayısal olarak da aynıdır);
  `0.95` ile `0.950` gibi sayısal eşitlik şema dışında, sözleşme kuralıyla geçersizdir.
- `decimals` için JSON `2.0` geçersiz vektör yazılmadı: vectors.json JCS ile yazıldığından `2.0` `2` olur ve
  girdi geçerli hâle gelir. Sözleşmedeki "`2.0` geçersiz" kuralı bu yüzden vektörle sınanmıyor.
- Satır sayısının üst sınırı sözleşmede yok (yalnız sarmalayıcının 65536 bayt girdi sınırı); vektör yok.

## mixed-returns
Sözleşme Örnek 1 girdisi, yeniden hesaplandı. Sıralı: −0.047, −0.031, −0.026, −0.018, −0.002, 0.004, 0.009,
0.012, 0.015, 0.021; n = 10; portföy 1000000; decimals 4.
- c 0.95: k = ⌈0.5⌉ = 1. VaR 0.047 → 0.0470, tutar 47000.0000; CVaR aynı.
- c 0.8: k = ⌈2⌉ = 2. VaR 0.031 → 0.0310, 31000.0000. CVaR (0.047 + 0.031)/2 = 0.039 → 0.0390, 39000.0000.
- c 0.75: k = ⌈2.5⌉ = 3. VaR 0.026 → 0.0260, 26000.0000. CVaR 0.104/3 = 0.034666… → 0.0347;
  tutar 104000/3 = 34666.666… → 34666.6667 (yuvarlanmış 0.0347'den 34700 çıkardı; yanlış).

## all-gains
Sözleşme Örnek 2, yeniden hesaplandı. Sıralı 0.01, 0.02, 0.03, 0.04; n = 4; portföy 250; decimals 2.
- c 0.75: k = ⌈1⌉ = 1. VaR −0.01 → -0.01; tutar −2.5 → -2.50; CVaR aynı.
- c 0.6: k = ⌈1.6⌉ = 2. VaR −0.02 → -0.02; tutar −5 → -5.00. CVaR −0.03/2 = −0.015 tam yarı → -0.02;
  tutar −0.015 × 250 = −3.75 → -3.75.

## all-losses
Getiriler −0.010, −0.025, −0.005, −0.040, −0.015, −0.030; sıralı −0.040, −0.030, −0.025, −0.015, −0.010,
−0.005; n = 6; portföy 50000; decimals 2.
- c 0.9: k = ⌈0.6⌉ = 1. VaR 0.04 → 0.04, tutar 2000.00; CVaR aynı.
- c 0.5: k = ⌈3⌉ = 3. VaR 0.025 tam yarı → 0.03; tutar 1250 → 1250.00. CVaR (0.040 + 0.030 + 0.025)/3 =
  0.095/3 = 0.031666… → 0.03; tutar 4750/3 = 1583.333… → 1583.33.

## confidence-range
Getiriler 0.02, −0.01, 0.03, −0.04; sıralı −0.04, −0.01, 0.02, 0.03; n = 4; portföy 100; decimals 3.
- c 0.5: k = ⌈2⌉ = 2. VaR 0.01 → 0.010, 1.000. CVaR 0.05/2 = 0.025 → 0.025, 2.500.
- c 0.9999: k = ⌈0.0004⌉ = 1. VaR 0.04 → 0.040, 4.000; CVaR aynı.
Hemen dışı: 0.49999999 (< 1/2), 0.99990001 (> 0.9999), 1 → INVALID_INPUT.

## levels-count
Beş düzey (istek sırası 0.95, 0.9, 0.85, 0.99, 0.6), 20 getiri (aşağıdaki R20), portföy 200000, decimals 4.
R20 sıralı: −0.050, −0.042, −0.035, −0.031, −0.027, −0.020, −0.015, −0.011, −0.006, −0.002, 0.001, 0.004,
0.008, 0.010, 0.013, 0.017, 0.021, 0.026, 0.030, 0.038.
- c 0.95: k = ⌈1⌉ = 1. VaR 0.05 → 0.0500, 10000.0000; CVaR aynı.
- c 0.9: k = ⌈2⌉ = 2. VaR 0.042 → 0.0420, 8400.0000. CVaR 0.092/2 = 0.046 → 0.0460, 9200.0000.
- c 0.85: k = ⌈3⌉ = 3. VaR 0.035 → 0.0350, 7000.0000. CVaR 0.127/3 = 0.042333… → 0.0423;
  tutar 25400/3 = 8466.666… → 8466.6667.
- c 0.99: k = ⌈0.2⌉ = 1 → 0.95 satırıyla aynı değerler.
- c 0.6: k = ⌈8⌉ = 8. VaR 0.011 → 0.0110, 2200.0000. CVaR (0.050 + 0.042 + 0.035 + 0.031 + 0.027 + 0.020 +
  0.015 + 0.011)/8 = 0.231/8 = 0.028875 → 4. basamaktan sonra 75 > yarı → 0.0289; tutar 5775 → 5775.0000.
Hemen dışı: boş dizi ve 6 öğe → INVALID_INPUT.

## rows-min
Tek getiri −0.013; portföy 1000; decimals 2. c 0.5: k = ⌈0.5⌉ = 1; c 0.9999: k = 1. Her iki satır: VaR 0.013 →
0.01, tutar 13 → 13.00; CVaR aynı; gözlem 1. Satırsız tablo → INVALID_INPUT.

## decimals-range
decimals 0: getiriler −0.5, 0.25, −1.5, 0.75; sıralı −1.5, −0.5, 0.25, 0.75; portföy 3.
- c 0.75: k = 1. VaR 1.5 → 2; tutar 4.5 → 5; CVaR aynı.
- c 0.5: k = 2. VaR 0.5 → 1 (tam yarı); tutar 1.5 → 2. CVaR (1.5 + 0.5)/2 = 1 → 1; tutar 3 → 3.
decimals 8: getiriler −0.01, −0.02, −0.04, 0.03, 0.05; sıralı −0.04, −0.02, −0.01, 0.03, 0.05; portföy 20.
- c 0.5: k = ⌈2.5⌉ = 3. VaR 0.01 → 0.01000000; tutar 0.2 → 0.20000000. CVaR 0.07/3 = 0.0233333333… →
  0.02333333; tutar 1.4/3 = 0.4666666666… → 0.46666667.
- c 0.9: k = ⌈0.5⌉ = 1. VaR 0.04 → 0.04000000; tutar 0.8 → 0.80000000; CVaR aynı.
decimals 9 ve -1 → INVALID_INPUT.

## portfolio-positive
Getiriler −0.5, 0.1; c 0.5: k = ⌈2 × 0.5⌉ = ⌈1⌉ = 1; portföy 0.00000001; decimals 8. VaR 0.5 → 0.50000000;
tutar 0.5 × 0.00000001 = 0.000000005, 8. basamakta tam yarı → 0.00000001; CVaR aynı. `0` ve `-100` →
INVALID_INPUT.

## integer-digits-max
N = 32 tane 9. Getiriler −N, 1; c 0.5: k = 1; portföy 1; decimals 2. VaR = N → N.00; tutar N.00; CVaR aynı.
Portföy 10: tutar 10N = 33 basamak → INVALID_INPUT. Getiri −N.5, portföy 1, decimals 0: VaR N.5 → half_up →
N + 1 = 10^32 (33 basamak) → INVALID_INPUT.

## fraction-digits-max
Getiriler −0.00000001, −0.00000003, 0.00000002; c 0.5: k = ⌈1.5⌉ = 2; portföy 3; decimals 8.
VaR 0.00000001 → 0.00000001; tutar 0.00000003. CVaR 0.00000004/2 = 0.00000002; tutar 0.00000006.
Getiri −0.000000001 (9 kesir basamağı) → INVALID_INPUT.

## k-ceiling
R20 (levels-count ile aynı), portföy 200000, decimals 4, düzeyler 0.95, 0.9499, 0.9, 0.8999.
- 0.95: 20 × 0.05 = 1 tam → k = 1 (kayan noktayla 2 çıkabilirdi). 0.0500, 10000.0000, 0.0500, 10000.0000.
- 0.9499: 20 × 0.0501 = 1.002 → k = 2. 0.0420, 8400.0000, 0.0460, 9200.0000.
- 0.9: 20 × 0.1 = 2 tam → k = 2. Aynı değerler.
- 0.8999: 20 × 0.1001 = 2.002 → k = 3. 0.0350, 7000.0000, 0.0423, 8466.6667.

## row-order-independent
R20 küçükten büyüğe değil, büyükten küçüğe verilir; düzeyler 0.85, 0.6. Sonuç levels-count'taki 0.85 ve 0.6
satırlarının aynısı: 0.0350, 7000.0000, 0.0423, 8466.6667 ve 0.0110, 2200.0000, 0.0289, 5775.0000.

## cvar-k-only-ties
Getiriler −0.05, −0.03, −0.03, −0.03, 0.01, 0.02, 0.02, 0.04, 0.05, 0.06 (karışık sırayla); n = 10; portföy
1000; decimals 3.
- c 0.8: k = 2. VaR 0.03 → 0.030, 30.000. CVaR (0.05 + 0.03)/2 = 0.04 → 0.040, 40.000 (VaR'a eşit ve küçük
  bütün getirilerin ortalaması 0.14/4 = 0.035 olurdu; yanlış).
- c 0.7: k = 3. VaR 0.03 → 0.030, 30.000. CVaR 0.11/3 = 0.036666… → 0.037; tutar 110/3 = 36.666… → 36.667.

## negative-zero
Getiriler 0.00004, 0.0002, 0.003, 0.004; portföy 2; decimals 4.
- c 0.9: k = ⌈0.4⌉ = 1. VaR −0.00004 → −0.0000 → 0.0000; tutar −0.00008 → -0.0001 (kesin getiriden);
  CVaR aynı: 0.0000, -0.0001.
- c 0.5: k = 2. VaR −0.0002 → -0.0002; tutar −0.0004 → -0.0004. CVaR −0.00024/2 = −0.00012 → -0.0001;
  tutar −0.00024 → -0.0002.
İkinci vektör: getiriler `-0`, `0`, `0.01`; c 0.6: k = ⌈1.2⌉ = 2; r_(2) = 0. VaR 0 → 0.00; CVaR 0 → 0.00;
tutarlar (portföy 100) 0.00; gözlem 3.

## equal-decimal-forms
Örnek 1 verisi başka yazımlarla: `0.0120`, `-00.031`, `-0.0180`, `00.021`, `-0.04700000`; portföy
`01000000.00`; düzeyler `0.950`, `00.8`, `0.75000000`. Sayısal değerler Örnek 1'in aynısı, sonuç değerleri
mixed-returns ile aynı; güven hücreleri `0.950`, `00.8`, `0.75000000` olarak aynen yazılır.
`["0.95", "0.950"]` → INVALID_INPUT (yinelenen düzey).

## exact-names
Sütunlar `Getiri`, `" "`; getiri sütunu `" "`; getiriler −0.25, 0.1; `Getiri` sütununda `x`, `y`
(denetlenmez). Yeni adlar: güven `Getiri`, VaR getirisi `" "`, diğerleri a, b, c, d. c 0.5: k = 1; portföy
100; decimals 1. VaR 0.25 tam yarı → 0.3; tutar 25 → 25.0; CVaR aynı; gözlem 2.
`return_column` `Getiri`, tabloda yalnız `getiri` → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
ADLAR = {"confidence_column": "guven", "var_return_column": "var", "var_amount_column": "var_tutar",
         "cvar_return_column": "cvar", "cvar_amount_column": "cvar_tutar", "observations_column": "gozlem"}
CIKIS = ["guven", "var", "var_tutar", "cvar", "cvar_tutar", "gozlem"]


def B(tablo, duzeyler, deger, ondalik, getiri="getiri", adlar=None):
    return {"table": tablo, "return_column": getiri, "confidence_levels": duzeyler, "portfolio_value": deger,
            **(adlar or ADLAR), "decimals": ondalik}


G = lambda degerler: T(["getiri"], [[d] for d in degerler])  # noqa: E731
SONUC = lambda satirlar, sutunlar=CIKIS: {"table": T(sutunlar, satirlar)}  # noqa: E731
N = "9" * 32
ORNEK1 = [["1", "0.012"], ["2", "-0.031"], ["3", "0.004"], ["4", "-0.018"], ["5", "0.021"], ["6", "-0.047"],
          ["7", "0.009"], ["8", "-0.002"], ["9", "0.015"], ["10", "-0.026"]]
ORNEK1_BICIM = [["1", "0.0120"], ["2", "-00.031"], ["3", "0.004"], ["4", "-0.0180"], ["5", "00.021"],
                ["6", "-0.04700000"], ["7", "0.009"], ["8", "-0.002"], ["9", "0.015"], ["10", "-0.026"]]
ORNEK1_DEGER = [["0.0470", "47000.0000", "0.0470", "47000.0000", "10"],
                ["0.0310", "31000.0000", "0.0390", "39000.0000", "10"],
                ["0.0260", "26000.0000", "0.0347", "34666.6667", "10"]]
R20 = ["0.013", "-0.031", "0.001", "-0.050", "0.026", "-0.006", "0.017", "-0.020", "0.038", "-0.042",
       "0.004", "-0.011", "0.030", "-0.027", "0.008", "-0.002", "0.021", "-0.035", "0.010", "-0.015"]
R20_AZALAN = ["0.038", "0.030", "0.026", "0.021", "0.017", "0.013", "0.010", "0.008", "0.004", "0.001",
              "-0.002", "-0.006", "-0.011", "-0.015", "-0.020", "-0.027", "-0.031", "-0.035", "-0.042", "-0.050"]
K1 = ["0.0500", "10000.0000", "0.0500", "10000.0000", "20"]
K2 = ["0.0420", "8400.0000", "0.0460", "9200.0000", "20"]
K3 = ["0.0350", "7000.0000", "0.0423", "8466.6667", "20"]
K8 = ["0.0110", "2200.0000", "0.0289", "5775.0000", "20"]
DORT = ["0.02", "-0.01", "0.03", "-0.04"]
VEKTORLER = [
    # bölümler
    {"id": "mixed-returns", "case": "typical", "covers": ["amount-from-exact", "mixed-returns"],
     "oracle": "mixed-returns",
     "input": B(T(["ay", "getiri"], ORNEK1), ["0.95", "0.8", "0.75"], "1000000", 4),
     "expected": SONUC([[c] + r for c, r in zip(["0.95", "0.8", "0.75"], ORNEK1_DEGER)])},
    {"id": "all-gains", "case": "typical", "covers": ["all-gains", "half-up-tie"], "oracle": "all-gains",
     "input": B(T(["getiri", "not"], [["0.01", "a"], ["0.03", ""], ["0.02", "b"], ["0.04", ""]]), ["0.75", "0.6"],
                "250", 2, adlar={"confidence_column": "c", "var_return_column": "vr", "var_amount_column": "vt",
                                 "cvar_return_column": "cr", "cvar_amount_column": "ct",
                                 "observations_column": "n"}),
     "expected": SONUC([["0.75", "-0.01", "-2.50", "-0.01", "-2.50", "4"],
                        ["0.6", "-0.02", "-5.00", "-0.02", "-3.75", "4"]], ["c", "vr", "vt", "cr", "ct", "n"])},
    {"id": "all-losses", "case": "typical", "covers": ["all-losses", "half-up-tie"], "oracle": "all-losses",
     "input": B(G(["-0.010", "-0.025", "-0.005", "-0.040", "-0.015", "-0.030"]), ["0.9", "0.5"], "50000", 2),
     "expected": SONUC([["0.9", "0.04", "2000.00", "0.04", "2000.00", "6"],
                        ["0.5", "0.03", "1250.00", "0.03", "1583.33", "6"]])},
    # sınırlar
    {"id": "confidence-min-max", "case": "boundary", "covers": ["confidence-range"], "oracle": "confidence-range",
     "input": B(G(DORT), ["0.5", "0.9999"], "100", 3),
     "expected": SONUC([["0.5", "0.010", "1.000", "0.025", "2.500", "4"],
                        ["0.9999", "0.040", "4.000", "0.040", "4.000", "4"]])},
    {"id": "confidence-below-min", "case": "invalid", "covers": ["confidence-range"], "oracle": "sozlesme",
     "input": B(G(DORT), ["0.49999999"], "100", 3)},
    {"id": "confidence-above-max", "case": "invalid", "covers": ["confidence-range"], "oracle": "sozlesme",
     "input": B(G(DORT), ["0.99990001"], "100", 3)},
    {"id": "confidence-one", "case": "invalid", "covers": ["confidence-range"], "oracle": "sozlesme",
     "input": B(G(DORT), ["0.95", "1"], "100", 3)},
    {"id": "levels-five", "case": "boundary", "covers": ["k-ceiling", "levels-count"], "oracle": "levels-count",
     "input": B(G(R20), ["0.95", "0.9", "0.85", "0.99", "0.6"], "200000", 4),
     "expected": SONUC([["0.95"] + K1, ["0.9"] + K2, ["0.85"] + K3, ["0.99"] + K1, ["0.6"] + K8])},
    {"id": "levels-empty", "case": "invalid", "covers": ["levels-count"], "oracle": "sozlesme",
     "input": B(G(DORT), [], "100", 3)},
    {"id": "levels-six", "case": "invalid", "covers": ["levels-count"], "oracle": "sozlesme",
     "input": B(G(DORT), ["0.5", "0.6", "0.7", "0.8", "0.9", "0.95"], "100", 3)},
    {"id": "single-observation", "case": "boundary", "covers": ["rows-min"], "oracle": "rows-min",
     "input": B(G(["-0.013"]), ["0.5", "0.9999"], "1000", 2),
     "expected": SONUC([["0.5", "0.01", "13.00", "0.01", "13.00", "1"],
                        ["0.9999", "0.01", "13.00", "0.01", "13.00", "1"]])},
    {"id": "no-rows", "case": "invalid", "covers": ["rows-min"], "oracle": "sozlesme",
     "input": B(G([]), ["0.95"], "1000", 2)},
    {"id": "decimals-zero", "case": "boundary", "covers": ["below-minus-one", "decimals-range", "half-up-tie"],
     "oracle": "decimals-range",
     "input": B(G(["-0.5", "0.25", "-1.5", "0.75"]), ["0.75", "0.5"], "3", 0),
     "expected": SONUC([["0.75", "2", "5", "2", "5", "4"], ["0.5", "1", "2", "1", "3", "4"]])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": B(G(["-0.01", "-0.02", "-0.04", "0.03", "0.05"]), ["0.5", "0.9"], "20", 8),
     "expected": SONUC([["0.5", "0.01000000", "0.20000000", "0.02333333", "0.46666667", "5"],
                        ["0.9", "0.04000000", "0.80000000", "0.04000000", "0.80000000", "5"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(G(DORT), ["0.95"], "100", 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(G(DORT), ["0.95"], "100", -1)},
    {"id": "portfolio-min", "case": "boundary", "covers": ["half-up-tie", "k-ceiling", "portfolio-positive"],
     "oracle": "portfolio-positive",
     "input": B(G(["-0.5", "0.1"]), ["0.5"], "0.00000001", 8),
     "expected": SONUC([["0.5", "0.50000000", "0.00000001", "0.50000000", "0.00000001", "2"]])},
    {"id": "portfolio-zero", "case": "invalid", "covers": ["portfolio-positive"], "oracle": "sozlesme",
     "input": B(G(DORT), ["0.95"], "0", 2)},
    {"id": "portfolio-negative", "case": "invalid", "covers": ["portfolio-positive"], "oracle": "sozlesme",
     "input": B(G(DORT), ["0.95"], "-100", 2)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max",
     "input": B(G(["-" + N, "1"]), ["0.5"], "1", 2),
     "expected": SONUC([["0.5", N + ".00", N + ".00", N + ".00", N + ".00", "2"]])},
    {"id": "integer-digits-over-amount", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(G(["-" + N, "1"]), ["0.5"], "10", 2)},
    {"id": "integer-digits-over-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": B(G(["-" + N + ".5", "1"]), ["0.5"], "1", 0)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max",
     "input": B(G(["-0.00000001", "-0.00000003", "0.00000002"]), ["0.5"], "3", 8),
     "expected": SONUC([["0.5", "0.00000001", "0.00000003", "0.00000002", "0.00000006", "3"]])},
    {"id": "fraction-digits-over-return", "case": "invalid", "covers": ["fraction-digits-max"],
     "oracle": "sozlesme", "input": B(G(["-0.000000001", "0.01"]), ["0.5"], "3", 8)},
    {"id": "k-ceiling", "case": "boundary", "covers": ["k-ceiling"], "oracle": "k-ceiling",
     "input": B(G(R20), ["0.95", "0.9499", "0.9", "0.8999"], "200000", 4),
     "expected": SONUC([["0.95"] + K1, ["0.9499"] + K2, ["0.9"] + K2, ["0.8999"] + K3])},
    # uçlar
    {"id": "row-order-independent", "case": "edge", "covers": ["row-order-independent"],
     "oracle": "row-order-independent",
     "input": B(G(R20_AZALAN), ["0.85", "0.6"], "200000", 4),
     "expected": SONUC([["0.85"] + K3, ["0.6"] + K8])},
    {"id": "cvar-k-only-ties", "case": "edge", "covers": ["cvar-k-only-ties", "duplicate-returns"],
     "oracle": "cvar-k-only-ties",
     "input": B(G(["0.02", "-0.03", "0.06", "-0.05", "-0.03", "0.01", "0.05", "-0.03", "0.04", "0.02"]),
                ["0.8", "0.7"], "1000", 3),
     "expected": SONUC([["0.8", "0.030", "30.000", "0.040", "40.000", "10"],
                        ["0.7", "0.030", "30.000", "0.037", "36.667", "10"]])},
    {"id": "negative-zero", "case": "edge", "covers": ["amount-from-exact", "negative-zero"],
     "oracle": "negative-zero",
     "input": B(G(["0.00004", "0.0002", "0.003", "0.004"]), ["0.9", "0.5"], "2", 4),
     "expected": SONUC([["0.9", "0.0000", "-0.0001", "0.0000", "-0.0001", "4"],
                        ["0.5", "-0.0002", "-0.0004", "-0.0001", "-0.0002", "4"]])},
    {"id": "negative-zero-cell", "case": "edge", "covers": ["duplicate-returns", "negative-zero"],
     "oracle": "negative-zero",
     "input": B(G(["-0", "0", "0.01"]), ["0.6"], "100", 2),
     "expected": SONUC([["0.6", "0.00", "0.00", "0.00", "0.00", "3"]])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"],
     "oracle": "equal-decimal-forms",
     "input": B(T(["ay", "getiri"], ORNEK1_BICIM), ["0.950", "00.8", "0.75000000"], "01000000.00", 4),
     "expected": SONUC([[c] + r for c, r in zip(["0.950", "00.8", "0.75000000"], ORNEK1_DEGER)])},
    {"id": "duplicate-levels", "case": "invalid", "covers": ["equal-decimal-forms"], "oracle": "sozlesme",
     "input": B(T(["ay", "getiri"], ORNEK1), ["0.95", "0.950"], "1000000", 4)},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names", "half-up-tie"], "oracle": "exact-names",
     "input": B(T(["Getiri", " "], [["x", "-0.25"], ["y", "0.1"]]), ["0.5"], "100", 1, getiri=" ",
                adlar={"confidence_column": "Getiri", "var_return_column": " ", "var_amount_column": "a",
                       "cvar_return_column": "b", "cvar_amount_column": "c", "observations_column": "d"}),
     "expected": SONUC([["0.5", "0.3", "25.0", "0.3", "25.0", "2"]], ["Getiri", " ", "a", "b", "c", "d"])},
    {"id": "return-column-case", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": B(G(DORT), ["0.95"], "100", 2, getiri="Getiri")},
    # önkoşullar ve şema
    {"id": "return-cell-comma", "case": "invalid", "oracle": "sozlesme",
     "input": B(G(["0.01", "1,2"]), ["0.95"], "100", 2)},
    {"id": "return-cell-empty", "case": "invalid", "oracle": "sozlesme",
     "input": B(G(["0.01", ""]), ["0.95"], "100", 2)},
    {"id": "return-cell-number", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["getiri"], [["0.01"], [0.02]]), ["0.95"], "100", 2)},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["ay", "getiri"], [["1", "0.01"], ["-0.02"]]), ["0.95"], "100", 2)},
    {"id": "same-output-names", "case": "invalid", "oracle": "sozlesme",
     "input": B(G(DORT), ["0.95"], "100", 2, adlar={**ADLAR, "var_amount_column": "var"})},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in B(G(DORT), ["0.95"], "100", 2).items() if k != "decimals"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(G(DORT), ["0.95"], "100", 2), "method": "historical"}},
]
