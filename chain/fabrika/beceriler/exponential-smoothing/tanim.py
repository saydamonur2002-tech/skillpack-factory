from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "exponential-smoothing"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Apply single exponential smoothing S = a*x + (1-a)*S_prev to a numeric column in table order, "
            "optionally per group, and append the smoothed value and the one-step forecast as new columns.")
GOVDE = (
    "Tablo sırasıyla dizilmiş bir sayı sütununa (isteğe bağlı olarak grup başına ayrı ayrı) basit üstel düzeltme "
    "uygular: S_1 = `initial` (verilmişse) ya da x_1; t ≥ 2 için S_t = α·x_t + (1 − α)·S_{t−1}. Düzeltilmiş değer "
    "`output_column`, verilmişse bir adım ileri tahmin F_t = S_{t−1} `forecast_column` adıyla tablonun sonuna "
    "eklenir; her serinin ilk satırında tahmin hücresi boş metindir. Eğilim, mevsimsellik, α kestirimi, eksik "
    "değer doldurma ve zamana göre sıralama kapsam dışıdır.\n\n"
    "Girdi: `table`, `value_column`, `alpha`, `output_column`, `decimals` (0–8 tam sayı) zorunlu; "
    "`forecast_column`, `group_column`, `initial` isteğe bağlı; başka alan yok.\n\n"
    "- Ondalık metin `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır). Değer hücreleri ondalık "
    "metindir (eksi ve sıfır serbest; boş ya da boşluklu hücre geçersiz). 0 < α ≤ 1; `initial` işareti serbest.\n"
    "- Grup anahtarı birebir dizgidir (harf duyarlı, kırpma yok; boş metin de bir gruptur); gruplar araya "
    "karışabilir, her grup yalnız kendi önceki satırına bakar. Satır sırası korunur.\n"
    "- Hesap kesindir (ara yuvarlama ve kayan nokta yok); S_t ve F_t ayrı ayrı `decimals` basamağına `half_up` "
    "(tam yarıda sıfırdan uzağa) yuvarlanır ve tam o kadar kesir basamağıyla yazılır; negatif sıfır yazılmaz. "
    "Yuvarlanmış değerin tam kısmı 32 basamağı aşarsa girdi geçersizdir.\n\n"
    "Önkoşullar: `value_column` ve `group_column` tabloda vardır ve farklıdır; `output_column` ve "
    "`forecast_column` tabloda yoktur ve farklıdır (harf duyarlı). `alpha`, `initial` ve `decimals` satır olmasa "
    "da doğrulanır. Adı geçmeyen sütunlar denetlenmez ve aynen aktarılır. Kurala uymayan tek bir hücre ya da alan "
    "bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız yeni sütun adları eklenir.")
