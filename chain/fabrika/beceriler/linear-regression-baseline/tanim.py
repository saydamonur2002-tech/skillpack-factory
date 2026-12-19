from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "linear-regression-baseline"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Fit an exact ordinary least squares line y = a + b*x with R squared, optionally per group, and append "
            "fitted value, residual, slope, intercept and R squared columns to the shared table. Use it for energy baselines.")
GOVDE = (
    "İki sayı sütunu (`x_column` bağımsız, `y_column` bağımlı) için, isteğe bağlı `group_column` grubu başına, en "
    "küçük kareler doğrusunu y = a + b·x ve belirleme katsayısı R²'yi kesin kesirle hesaplar; her satıra sırasıyla "
    "`y_hat`, `residual` (y − ŷ), `slope`, `intercept`, `r_squared` sütunlarını ekler. Diğer sütunlar ve satır "
    "sırası değişmez. Kaynak: sıradan en küçük kareler basit doğrusal regresyon ve R² tanımları (NIST/SEMATECH "
    "e-Handbook, Bölüm 4).\n\n"
    "Girdi: `table`, `x_column`, `y_column`, `decimals` (0–8 JSON tam sayısı; `2.0`, `\"2\"`, `true` geçersiz) "
    "zorunlu; `group_column` isteğe bağlı ve `null` olamaz; başka alan yok.\n\n"
    "- Hesap grup başına: x̄, ȳ; Sxx = Σ(x − x̄)², Sxy = Σ(x − x̄)(y − ȳ), Syy = Σ(y − ȳ)²; b = Sxy/Sxx; "
    "a = ȳ − b·x̄; ŷ = a + b·x; kalıntı yuvarlanmamış ŷ'den; Syy > 0 ise R² = Sxy²/(Sxx·Syy), Syy = 0 ise "
    "`r_squared` boş metin. Kayan nokta ve ara yuvarlama yok.\n"
    "- Beş değer ayrı ayrı `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır, tam o "
    "kadar basamakla yazılır (`decimals` 0'da nokta yok); `-0` yazılmaz. Yuvarlanmış değerin tam kısmı 32 "
    "basamağı aşarsa girdi geçersizdir.\n"
    "- Grup anahtarı birebir dizgi eşitliğidir (`A`, `a`, `A `, `\"\"`, `\" \"` ayrı gruplar); grup hücresi "
    "denetlenmez. Her grupta n ≥ 2 ve x'ler sayısal değerce hepsi eşit olmamalıdır; aksi bütün girdiyi "
    "geçersiz yapar. Bütün y'leri eşit grup geçerlidir (b = 0, a = ȳ, R² boş).\n\n"
    "Önkoşullar: x ve y hücreleri ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` "
    "sıfırdır); boş, boşluklu, `+5`, `.5`, `1e3`, `5,2` geçersiz. Adı geçen sütunlar tabloda var ve birbirinden "
    "farklı; beş çıkış adından biri tabloda varsa girdi geçersiz (`Slope` farklı addır). Her satır başlık "
    "genişliğinde. Kurala uymayan tek hücre ya da tek geçersiz grup bütün girdiyi INVALID_INPUT yapar. Satırsız "
    "tablo: yalnız beş sütun adı eklenir; `decimals` ve ad kuralları yine denetlenir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "x_column", "y_column", "decimals"],
    "description": "Gözlem tablosu, x ve y sütun adları, isteğe bağlı grup sütunu ve çıkış kesir basamağı.",
    "properties": {
        "table": TABLO, "x_column": SUTUN_ADI, "y_column": SUTUN_ADI, "group_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["grouped", "no-group"]
SINIRLAR = ["constant-x", "decimals-range", "fraction-digits-max", "group-size-min", "integer-digits-max", "no-rows"]
UCLAR = ["constant-y", "duplicate-observations", "equal-decimal-forms", "exact-group-key", "exact-names",
         "half-up-tie", "negative-zero", "residual-from-exact"]
KAPSAM = {
    "no-group": "Grup sütunu yok: bütün tablo tek doğru (üretim → kWh); adı geçmeyen sütunlar aynen taşınır.",
    "grouped": "İki grup araya karışık satırlarda; her satır kendi grubunun doğrusuyla, sıra korunur.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9, -1, `\"2\"`, `true` INVALID_INPUT (`2.0` JCS'de `2` "
                      "olur; vektörle sınanamaz).",
    "group-size-min": "n = 2 (grupta ve grupsuz) geçerli, R² = 1; n = 1 olan tek grup ya da tek satırlı grupsuz "
                      "tablo INVALID_INPUT.",
    "constant-x": "Grubun x'leri `04` ve `4.0` (sayısal eşit) INVALID_INPUT; 0.00000001 farklı x'ler geçerli.",
    "fraction-digits-max": "8 kesir basamaklı x ve y hücreleri geçerli; x ya da y hücresinde 9 kesir basamağı "
                           "INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı eğim ve tahmin geçerli (N.4 → N); eğim 33 basamak ya da N.5'in "
                          "yuvarlanıp 10^32 olması INVALID_INPUT.",
    "no-rows": "Satırsız tablo (grupsuz ve gruplu): yalnız beş ad eklenir; satırsızken `decimals` 9 ve çıkış adı "
               "çakışması INVALID_INPUT.",
    "constant-y": "Bütün y'leri eşit gruplar (`-0`, `0`, `0.0` ve `5`, `5`, `5.00`): eğim 0, kesişim ȳ, kalıntı "
                  "0, `r_squared` boş metin.",
    "duplicate-observations": "Aynı (x, y) çifti iki satırda: her satır ayrı gözlem, ayıklanmaz.",
    "equal-decimal-forms": "`001`, `2.0`, `03.00`, `-0`, `02.0` sayısal değeriyle hesaplanır; hücreler olduğu "
                           "gibi kalır.",
    "exact-group-key": "`A`, `a`, `A `, boş ve tek boşluk beş ayrı grup; her birinin eğimi farklı.",
    "exact-names": "`kwh` ile `kWh` ayrı sütun; tek boşluk `\" \"` y sütun adı olarak eşlenir; `Slope` adlı "
                   "girdi sütunu çakışma değildir.",
    "half-up-tie": "Tam yarılar sıfırdan uzağa: eğim 1.5 → 2, ŷ −1.5 → −2, kesişim 0.5 → 1, kalıntı −0.5 → −1, "
                   "R² 0.5 → 1 (`decimals` 0).",
    "negative-zero": "Sıfıra yuvarlanan negatif kesişim, tahmin ve kalıntılar `0` / `0.0` yazılır, `-0` değil.",
    "residual-from-exact": "Kalıntı kesin ŷ'den: ŷ 1.25 (`1.3` yazılır), y 1.3 → kalıntı 0.05 → `0.1`; "
                           "yuvarlanmış ŷ'den hesaplansa `0.0` çıkardı.",
}
ORNEK_GECERLI = "grouped"
ORNEK_GECERSIZ = "group-size-one"
OGRETI = ("Basit doğrusal regresyon grup başına kesin kesirle kurulur: eğim Sxy/Sxx, kesişim ȳ − b·x̄, tahmin "
          "a + b·x, kalıntı y − ŷ (yuvarlanmamış tahminden), R² = Sxy²/(Sxx·Syy). Beş değer yalnız sonda, ayrı ayrı "
          "`half_up` ile yuvarlanır. Tek gözlemli ya da x'leri hep eşit bir grup bütün girdiyi geçersiz kılar; "
          "y'leri hep eşit grupta doğru vardır ama R² boş kalır.")
KAYNAK = ("Formüller: sıradan en küçük kareler basit doğrusal regresyon ve belirleme katsayısı tanımları "
          "(NIST/SEMATECH e-Handbook of Statistical Methods, Bölüm 4 Process Modeling; ABD hükümeti yayını, kamu "
          "malı). Beklenen değerler beceri koşusundan önce elle, sapma çarpımları toplamıyla hesaplandı; yalnız "
          "aritmetik denetimi için ayrı bir kesin kesir hesabıyla karşılaştırıldı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: her grup için x̄, ȳ, sapmalar dx = x − x̄, dy = y − ȳ; Sxx = Σdx², Sxy = Σdx·dy, Syy = Σdy²;
b = Sxy/Sxx, a = ȳ − b·x̄, ŷ = a + b·x, e = y − ŷ (kesin), R² = Sxy²/(Sxx·Syy). Sonra her değer ayrı ayrı
`decimals` basamağına half_up (tam yarıda sıfırdan uzağa) yuvarlanır; `-0` yerine `0` yazılır. Çıkış sütunları
girdi sütunlarından sonra `y_hat`, `residual`, `slope`, `intercept`, `r_squared` sırasıyladır.

Sınanmadı: decimals 2.0 JCS'de 2 olur; vektörle sınanamaz (vektör dosyası RFC 8785 ile yazılır, girdi geçerli
decimals 2'ye döner).

Varsayımlar: yok; her vektör sözleşmede açıkça yazılı bir kurala dayanır. Sözleşmenin sessiz kaldığı noktalar
için vektör yazılmadı.

## no-group
Sütunlar ay, uretim (x), kwh (y), not; decimals 3. not sütunundaki `-`, boş, `abc`, `x`, `1e3` denetlenmez.
x: 2, 4, 6, 8, 10; y: 15, 22, 34, 38, 51. x̄ = 6, ȳ = 160/5 = 32.
dx: −4, −2, 0, 2, 4 → Sxx = 40. dy: −17, −10, 2, 6, 19 → Sxy = 68 + 20 + 0 + 12 + 76 = 176;
Syy = 289 + 100 + 4 + 36 + 361 = 790.
b = 176/40 = 4.4 → `4.400`; a = 32 − 4.4·6 = 5.6 → `5.600`; R² = 176²/(40·790) = 30976/31600 = 0.980253… → `0.980`.
ŷ: 14.4, 23.2, 32.0, 40.8, 49.6 → `14.400`, `23.200`, `32.000`, `40.800`, `49.600`.
e: 0.6, −1.2, 2.0, −2.8, 1.4 → `0.600`, `-1.200`, `2.000`, `-2.800`, `1.400` (Σe = 0).

## grouped
Sütunlar hat, x, y; group_column hat; decimals 2. Satır sırası: H1, H2, H1, H1, H2, H1, H2.
- H1 (1,3), (2,5), (3,4), (4,8): x̄ = 2.5, ȳ = 5; dx −1.5, −0.5, 0.5, 1.5 → Sxx = 5; dy −2, 0, −1, 3 →
  Sxy = 3 + 0 − 0.5 + 4.5 = 7; Syy = 14. b = 1.4 → `1.40`; a = 5 − 3.5 = 1.5 → `1.50`; R² = 49/70 = 0.7 → `0.70`.
  ŷ 2.9, 4.3, 5.7, 7.1; e 0.1, 0.7, −1.7, 0.9.
- H2 (10,100), (20,90), (30,95): x̄ = 20, ȳ = 95; Sxx = 200; dy 5, −5, 0 → Sxy = −50; Syy = 50.
  b = −0.25 → `-0.25`; a = 95 + 0.25·20 = 100 → `100.00`; R² = 2500/(200·50) = 0.25 → `0.25`.
  ŷ 97.5, 95, 92.5; e 2.5, −5, 2.5.

## decimals-zero
x 0, 1, 2; y 0, 1, 3; decimals 0. x̄ = 1, ȳ = 4/3; Sxx = 2; dy −4/3, −1/3, 5/3 → Sxy = 3; Syy = 42/9 = 14/3.
b = 1.5 → tam yarı → `2`; a = 4/3 − 3/2 = −1/6 → `0` (eksi sıfır yazılmaz); R² = 9/(2·14/3) = 27/28 = 0.964… → `1`.
ŷ: −1/6 → `0`; 4/3 → `1`; 17/6 = 2.83… → `3`. e: 1/6 → `0`; −1/3 → `0`; 1/6 → `0`. Ondalık nokta yazılmaz.

## decimals-eight
x 0, 1, 2; y 0, 0, 1; decimals 8. x̄ = 1, ȳ = 1/3; Sxx = 2; dy −1/3, −1/3, 2/3 → Sxy = 1; Syy = 2/3.
b = 0.5 → `0.50000000`; a = 1/3 − 1/2 = −1/6 = −0.16666666|66… → `-0.16666667`; R² = 1/(2·2/3) = 0.75 →
`0.75000000`. ŷ: −1/6 → `-0.16666667`; 1/3 → `0.33333333`; 5/6 = 0.83333333|33… → `0.83333333`.
e: 1/6 → `0.16666667`; −1/3 → `-0.33333333`; 1/6 → `0.16666667`.

## group-size-two
Sütunlar g, x, y; decimals 2. Satırlar P, Q, Q, P, Q.
- P (1,10), (3,4): n = 2; b = (4 − 10)/(3 − 1) = −3 → `-3.00`; a = 10 + 3 = 13 → `13.00`; ŷ 10, 4 (kalıntı 0);
  R² = 1 → `1.00`.
- Q (0,0), (1,1), (2,1): x̄ = 1, ȳ = 2/3; Sxx = 2; dy −2/3, 1/3, 1/3 → Sxy = 1; Syy = 6/9 = 2/3.
  b = 0.5 → `0.50`; a = 1/6 = 0.1666… → `0.17`; R² = 1/(2·2/3) = 0.75 → `0.75`.
  ŷ: 1/6 → `0.17`, 2/3 → `0.67`, 7/6 = 1.1666… → `1.17`. e: −1/6 → `-0.17`, 1/3 → `0.33`, −1/6 → `-0.17`.

## no-group-two-rows
x 5, 5.5; y 7, 8; decimals 1. b = 1/0.5 = 2 → `2.0`; a = 7 − 10 = −3 → `-3.0`; ŷ 7, 8 → `7.0`, `8.0`; e `0.0`;
R² = 1 → `1.0` (n = 2, iki farklı y).

## constant-x-near
x `4`, `4.00000001`; y `0.00000001`, `0.00000003` (x ve y'de 8 kesir basamağı); decimals 8.
Sxx ≠ 0 (x'ler 0.00000001 farklı). b = 0.00000002/0.00000001 = 2 → `2.00000000`;
a = 0.00000001 − 2·4 = −7.99999999 → `-7.99999999`; ŷ(4) = 0.00000001, ŷ(4.00000001) = 0.00000003 → aynı yazım;
e `0.00000000`; R² = 1 → `1.00000000`.

## integer-digits-max
N = 99999999999999999999999999999999 (32 dokuz). x 0, 1; y 0, N.4; decimals 0.
b = N.4 → `N` (0.4 < 0.5); a = 0 → `0`; ŷ 0 → `0`, N.4 → `N`; e `0`, `0`; R² = 1 → `1`. 32 tam basamak geçerli.
Geçersiz komşular: x 0, 0.5; y 0, N → b = 2N (33 basamak) → INVALID_INPUT. x 0, 1; y 0, N.5 → b = N.5 → half_up
→ N + 1 = 10^32 (33 basamak) → INVALID_INPUT.

## no-rows
columns [g, x, y], rows [] → columns [g, x, y, y_hat, residual, slope, intercept, r_squared], rows []; grupsuz ve
`group_column` g ile aynı. Satırsızken `decimals` 9 ve tabloda `r_squared` sütunu → INVALID_INPUT.

## half-up-tie
(a) x −1, 0, 1; y −1.5, 0, 1.5; decimals 0. x̄ = 0, ȳ = 0; Sxx = 2; Sxy = 1.5 + 1.5 = 3; b = 1.5 → `2`; a = 0 → `0`;
ŷ −1.5 → `-2`, 0 → `0`, 1.5 → `2`; e `0`; R² = 1 → `1`.
(b) x 0, 0, 1, 1; y 0, 1, 1, 2; decimals 0. x̄ = 0.5, ȳ = 1; dx −0.5, −0.5, 0.5, 0.5; dy −1, 0, 0, 1 →
Sxx = 1, Sxy = 1, Syy = 2. b = 1 → `1`; a = 0.5 → `1`; ŷ 0.5, 0.5, 1.5, 1.5 → `1`, `1`, `2`, `2`;
e −0.5, 0.5, −0.5, 0.5 → `-1`, `1`, `-1`, `1`; R² = 1/(1·2) = 0.5 → `1`. Hepsi tam yarı.
İkinci satırda yazılı ŷ + e = 2 ≠ y = 1 (kalıntı kesin ŷ'den; sözleşmede izin verilen sapma).

## constant-y
Sütunlar g, x, y; decimals 2. Satırlar s, t, s, t, s, t.
- s: x 1, 2, 3; y `-0`, `0`, `0.0` → bütün y'ler 0, Syy = 0. b = 0 → `0.00`; a = 0 → `0.00`; ŷ `0.00`;
  e `0.00`; R² tanımsız → `""`.
- t: x 0, 10, 20; y `5`, `5`, `5.00` → Syy = 0. b = 0 → `0.00`; a = 5 → `5.00`; ŷ `5.00`; e `0.00`; R² `""`.

## residual-from-exact
x 0, 1, 2; y 1.0, 1.3, 1.45; decimals 1. x̄ = 1, ȳ = 3.75/3 = 1.25; dy −0.25, 0.05, 0.2 →
Sxy = 0.25 + 0.2 = 0.45; Sxx = 2; Syy = 0.0625 + 0.0025 + 0.04 = 0.105.
b = 0.225 → `0.2`; a = 1.25 − 0.225 = 1.025 → `1.0`; R² = 0.2025/0.21 = 0.964… → `1.0`.
ŷ: 1.025 → `1.0`; 1.25 → tam yarı → `1.3`; 1.475 → `1.5`.
e (kesin ŷ'den): 1.0 − 1.025 = −0.025 → `0.0` (eksi sıfır yazılmaz); 1.3 − 1.25 = 0.05 → tam yarı → `0.1`;
1.45 − 1.475 = −0.025 → `0.0`. Yuvarlanmış ŷ'den hesaplansa 2. satır `0.0`, 3. satır `-0.1` çıkardı.

## equal-decimal-forms
Sütunlar `kWh` (metin), `kwh` (x), tek boşluk `" "` (y), `Slope` (metin); decimals 2.
x `001`, `2.0`, `03.00` = 1, 2, 3; y `-0`, `02.0`, `4.00` = 0, 2, 4. Tam doğru: b = 2 → `2.00`; a = −2 → `-2.00`;
ŷ 0, 2, 4 → `0.00`, `2.00`, `4.00`; e `0.00`; R² = 1 → `1.00`. `kWh` ve `Slope` sütunlarındaki `a`, boş, `1e3`,
`zz`, `x` denetlenmez ve aynen kalır; `Slope` çıkış adı `slope` ile çakışmaz.

## exact-group-key
Sütunlar g, x, y; decimals 0. Gruplar `A`, `a`, `A `, boş, tek boşluk; her biri (0, 0) ve (1, k), k = 1 … 5.
n = 2: b = k, a = 0, ŷ = y, e = 0, R² = 1. Eğimler sırasıyla `1`, `2`, `3`, `4`, `5`. Gruplar birleştirilse
(kırpma ya da harf duyarsızlığıyla) eğimler farklı çıkardı.

## duplicate-observations
x 1, 1, 2, 3; y 2, 2, 4, 4 (ilk iki satır aynı çift); decimals 2. x̄ = 7/4, ȳ = 3.
dx −3/4, −3/4, 1/4, 5/4 → Sxx = 9/16 + 9/16 + 1/16 + 25/16 = 44/16 = 11/4. dy −1, −1, 1, 1 →
Sxy = 3/4 + 3/4 + 1/4 + 5/4 = 3; Syy = 4.
b = 3/(11/4) = 12/11 = 1.0909… → `1.09`; a = 3 − (12/11)(7/4) = 3 − 21/11 = 12/11 → `1.09`;
R² = 9/((11/4)·4) = 9/11 = 0.8181… → `0.82`.
ŷ: 24/11 = 2.1818… → `2.18` (iki kez); 36/11 = 3.2727… → `3.27`; 48/11 = 4.3636… → `4.36`.
e: −2/11 = −0.1818… → `-0.18` (iki kez); 8/11 = 0.7272… → `0.73`; −4/11 = −0.3636… → `-0.36`.
Yinelenen satır ayıklansa eğim 1 çıkardı.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731


def B(tablo, x, y, ondalik, grup=None, **ek):
    girdi = {"table": tablo, "x_column": x, "y_column": y, "decimals": ondalik}
    if grup is not None:
        girdi["group_column"] = grup
    girdi.update(ek)
    return girdi


CIKIS = ["y_hat", "residual", "slope", "intercept", "r_squared"]
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar + CIKIS, satirlar)}  # noqa: E731
EK = lambda satirlar, ekler: [s + e for s, e in zip(satirlar, ekler)]  # noqa: E731
N = "9" * 32
GXY = ["g", "x", "y"]
XY = ["x", "y"]

URETIM = [["Oca", "2", "15", "-"], ["Sub", "4", "22", ""], ["Mar", "6", "34", "abc"], ["Nis", "8", "38", "x"],
          ["May", "10", "51", "1e3"]]
HATLAR = [["H1", "1", "3"], ["H2", "10", "100"], ["H1", "2", "5"], ["H1", "3", "4"], ["H2", "20", "90"],
          ["H1", "4", "8"], ["H2", "30", "95"]]
H1 = ["1.40", "1.50", "0.70"]
H2 = ["-0.25", "100.00", "0.25"]
IKILI = [["P", "1", "10"], ["Q", "0", "0"], ["Q", "1", "1"], ["P", "3", "4"], ["Q", "2", "1"]]
P = ["-3.00", "13.00", "1.00"]
Q = ["0.50", "0.17", "0.75"]
SABIT_Y = [["s", "1", "-0"], ["t", "0", "5"], ["s", "2", "0"], ["t", "10", "5"], ["s", "3", "0.0"],
           ["t", "20", "5.00"]]
ANAHTAR = [["A", "0", "0"], ["a", "0", "0"], ["A ", "0", "0"], ["", "0", "0"], [" ", "0", "0"],
           ["A", "1", "1"], ["a", "1", "2"], ["A ", "1", "3"], ["", "1", "4"], [" ", "1", "5"]]
ADLAR = ["kWh", "kwh", " ", "Slope"]
BICIM = [["a", "001", "-0", "x"], ["", "2.0", "02.0", "1e3"], ["zz", "03.00", "4.00", ""]]
YINELENEN = [["1", "2"], ["1", "2"], ["2", "4"], ["3", "4"]]
# geçersiz vektörlerin tabanı: A (1,2), (2,3), (3,5); B (0,1), (8,0) — kendisi geçerli bir girdidir
TABAN = [["A", "1", "2"], ["B", "0", "1"], ["A", "2", "3"], ["A", "3", "5"], ["B", "8", "0"]]


def taban(degis=None, sutunlar=None):
    satirlar = [list(s) for s in TABAN]
    for (i, j), deger in (degis or {}).items():
        satirlar[i][j] = deger
    return T(sutunlar or GXY, satirlar)


VEKTORLER = [
    {"id": "no-group", "case": "typical", "covers": ["no-group"], "oracle": "no-group",
     "input": B(T(["ay", "uretim", "kwh", "not"], URETIM), "uretim", "kwh", 3),
     "expected": SONUC(["ay", "uretim", "kwh", "not"], EK(URETIM, [
         ["14.400", "0.600", "4.400", "5.600", "0.980"], ["23.200", "-1.200", "4.400", "5.600", "0.980"],
         ["32.000", "2.000", "4.400", "5.600", "0.980"], ["40.800", "-2.800", "4.400", "5.600", "0.980"],
         ["49.600", "1.400", "4.400", "5.600", "0.980"]]))},
    {"id": "grouped", "case": "typical", "covers": ["grouped"], "oracle": "grouped",
     "input": B(T(["hat", "x", "y"], HATLAR), "x", "y", 2, "hat"),
     "expected": SONUC(["hat", "x", "y"], EK(HATLAR, [
         ["2.90", "0.10"] + H1, ["97.50", "2.50"] + H2, ["4.30", "0.70"] + H1, ["5.70", "-1.70"] + H1,
         ["95.00", "-5.00"] + H2, ["7.10", "0.90"] + H1, ["92.50", "2.50"] + H2]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "negative-zero"],
     "oracle": "decimals-zero",
     "input": B(T(XY, [["0", "0"], ["1", "1"], ["2", "3"]]), "x", "y", 0),
     "expected": SONUC(XY, [["0", "0", "0", "0", "2", "0", "1"], ["1", "1", "1", "0", "2", "0", "1"],
                            ["2", "3", "3", "0", "2", "0", "1"]])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-eight",
     "input": B(T(XY, [["0", "0"], ["1", "0"], ["2", "1"]]), "x", "y", 8),
     "expected": SONUC(XY, [
         ["0", "0", "-0.16666667", "0.16666667", "0.50000000", "-0.16666667", "0.75000000"],
         ["1", "0", "0.33333333", "-0.33333333", "0.50000000", "-0.16666667", "0.75000000"],
         ["2", "1", "0.83333333", "0.16666667", "0.50000000", "-0.16666667", "0.75000000"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(taban(), "x", "y", 9, "g")},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(taban(), "x", "y", -1, "g")},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(taban(), "x", "y", "2", "g")},
    {"id": "decimals-bool", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(taban(), "x", "y", True, "g")},
    {"id": "group-size-two", "case": "boundary", "covers": ["group-size-min"], "oracle": "group-size-two",
     "input": B(T(GXY, IKILI), "x", "y", 2, "g"),
     "expected": SONUC(GXY, EK(IKILI, [["10.00", "0.00"] + P, ["0.17", "-0.17"] + Q, ["0.67", "0.33"] + Q,
                                       ["4.00", "0.00"] + P, ["1.17", "-0.17"] + Q]))},
    {"id": "no-group-two-rows", "case": "boundary", "covers": ["group-size-min"], "oracle": "no-group-two-rows",
     "input": B(T(XY, [["5", "7"], ["5.5", "8"]]), "x", "y", 1),
     "expected": SONUC(XY, [["5", "7", "7.0", "0.0", "2.0", "-3.0", "1.0"],
                            ["5.5", "8", "8.0", "0.0", "2.0", "-3.0", "1.0"]])},
    {"id": "group-size-one", "case": "invalid", "covers": ["group-size-min"], "oracle": "sozlesme",
     "input": B(T(GXY, TABAN[:4]), "x", "y", 2, "g")},
    {"id": "single-row-no-group", "case": "invalid", "covers": ["group-size-min"], "oracle": "sozlesme",
     "input": B(T(XY, [["1", "2"]]), "x", "y", 2)},
    {"id": "constant-x-near", "case": "boundary", "covers": ["constant-x", "fraction-digits-max"],
     "oracle": "constant-x-near",
     "input": B(T(XY, [["4", "0.00000001"], ["4.00000001", "0.00000003"]]), "x", "y", 8),
     "expected": SONUC(XY, [
         ["4", "0.00000001", "0.00000001", "0.00000000", "2.00000000", "-7.99999999", "1.00000000"],
         ["4.00000001", "0.00000003", "0.00000003", "0.00000000", "2.00000000", "-7.99999999", "1.00000000"]])},
    {"id": "constant-x-forms", "case": "invalid", "covers": ["constant-x"], "oracle": "sozlesme",
     "input": B(taban({(1, 1): "04", (4, 1): "4.0"}), "x", "y", 2, "g")},
    {"id": "x-nine-fraction-digits", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(taban({(2, 1): "2.000000001"}), "x", "y", 2, "g")},
    {"id": "y-nine-fraction-digits", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(taban({(3, 2): "5.000000001"}), "x", "y", 2, "g")},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": B(T(XY, [["0", "0"], ["1", N + ".4"]]), "x", "y", 0),
     "expected": SONUC(XY, [["0", "0", "0", "0", N, "0", "1"], ["1", N + ".4", N, "0", N, "0", "1"]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(XY, [["0", "0"], ["0.5", N]]), "x", "y", 0)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": B(T(XY, [["0", "0"], ["1", N + ".5"]]), "x", "y", 0)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(GXY, []), "x", "y", 2), "expected": SONUC(GXY, [])},
    {"id": "no-rows-grouped", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(GXY, []), "x", "y", 8, "g"), "expected": SONUC(GXY, [])},
    {"id": "no-rows-decimals-nine", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": B(T(GXY, []), "x", "y", 9, "g")},
    {"id": "no-rows-name-clash", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(GXY + ["r_squared"], []), "x", "y", 2, "g")},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": B(T(XY, [["-1", "-1.5"], ["0", "0"], ["1", "1.5"]]), "x", "y", 0),
     "expected": SONUC(XY, [["-1", "-1.5", "-2", "0", "2", "0", "1"], ["0", "0", "0", "0", "2", "0", "1"],
                            ["1", "1.5", "2", "0", "2", "0", "1"]])},
    {"id": "half-up-tie-all", "case": "edge", "covers": ["half-up-tie", "residual-from-exact"],
     "oracle": "half-up-tie",
     "input": B(T(XY, [["0", "0"], ["0", "1"], ["1", "1"], ["1", "2"]]), "x", "y", 0),
     "expected": SONUC(XY, [["0", "0", "1", "-1", "1", "1", "1"], ["0", "1", "1", "1", "1", "1", "1"],
                            ["1", "1", "2", "-1", "1", "1", "1"], ["1", "2", "2", "1", "1", "1", "1"]])},
    {"id": "constant-y", "case": "edge", "covers": ["constant-y", "equal-decimal-forms"], "oracle": "constant-y",
     "input": B(T(GXY, SABIT_Y), "x", "y", 2, "g"),
     "expected": SONUC(GXY, EK(SABIT_Y, [
         ["0.00", "0.00", "0.00", "0.00", ""], ["5.00", "0.00", "0.00", "5.00", ""],
         ["0.00", "0.00", "0.00", "0.00", ""], ["5.00", "0.00", "0.00", "5.00", ""],
         ["0.00", "0.00", "0.00", "0.00", ""], ["5.00", "0.00", "0.00", "5.00", ""]]))},
    {"id": "residual-from-exact", "case": "edge", "covers": ["negative-zero", "residual-from-exact"],
     "oracle": "residual-from-exact",
     "input": B(T(XY, [["0", "1.0"], ["1", "1.3"], ["2", "1.45"]]), "x", "y", 1),
     "expected": SONUC(XY, [["0", "1.0", "1.0", "0.0", "0.2", "1.0", "1.0"],
                            ["1", "1.3", "1.3", "0.1", "0.2", "1.0", "1.0"],
                            ["2", "1.45", "1.5", "0.0", "0.2", "1.0", "1.0"]])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms", "exact-names"],
     "oracle": "equal-decimal-forms",
     "input": B(T(ADLAR, BICIM), "kwh", " ", 2),
     "expected": SONUC(ADLAR, EK(BICIM, [["0.00", "0.00", "2.00", "-2.00", "1.00"],
                                         ["2.00", "0.00", "2.00", "-2.00", "1.00"],
                                         ["4.00", "0.00", "2.00", "-2.00", "1.00"]]))},
    {"id": "exact-group-key", "case": "edge", "covers": ["exact-group-key"], "oracle": "exact-group-key",
     "input": B(T(GXY, ANAHTAR), "x", "y", 0, "g"),
     "expected": SONUC(GXY, EK(ANAHTAR, [[s[2], "0", str(k), "0", "1"]
                                         for s, k in zip(ANAHTAR, [1, 2, 3, 4, 5, 1, 2, 3, 4, 5])]))},
    {"id": "duplicate-observations", "case": "edge", "covers": ["duplicate-observations"],
     "oracle": "duplicate-observations",
     "input": B(T(XY, YINELENEN), "x", "y", 2),
     "expected": SONUC(XY, EK(YINELENEN, [["2.18", "-0.18", "1.09", "1.09", "0.82"],
                                          ["2.18", "-0.18", "1.09", "1.09", "0.82"],
                                          ["3.27", "0.73", "1.09", "1.09", "0.82"],
                                          ["4.36", "-0.36", "1.09", "1.09", "0.82"]]))},
    # önkoşullar ve şema
    {"id": "group-column-null", "case": "invalid", "oracle": "sozlesme",
     "input": B(taban(), "x", "y", 2, group_column=None)},
    {"id": "group-same-as-x", "case": "invalid", "oracle": "sozlesme", "input": B(taban(), "x", "y", 2, "x")},
    {"id": "x-same-as-y", "case": "invalid", "oracle": "sozlesme", "input": B(taban(), "y", "y", 2, "g")},
    {"id": "unknown-x-column", "case": "invalid", "oracle": "sozlesme", "input": B(taban(), "X", "y", 2, "g")},
    {"id": "output-name-clash", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["g", "x", "y", "residual"], [s + ["0"] for s in TABAN]), "x", "y", 2, "g")},
    {"id": "y-empty-cell", "case": "invalid", "oracle": "sozlesme",
     "input": B(taban({(4, 2): ""}), "x", "y", 2, "g")},
    {"id": "x-plus-sign", "case": "invalid", "oracle": "sozlesme",
     "input": B(taban({(0, 1): "+1"}), "x", "y", 2, "g")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": B(taban(), "x", "y", 2, "g", intercept_zero=True)},
]
