from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "clv-calc"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute simple infinite-horizon customer lifetime value per row from order value, yearly frequency, gross "
            "margin and retention, exactly, and append it rounded half-up as a new column of the shared table.")
GOVDE = (
    "Her satırda ortalama sipariş tutarı o (`order_value_column`), yıllık sipariş sıklığı f (`frequency_column`), "
    "brüt marj oranı g (`margin_column`) ve yıllık elde tutma oranı r (`retention_column`) ile yıllık iskonto "
    "oranı d (`discount_rate`) kullanılarak sonsuz ufuklu basit müşteri yaşam boyu değeri hesaplanır ve "
    "`output_column` adıyla tablonun sonuna eklenir: yıllık marj m = o·f·g, CLV = m·r/(1 + d − r). Diğer "
    "sütunlar ve satır sırası değişmez; aynı segment adı iki satırda geçse bile birleştirme yapılmaz.\n\n"
    "Varsayımlar: müşteri 0. dönemde edinilmiştir ve 0. dönemde marj sayılmaz; t. yılın marjı yıl sonunda, "
    "müşteri o yıla kadar kalmışsa (olasılık r^t) elde edilir ve (1 + d)^t ile iskontolanır. Marj, sıklık ve elde "
    "tutma her yıl sabittir; edinim maliyeti düşülmez. Payda 1 + d − r her zaman sıfırdan büyüktür.\n\n"
    "Hücreler ve `discount_rate` ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır). "
    "Koşullar: o ≥ 0, f ≥ 0 (tam sayı olması gerekmez), 0 ≤ g ≤ 1 (oran, yüzde değil), 0 ≤ r < 1, d ≥ 0. "
    "`decimals` JSON tam sayı 0–8. `discount_rate` ve `decimals` satır olmasa da doğrulanır.\n\n"
    "Hesap kesin kesirle yapılır; ara yuvarlama ve kayan nokta yoktur. Sonuç `decimals` kesir basamağına "
    "`half_up` ile (tam yarıda sıfırdan uzağa) yuvarlanır ve tam o kadar kesir basamağıyla yazılır (`decimals` 0 "
    "ise nokta yok); `-0` yazılmaz. Sonuç 32 tam basamağı aşarsa girdi geçersizdir.\n\n"
    "Önkoşullar: dört girdi sütunu tabloda vardır ve birbirinden farklıdır; `output_column` boş olmayan ve "
    "tabloda bulunmayan addır (satır olmasa da). Adlar birebir, harf duyarlı eşleşir; yalnız boşluktan oluşan ad "
    "geçerlidir. Adı geçmeyen sütunlar denetlenmez ve olduğu gibi kopyalanır; her hücre JSON metnidir ve her satır "
    "başlık genişliğindedir. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: "
    "yalnız sütun adı eklenir.\n\n"
    "Kapsam notu: sonuç basit bir model hesabıdır, gelecekteki geliri öngörmez; reklam bütçesi kararı, istatistik "
    "danışmanlığı, denetlenmiş kampanya raporu ya da yatırım tavsiyesi değildir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "order_value_column", "frequency_column", "margin_column", "retention_column",
                 "discount_rate", "output_column", "decimals"],
    "description": "Tablo, dört girdi sütunu, yıllık iskonto oranı, yeni sütun adı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "order_value_column": SUTUN_ADI, "frequency_column": SUTUN_ADI,
        "margin_column": SUTUN_ADI, "retention_column": SUTUN_ADI, "output_column": SUTUN_ADI,
        "discount_rate": {"type": "string", "pattern": ONDALIK},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["fractional-inputs", "positive-discount", "zero-discount"]
SINIRLAR = ["decimals-range", "discount-min", "fraction-digits-max", "frequency-min", "integer-digits-max",
            "margin-range", "no-rows", "order-value-min", "retention-range"]
UCLAR = ["duplicate-segment", "equal-decimal-forms", "exact-names", "half-up-tie", "negative-zero", "not-a-tie",
         "retention-near-one", "unlisted-columns"]