ONDALIK_METIN = {"type": "string", "pattern": ONDALIK}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "value_column", "alpha", "output_column", "decimals"],
    "description": "Tablo, değer sütunu, düzeltme katsayısı, düzeltilmiş değer sütunu adı, isteğe bağlı tahmin "
                   "sütunu adı, grup sütunu ve başlangıç değeri, kesir basamağı.",
    "properties": {
        "table": TABLO, "value_column": SUTUN_ADI, "output_column": SUTUN_ADI, "forecast_column": SUTUN_ADI,
        "group_column": SUTUN_ADI, "alpha": ONDALIK_METIN, "initial": ONDALIK_METIN,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["grouped-series", "single-series", "smoothed-only"]
SINIRLAR = ["alpha-range", "decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows", "series-start"]
UCLAR = ["column-name-rules", "decimal-forms", "exact-intermediate", "group-key-equality", "half-up-tie",
         "initial-value", "negative-values", "negative-zero", "repeated-rows", "untouched-columns"]
KAPSAM = {
    "single-series": "Tek seri, tahmin sütunlu, α 0.25 (sözleşme örnek 1).",
    "grouped-series": "İç içe iki grup, verilen başlangıç, eksi değerler, α 0.5, decimals 0 (sözleşme örnek 2).",
    "smoothed-only": "`forecast_column` yok: yalnız düzeltilmiş değer sütunu eklenir (α 1 ve α 0.3 ile başlangıç).",
    "alpha-range": "α `0.00000001`, `1`, `1.0` geçerli; `0`, `-0`, `1.00000001`, JSON sayı `0.3` ve satırsız "
                   "tabloda `0` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı değerler kesin işlenir; 9 kesir basamaklı değer INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı S ve F geçerli (N/2 → 5·10^31); değer ya da `initial` yuvarlamayla 33 "
                          "basamağa çıkarsa INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız yeni sütun adları (tahminli ve gruplu); satırsızken α `0` INVALID_INPUT.",
    "series-start": "Her serinin ilk satırı: S_1 = x_1 (ya da `initial`), tahmin `\"\"`; tek satırlı gruplar ve tek "
                    "satırlı tablo.",
    "half-up-tie": "Tam yarılar sıfırdan uzağa: 4.625 → 4.63, 15.1615 → 15.162, 0.15 → 0.2, -0.075 → -0.1, "
                   "-4.625 → -4.63, -2.5 → -3, 1.005 → 1.01, 0.000000005 → 0.00000001.",
    "negative-zero": "Sıfıra yuvarlanan eksi S ve F `0.0` ve `0.00` yazılır: -0.04, -0.0375, -0.004, -0.002.",
    "negative-values": "Eksi değerler ve eksi başlangıç; yuvarlama sıfırdan uzağa simetrik.",
    "exact-intermediate": "S_t kesin S_{t−1}'den, F_t kesin S_{t−1}'den: 0.5 → `1` yazılır ama sonraki S 0.25 → `0`.",
    "group-key-equality": "`T1`, `t1`, `T1 `, `\"\"`, `\" \"` beş ayrı grup; araya karışık satırlar.",
    "initial-value": "`initial` S_1'in kendisidir, x_1 S_1'i etkilemez; serideki değerlerin dışındaki başlangıç "
                     "(-50) ve her grupta aynı başlangıç.",
    "repeated-rows": "Aynı grupta özdeş satırlar ayrı ardışık gözlemlerdir.",
    "decimal-forms": "`007.50`, `-0.0`, `1.00000000`, `0100`, `02.0`, `0.50` sayısal değerleriyle; hücreler olduğu "
                     "gibi kalır.",
    "column-name-rules": "Adlar harf duyarlı: `hiz`/`Hiz`, `s`/`S` ayrı; `\" \"` geçerli grup sütunu.",
    "untouched-columns": "Adı geçmeyen sütunlarda boş, `x`, `1e3`, ` 5` denetlenmez ve aynen aktarılır.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "alpha-zero"
OGRETI = ("Her seri (gruplu ise her grup) tablo sırasıyla düzeltilir: ilk düzeltilmiş değer başlangıç değeri ya "
          "da ilk gözlemdir, sonra S = α·x + (1 − α)·S_önceki. Tahmin, aynı serinin önceki satırındaki kesin S'dir; "
          "her serinin ilk satırında tahmin boştur. Ara değerler yuvarlanmaz; her hücre sonda bir kez yarımda "
          "sıfırdan uzağa yuvarlanır.")
KAYNAK = ("Tanım: NIST/SEMATECH e-Handbook of Statistical Methods, §6.4.3.1 \"Single Exponential Smoothing\" "
          "(ABD hükümeti, kamu malı); sözleşmedeki dizin eşlemesiyle S_t = α·x_t + (1 − α)·S_{t−1}, S_1 = x_1. "
          "Beklenen değerler beceri koşusundan önce elle (kesir ve sonlu ondalık aritmetiği) hesaplandı ve ayrı "
          "küçük bir kesin kesir hesabıyla karşılaştırıldı (beceri kodu değil); sözleşmedeki elle hesaplanmış "
          "örnekler aynı değerleri verdi. Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Beceri koşusundan önce elle hesaplandı. Bütün ara değerler kesin (sonlu ondalık ya da kesir); S_t ve F_t = S_{t−1}
ayrı ayrı `decimals` basamağına half_up (tam yarıda sıfırdan uzağa) yuvarlanır; negatif sıfır yazılmaz. Her
serinin ilk satırında F boş metindir. Aşağıda S ve F sütunları, verilmişse tahmin sütunu ile birlikte yazıldı.

Varsayımlar: yok; sözleşmenin sessiz kaldığı noktalar için vektör yazılmadı.

Not (vektör değil): `decimals` için JSON `2.0` ile geçersiz vektör yazılmadı; vectors.json JCS ile yazıldığından
`2.0` değeri `2` olur ve girdi geçerli hâle gelir. Sözleşmeye göre `2.0` geçersizdir.

## single-series
Sözleşme örnek 1, α 0.25, decimals 2.
- S_1 = 4 → `4.00`, F `""`.
- S_2 = 1.5 + 3 = 4.5 → `4.50`; F = 4 → `4.00`.
- S_3 = 1.25 + 3.375 = 4.625 → `4.63` (tam yarı); F = 4.5 → `4.50`.
- S_4 = 1.75 + 0.75·4.625 = 1.75 + 3.46875 = 5.21875 → `5.22`; F = 4.625 → `4.63`.
- S_5 = 0.75 + 3.9140625 = 4.6640625 → `4.66`; F = 5.21875 → `5.22`.

## grouped-series
Sözleşme örnek 2, α 0.5, initial 6, decimals 0.
- T1: S 6 → `6` (F `""`); 0.5·10 + 3 = 8 → `8` (F `6`); 4.5 + 4 = 8.5 → `9` (F `8`).
- T2: S 6 → `6` (F `""`); −0.5 + 3 = 2.5 → `3` (F `6`); −3.75 + 1.25 = −2.5 → `-3` (F 2.5 → `3`).

## smoothed-only
Sözleşme örnek 3: α 1, decimals 1: S = x → 3.25 → `3.3`; −0.04 → `0.0` (negatif sıfır yok). Yalnız `S` eklenir.
α 0.3, initial 10, decimals 3, değerler 12, 15, 11, 20, 18, 9 (12 S_1'i etkilemez):
- S_1 = 10 → `10.000`.
- S_2 = 4.5 + 7 = 11.5 → `11.500`.
- S_3 = 3.3 + 8.05 = 11.35 → `11.350`.
- S_4 = 6 + 7.945 = 13.945 → `13.945`.
- S_5 = 5.4 + 9.7615 = 15.1615 → tam yarı → `15.162`.
- S_6 = 2.7 + 10.61305 = 13.31305 → `13.313`.

## alpha-range
α 0.00000001, decimals 8, değerler 10, 20, 0:
- S_1 = 10 → `10.00000000`, F `""`.
- S_2 = 0.0000002 + 0.99999999·10 = 0.0000002 + 9.9999999 = 10.0000001 → `10.00000010`; F `10.00000000`.
- S_3 = 0 + 0.99999999·10.0000001 = 9.999999999999999 → `10.00000000`; F = 10.0000001 → `10.00000010`.
α `1.0`, decimals 2, değerler 2.5, −3, 0.125, 7: S = x → `2.50`, `-3.00`, `0.13` (tam yarı), `7.00`;
F = önceki x → `""`, `2.50`, `-3.00`, `0.13`.
α `0`, `-0`, `1.00000001`, JSON sayı 0.3 ve satırsız tabloda `0` → INVALID_INPUT.

## decimals-range
α 0.4, decimals 0, değerler 1, 2, 4, 3:
- S_1 = 1 → `1`; S_2 = 0.8 + 0.6 = 1.4 → `1`; S_3 = 1.6 + 0.84 = 2.44 → `2`; S_4 = 1.2 + 1.464 = 2.664 → `3`.
- F: `""`, `1`, 1.4 → `1`, 2.44 → `2`.
decimals 8 için bkz. alpha-range. `decimals` 9 ve -1 → INVALID_INPUT.

## integer-digits-max
N = 32 dokuz. α 0.5, decimals 0, değerler N, −N, N:
- S_1 = N → N; S_2 = −N/2 + N/2 = 0 → `0`; S_3 = N/2 + 0 = N/2 (…9.5) → half_up → 5·10^31 (`5` ve 31 sıfır,
  32 basamak).
- F: `""`, N, `0`.
Geçersiz: değer N.9, decimals 0 → 10^32 (33 basamak). `initial` −N.5, decimals 0 → −10^32 (33 basamak).

## fraction-digits-max
α 0.5, decimals 8, değerler 0.00000001, 0.00000003, −0.00000001:
- S_1 = 0.00000001 → `0.00000001`; S_2 = 0.000000015 + 0.000000005 = 0.00000002 → `0.00000002`;
  S_3 = −0.000000005 + 0.00000001 = 0.000000005 → tam yarı → `0.00000001`.
- F: `""`, `0.00000001`, `0.00000002`.
Değer `1.000000001` (9 kesir basamağı) → INVALID_INPUT.

## no-rows
Sözleşme örnek 4: columns [v, S, F], rows []. Gruplu, initial 5, tahminsiz: columns [g, v, S], rows [].
Satırsızken α `0` → INVALID_INPUT.

## series-start
Üç tek satırlı grup (A, B, C), α 0.2, decimals 2, tahminli: her satır kendi serisinin ilk satırıdır: S = x →
7.777 → `7.78`, −2 → `-2.00`, 5 → `5.00`; F hepsi `""`.
Tek satırlı tablo, initial 1.005, değer 7.777, decimals 2: S_1 = 1.005 → tam yarı → `1.01`; F `""`.

## half-up-tie
α 0.5, decimals 1, değerler 0.1, 0.2, −0.3, 0:
- S_1 = 0.1 → `0.1`; S_2 = 0.1 + 0.05 = 0.15 → `0.2`; S_3 = −0.15 + 0.075 = −0.075 → `-0.1` (sıfırdan uzağa);
  S_4 = 0 − 0.0375 = −0.0375 → `0.0` (negatif sıfır yok).
- F: `""`, `0.1`, 0.15 → `0.2`, −0.075 → `-0.1`.

## negative-values
α 0.25, decimals 2, değerler −4, −6, −5, 2:
- S_1 = −4 → `-4.00`; S_2 = −1.5 − 3 = −4.5 → `-4.50`; S_3 = −1.25 − 3.375 = −4.625 → `-4.63`;
  S_4 = 0.5 − 3.46875 = −2.96875 → `-2.97`.
- F: `""`, `-4.00`, `-4.50`, `-4.63`.

## negative-zero
α 0.5, decimals 2, değerler −0.008, 0, 0:
- S_1 = −0.008 → `-0.01`; S_2 = −0.004 → `0.00`; S_3 = −0.002 → `0.00`.
- F: `""`, `-0.01`, −0.004 → `0.00`.

## exact-intermediate
α 0.5, decimals 0, değerler 1, 0, 0, 0:
- S: 1 → `1`; 0.5 → `1`; 0.25 → `0`; 0.125 → `0`. (Yuvarlanmış S_2 = 1 kullanılsaydı S_3 0.5 → `1` olurdu.)
- F: `""`, `1`, 0.5 → `1`, 0.25 → `0`.

## group-key-equality
Grup sütunu sırasıyla `T1`, `t1`, `T1 `, `""`, `T1`, `" "`, `t1`; değerler 1–7; α 0.5, decimals 1, tahminli.
- `T1`: S 1 → `1.0` (F `""`); satır 5: 0.5·5 + 0.5·1 = 3 → `3.0` (F `1.0`).
- `t1`: S 2 → `2.0` (F `""`); satır 7: 3.5 + 1 = 4.5 → `4.5` (F `2.0`).
- `T1 `: 3 → `3.0`; `""`: 4 → `4.0`; `" "`: 6 → `6.0`; her biri tek satır, F `""`.

## initial-value
initial −50, α 0.2, decimals 1, değerler 100, 0, 10 (100 S_1'i etkilemez):
- S_1 = −50 → `-50.0`; S_2 = 0 − 40 = −40 → `-40.0`; S_3 = 2 − 32 = −30 → `-30.0`.
- F: `""`, `-50.0`, `-40.0`.

## repeated-rows
Grup A'da özdeş satırlar, α 0.5, decimals 2, değerler 5, 5, 5, 1, 1:
- S: 5, 5, 5, 3, 2 → `5.00`, `5.00`, `5.00`, `3.00`, `2.00`; F: `""`, `5.00`, `5.00`, `5.00`, `3.00`.

## decimal-forms
initial `02.0`, α `0.50`, decimals 2, değerler `007.50`, `-0.0`, `1.00000000`, `0100`:
- S_1 = 2 → `2.00`; S_2 = 0 + 1 = 1 → `1.00`; S_3 = 0.5 + 0.5 = 1 → `1.00`; S_4 = 50 + 0.5 = 50.5 → `50.50`.
- F: `""`, `2.00`, `1.00`, `1.00`. Hücreler olduğu gibi kalır.

## column-name-rules
Tablo [Hiz, hiz, S, " "]; value_column `hiz`, group_column `" "`, output_column `s`, forecast_column `F`; α 0.5,
decimals 1. Grup `g` tek seri: S 3 → `3.0`, (5 + 3)/2 = 4 → `4.0`; F `""`, `3.0`. `Hiz` (`1e3`, ` 5`) ve `S`
(`keep`, boş) denetlenmez.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731


def B(tablo, deger, alfa, ondalik, cikis="S", tahmin="F", grup=None, baslangic=None):
    g = {"table": tablo, "value_column": deger, "alpha": alfa, "output_column": cikis, "decimals": ondalik}
    if tahmin is not None:
        g["forecast_column"] = tahmin
    if grup is not None:
        g["group_column"] = grup
    if baslangic is not None:
        g["initial"] = baslangic
    return g


def EK(satirlar, *sutunlar):
    return [s + [k[i] for k in sutunlar] for i, s in enumerate(satirlar)]


TX = lambda degerler: [[str(i + 1), x] for i, x in enumerate(degerler)]  # noqa: E731
N = "9" * 32
EX1 = [["00", "4", ""], ["01", "6", "x"], ["02", "5", ""], ["03", "7", ""], ["04", "3", ""]]
EX2 = [["T1", "8", "00"], ["T2", "5", ""], ["T1", "10", "01"], ["T2", "-1", "01"], ["T1", "9", "02"],
       ["T2", "-7.5", "02"]]
EX3 = TX(["3.25", "-0.04"])
DUZ = TX(["12", "15", "11", "20", "18", "9"])
AMIN = TX(["10", "20", "0"])
A1 = TX(["2.5", "-3", "0.125", "7"])
D0 = TX(["1", "2", "4", "3"])
BUYUK = TX([N, "-" + N, N])
KUCUK = TX(["0.00000001", "0.00000003", "-0.00000001"])
TEKLI = [["A", "7.777"], ["B", "-2"], ["C", "5"]]
YARI = TX(["0.1", "0.2", "-0.3", "0"])
EKSI = TX(["-4", "-6", "-5", "2"])
NSIFIR = TX(["-0.008", "0", "0"])
KESIN = TX(["1", "0", "0", "0"])
ANAHTAR = [[k, str(i + 1)] for i, k in enumerate(["T1", "t1", "T1 ", "", "T1", " ", "t1"])]
BASLA = TX(["100", "0", "10"])
OZDES = [["A", "5"], ["A", "5"], ["A", "5"], ["A", "1"], ["A", "1"]]
BICIM = TX(["007.50", "-0.0", "1.00000000", "0100"])
ADLAR = ["Hiz", "hiz", "S", " "]
AD_SATIR = [["1e3", "3", "keep", "g"], [" 5", "5", "", "g"]]
TV = ["t", "v"]
TVSF = ["t", "v", "S", "F"]
TVS = ["t", "v", "S"]
TEK = T(TV, [["1", "4"]])

VEKTORLER = [
    {"id": "contract-example-1", "case": "typical",
     "covers": ["exact-intermediate", "half-up-tie", "single-series", "untouched-columns"], "oracle": "single-series",
     "input": B(T(["saat", "hiz", "not"], EX1), "hiz", "0.25", 2),
     "expected": SONUC(["saat", "hiz", "not", "S", "F"],
                       EK(EX1, ["4.00", "4.50", "4.63", "5.22", "4.66"], ["", "4.00", "4.50", "4.63", "5.22"]))},
    {"id": "contract-example-2", "case": "typical",
     "covers": ["grouped-series", "half-up-tie", "initial-value", "negative-values"], "oracle": "grouped-series",
     "input": B(T(["turbin", "v", "saat"], EX2), "v", "0.5", 0, grup="turbin", baslangic="6"),
     "expected": SONUC(["turbin", "v", "saat", "S", "F"],
                       EK(EX2, ["6", "6", "8", "3", "9", "-3"], ["", "", "6", "6", "8", "3"]))},
    {"id": "contract-example-3", "case": "typical", "covers": ["alpha-range", "negative-zero", "smoothed-only"],
     "oracle": "smoothed-only", "input": B(T(TV, EX3), "v", "1", 1, tahmin=None),
     "expected": SONUC(TVS, EK(EX3, ["3.3", "0.0"]))},
    {"id": "smoothed-with-initial", "case": "typical", "covers": ["half-up-tie", "initial-value", "smoothed-only"],
     "oracle": "smoothed-only", "input": B(T(TV, DUZ), "v", "0.3", 3, tahmin=None, baslangic="10"),
     "expected": SONUC(TVS, EK(DUZ, ["10.000", "11.500", "11.350", "13.945", "15.162", "13.313"]))},
    # sınırlar
    {"id": "alpha-min", "case": "boundary", "covers": ["alpha-range", "decimals-range"], "oracle": "alpha-range",
     "input": B(T(TV, AMIN), "v", "0.00000001", 8),
     "expected": SONUC(TVSF, EK(AMIN, ["10.00000000", "10.00000010", "10.00000000"],
                                ["", "10.00000000", "10.00000010"]))},
    {"id": "alpha-one", "case": "boundary", "covers": ["alpha-range", "half-up-tie", "negative-values"],
     "oracle": "alpha-range", "input": B(T(TV, A1), "v", "1.0", 2),
     "expected": SONUC(TVSF, EK(A1, ["2.50", "-3.00", "0.13", "7.00"], ["", "2.50", "-3.00", "0.13"]))},
    {"id": "alpha-zero", "case": "invalid", "covers": ["alpha-range"], "oracle": "sozlesme",
     "input": B(TEK, "v", "0", 2)},
    {"id": "alpha-negative-zero", "case": "invalid", "covers": ["alpha-range"], "oracle": "sozlesme",
     "input": B(TEK, "v", "-0", 2)},
    {"id": "alpha-above-one", "case": "invalid", "covers": ["alpha-range"], "oracle": "sozlesme",
     "input": B(TEK, "v", "1.00000001", 2)},
    {"id": "alpha-json-number", "case": "invalid", "covers": ["alpha-range"], "oracle": "sozlesme",
     "input": B(TEK, "v", 0.3, 2)},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": B(T(TV, D0), "v", "0.4", 0),
     "expected": SONUC(TVSF, EK(D0, ["1", "1", "2", "3"], ["", "1", "1", "2"]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(TEK, "v", "0.5", 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(TEK, "v", "0.5", -1)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max", "negative-values"],
     "oracle": "integer-digits-max", "input": B(T(TV, BUYUK), "v", "0.5", 0),
     "expected": SONUC(TVSF, EK(BUYUK, [N, "0", "5" + "0" * 31], ["", N, "0"]))},
    {"id": "integer-digits-over-value", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(TV, [["1", N + ".9"]]), "v", "0.5", 0)},
    {"id": "integer-digits-over-initial", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(TV, [["1", "1"]]), "v", "0.5", 0, baslangic="-" + N + ".5")},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max", "half-up-tie"],
     "oracle": "fraction-digits-max", "input": B(T(TV, KUCUK), "v", "0.5", 8),
     "expected": SONUC(TVSF, EK(KUCUK, ["0.00000001", "0.00000002", "0.00000001"], ["", "0.00000001", "0.00000002"]))},
    {"id": "fraction-digits-over-value", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(T(TV, [["1", "1"], ["2", "1.000000001"]]), "v", "0.5", 8)},
    {"id": "contract-example-4", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(["v"], []), "v", "0.3", 2), "expected": SONUC(["v", "S", "F"], [])},
    {"id": "no-rows-grouped", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(["g", "v"], []), "v", "0.5", 2, tahmin=None, grup="g", baslangic="5"),
     "expected": SONUC(["g", "v", "S"], [])},
    {"id": "no-rows-alpha-zero", "case": "invalid", "covers": ["alpha-range", "no-rows"], "oracle": "sozlesme",
     "input": B(T(["v"], []), "v", "0", 2)},
    {"id": "series-start-groups", "case": "boundary", "covers": ["half-up-tie", "series-start"],
     "oracle": "series-start", "input": B(T(["g", "v"], TEKLI), "v", "0.2", 2, grup="g"),
     "expected": SONUC(["g", "v", "S", "F"], EK(TEKLI, ["7.78", "-2.00", "5.00"], ["", "", ""]))},
    {"id": "series-start-initial", "case": "boundary", "covers": ["half-up-tie", "initial-value", "series-start"],
     "oracle": "series-start", "input": B(T(TV, [["1", "7.777"]]), "v", "0.2", 2, baslangic="1.005"),
     "expected": SONUC(TVSF, [["1", "7.777", "1.01", ""]])},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie", "negative-zero"], "oracle": "half-up-tie",
     "input": B(T(TV, YARI), "v", "0.5", 1),
     "expected": SONUC(TVSF, EK(YARI, ["0.1", "0.2", "-0.1", "0.0"], ["", "0.1", "0.2", "-0.1"]))},
    {"id": "negative-values", "case": "edge", "covers": ["half-up-tie", "negative-values"],
     "oracle": "negative-values", "input": B(T(TV, EKSI), "v", "0.25", 2),
     "expected": SONUC(TVSF, EK(EKSI, ["-4.00", "-4.50", "-4.63", "-2.97"], ["", "-4.00", "-4.50", "-4.63"]))},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": B(T(TV, NSIFIR), "v", "0.5", 2),
     "expected": SONUC(TVSF, EK(NSIFIR, ["-0.01", "0.00", "0.00"], ["", "-0.01", "0.00"]))},
    {"id": "exact-intermediate", "case": "edge", "covers": ["exact-intermediate"],
     "oracle": "exact-intermediate", "input": B(T(TV, KESIN), "v", "0.5", 0),
     "expected": SONUC(TVSF, EK(KESIN, ["1", "1", "0", "0"], ["", "1", "1", "0"]))},
    {"id": "group-key-equality", "case": "edge", "covers": ["group-key-equality", "series-start"],
     "oracle": "group-key-equality", "input": B(T(["g", "v"], ANAHTAR), "v", "0.5", 1, grup="g"),
     "expected": SONUC(["g", "v", "S", "F"], EK(ANAHTAR, ["1.0", "2.0", "3.0", "4.0", "3.0", "6.0", "4.5"],
                                                ["", "", "", "", "1.0", "", "2.0"]))},
    {"id": "initial-value", "case": "edge", "covers": ["initial-value", "negative-values"],
     "oracle": "initial-value", "input": B(T(TV, BASLA), "v", "0.2", 1, baslangic="-50"),
     "expected": SONUC(TVSF, EK(BASLA, ["-50.0", "-40.0", "-30.0"], ["", "-50.0", "-40.0"]))},
    {"id": "repeated-rows", "case": "edge", "covers": ["repeated-rows"], "oracle": "repeated-rows",
     "input": B(T(["g", "v"], OZDES), "v", "0.5", 2, grup="g"),
     "expected": SONUC(["g", "v", "S", "F"], EK(OZDES, ["5.00", "5.00", "5.00", "3.00", "2.00"],
                                              ["", "5.00", "5.00", "5.00", "3.00"]))},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms", "initial-value"], "oracle": "decimal-forms",
     "input": B(T(TV, BICIM), "v", "0.50", 2, baslangic="02.0"),
     "expected": SONUC(TVSF, EK(BICIM, ["2.00", "1.00", "1.00", "50.50"], ["", "2.00", "1.00", "1.00"]))},
    {"id": "column-name-rules", "case": "edge", "covers": ["column-name-rules", "untouched-columns"],
     "oracle": "column-name-rules", "input": B(T(ADLAR, AD_SATIR), "hiz", "0.5", 1, cikis="s", grup=" "),
     "expected": SONUC(ADLAR + ["s", "F"], EK(AD_SATIR, ["3.0", "4.0"], ["", "3.0"]))},
    # önkoşullar ve şema
    {"id": "value-empty-cell", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(TV, [["1", "4"], ["2", ""]]), "v", "0.5", 2)},
    {"id": "initial-not-decimal", "case": "invalid", "oracle": "sozlesme",
     "input": B(TEK, "v", "0.5", 2, baslangic="abc")},
    {"id": "group-same-as-value", "case": "invalid", "oracle": "sozlesme",
     "input": B(TEK, "v", "0.5", 2, grup="v")},
    {"id": "group-unknown", "case": "invalid", "oracle": "sozlesme",
     "input": B(TEK, "v", "0.5", 2, grup="g")},
    {"id": "output-equals-forecast", "case": "invalid", "oracle": "sozlesme",
     "input": B(TEK, "v", "0.5", 2, cikis="S", tahmin="S")},
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(TEK, "v", "0.5", 2, cikis="t")},
    {"id": "forecast-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(TEK, "v", "0.5", 2, tahmin="t")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(TEK, "v", "0.5", 2), "beta": "0.1"}},
]
