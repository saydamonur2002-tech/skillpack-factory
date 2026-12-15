from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "basal-area"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute each tree's basal area contribution per hectare, g/A with g = pi/40000 * d^2 (d in cm, plot "
            "area A in ha), on a fixed 50-digit decimal path and append it as basal_area_m2_ha.")
GOVDE = (
    "Her satırda (bir ağaç) göğüs çapı d ve ağacın ölçüldüğü örnek alanın büyüklüğü A'dan, ağacın göğüs yüzeyi "
    "g = π/40000 × d² (m²) üzerinden hektara düşen katkıyı g / A (m²/ha) hesaplar ve sabit adlı `basal_area_m2_ha` "
    "sütunu olarak tablonun sonuna ekler. Çıktı her ağacın katkısıdır; satırlar gruplanmaz ve toplanmaz. A = 1 "
    "verilirse çıktı ağacın kendi göğüs yüzeyidir (m²). Girdi sütunları, hücreleri ve satır sırası değişmez.\n\n"
    "Girdi: `table`, `diameter_column`, `plot_area_column` (iki ad birbirinden farklı), `decimals` (JSON tam sayısı "
    "0–8); dördü de zorunludur, başka alan yoktur.\n\n"
    "- Birimler: d santimetre, A hektar, çıktı m²/ha. Birim dönüşümü ve denetimi yoktur (400 m² = `0.04` ha).\n"
    "- Değerler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır). d > 0 ve A > 0; "
    "üst sınır yoktur; A satırdan satıra farklı olabilir. `decimals` satır olmasa da denetlenir.\n"
    "- Bağlayıcı yol: K = `Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999, "
    "traps=[InvalidOperation, DivisionByZero, Overflow])`; PI = `3.1415926535897932384626433832795028841971693993751` "
    "(yalnız bu literal); a1 = K.multiply(d, d); a2 = K.multiply(PI, a1); g = K.divide(a2, 40000); "
    "B50 = K.divide(g, A). g yazılmaz ve yuvarlanmaz. Kayan nokta, `math`, `power` ve `**` yasaktır.\n"
    "- B50 bir kez `decimals` basamağına `half_up` ile yuvarlanır ve tam `decimals` kesir basamağıyla yazılır "
    "(`decimals` 0 ise nokta yok; `-0` ve üslü biçim yok; sıfıra yuvarlanan sonuç `0.00` gibi geçerli). "
    "Yuvarlanmış sonuç ≥ 10^32 ise ya da K'de veya yuvarlamada `InvalidOperation`/`Overflow` doğarsa girdi "
    "geçersizdir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen iki sütun tabloda vardır; `basal_area_m2_ha` tabloda "
    "yoktur. Ad eşleşmesi birebir dizgi eşitliğidir (kırpma yok, harf duyarlı). Adı geçen sütunlarda kurala "
    "uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; adı geçmeyen sütunlar denetlenmez. Satırsız tablo: "
    "yalnız `basal_area_m2_ha` eklenir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "diameter_column", "plot_area_column", "decimals"],
    "description": "Ağaç tablosu, göğüs çapı (cm) ve örnek alan büyüklüğü (ha) sütunlarının adları ve kesir basamağı.",
    "properties": {
        "table": TABLO, "diameter_column": SUTUN_ADI, "plot_area_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["per-hectare", "unit-plot-area"]
SINIRLAR = ["decimals-range", "diameter-positive", "fraction-digits-max", "integer-digits-max", "no-rows",
            "plot-area-positive"]
UCLAR = ["decimal-forms", "exact-names", "independent-rows", "large-value-exact", "unnamed-columns",
         "varying-plot-area", "zero-after-rounding"]
KAPSAM = {
    "per-hectare": "Sabit alanlı örnek alanda ağaç başına hektar katkısı: sözleşme Örnek 1 ve 2 ile 400 m²'lik "
                   "(`0.04` ha) yeni bir örnek alan.",
    "unit-plot-area": "A = `1`: çıktı ağacın kendi göğüs yüzeyi g (m²); 30 cm → 0.070686.",
    "decimals-range": "`decimals` 0 (nokta yok) ve 8 geçerli; 9, -1, `null` ve satırsız tabloda `true` INVALID_INPUT.",
    "diameter-positive": "d en küçük pozitif `0.00000001` geçerli; `0`, `-0` ve `-30` INVALID_INPUT.",
    "plot-area-positive": "A en küçük pozitif `0.00000001` ve 32 tam basamaklı A geçerli; `0`, `-0` ve `-0.04` "
                          "INVALID_INPUT (sıfıra bölme yok).",
    "integer-digits-max": "32 tam basamaklı sonuç (d 10^14 ve 1.12 × 10^14, A 0.00000001) geçerli; d 1.13 × 10^14 "
                          "(≈ 1.003 × 10^32) ve d 10^16 (≈ 7.85 × 10^35) INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı d ve A kesin işlenir; 9 kesir basamaklı A INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `basal_area_m2_ha` eklenir; `decimals` `true`, tabloda olmayan sütun ve var "
               "olan `basal_area_m2_ha` satırsız da INVALID_INPUT.",
    "varying-plot-area": "Aynı tabloda farklı A (0.04 ve 0.1 ha) satır satır kullanılır; tutarlılık denetlenmez.",
    "independent-rows": "Birebir aynı iki satır ayrı ayrı hesaplanır (Örnek 2); gruplanmaz, toplanmaz.",
    "unnamed-columns": "Meşcere ve tür sütunları ile boş hücreler denetlenmez, aynen taşınır.",
    "zero-after-rounding": "Çok küçük katkılar (7.85 × 10^-9, 7.07 × 10^-8, 3.14 × 10^-34) `0.00`, `0.0000` "
                           "yazılır; üslü biçim ya da `-0` yazılmaz.",
    "exact-names": "Yalnız boşluktan oluşan ad (`\" \"`) ve büyük `A` birebir eşlenir; küçük `a` ve "
                   "`Basal_area_m2_ha` başka sütunlardır.",
    "decimal-forms": "`030.0`, `30.00000000`, `0030`, `0.040`, `00.04`, `0.04000000` sayısal değeriyle işlenir; "
                     "hücreler olduğu gibi kalır.",
    "large-value-exact": "Büyük sonuçta 8 kesir basamağı kesin: d 1000000, A 0.25 → 314159265.35897932.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "plot-area-zero"
OGRETI = ("Göğüs yüzeyi, göğüs yüksekliğindeki çapın daire kesit alanıdır: g = π·d²/40000 (d cm, g m²). Sabit "
          "alanlı örnek alanda her ağaç hektara 1/A çarpanıyla katılır, bu yüzden ağacın katkısı g/A m²/ha'dır; "
          "meşcere toplamı bu katkıların toplanmasıyla zincirde alınır. Adımlar sabit 50 basamaklı Decimal "
          "bağlamında ve yazılı sırayla yapılır; π sözleşmedeki literaldir; yuvarlama yalnız sonda `half_up`.")
KAYNAK = ("Tanım: göğüs yüzeyinin ormancılık ölçme bilgisindeki genel tanımı (g = π·d²/4; USDA Forest Service FIA "
          "yayınlarındaki BA = 0.005454 × DBH² tanımının metrik karşılığı) ve sabit alanlı örnek alanda 1/A "
          "hektar çarpanı; bağlayıcı olan sözleşmedeki işlem sırasıdır. Beklenen sonuçlar beceri koşusundan önce, "
          "beceri kodu görülmeden, sözleşme adımları tek tek izlenerek elle hesaplandı; 50 basamaklı çarpım ve "
          "bölümler yalnız aritmetik denetimi için ayrı, küçük bir Python `decimal`/`fractions` hesabıyla bulundu "
          "(beceri kodu değil) ve bu hesap önce sözleşmenin elle hesaplanmış iki örneğini ara değerleriyle "
          "birlikte basamak basamak yeniden üretti. Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: her satırda sözleşmenin dört adımı K bağlamında (prec 50, ROUND_HALF_EVEN) sırayla izlendi:
a1 = d·d, a2 = PI·a1, g = a2/40000, B50 = g/A; sonra B50 `decimals` basamağına `half_up` ile yuvarlandı. PI
sözleşmedeki 50 basamaklı literaldir. Kaba denetim: B ≈ 0.0000785398 × d² / A. Hiçbir beklenen değer yarım
noktaya yakın değildir (en yakın durumda bile kesilen kısım yarıdan 0.01 birimden çok uzaktır).

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da sınanamıyor):
- `decimals` için JSON `2.0` geçersiz sayılır (sözleşme), ama vectors.json JCS ile yazıldığından `2.0` değeri `2`
  olur ve girdi geçerli hâle gelir; bu yüzden `2.0` için vektör yazılmadı.
- "Yuvarlamayla 10^32'ye ulaşma" durumu bu formülde kurulamadı (B50'nin 10^32'nin 0.5 × 10^-8 altına düşmesi
  girdilerin sağlayamadığı bir ince ayar ister); sınır yalnız 10^32'yi açıkça aşan sonuçla sınandı.
- Girdi JSON'unda yinelenen anahtar (`INVALID_JSON`) vektör nesnesiyle ifade edilemez; sınanmadı.
- Tam yarım noktaya düşen bir B50 (π çarpanı yüzünden) kurulamadığından `half_up` ile `half_even` ayrımı bu
  becerinin vektörleriyle sınanamadı.

## contract-example-1
Sözleşme Örnek 1 (`decimals` 4), ara değerler sözleşmeyle basamak basamak aynı.
A1 (30, 0.04): a1 900, g = 0.07068583470577034786540947612378881489443631148594; B50 = 1.7671458676442586966352369030947203723609077871485 → 1.7671.
A2 (12.5, 0.04): a1 156.25, B50 = 0.30679615757712824594361751789838895353487982415772 → 0.3068.
A3 (52, 0.1): a1 2704, B50 = 2.1237166338267002292007469270969439497172865139776 → 2.1237.

## contract-example-2
Sözleşme Örnek 2 (`decimals` 2): satır 1 ve 2 (24, 0.05) aynı → 0.90 ve 0.90; (8, 0.05) → 0.10; (41.3, 0.05):
a1 1705.69, B50 = 2.679291586650787214456673096213007637273134936410 → 2.68; (1, 10000): B50 =
7.8539816339744830961566084581987572104929234984378E-9 → 0.00. `mescere` sütunu (boş hücre dahil) taşınır.

## plot-400m2
400 m² = 0.04 ha (son ağaç 0.1 ha), `decimals` 2; `tur` sütunu taşınır.
(18, 0.04): a1 324, g = 0.025446900494077325231547411404563973361997072134938, B50 = 0.63617251235193313078868528511409933404992680337345 → 0.64.
(27.4, 0.04): a1 750.76, B50 = 1.4741138128806707323176338415193247408374168114218 → 1.47.
(35, 0.04): a1 1225, B50 = 2.4052818754046854481979613403233693957134578213966 → 2.41 (kesir .4052…, 3. basamak 5, sonrası 28… → yukarı).
(9.5, 0.04): a1 90.25, B50 = 0.1772054606165492748570334783381094595617465864335 → 0.18.
(63, 0.1): a1 3969, B50 = 3.11724531052447234086455789705908673684464133653 → 3.12.
(Kaba: 0.0000785398 × 324 / 0.04 ≈ 0.636; × 1225 / 0.04 ≈ 2.405.)

## unit-plot-area
A = 1, `decimals` 6: çıktı g'nin kendisi.
30: g = 0.07068583470577034786540947612378881489443631148594 → 0.070686.
12.5: g = 0.012271846303085129837744700715935558141395192966309 → 0.012272.
100: g = 0.78539816339744830961566084581987572104929234984378 → 0.785398.
56.4: a1 3180.96, g = 0.24983201418407471749550325241191918736289569931590 → 0.249832.

## decimals-zero
Örnek 1 satırları, `decimals` 0: 1.767… → 2; 0.306… → 0; 2.123… → 2. Nokta yazılmaz.

## decimals-eight
Örnek 1 satırları, `decimals` 8: 1.76714586|76… → 1.76714587; 0.30679615|75… → 0.30679616; 2.12371663|38… → 2.12371663.

## diameter-min
d 0.00000001 (en küçük pozitif), `decimals` 8. A 0.00000001: a1 1E-16, g = 7.8539816339744830961566084581987572104929234984378E-21,
B50 = 7.8539816339744830961566084581987572104929234984378E-13 → 0.00000000. A 1: B50 = g → 0.00000000.

## plot-area-min
A 0.00000001 (en küçük pozitif), d 1000, `decimals` 2: a1 1000000, g = 78.539816339744830961566…; B50 =
7853981633.9744830961566084581987572104929234984378 → 7853981633.97.

## integer-digits-max
A 0.00000001, `decimals` 0. d 100000000000000 (10^14): a1 10^28, g = 785398163397448309615660.84581987572104929234984378;
B50 = 78539816339744830961566084581987.572104929234984378 → 78539816339744830961566084581988 (32 tam basamak).
d 112000000000000: a1 1.2544 × 10^28; B50 = 98520345616575915958188496499645.210448423232364402 → 98520345616575915958188496499645.
Hemen dışı (geçersiz vektör): d 113000000000000 → B50 = 100287491484220174654823733402739.93082078414015155 ≥ 10^32.

## fraction-digits-max
d 30.12345678, A 0.04000001 (sekizer kesir basamağı), `decimals` 8: a1 ≈ 907.42265 (kesin, yuvarlanmadan K içinde kalır);
g = 0.071268808146017359640369928074739032092544164020855; B50 = 1.7817197582204944358856392304586681876465571888821 → 1.78171976.

## no-rows
Sözleşme Örnek 3: satırsız tablo, columns sonuna `basal_area_m2_ha`, rows boş.

## exact-names
`diameter_column` `" "` (yalnız boşluk), `plot_area_column` `A` (büyük). Küçük `a` ve `Basal_area_m2_ha` adı
geçmeyen sütunlardır. `decimals` 4: (30, 0.04) → 1.7671; (12.5, 0.04) → 0.3068 (Örnek 1).

## decimal-forms
`decimals` 4; üç satırın değeri d = 30, A = 0.04: (`030.0`, `0.040`), (`30.00000000`, `00.04`), (`0030`,
`0.04000000`) → hepsi 1.7671. Hücreler olduğu gibi taşınır.

## zero-after-rounding
`decimals` 4. (3, 10000): g = 0.0007068583…, B50 = 7.068583470577034786540947612378881489443631148594E-8 → 0.0000.
(1, 10000): B50 = 7.8539816339744830961566084581987572104929234984378E-9 → 0.0000.
(20, 32 dokuz): g = 0.03141592653589793238462643383279502884197169399375, B50 = 3.1415926535897932384626433832795343001237052973074E-34 → 0.0000.
Karşıt satır (100, 1000): B50 = 0.00078539816339744830961566084581987572104929234984378 → 0.0008.

## large-value-exact
d 1000000, A 0.25, `decimals` 8: a1 10^12, g = 78539816.339744830961566084581987572104929234984378; B50 =
314159265.35897932384626433832795028841971693993751 → 314159265.35897932.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
B = lambda tablo, dec, d="dbh", A="alan_ha": {  # noqa: E731
    "table": tablo, "diameter_column": d, "plot_area_column": A, "decimals": dec}
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731
YENI = "basal_area_m2_ha"
DA = ["dbh", "alan_ha"]
DAB = DA + [YENI]
GT = lambda satirlar: T(DA, satirlar)  # noqa: E731
C1 = ["agac", "dbh", "alan_ha"]
C1B = C1 + [YENI]
R1 = [["A1", "30", "0.04"], ["A2", "12.5", "0.04"], ["A3", "52", "0.1"]]
C2 = ["mescere", "cap", "A"]
R2 = [["M1", "24", "0.05"], ["M1", "24", "0.05"], ["M1", "8", "0.05"], ["M2", "41.3", "0.05"], ["", "1", "10000"]]
C3 = ["agac", "tur", "dbh", "alan_ha"]
R3 = [["P1", "kayin", "18", "0.04"], ["P2", "kayin", "27.4", "0.04"], ["P3", "goknar", "35", "0.04"],
      ["P4", "goknar", "9.5", "0.04"], ["P5", "kayin", "63", "0.1"]]
RU = [["30", "1"], ["12.5", "1"], ["100", "1"], ["56.4", "1"]]
R1D = [["30", "0.04"], ["12.5", "0.04"], ["52", "0.1"]]
A8 = "0.00000001"
CN = [" ", "A", "a", "Basal_area_m2_ha"]
RN = [["30", "0.04", "abc", ""], ["12.5", "0.04", "", "x"]]
CF = ["etiket", "dbh", "alan_ha"]
RF = [["a", "030.0", "0.040"], ["b", "30.00000000", "00.04"], ["c", "0030", "0.04000000"]]
RZ = [["3", "10000"], ["1", "10000"], ["20", "9" * 32], ["100", "1000"]]
VEKTORLER = [
    # tipik
    {"id": "contract-example-1", "case": "typical", "covers": ["per-hectare", "varying-plot-area"],
     "oracle": "contract-example-1", "input": B(T(C1, R1), 4),
     "expected": SONUC(C1B, EK(R1, ["1.7671", "0.3068", "2.1237"]))},
    {"id": "contract-example-2", "case": "typical",
     "covers": ["independent-rows", "per-hectare", "unnamed-columns", "zero-after-rounding"],
     "oracle": "contract-example-2", "input": B(T(C2, R2), 2, "cap", "A"),
     "expected": SONUC(C2 + [YENI], EK(R2, ["0.90", "0.90", "0.10", "2.68", "0.00"]))},
    {"id": "plot-400m2", "case": "typical", "covers": ["per-hectare", "unnamed-columns", "varying-plot-area"],
     "oracle": "plot-400m2", "input": B(T(C3, R3), 2),
     "expected": SONUC(C3 + [YENI], EK(R3, ["0.64", "1.47", "2.41", "0.18", "3.12"]))},
    {"id": "unit-plot-area", "case": "typical", "covers": ["unit-plot-area"], "oracle": "unit-plot-area",
     "input": B(GT(RU), 6), "expected": SONUC(DAB, EK(RU, ["0.070686", "0.012272", "0.785398", "0.249832"]))},
    # decimals
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-zero",
     "input": B(GT(R1D), 0), "expected": SONUC(DAB, EK(R1D, ["2", "0", "2"]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-eight",
     "input": B(GT(R1D), 8), "expected": SONUC(DAB, EK(R1D, ["1.76714587", "0.30679616", "2.12371663"]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(GT(R1D), 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(GT(R1D), -1)},
    {"id": "decimals-null", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(GT(R1D), None)},
    # çap
    {"id": "diameter-min", "case": "boundary", "covers": ["diameter-positive", "zero-after-rounding"],
     "oracle": "diameter-min", "input": B(GT([[A8, A8], [A8, "1"]]), 8),
     "expected": SONUC(DAB, [[A8, A8, "0.00000000"], [A8, "1", "0.00000000"]])},
    {"id": "diameter-zero", "case": "invalid", "covers": ["diameter-positive"], "oracle": "sozlesme",
     "input": B(GT([["30", "0.04"], ["0", "0.04"]]), 4)},
    {"id": "diameter-negative-zero", "case": "invalid", "covers": ["diameter-positive"], "oracle": "sozlesme",
     "input": B(GT([["-0", "0.04"]]), 4)},
    {"id": "diameter-negative", "case": "invalid", "covers": ["diameter-positive"], "oracle": "sozlesme",
     "input": B(GT([["-30", "0.04"]]), 4)},
    # örnek alan
    {"id": "plot-area-min", "case": "boundary", "covers": ["plot-area-positive"], "oracle": "plot-area-min",
     "input": B(GT([["1000", A8]]), 2), "expected": SONUC(DAB, [["1000", A8, "7853981633.97"]])},
    {"id": "plot-area-zero", "case": "invalid", "covers": ["plot-area-positive"], "oracle": "sozlesme",
     "input": B(GT([["30", "0.04"], ["12.5", "0"]]), 4)},
    {"id": "plot-area-negative-zero", "case": "invalid", "covers": ["plot-area-positive"], "oracle": "sozlesme",
     "input": B(GT([["30", "-0"]]), 4)},
    {"id": "plot-area-negative", "case": "invalid", "covers": ["plot-area-positive"], "oracle": "sozlesme",
     "input": B(GT([["30", "-0.04"]]), 4)},
    # 32 tam basamak
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": B(GT([["100000000000000", A8], ["112000000000000", A8]]), 0),
     "expected": SONUC(DAB, [["100000000000000", A8, "78539816339744830961566084581988"],
                             ["112000000000000", A8, "98520345616575915958188496499645"]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(GT([["112000000000000", A8], ["113000000000000", A8]]), 0)},
    {"id": "integer-digits-over-far", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(GT([["10000000000000000", A8]]), 0)},
    # kesir basamağı
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": B(GT([["30.12345678", "0.04000001"]]), 8),
     "expected": SONUC(DAB, [["30.12345678", "0.04000001", "1.78171976"]])},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(GT([["30", "0.040000001"]]), 8)},
    # satırsız
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(C1, []), 4), "expected": SONUC(C1B, [])},
    {"id": "no-rows-decimals-boolean", "case": "invalid", "covers": ["decimals-range", "no-rows"],
     "oracle": "sozlesme", "input": B(T(C1, []), True)},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(C1, []), 4, "dbh", "alan")},
    {"id": "no-rows-output-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(C1B, []), 4)},
    # uçlar
    {"id": "exact-names", "case": "edge", "covers": ["exact-names", "unnamed-columns"], "oracle": "exact-names",
     "input": B(T(CN, RN), 4, " ", "A"), "expected": SONUC(CN + [YENI], EK(RN, ["1.7671", "0.3068"]))},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": B(T(CF, RF), 4), "expected": SONUC(CF + [YENI], EK(RF, ["1.7671", "1.7671", "1.7671"]))},
    {"id": "zero-after-rounding", "case": "edge", "covers": ["plot-area-positive", "zero-after-rounding"],
     "oracle": "zero-after-rounding", "input": B(GT(RZ), 4),
     "expected": SONUC(DAB, EK(RZ, ["0.0000", "0.0000", "0.0000", "0.0008"]))},
    {"id": "large-value-exact", "case": "edge", "covers": ["large-value-exact"], "oracle": "large-value-exact",
     "input": B(GT([["1000000", "0.25"]]), 8), "expected": SONUC(DAB, [["1000000", "0.25", "314159265.35897932"]])},
    # önkoşullar ve şema
    {"id": "same-column", "case": "invalid", "oracle": "sozlesme", "input": B(GT(R1D), 4, "dbh", "dbh")},
    {"id": "case-mismatch", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": B(GT(R1D), 4, "DBH", "alan_ha")},
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme", "input": B(T(DAB, [["30", "0.04", ""]]), 4)},
    {"id": "cell-trailing-space", "case": "invalid", "oracle": "sozlesme", "input": B(GT([["30 ", "0.04"]]), 4)},
    {"id": "cell-exponent", "case": "invalid", "oracle": "sozlesme", "input": B(GT([["30", "4e-2"]]), 4)},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": B(GT([["30", "0.04"], ["12.5", "0.04", "x"]]), 4)},
    {"id": "duplicate-column-names", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["dbh", "alan_ha", "alan_ha"], [["30", "0.04", "0.04"]]), 4)},
    {"id": "missing-plot-area-column", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": GT(R1D), "diameter_column": "dbh", "decimals": 4}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**B(GT(R1D), 4), "baf": "4"}},
]