KAPSAM = {
    "positive-discount": "d > 0 (0.1): çarpan r/(1.1 − r); tam ve tekrarlayan kesirli sonuçlar.",
    "zero-discount": "d = 0: çarpan r/(1 − r); r = 0.5 → 1, r = 0.8 → 4, r = 0.25 → 1/3.",
    "fractional-inputs": "Ondalık tutar, tam sayı olmayan sıklık (`2.4`, `1.5`, `0.5`) ve d = 0.12; 4 kesir basamağı.",
    "retention-range": "r = 0 → 0, r = 0.00000001 ve 0.99999999 geçerli; `1` ve `-0.00000001` INVALID_INPUT.",
    "margin-range": "g = 0, 0.00000001, 0.99999999 ve 1 geçerli; `1.00000001` ve `-0.00000001` INVALID_INPUT.",
    "order-value-min": "o = 0 → 0 ve o = 0.00000001 geçerli; `-0.00000001` INVALID_INPUT.",
    "frequency-min": "f = 0 → 0 ve f = 0.00000001 geçerli; `-0.00000001` INVALID_INPUT.",
    "discount-min": "d = `0` ve `-0` geçerli (sıfır); `-0.00000001` ve JSON sayısı INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı sonuç geçerli; tam 10^32 (33 basamak) INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücre ve d kesin işlenir; 9 kesir basamaklı hücre INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız sütun adı eklenir; `output_column` ve `discount_rate` yine denetlenir.",
    "half-up-tie": "Kesin tam yarı sıfırdan uzağa: 0.005 → 0.01, 5.505 → 5.51, 144.005 → 144.01, "
                   "0.000000025 → 0.00000003, 49999999.5 → 50000000.",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan sonuçlar (0.12499999, 0.12500001, 1/3, 2/3) en yakına.",
    "retention-near-one": "r 1'e çok yakın: d = 0 iken 0.99 → çarpan 99, 0.99999999 → 99999999; d = 0.00000001 "
                          "iken çarpan 49999999.5 ve 33333332.666…",
    "negative-zero": "`-0`, `-0.0` hücreler ve d = `-0` sıfır sayılır; çıkışta `0.00` yazılır, `-0.00` değil.",
    "equal-decimal-forms": "`0250`, `04.0`, `0.750`, `80.00`, d `0.10` sayısal değeriyle işlenir; hücreler aynen kalır.",
    "unlisted-columns": "Girdi sütunları tablo içinde karışık sırada; adı geçmeyen sütunlardaki `abc`, boş, `-` "
                        "denetlenmez ve aynen kopyalanır.",
    "duplicate-segment": "Aynı segment adı üç satırda: her satır ayrı hesaplanır, birleştirme yok.",
    "exact-names": "Harf duyarlı ad (`Marj` ≠ `marj`) ve yalnız boşluktan oluşan sütun adları (`\" \"`, `\"  \"`) geçerli.",
}
ORNEK_GECERLI = "positive-discount"
ORNEK_GECERSIZ = "retention-one"
OGRETI = ("CLV = m·r/(1 + d − r), m = o·f·g: her yılın marjı müşterinin kalma olasılığı r^t ile ağırlıklanıp "
          "(1 + d)^t ile iskontolanır ve toplanır. Hesap kesin kesirle yapılır, yalnız sonda bir kez `half_up` ile "
          "yuvarlanır. Marj oranı yüzde değil orandır; elde tutma 1 olamaz. Kurala uymayan tek bir hücre bütün "
          "girdiyi geçersiz kılar.")
