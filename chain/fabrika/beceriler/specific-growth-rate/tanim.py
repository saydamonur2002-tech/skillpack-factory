from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "specific-growth-rate"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the specific growth rate SGR = 100 x (ln Wf - ln Wi) / t in percent per day for each row "
            "from initial weight, final weight and days, and append it as column sgr. Use it for fish growth reports.")
GOVDE = (
    "Her satırda başlangıç ağırlığı (Wi), son ağırlık (Wf) ve gün sayısından (t) spesifik büyüme oranını "
    "SGR = 100 × (ln Wf − ln Wi) / t (%/gün) hesaplar ve sabit adlı `sgr` sütunu olarak tablonun sonuna ekler. "
    "Kaynak: W. E. Ricker (1975), Bulletin of the Fisheries Research Board of Canada 191, anlık büyüme oranı "
    "G = (ln w2 − ln w1) / (t2 − t1); SGR bunun yüz katıdır.\n\n"
    "Girdi: `table`, `initial_weight_column`, `final_weight_column`, `days_column` ve `decimals` (0–8 JSON tam "
    "sayısı); hepsi zorunlu, başka alan yok; üç sütun adı birbirinden farklı.\n\n"
    "Birimler: Wi ve Wf aynı birimde ağırlık, t gün, `sgr` %/gün. Beceri birim dönüşümü yapmaz ve birimi "
    "denetleyemez.\n\n"
    "Değerler: ondalık metin (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; baştaki sıfırlar geçerli; `-0` "
    "sıfırdır). Wi > 0 ve Wf > 0 (`0`, `-0` geçersiz); Wf < Wi eksi SGR, Wf = Wi sıfır verir. t tam sayı değerli "
    "(`30.0` = 30, `30.5` geçersiz) ve ≥ 1. Boş, boşluklu, `+10`, `.5`, `10.`, `10,5`, `1e2`, `NaN` geçersiz; "
    "adı geçmeyen sütunlar denetlenmez.\n\n"
    "Hesap yolu: kayan nokta yok; girdi kesin Decimal; bağlam prec=50, ROUND_HALF_EVEN, Emin=-999999, "
    "Emax=999999; sırayla L1 = ln Wf, L2 = ln Wi, d = L1 − L2, n = 100 × d, S50 = n / t; S50 en sonda "
    "`decimals` kesir basamağına ROUND_HALF_UP ile (tam yarıda sıfırdan uzağa) yuvarlanır. Her zaman tam "
    "`decimals` kesir basamağı yazılır (0 ise nokta yok); eksi değer `-` ile, sıfıra yuvarlanan eksi değer "
    "`0.000` olarak yazılır, `-0.000` ve `0E-…` yazılmaz. Yuvarlanmış SGR'nin tam kısmı 32 basamağı aşarsa ya da "
    "bağlamda InvalidOperation/Overflow doğarsa girdi geçersizdir.\n\n"
    "Çıkış: girdi sütunları ve hücreleri değişmeden, ardından `sgr`; satır sayısı ve sırası değişmez; satırlar "
    "bağımsızdır. Tabloda `sgr` (birebir) varsa girdi geçersizdir. Ad eşleşmesi birebir dizgi eşitliğidir. "
    "Satırsız tablo: yalnız `sgr` adı eklenir; `decimals`, sütun varlığı ve ad çakışmaları yine denetlenir. "
    "Kurala uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "initial_weight_column", "final_weight_column", "days_column", "decimals"],
    "description": "Tablo, başlangıç ağırlığı, son ağırlık ve gün sütunlarının adları, kesir basamağı.",
    "properties": {
        "table": TABLO, "initial_weight_column": SUTUN_ADI, "final_weight_column": SUTUN_ADI,
        "days_column": SUTUN_ADI, "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["growth", "no-change", "weight-loss"]
SINIRLAR = ["days-integer", "days-min", "decimals-range", "digit-limits", "no-rows", "weight-positive"]
UCLAR = ["duplicate-rows", "equal-decimal-forms", "name-matching", "negative-rounding", "negative-zero",
         "scale-invariance", "unit-weight-one"]
KAPSAM = {
    "growth": "Wf > Wi: artı SGR (10 g → 25 g, 60 gün → `1.527`).",
    "weight-loss": "Wf < Wi: eksi SGR (200 g → 190 g, 14 gün → `-0.366`; 100 → 1 → `-460.52`).",
    "no-change": "Wf = Wi: d = 0, SGR `0.000` (yazımı farklı eşit ağırlıklar dahil).",
    "decimals-range": "`decimals` 0 (noktasız; 0.4888 → `0`, 0.5087 → `1`) ve 8 geçerli; 9 ve -1 (satırsız "
                      "tabloda da) INVALID_INPUT.",
    "weight-positive": "En küçük artı ağırlık `0.00000001` geçerli; Wi `0`, Wf `-0`, Wi `-1` INVALID_INPUT.",
    "days-min": "t = 1 geçerli; t `0` ve `-5` INVALID_INPUT.",
    "days-integer": "t `30.0`, `030`, `30.00000000` 30 sayılır; `30.5` ve hemen dışı `30.00000001` "
                    "INVALID_INPUT.",
    "digit-limits": "32 tam ve 8 kesir basamaklı ağırlık ve 32 basamaklı t geçerli (|SGR| ≈ 9210.34); 33 tam "
                    "basamak ya da 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `sgr` eklenir; satırsızken `sgr` çakışması, `decimals` 9 ve olmayan sütun "
               "INVALID_INPUT.",
    "unit-weight-one": "W = 1 ise ln W = 0 kesin; Wi = 1 ya da Wf = 1 satırları.",
    "negative-zero": "Sıfıra yuvarlanan eksi SGR `0.00`/`0.000`/`0` yazılır; −0.00500013 `half_up` ile `-0.01`, "
                     "−0.00499912 `0.00`.",
    "negative-rounding": "Eksi SGR'de `half_up` sıfırdan uzağa: −0.36638 → `-0.3664`, −5.79235869 → `-5.7924`.",
    "equal-decimal-forms": "`010`, `25.000`, `5.0`, `0.50`, `001`, `7.0` sayısal değeriyle hesaplanır; hücreler "
                           "olduğu gibi kalır.",
    "scale-invariance": "Aynı oranlı g, kg ve 1000 kat değerler aynı yuvarlanmış SGR'yi verir (S50 son basamakta "
                        "farklı olsa da).",
    "duplicate-rows": "Birebir aynı satırlar ve aynı grup adı ayrı ayrı hesaplanır; teklik denetimi yok.",
    "name-matching": "Yalnız boşluk adı `\" \"` geçerli ve eşlenir; `wi` ile `Wi` farklı; tablodaki `SGR` sütunu "
                     "sorun değil; adı geçmeyen sütunlardaki `x`, `abc` denetlenmez.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "initial-weight-zero"
OGRETI = ("SGR, ağırlığın doğal logaritmasının günlük artışının yüz katıdır: 100 × (ln Wf − ln Wi) / t. Hesap 50 "
          "basamaklı sabit Decimal bağlamında sözleşmedeki sırayla yapılır ve yalnız sonda bir kez `half_up` ile "
          "yuvarlanır. Ağırlıklar artı, gün sayısı en az 1 olan tam sayıdır; tek bir bozuk hücre bütün girdiyi "
          "geçersiz kılar. Sıfıra yuvarlanan eksi değer işaretsiz yazılır.")
KAYNAK = ("Tanım: W. E. Ricker, \"Computation and Interpretation of Biological Statistics of Fish Populations\", "
          "Bulletin of the Fisheries Research Board of Canada 191, Ottawa, 1975: anlık büyüme oranı "
          "G = (ln w2 − ln w1) / (t2 − t1); SGR bunun yüz katı (%/gün). Beklenen sonuçlar beceri koşusundan önce "
          "elle (logaritma seri açılımı ve ln 2, ln 10 değerleriyle) hesaplandı; yalnız aritmetik denetimi için "
          "sözleşmedeki adımlar Python `decimal` ile ayrıca izlendi (beceri kodu değil) ve sözleşmedeki elle "
          "hesaplanmış ara değerlerle karşılaştırıldı. Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: SGR = 100 × (ln Wf − ln Wi) / t; değerler ln 2 ≈ 0.69314718, ln 10 ≈ 2.30258509,
ln 2.5 ≈ 0.91629073 ve ln(1 + x) ≈ x − x²/2 + x³/3 seri açılımıyla bulundu. Her satırda S50 sözleşmedeki sırayla
(L1 = ln Wf, L2 = ln Wi, d = L1 − L2, n = 100 × d, S50 = n / t; prec 50, ROUND_HALF_EVEN) hesaplanır ve yalnız
sonda `decimals` basamağına `half_up` ile yuvarlanır. Aşağıda S50, karar basamağından üç basamak sonrasına kadar
kesilerek yazılmıştır (… sonrası atılmış basamaklardır); hiçbir satır yuvarlama sınırına bu basamaklardan daha yakın
değildir. Aritmetik ayrıca Python `decimal` ile sözleşmedeki adımlar izlenerek denetlendi; sözleşmedeki Örnek 1 ve
Örnek 2 ara değerleri bu denetimle basamak basamak aynı çıktı.

Varsayımlar ve notlar (sözleşmenin sessiz ya da sınanamaz olduğu noktalar):
- Tam yarı: ln değerleri aşkın sayılar olduğundan S50'nin `decimals` basamağında tam yarı (…5000…) düşmesi
  pratikte kurulamaz; `half_up` ile `half_even` arasındaki fark tam yarıda sınanmadı. Yalnız yarıya yakın ama yarı
  olmayan değerler (0.4888, 0.5087, −0.00500013, −0.00499912, −5.79235869) ve eksi değerde sıfırdan uzağa yön
  sınandı.
- İşlem sırası: sözleşme başka sıranın (önce Wf/Wi, ya da önce d/t) son basamakta farklı S50 verebileceğini
  söyler; bu fark 50. basamak dolayındadır ve 8 kesir basamağına yuvarlanmış çıktıda görünür bir vektör
  kurulamadı. Sıra yalnız `scale-invariance` notunda (S50'nin son basamağı farklı, çıktı aynı) gösterildi.
- 32 tam basamak sınırı ve bağlamda Overflow: sözleşmenin kendi notuna göre desen içinde |SGR| < 9300 olduğundan
  bu sınırı aşan geçerli desenli girdi yoktur; vektör yazılmadı. En büyük |SGR| `digit-limits` vektöründedir.
- `decimals` için JSON `2.0` değeri sözleşmede geçersiz sayılır, ama vectors.json JCS ile yazıldığından `2.0`
  `2`'ye dönüşür ve girdi geçerli hâle gelir; bu yüzden `2.0` ile geçersiz vektör yazılmadı. Metin `"2"` yazıldı.
- Satırsız tabloda Wi/Wf/t değer kuralları uygulanacak hücre yoktur; yalnız ad ve `decimals` kuralları sınandı.
- Sonuç `{"table": {...}}` biçimindedir; `sgr` en sona eklenir.

## example-1
Sözleşme Örnek 1, `decimals` 3.
- A: ln 25 − ln 10 = ln 2.5 ≈ 0.91629073; ×100/60 → S50 = 1.527151… → `1.527`.
- B: ln 450.5 − ln 150 = ln 3.0033… ≈ 1.09972278; ×100/90 → 1.221914… → `1.222`.
- C: ln 0.95 ≈ −0.05129329; ×100/14 → −0.366380… → `-0.366` (4. basamak 3).
- D: Wf = Wi → d = 0 → `0.000`.
- E: ln 0.99999 ≈ −1.000005×10⁻⁵; ×100/30 → −0.000033… → sıfıra yuvarlanır → `0.000` (`-0.000` değil).

## example-2
Sözleşme Örnek 2, `decimals` 2. `not` sütunundaki boş ve `?` hücreleri denetlenmez.
- X1: Wi = 1 → L2 = 0; Wf `2.71828182` (8 kesir basamağı) = e − δ, δ = 2.718281828459… − 2.71828182 ≈ 8.459×10⁻⁹;
  ln(e − δ) = 1 + ln(1 − δ/e) ≈ 1 − δ/e ≈ 1 − 3.1119×10⁻⁹ → S50 = 99.99999968… → `100.00`.
- X2: Wf = 1 → L1 = 0; −ln 0.5 = ln 2 ≈ 0.69314718; t `7.0` = 7; 69.314718/7 = 9.902102… → `9.90`.
- X3: ln 1 − ln 100 = −2 ln 10 ≈ −4.60517019; ×100/1 = −460.517… → `-460.52`.

## decimals-range
`decimals` 0, ondalık nokta yazılmaz:
- 10 → 25, t 60: 1.527… → `2`. 100 → 1, t 1: −460.517… → `-461`. 2 → 1, t 100: −ln 2 = −0.693… → `-1`.
- 1 → 1.0049, t 1: ln 1.0049 ≈ 0.0049 − 1.2005×10⁻⁵ + 3.92×10⁻⁸ = 0.00488803; ×100 = 0.48880… → `0`.
- 1 → 1.0051, t 1: ln 1.0051 ≈ 0.0051 − 1.3005×10⁻⁵ + 4.42×10⁻⁸ = 0.00508704; ×100 = 0.50870… → `1`.
- 1.0051 → 1: −0.50870… → sıfırdan uzağa `-1`. 1.0049 → 1: −0.48880… → `0` (`-0` değil).
`decimals` 8:
- 10 → 25, t 60: 1.52715121|979… → `1.52715122`.
- 150 → 450.5, t 90: 1.22191420|328… → `1.22191420` (sondaki sıfır yazılır).
- 200 → 190, t 14: −0.36638067|419… → `-0.36638067`.
- 1000 → 999.99, t 30: −0.00003333|350… → `-0.00003333`.
`decimals` 9 ve −1 şema aralığı dışında → INVALID_INPUT; satırsız tabloda `decimals` 9 da INVALID_INPUT.

## weight-positive
`decimals` 4; en küçük artı ağırlık 0.00000001 = 10⁻⁸:
- 10⁻⁸ → 2×10⁻⁸, t 1: 100 ln 2 = 69.31471… → `69.3147`.
- 1 → 10⁻⁸, t 1: −800 ln 10 = −1842.06807… → `-1842.0681`.
- 10⁻⁸ → 10⁻⁸: d = 0 → `0.0000`.
- 10⁻⁸ → 1, t 1: 1842.06807… → `1842.0681`.
Wi `0`, Wf `-0`, Wi `-1` (ln tanımsız) → INVALID_INPUT; başka satırlar geçerli olsa da.

## days-min
Wi 10, Wf 25, `decimals` 3: t `1` → 100 × 0.91629073 = 91.62907… → `91.629`; t `30.0`, `030`, `30.00000000`
(hepsi 30) → 91.629073/30 = 3.054302… → `3.054`. Hücreler olduğu gibi kalır.
t `0`, `-5` (≥ 1 değil), `30.5` ve `30.00000001` (tam sayı değil) → INVALID_INPUT.

## digit-limits
N = 32 dokuz, M = N.99999999 (desenin en büyük değeri, 10³² − 10⁻⁸), `decimals` 2:
- 10⁻⁸ → M, t 1: ln M − ln 10⁻⁸ ≈ 40 ln 10 = 92.10340372; ×100 = 9210.340… → `9210.34`.
- M → 10⁻⁸, t 1: `-9210.34`.
- N → M, t N: d ≈ 0.99999999/N ≈ 10⁻³²; S ≈ 10⁻⁶² → `0.00` (alt taşma yok, üs Emin içinde).
- 1 → N, t 1: ln N ≈ 32 ln 10 = 73.68272298; ×100 = 7368.272… → `7368.27`.
Wf 33 basamaklı tam kısım (10³²) ve Wi `1.000000001` (9 kesir basamağı) desene uymaz → INVALID_INPUT.

## no-rows
Sözleşme Örnek 3: Örnek 2 sütunları, `rows` [] → columns `id, w0, w1, t, not, sgr`, rows []. Satırsızken tabloda
`sgr` sütunu, `decimals` 9 ya da tabloda olmayan `days_column` → INVALID_INPUT.

## negative-zero
`decimals` 2:
- 100 → 99.999, t 1: ln 0.99999 ≈ −1.000005×10⁻⁵; ×100 = −0.00100000… → `0.00`.
- 1 → 0.99995, t 1: ln 0.99995 = −(5×10⁻⁵ + 1.25×10⁻⁹ + …) = −5.00012…×10⁻⁵; ×100 = −0.00500012… →
  −0.005'in hemen ötesinde → `half_up` sıfırdan uzağa `-0.01`.
- 1 → 0.99995001, t 1: ln ≈ −4.999×10⁻⁵ − 1.25×10⁻⁹ = −4.99912…×10⁻⁵; ×100 = −0.00499912… → `0.00`.
- 1000000 → 999999.99999999, t 1000: ln(1 − 10⁻¹⁴) ≈ −10⁻¹⁴; ×100/1000 ≈ −10⁻¹⁵ → `0.00`.

## negative-rounding
`decimals` 4, eksi değerlerde `half_up`:
- 200 → 190, t 14: −0.36638|067… → `-0.3664` (5. basamak 8, sıfırdan uzağa).
- 100 → 1, t 1: −460.5170|186… → `-460.5170`.
- 3 → 2, t 7: 100 ln(2/3) = −40.5465108; /7 = −5.7923|586… → `-5.7924` (yarının üstünde).
- 1 → 0.5, t 3: −69.3147181/3 = −23.1049|060… → `-23.1049`.

## equal-decimal-forms
`decimals` 3: `010` → `25.000`, t `60` = 10 → 25 → `1.527`; `5` → `5.0` eşit → `0.000`; `0.50` → `001`, t `7.0`
= 0.5 → 1, t 7 → 9.902102… → `9.902`. Hücreler yazıldığı gibi taşınır.

## scale-invariance
`decimals` 6; aynı oran 2.5 üç birimde: 10 → 25, 0.01 → 0.025, 10000 → 25000, t 60 → hepsi 1.527151|219… →
`1.527151`. Not: 10000 → 25000 satırında L1 ve L2 ayrı ayrı 50 basamağa yuvarlandığından S50 son basamakta
(10⁻⁴⁹ düzeyinde) öteki iki satırdan farklıdır; yuvarlanmış çıktı aynıdır.

## duplicate-rows
`decimals` 3: iki birebir aynı A satırı (10 → 25, t 60) ikisi de `1.527`; üçüncü A satırı 10 → 12, t 30:
ln 1.2 ≈ 0.18232156; ×100/30 = 0.607738… → `0.608`. Satır sayısı ve sırası değişmez.

## name-matching
Sütunlar `" "`, `Wi`, `wi`, `SGR`, `t`; `initial_weight_column` `" "`, `final_weight_column` `Wi`, `days_column`
`t`, `decimals` 2. Satır: `" "` = 10, `Wi` = 25, `wi` = `x`, `SGR` = `abc`, `t` = 60 → 1.527… → `1.53`.
`wi` ve `SGR` adı geçmeyen sütunlardır, denetlenmez; `SGR` `sgr` ile çakışmaz. `initial_weight_column` `wi`
verilip tabloda yalnız `Wi` varsa sütun yoktur → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
B = lambda tablo, wi, wf, gun, ondalik: {  # noqa: E731
    "table": tablo, "initial_weight_column": wi, "final_weight_column": wf, "days_column": gun,
    "decimals": ondalik}
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731
G = ["grup", "Wi", "Wf", "gun"]
GS = G + ["sgr"]
S = lambda satirlar, ondalik: B(T(G, satirlar), "Wi", "Wf", "gun", ondalik)  # noqa: E731
N = "9" * 32
M = N + ".99999999"
GECERLI = ["A", "10", "25", "60"]
ORNEK1 = [["A", "10", "25", "60"], ["B", "150", "450.5", "90"], ["C", "200", "190", "14"], ["D", "5", "5", "30"],
          ["E", "1000", "999.99", "30"]]
ORNEK2_SUT = ["id", "w0", "w1", "t", "not"]
ORNEK2 = [["X1", "1", "2.71828182", "1", ""], ["X2", "0.5", "1", "7.0", "?"], ["X3", "100", "1", "1", ""]]
ORNEK2_B = lambda satirlar: B(T(ORNEK2_SUT, satirlar), "w0", "w1", "t", 2)  # noqa: E731
ONDALIK0 = [["A", "10", "25", "60"], ["B", "100", "1", "1"], ["C", "2", "1", "100"], ["D", "1", "1.0049", "1"],
            ["E", "1", "1.0051", "1"], ["F", "1.0051", "1", "1"], ["G", "1.0049", "1", "1"]]
ONDALIK8 = [["A", "10", "25", "60"], ["B", "150", "450.5", "90"], ["C", "200", "190", "14"],
            ["E", "1000", "999.99", "30"]]
EN_KUCUK = [["A", "0.00000001", "0.00000002", "1"], ["B", "1", "0.00000001", "1"],
            ["C", "0.00000001", "0.00000001", "1"], ["D", "0.00000001", "1", "1"]]
GUNLER = [["A", "10", "25", "1"], ["B", "10", "25", "30.0"], ["C", "10", "25", "030"], ["D", "10", "25", "30.00000000"]]
BASAMAK = [["A", "0.00000001", M, "1"], ["B", M, "0.00000001", "1"], ["C", N, M, N], ["D", "1", N, "1"]]
EKSI_SIFIR = [["A", "100", "99.999", "1"], ["B", "1", "0.99995", "1"], ["C", "1", "0.99995001", "1"],
              ["D", "1000000", "999999.99999999", "1000"]]
EKSI = [["A", "200", "190", "14"], ["B", "100", "1", "1"], ["C", "3", "2", "7"], ["D", "1", "0.5", "3"]]
YAZIM = [["A", "010", "25.000", "60"], ["B", "5", "5.0", "30"], ["C", "0.50", "001", "7.0"]]
OLCEK = [["g", "10", "25", "60"], ["kg", "0.01", "0.025", "60"], ["mg", "10000", "25000", "60"]]
YINELENEN = [["A", "10", "25", "60"], ["A", "10", "25", "60"], ["A", "10", "12", "30"]]
ADLAR = [" ", "Wi", "wi", "SGR", "t"]
GECERSIZ = lambda satir: S([GECERLI, satir], 3)  # noqa: E731
VEKTORLER = [
    {"id": "contract-example-1", "case": "typical", "covers": ["growth", "negative-zero", "no-change", "weight-loss"],
     "oracle": "example-1", "input": S(ORNEK1, 3),
     "expected": SONUC(GS, EK(ORNEK1, ["1.527", "1.222", "-0.366", "0.000", "0.000"]))},
    {"id": "contract-example-2", "case": "typical", "covers": ["growth", "unit-weight-one", "weight-loss"],
     "oracle": "example-2", "input": ORNEK2_B(ORNEK2),
     "expected": SONUC(ORNEK2_SUT + ["sgr"], EK(ORNEK2, ["100.00", "9.90", "-460.52"]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "negative-zero"],
     "oracle": "decimals-range", "input": S(ONDALIK0, 0),
     "expected": SONUC(GS, EK(ONDALIK0, ["2", "-461", "-1", "0", "1", "-1", "0"]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": S(ONDALIK8, 8),
     "expected": SONUC(GS, EK(ONDALIK8, ["1.52715122", "1.22191420", "-0.36638067", "-0.00003333"]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": S([GECERLI], 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": S([GECERLI], -1)},
    {"id": "weight-min", "case": "boundary", "covers": ["unit-weight-one", "weight-positive"],
     "oracle": "weight-positive", "input": S(EN_KUCUK, 4),
     "expected": SONUC(GS, EK(EN_KUCUK, ["69.3147", "-1842.0681", "0.0000", "1842.0681"]))},
    {"id": "initial-weight-zero", "case": "invalid", "covers": ["weight-positive"], "oracle": "sozlesme",
     "input": GECERSIZ(["B", "0", "25", "60"])},
    {"id": "final-weight-negative-zero", "case": "invalid", "covers": ["weight-positive"], "oracle": "sozlesme",
     "input": GECERSIZ(["B", "10", "-0", "60"])},
    {"id": "initial-weight-negative", "case": "invalid", "covers": ["weight-positive"], "oracle": "sozlesme",
     "input": GECERSIZ(["B", "-1", "25", "60"])},
    {"id": "days-min-and-forms", "case": "boundary", "covers": ["days-integer", "days-min"], "oracle": "days-min",
     "input": S(GUNLER, 3), "expected": SONUC(GS, EK(GUNLER, ["91.629", "3.054", "3.054", "3.054"]))},
    {"id": "days-zero", "case": "invalid", "covers": ["days-min"], "oracle": "sozlesme",
     "input": GECERSIZ(["B", "10", "25", "0"])},
    {"id": "days-negative", "case": "invalid", "covers": ["days-min"], "oracle": "sozlesme",
     "input": GECERSIZ(["B", "10", "25", "-5"])},
    {"id": "days-fraction", "case": "invalid", "covers": ["days-integer"], "oracle": "sozlesme",
     "input": GECERSIZ(["B", "10", "25", "30.5"])},
    {"id": "days-fraction-tiny", "case": "invalid", "covers": ["days-integer"], "oracle": "sozlesme",
     "input": GECERSIZ(["B", "10", "25", "30.00000001"])},
    {"id": "digit-limits", "case": "boundary", "covers": ["digit-limits"], "oracle": "digit-limits",
     "input": S(BASAMAK, 2), "expected": SONUC(GS, EK(BASAMAK, ["9210.34", "-9210.34", "0.00", "7368.27"]))},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["digit-limits"], "oracle": "sozlesme",
     "input": GECERSIZ(["B", "1", "1" + "0" * 32, "1"])},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["digit-limits"], "oracle": "sozlesme",
     "input": GECERSIZ(["B", "1.000000001", "25", "60"])},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows", "input": ORNEK2_B([]),
     "expected": SONUC(ORNEK2_SUT + ["sgr"], [])},
    {"id": "no-rows-sgr-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(ORNEK2_SUT + ["sgr"], []), "w0", "w1", "t", 2)},
    {"id": "no-rows-decimals-nine", "case": "invalid", "covers": ["decimals-range", "no-rows"],
     "oracle": "sozlesme", "input": B(T(ORNEK2_SUT, []), "w0", "w1", "t", 9)},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(ORNEK2_SUT, []), "w0", "w1", "gun", 2)},
    # uçlar
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": S(EKSI_SIFIR, 2), "expected": SONUC(GS, EK(EKSI_SIFIR, ["0.00", "-0.01", "0.00", "0.00"]))},
    {"id": "negative-rounding", "case": "edge", "covers": ["negative-rounding", "weight-loss"],
     "oracle": "negative-rounding", "input": S(EKSI, 4),
     "expected": SONUC(GS, EK(EKSI, ["-0.3664", "-460.5170", "-5.7924", "-23.1049"]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms", "no-change"],
     "oracle": "equal-decimal-forms", "input": S(YAZIM, 3),
     "expected": SONUC(GS, EK(YAZIM, ["1.527", "0.000", "9.902"]))},
    {"id": "scale-invariance", "case": "edge", "covers": ["scale-invariance"], "oracle": "scale-invariance",
     "input": S(OLCEK, 6), "expected": SONUC(GS, EK(OLCEK, ["1.527151", "1.527151", "1.527151"]))},
    {"id": "duplicate-rows", "case": "edge", "covers": ["duplicate-rows"], "oracle": "duplicate-rows",
     "input": S(YINELENEN, 3), "expected": SONUC(GS, EK(YINELENEN, ["1.527", "1.527", "0.608"]))},
    {"id": "name-matching", "case": "edge", "covers": ["name-matching"], "oracle": "name-matching",
     "input": B(T(ADLAR, [["10", "25", "x", "abc", "60"]]), " ", "Wi", "t", 2),
     "expected": SONUC(ADLAR + ["sgr"], [["10", "25", "x", "abc", "60", "1.53"]])},
    # önkoşullar ve şema
    {"id": "cell-empty", "case": "invalid", "oracle": "sozlesme", "input": GECERSIZ(["B", "10", "", "60"])},
    {"id": "cell-space", "case": "invalid", "oracle": "sozlesme", "input": GECERSIZ(["B", " 10", "25", "60"])},
    {"id": "cell-comma", "case": "invalid", "oracle": "sozlesme", "input": GECERSIZ(["B", "10", "10,5", "60"])},
    {"id": "cell-exponent", "case": "invalid", "oracle": "sozlesme", "input": GECERSIZ(["B", "10", "25", "1e2"])},
    {"id": "cell-plus", "case": "invalid", "oracle": "sozlesme", "input": GECERSIZ(["B", "+10", "25", "60"])},
    {"id": "same-column-twice", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(G, [GECERLI]), "Wi", "Wi", "gun", 3)},
    {"id": "column-case-missing", "case": "invalid", "covers": ["name-matching"], "oracle": "sozlesme",
     "input": B(T(G, [GECERLI]), "wi", "Wf", "gun", 3)},
    {"id": "sgr-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(G + ["sgr"], [GECERLI + ["1"]]), "Wi", "Wf", "gun", 3)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": S([GECERLI], "2")},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in S([GECERLI], 3).items() if k != "days_column"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**S([GECERLI], 3), "output_column": "sgr2"}},
]