KAYNAK = ("Formül: sabit marj ve sabit elde tutma oranlı sonsuz ufuk CLV, m·r/(1 + d − r) (marj çarpanı biçimi; "
          "Gupta ve Lehmann'ın müşteri varlığı yaklaşımında yayımlanan kamuya açık tanım; atıf bellekten, "
          "doğrulanmadı). Beklenen değerler beceri koşusundan önce elle kesir hesabıyla bulundu; ayrıca yalnız "
          "aritmetik denetimi için `fractions.Fraction` ile kesin sonuç ve yarım farkı karşılaştırıldı (beceri kodu "
          "değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: m = o·f·g, çarpan k = r/(1 + d − r), CLV = m·k kesin kesir; sonra `decimals` basamağında
kesilen kısım yarıyla karşılaştırılır, tam yarıda ve üstünde yukarı (bütün sonuçlar ≥ 0, sıfırdan uzağa = yukarı).

Varsayımlar ve notlar (sözleşmeden):
- Sonuç `{"table": {...}}` biçimindedir; yeni sütun en sona eklenir.
- `-0` hücre ve `-0` iskonto sıfırdır; alt sınırlar (o, f, g, r, d ≥ 0) bunlarla sağlanır.
- `decimals` için JSON `2.0` geçersizdir (sözleşme), ama vektör yazılmadı: vectors.json JCS ile yazıldığından
  `2.0` → `2` olur ve girdi geçerli hâle gelir. Yerine `"2"` metni ve `true` sözleşmede geçersiz sayılır; burada
  aralık dışı 9 ve -1 sınandı.
- 32 tam basamak sınırı, yuvarlamayla 10^32'ye çıkan bir sonuca nasıl uygulanır, sözleşme söylemiyor; sınanmadı.
  Sınanan aşım kesin değeri tam 10^32 olan sonuçtur.
- Ara değer (m) 32 basamağı aşıp sonuç sığarsa ne olacağını sözleşme söylemiyor; sınanmadı.

## positive-discount
d = 0.1, decimals 2.
P1: m = 250·4·0.4 = 400; k = 0.75/0.35 = 15/7; CLV = 6000/7 = 857.142857… → 857.14.
P2: m = 80·6·0.25 = 120; k = 0.6/0.5 = 6/5; CLV = 144 → 144.00.
P3: m = 1000·1·0.5 = 500; k = 0.5/0.6 = 5/6; CLV = 1250/3 = 416.666… → 416.67.
P4: m = 60·2·0.5 = 60; k = 0.9/0.2 = 9/2; CLV = 270 → 270.00.

## zero-discount
d = 0, decimals 2. Z1: m = 50·10·0.2 = 100; k = 0.8/0.2 = 4 → 400.00. Z2: m = 30·5·0.6 = 90; k = 1 → 90.00.
Z3: m = 12·3·0.5 = 18; k = 9 → 162.00. Z4: m = 7·3·0.3 = 6.3; k = 0.25/0.75 = 1/3; CLV = 2.1 → 2.10.

## fractional-inputs
d = 0.12, decimals 4.
F1: m = 123.45·2.4·0.35 = 296.28·0.35 = 103.698; k = 0.7/0.42 = 5/3; CLV = 518.49/3 = 172.83 → 172.8300.
F2: m = 19.99·1.5·0.42 = 29.985·0.42 = 12.5937; k = 0.65/0.47 = 65/47; CLV = 818.5905/47 = 17.416819… → 17.4168.
F3: m = 7.5·0.5·0.6 = 2.25; k = 0.3/0.82 = 15/41; CLV = 33.75/41 = 0.823170… → 0.8232.

## retention-range
d = 0.1, decimals 2. R1: r = 0 → k = 0 → 0.00. R2: m = 1; k = 0.99999999/0.10000001 = 99999999/10000001
= 9.99999890000011… → 10.00. R3: m = 100; k = 0.00000001/1.09999999; CLV = 100/109999999 ≈ 0.000000909 → 0.00.
r = `1` ve r = `-0.00000001` → INVALID_INPUT.

## margin-range
d = 0.25, r = 0.5 → k = 0.5/0.75 = 2/3, decimals 2. o = 90, f = 2.
g = 0 → 0.00; g = 1: m = 180, CLV = 120 → 120.00; g = 0.99999999: m = 179.9999982, CLV = 119.9999988 → 120.00;
g = 0.00000001: m = 0.0000018, CLV = 0.0000012 → 0.00.
g = `1.00000001` ve g = `-0.00000001` → INVALID_INPUT.

## order-value-min
d = 0.05, decimals 8. o = 0 (f 12, g 0.5, r 0.8) → 0.00000000. o = 0.00000001, f = 1, g = 1, r = 0.5:
k = 0.5/0.55 = 10/11; CLV = 1/110000000 = 0.00000000909… → 9. basamak 9 → 0.00000001.
o = `-0.00000001` → INVALID_INPUT.

## frequency-min
Aynı vektör (d = 0.05, decimals 8). f = 0 (o 25) → 0.00000000. f = 0.00000001, o = 1, g = 1, r = 0.75:
k = 0.75/0.3 = 5/2; CLV = 0.000000025 = 1/40000000 → tam yarı → 0.00000003.
f = `-0.00000001` → INVALID_INPUT.

## discount-min
d = `0`: zero-discount bölümü. d = `-0`: negative-zero bölümü. d = `-0.00000001` ve JSON sayısı 0.1 →
INVALID_INPUT.

## decimals-range
decimals 0, d = 0 (noktasız yazım): D1: m = 5·1·0.5 = 2.5, k = 1 → 2.5 tam yarı → 3. D2: m = 0.5, k = 1 → 1.
D3: m = 400, k = 0.75/0.25 = 3 → 1200. D4: m = 10, k = 1/3 → 3.333… → 3. D5: m = 10, k = 0.4/0.6 = 2/3 →
6.666… → 7. A1: m = 10·12·0.4 = 48, k = 0.99/0.01 = 99 → 4752. A2: m = 2·1·0.5 = 1, k = 99999999 → 99999999.
decimals 8: order-value-min bölümü. decimals 9 ve -1 → INVALID_INPUT.

## integer-digits-max
d = 0, r = 0.5 → k = 1; g = 1, f = 4, decimals 2. o = 24999999999999999999999999999999.75 (32 tam basamak):
o·4 = 99999999999999999999999999999996 + 3 = 99999999999999999999999999999999 (32 dokuz) →
99999999999999999999999999999999.00. o = 25000000000000000000000000000000: CLV = 10^32 (33 basamak) →
INVALID_INPUT.

## fraction-digits-max
d = 0.00000001, decimals 8; o = 0.12345678, f = 1, g = 0.5, r = 0.5: m = 0.06172839; k = 0.5/0.50000001 =
50000000/50000001; CLV = 0.06172839 − 0.06172839/50000001 = 0.0617283887654… → 0.06172839.
r = `0.123456789` (9 kesir basamağı) → INVALID_INPUT.

## no-rows
columns [segment, siparis, siklik, marj, tutma], rows [], d = 0.1, decimals 2 → columns + [clv], rows [].
Satırsızken `output_column` = `marj` (tabloda var) ve d = `-0.1` → INVALID_INPUT.

## half-up-tie
d = 0.25, decimals 2. H1: m = 0.03·0.5·0.5 = 0.0075, k = 2/3 → 0.005 → 0.01. H2: m = 3.67, k = 0.75/0.5 = 3/2 →
5.505 → 5.51. H3: m = 0.5, k = 0.25/1 = 1/4 → 0.125 → 0.13. H4: m = 216.0075, k = 2/3 → 144.005 → 144.01.

## not-a-tie
d = 0, decimals 2. r = 0.5 → k = 1: 0.12499999 → 0.12; 0.12500001 → 0.13. m = 1, r = 0.25 → 1/3 → 0.33;
r = 0.4 → 2/3 → 0.67. m = 1·3·0.33333333 = 0.99999999, k = 1 → 1.00.

## retention-near-one
d = 0.00000001, decimals 0, m = 1. r = 0.99999999: k = 0.99999999/0.00000002 = 49999999.5 → tam yarı →
50000000. r = 0.99999998: k = 0.99999998/0.00000003 = 33333332.666… → 33333333. r = 0.99:
k = 0.99/0.01000001 = 98.9999010… → 99. (d = 0 iken r = 0.99 ve 0.99999999: decimals-range bölümü.)

## negative-zero
d = `-0` (= 0), decimals 2. o = `-0` → 0.00; f = `-0.0` → 0.00; g = `-0` → 0.00; r = `-0` → k = 0 → 0.00;
o = 10, f = 2, g = 0.5, r = 0.5 → m = 10, k = 1 → 10.00. Hiçbiri `-0.00` yazılmaz.

## equal-decimal-forms
d = `0.10` (= 0.1), decimals 2. `0250`·`04.0`·`0.40` = 400, r = `0.750` → k = 15/7 → 857.14.
`80.00`·`6`·`0.250` = 120, r = `0.60` → k = 6/5 → 144.00. Hücreler olduğu gibi kalır.

## unlisted-columns
Sütunlar [tutma, not, siparis, kimlik, marj, siklik]; d = 0.1, decimals 2, çıkış `deger`.
Satır 1: o 250, f 4, g 0.4, r 0.75 → 857.14 (positive-discount P1 ile aynı). Satır 2: o 80, f 6, g 0.25, r 0.6 →
144.00. `abc`, boş, `-`, `x y` denetlenmez, aynen kopyalanır.

## duplicate-segment
d = 0, decimals 2. S1 (50, 10, 0.2, 0.8) iki kez → 400.00, 400.00; S1 (30, 5, 0.6, 0.5) → 90.00. Birleştirme yok.

## exact-names
Sütunlar [Marj, marj, " ", siklik, tutma]; o = `" "`, g = `marj`, çıkış `"  "` (iki boşluk); d = 0, decimals 2.
Satır 1: o 100, f 2, g 0.5, r 0.5 → m = 100, k = 1 → 100.00 (`Marj` = 5 kullanılmaz, denetlenmez).
Satır 2: o 40, f 3, g 0.25, r 0.6 → m = 30, k = 3/2 → 45.00 (`Marj` = `abc` denetlenmez).
"""

C5 = ["segment", "siparis", "siklik", "marj", "tutma"]
T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731


def B(tablo, d, ondalik, cikis="clv", o="siparis", f="siklik", g="marj", r="tutma"):
    return {"table": tablo, "order_value_column": o, "frequency_column": f, "margin_column": g,
            "retention_column": r, "discount_rate": d, "output_column": cikis, "decimals": ondalik}


IYI = ["S1", "200", "4", "0.3", "0.8"]
KOTU = lambda o="10", f="2", g="0.5", r="0.5": B(T(C5, [IYI, ["S2", o, f, g, r]]), "0.1", 2)  # noqa: E731
C5C = C5 + ["clv"]
POZ = [["P1", "250", "4", "0.4", "0.75"], ["P2", "80", "6", "0.25", "0.6"], ["P3", "1000", "1", "0.5", "0.5"],
       ["P4", "60", "2", "0.5", "0.9"]]
SIF = [["Z1", "50", "10", "0.2", "0.8"], ["Z2", "30", "5", "0.6", "0.5"], ["Z3", "12", "3", "0.5", "0.9"],
       ["Z4", "7", "3", "0.3", "0.25"]]
KES = [["F1", "123.45", "2.4", "0.35", "0.7"], ["F2", "19.99", "1.5", "0.42", "0.65"],
       ["F3", "7.5", "0.5", "0.6", "0.3"]]
TUT = [["R1", "100", "2", "0.5", "0"], ["R2", "1", "1", "1", "0.99999999"], ["R3", "100", "1", "1", "0.00000001"]]
MAR = [["G1", "90", "2", "0", "0.5"], ["G2", "90", "2", "1", "0.5"], ["G3", "90", "2", "0.99999999", "0.5"],
       ["G4", "90", "2", "0.00000001", "0.5"]]
SFR = [["O1", "0", "12", "0.5", "0.8"], ["O2", "25", "0", "0.5", "0.8"], ["O3", "0.00000001", "1", "1", "0.5"],
       ["O4", "1", "0.00000001", "1", "0.75"]]
OND = [["D1", "5", "1", "0.5", "0.5"], ["D2", "1", "1", "0.5", "0.5"], ["D3", "250", "4", "0.4", "0.75"],
       ["D4", "10", "1", "1", "0.25"], ["D5", "10", "1", "1", "0.4"], ["A1", "10", "12", "0.4", "0.99"],
       ["A2", "2", "1", "0.5", "0.99999999"]]
TAM = "24999999999999999999999999999999.75"
DOKUZ = "9" * 32
ASIM = "25" + "0" * 30
YARI = [["H1", "0.03", "0.5", "0.5", "0.5"], ["H2", "3.67", "1", "1", "0.75"], ["H3", "0.5", "1", "1", "0.25"],
        ["H4", "216.0075", "1", "1", "0.5"]]
YAKIN = [["N1", "0.12499999", "1", "1", "0.5"], ["N2", "0.12500001", "1", "1", "0.5"], ["N3", "1", "1", "1", "0.25"],
         ["N4", "1", "1", "1", "0.4"], ["N5", "1", "3", "0.33333333", "0.5"]]
BIR = [["B1", "1", "1", "1", "0.99999999"], ["B2", "1", "1", "1", "0.99999998"], ["B3", "1", "1", "1", "0.99"]]
EKSI = [["NZ1", "-0", "5", "0.5", "0.5"], ["NZ2", "10", "-0.0", "0.5", "0.5"], ["NZ3", "10", "5", "-0", "0.5"],
        ["NZ4", "10", "5", "0.5", "-0"], ["NZ5", "10", "2", "0.5", "0.5"]]
ESD = [["E1", "0250", "04.0", "0.40", "0.750"], ["E2", "80.00", "6", "0.250", "0.60"]]
KAR = ["tutma", "not", "siparis", "kimlik", "marj", "siklik"]
KARS = [["0.75", "abc", "250", "", "0.4", "4"], ["0.6", "-", "80", "x y", "0.25", "6"]]
YIN = [["S1", "50", "10", "0.2", "0.8"], ["S1", "50", "10", "0.2", "0.8"], ["S1", "30", "5", "0.6", "0.5"]]
ADS = ["Marj", "marj", " ", "siklik", "tutma"]
ADR = [["5", "0.5", "100", "2", "0.5"], ["abc", "0.25", "40", "3", "0.6"]]

VEKTORLER = [
    # bölümler
    {"id": "positive-discount", "case": "typical", "covers": ["positive-discount"], "oracle": "positive-discount",
     "input": B(T(C5, POZ), "0.1", 2),
     "expected": SONUC(C5C, EK(POZ, ["857.14", "144.00", "416.67", "270.00"]))},
    {"id": "zero-discount", "case": "typical", "covers": ["discount-min", "zero-discount"], "oracle": "zero-discount",
     "input": B(T(C5, SIF), "0", 2),
     "expected": SONUC(C5C, EK(SIF, ["400.00", "90.00", "162.00", "2.10"]))},
    {"id": "fractional-inputs", "case": "typical", "covers": ["fractional-inputs"], "oracle": "fractional-inputs",
     "input": B(T(C5, KES), "0.12", 4),
     "expected": SONUC(C5C, EK(KES, ["172.8300", "17.4168", "0.8232"]))},
    # sınırlar
    {"id": "retention-bounds", "case": "boundary", "covers": ["retention-range"], "oracle": "retention-range",
     "input": B(T(C5, TUT), "0.1", 2), "expected": SONUC(C5C, EK(TUT, ["0.00", "10.00", "0.00"]))},
    {"id": "retention-one", "case": "invalid", "covers": ["retention-range"], "oracle": "sozlesme",
     "input": KOTU(r="1")},
    {"id": "retention-negative", "case": "invalid", "covers": ["retention-range"], "oracle": "sozlesme",
     "input": KOTU(r="-0.00000001")},
    {"id": "margin-bounds", "case": "boundary", "covers": ["margin-range"], "oracle": "margin-range",
     "input": B(T(C5, MAR), "0.25", 2), "expected": SONUC(C5C, EK(MAR, ["0.00", "120.00", "120.00", "0.00"]))},
    {"id": "margin-over-one", "case": "invalid", "covers": ["margin-range"], "oracle": "sozlesme",
     "input": KOTU(g="1.00000001")},
    {"id": "margin-negative", "case": "invalid", "covers": ["margin-range"], "oracle": "sozlesme",
     "input": KOTU(g="-0.00000001")},
    {"id": "zero-amounts", "case": "boundary",
     "covers": ["decimals-range", "frequency-min", "half-up-tie", "order-value-min"], "oracle": "order-value-min",
     "input": B(T(C5, SFR), "0.05", 8),
     "expected": SONUC(C5C, EK(SFR, ["0.00000000", "0.00000000", "0.00000001", "0.00000003"]))},
    {"id": "order-value-negative", "case": "invalid", "covers": ["order-value-min"], "oracle": "sozlesme",
     "input": KOTU(o="-0.00000001")},
    {"id": "frequency-negative", "case": "invalid", "covers": ["frequency-min"], "oracle": "sozlesme",
     "input": KOTU(f="-0.00000001")},
    {"id": "discount-negative", "case": "invalid", "covers": ["discount-min"], "oracle": "sozlesme",
     "input": B(T(C5, [IYI]), "-0.00000001", 2)},
    {"id": "discount-number", "case": "invalid", "covers": ["discount-min"], "oracle": "sozlesme",
     "input": B(T(C5, [IYI]), 0.1, 2)},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "retention-near-one"],
     "oracle": "decimals-range", "input": B(T(C5, OND), "0", 0),
     "expected": SONUC(C5C, EK(OND, ["3", "1", "1200", "3", "7", "4752", "99999999"]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(C5, [IYI]), "0.1", 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(C5, [IYI]), "0.1", -1)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": B(T(C5, [["M", TAM, "4", "1", "0.5"]]), "0", 2),
     "expected": SONUC(C5C, [["M", TAM, "4", "1", "0.5", DOKUZ + ".00"]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(C5, [["M", ASIM, "4", "1", "0.5"]]), "0", 2)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": B(T(C5, [["K", "0.12345678", "1", "0.5", "0.5"]]), "0.00000001", 8),
     "expected": SONUC(C5C, [["K", "0.12345678", "1", "0.5", "0.5", "0.06172839"]])},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": KOTU(r="0.123456789")},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(C5, []), "0.1", 2), "expected": SONUC(C5C, [])},
    {"id": "no-rows-output-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(C5, []), "0.1", 2, cikis="marj")},
    {"id": "no-rows-bad-discount", "case": "invalid", "covers": ["discount-min", "no-rows"], "oracle": "sozlesme",
     "input": B(T(C5, []), "-0.1", 2)},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": B(T(C5, YARI), "0.25", 2), "expected": SONUC(C5C, EK(YARI, ["0.01", "5.51", "0.13", "144.01"]))},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": B(T(C5, YAKIN), "0", 2), "expected": SONUC(C5C, EK(YAKIN, ["0.12", "0.13", "0.33", "0.67", "1.00"]))},
    {"id": "retention-near-one", "case": "edge", "covers": ["half-up-tie", "retention-near-one"],
     "oracle": "retention-near-one", "input": B(T(C5, BIR), "0.00000001", 0),
     "expected": SONUC(C5C, EK(BIR, ["50000000", "33333333", "99"]))},
    {"id": "negative-zero", "case": "edge", "covers": ["discount-min", "negative-zero"], "oracle": "negative-zero",
     "input": B(T(C5, EKSI), "-0", 2),
     "expected": SONUC(C5C, EK(EKSI, ["0.00", "0.00", "0.00", "0.00", "10.00"]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": B(T(C5, ESD), "0.10", 2), "expected": SONUC(C5C, EK(ESD, ["857.14", "144.00"]))},
    {"id": "unlisted-columns", "case": "edge", "covers": ["unlisted-columns"], "oracle": "unlisted-columns",
     "input": B(T(KAR, KARS), "0.1", 2, cikis="deger"),
     "expected": SONUC(KAR + ["deger"], EK(KARS, ["857.14", "144.00"]))},
    {"id": "duplicate-segment", "case": "edge", "covers": ["duplicate-segment"], "oracle": "duplicate-segment",
     "input": B(T(C5, YIN), "0", 2), "expected": SONUC(C5C, EK(YIN, ["400.00", "400.00", "90.00"]))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names"], "oracle": "exact-names",
     "input": B(T(ADS, ADR), "0", 2, cikis="  ", o=" ", g="marj"),
     "expected": SONUC(ADS + ["  "], EK(ADR, ["100.00", "45.00"]))},
    # önkoşullar ve şema
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in B(T(C5, [IYI]), "0.1", 2).items() if k != "decimals"}},
    {"id": "empty-cell", "case": "invalid", "oracle": "sozlesme", "input": KOTU(f="")},
    {"id": "comma-decimal", "case": "invalid", "oracle": "sozlesme", "input": KOTU(o="10,5")},
    {"id": "unknown-column", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(C5, [IYI]), "0.1", 2, g="kar")},
    {"id": "same-input-columns", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(C5, [IYI]), "0.1", 2, f="siparis")},
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(C5, [IYI]), "0.1", 2, cikis="segment")},
    {"id": "null-cell", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(C5, [IYI, [None, "10", "2", "0.5", "0.5"]]), "0.1", 2)},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(C5, [IYI]), "0.1", 2), "horizon_years": 5}},
]
