from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "process-capability-cpk"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute process capability indices Cp and Cpk per group from measurements and specification "
            "limits (constants or columns) using the sample standard deviation, with fixed 50-digit decimal "
            "arithmetic. Use it for SPC capability reports.")
GOVDE = (
    "Ölçümler ve şartname sınırlarından grup (karakteristik) başına süreç yeterlilik indekslerini Cp ve Cpk'yı "
    "hesaplar. Kaynak: AIAG SPC el kitabı tanımları; σ yerine örneklem standart sapması s (n − 1) kullanılır, alt "
    "grup içi σ (R̄/d2) kapsam dışıdır.\n\n"
    "Girdi: `table`, `value_column`, isteğe bağlı `group_column` (yoksa bütün tablo tek grup), `lsl` ve `usl` "
    "(her biri `{\"column\": ad}` ya da `{\"constant\": ondalık metin}`, tam olarak bir alan); başka alan yoktur.\n\n"
    "- Sınır sütundan veriliyorsa grubun bütün satırlarında sayısal değerce aynı olmalıdır. Her grupta LSL < USL. "
    "Sabit sınırlar satır olmasa da doğrulanır.\n"
    "- Grup başına n ≥ 2. μ = Σx / n; s = √(Σ(x − μ)² / (n − 1)); s = 0 ise girdi geçersizdir.\n"
    "- Cp = (USL − LSL) / (6s); Cpk = min(USL − μ, μ − LSL) / (3s). Cpk negatif olabilir.\n"
    "- Hesap yolu: μ, varyans V ve Cpk payı kesin kesirdir. Python `decimal` bağlamı prec=50, "
    "rounding=ROUND_HALF_EVEN: V = pay/payda bağlam bölmesiyle Decimal'e çevrilir, s = bağlamda karekök; 6s ve 3s "
    "bağlamda çarpılır; Cp payı (kesin ondalık) ve Cpk payı (pay/payda bağlam bölmesi) bu çarpımlara bağlamda "
    "bölünür.\n"
    "- Yazım: `mean` kesin μ'dan, `stdev` 50 basamaklı s'den, `cp` ve `cpk` 50 basamaklı sonuçtan 4 kesir "
    "basamağına `half_up` (tam yarıda sıfırdan uzağa: `-1.23445` → `-1.2345`) yuvarlanır ve her zaman 4 kesir "
    "basamağıyla yazılır; negatif sıfır yazılmaz (`0.0000`). `n` ondalıksız tam sayı metnidir.\n"
    "- Çıkış sütunları: `group_column` (verilmişse), `n`, `mean`, `stdev`, `cp`, `cpk`; gruplar ilk görüldükleri "
    "sırayla, eşitlik birebir dizgi eşitliği. Satırsız tablo: satırsız sonuç.\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır).\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen sütunlar tabloda vardır. Çıkış yeni tablodur: sabit "
    "adların girdi tablosunda bulunması sorun değildir, ama `group_column` sabit adlardan biriyse girdi geçersizdir. "
    "Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.")
SINIR = {"oneOf": [
    {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
    {"type": "object", "additionalProperties": False, "required": ["constant"],
     "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "value_column", "lsl", "usl"],
    "description": "Ölçüm tablosu, ölçüm sütunu, isteğe bağlı grup sütunu, alt ve üst şartname sınırı (sütun ya da "
                   "sabit).",
    "properties": {"table": TABLO, "value_column": SUTUN_ADI, "group_column": SUTUN_ADI, "lsl": SINIR, "usl": SINIR},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["column-limits", "constant-limits", "grouped", "ungrouped"]
SINIRLAR = ["column-limit-consistency", "constant-limits-no-rows", "limit-order", "n-min", "no-rows",
            "stdev-zero"]
UCLAR = ["exact-group-equality", "float-trap", "half-up-ties", "input-fixed-names", "negative-cpk",
         "negative-zero", "value-forms"]
KAPSAM = {
    "grouped": "Üç hat araya karışık (`hat-2` önce görülür); Cpk iki yanda eşit, üst yanda ve alt yanda küçük.",
    "ungrouped": "`group_column` yok: bütün tablo tek grup, çıkışta grup sütunu yok (beş sütun).",
    "constant-limits": "LSL 9.95, USL 10.05 sabit; her grup için aynı.",
    "column-limits": "LSL ve USL her satırda sütundan; gruba göre farklı USL; sabit LSL ile karışık kullanım.",
    "column-limit-consistency": "Sütun sınırı grup içinde `7`, `7.0`, `007.000` (sayıca aynı) geçerli; "
                                "`7.00000001` farkı INVALID_INPUT.",
    "constant-limits-no-rows": "Satırsız tabloda geçerli sabit sınırlar satırsız sonuç; LSL = USL ya da LSL > USL "
                               "sabit satırsız da INVALID_INPUT.",
    "limit-order": "USL = LSL + 0.00000001 geçerli; LSL = USL (`10` ve `10.0` dahil) ve LSL > USL INVALID_INPUT.",
    "n-min": "n = 2 geçerli; bir grupta n = 1 INVALID_INPUT.",
    "stdev-zero": "Bütün değerler sayıca eşit (`10`, `10.0`, `010`) s = 0 INVALID_INPUT; 0 ve 0.00000001 "
                  "(s ≈ 7.07e-9) geçerli ve Cp 47140452.0791.",
    "no-rows": "Satırsız tablo: grup sütunuyla altı, grupsuz beş çıkış sütunu, `rows` boş.",
    "half-up-ties": "Tam yarılar sıfırdan uzağa: Cp 1.00005 → 1.0001, Cpk -1.23445 → -1.2345, mean 10.00005 → "
                    "10.0001, stdev 0.00005 → 0.0001 (half_even dördünde farklı sonuç verirdi).",
    "float-trap": "0.1, 0.2, 0.3: s tam 0.1, Cp tam 1.00005 → 1.0001; ikili kayan nokta bu yarıyı bozar.",
    "negative-cpk": "Ortalama LSL'nin altında ya da USL'nin üstünde: Cpk negatif (-0.1667, -1.2345).",
    "negative-zero": "Cpk -0.00003 ve mean -0.000005 `0.0000` yazılır; mean -0.00005 tam yarıda `-0.0001`.",
    "exact-group-equality": "`A`, `a` ve `A ` ayrı gruplardır; ilk görülme sırasıyla yazılır, sıralanmaz.",
    "input-fixed-names": "Girdi tablosunda `mean` ve `cp` adlı sütunlar ve `n` adlı ölçüm sütunu sorun değildir.",
    "value-forms": "`010.0`, `9.000`, `11` ve sabit `07.0`, `13.00` sayısal değerleriyle hesaplanır.",
}
ORNEK_GECERLI = "grouped-constant-limits"
ORNEK_GECERSIZ = "stdev-zero"
OGRETI = ("Cp şartname genişliğini 6s ile, Cpk ortalamanın yakın sınıra uzaklığını 3s ile karşılaştırır; s örneklem "
          "standart sapmasıdır (n − 1). Ortalama ve varyans kesin kesirle, karekök ve bölmeler 50 basamaklı "
          "decimal bağlamında hesaplanır; yuvarlama yalnız yazımda ve tam yarıda sıfırdan uzağadır. Sınırlar sütundan "
          "gelirse grup içinde sabit olmalı; her grupta LSL < USL, n ≥ 2 ve s > 0 olmalıdır.")
KAYNAK = ("Tanımlar: AIAG Statistical Process Control (SPC) Reference Manual, 2. baskı (2005), Cp = (USL − LSL) / 6σ, "
          "Cpk = min(CPU, CPL); σ yerine sözleşme gereği örneklem s (n − 1). Beklenen değerler beceri koşusundan "
          "önce elle hesaplandı: veriler s'nin kesin (1, 0.1, 0.00005) ya da √2, √(20/3), √0.00025 katı olacağı "
          "biçimde seçildi; irrasyonel sonuçlar ve yarı durumları yalnız aritmetik denetimi için sözleşmedeki 50 "
          "basamaklı `decimal` yoluyla ayrıca karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. μ = Σx/n kesin; V = Σ(x − μ)²/(n − 1); s = √V; Cp = (USL − LSL)/(6s); Cpk = min(USL − μ, μ − LSL)/(3s).
Yazım 4 kesir basamağı, tam yarıda sıfırdan uzağa; `-0.0000` yerine `0.0000`. Satırlar: grup, n, mean, stdev, cp, cpk.
Yarı durumlarında s kesin seçildi (1, 0.1, 0.00005), böylece 50 basamaklı yol kesin değeri verir.

Varsayımlar (sözleşme açıkça söylemiyor):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- Grup hücresi için kural yoktur; vektörlerde grup hücreleri boş olmayan sıradan metindir. Grup, ölçüm ve sınır
  sütunu adlarının birbirine eşit olduğu durum sınanmadı.
- Sınır sütunu verilmişse hücreleri ondalık metin desenine uymalıdır (kurala uymayan tek hücre).

## grouped / constant-limits (LSL 9.95, USL 10.05)
hat-2: 10.02, 10.03, 10.01, 10.04, 10.00 → Σ 50.10, μ 10.02; sapmalar 0, .01, −.01, .02, −.02 → Σ² 0.001; V = 0.00025;
s = 0.015811388… → 0.0158. 6s = 0.0948683; Cp = 0.1/0.0948683 = 1.0540926 → 1.0541. Cpk = min(0.03, 0.07)/0.0474342 =
0.6324555 → 0.6325.
hat-1: 10.00, 10.01, 9.99, 10.02, 9.98 → μ 10.00, aynı s; Cpk = 0.05/0.0474342 = 1.0540926 → 1.0541.
hat-3: 9.97, 9.98, 9.96, 9.99, 9.95 → μ 9.97, aynı s; Cpk = min(0.08, 0.02)/0.0474342 = 0.4216370 → 0.4216 (alt yan).
Sıra: hat-2, hat-1, hat-3 (ilk görülme).

## ungrouped / column-limits
12, 14, 16, 18 → μ 15; Σ² 9+1+1+9 = 20; V = 20/3; s = 2.5819889 → 2.5820. LSL sütunu 6 (`6`, `6.0`, `06`, `6`), USL
26. Cp = 20/15.4919334 = 1.2909944 → 1.2910. Cpk = min(11, 9)/7.7459667 = 1.1618950 → 1.1619. Çıkış beş sütun.

## column-limits (karışık: LSL sabit 0, USL sütun)
K1: 1, 2, 3, USL 5 → μ 2, s 1; Cp 5/6 = 0.83333 → 0.8333; Cpk min(3, 2)/3 = 0.66667 → 0.6667.
K2: 2, 4, 6, 8, USL 20 → μ 5, V 20/3, s 2.5820; Cp 20/15.4919334 = 1.2910; Cpk min(15, 5)/7.7459667 = 0.6454972 →
0.6455.

## half-up-ties (sütun sınırları)
G1: 9, 10, 11 (s 1), LSL 6.99985, USL 13.00015: Cp 6.0003/6 = 1.00005 → 1.0001; Cpk 3.00015/3 = 1.00005 → 1.0001.
G2: 9, 10, 11, LSL 0, USL 6.29665: Cp 6.29665/6 = 1.0494417 → 1.0494; Cpk min(−3.70335, 10)/3 = −1.23445 → −1.2345.
G3: 10.0000, 10.0001 → μ 10.00005 → 10.0001; s = 0.00005·√2 = 0.0000707 → 0.0001; LSL 9.9999, USL 10.0002:
Cp 0.0003/(0.0003·√2) = 1/√2 = 0.7071068 → 0.7071; Cpk 0.00015/(0.00015·√2) → 0.7071.
G4: 9.99995, 10, 10.00005 → μ 10; Σ² 2·0.00005² = 5e-9; V 2.5e-9; s = 0.00005 → 0.0001 (half_even 0.0000 verirdi);
LSL 9.9997, USL 10.0003: Cp 0.0006/0.0003 = 2 → 2.0000; Cpk 0.0003/0.00015 = 2.0000.

## float-trap
0.1, 0.2, 0.3 → μ 0.2; Σ² 0.02; V 0.01; s 0.1. LSL −0.1, USL 0.50003: Cp 0.60003/0.6 = 1.00005 → 1.0001;
Cpk min(0.30003, 0.3)/0.3 = 1 → 1.0000.

## negative-cpk ve negative-zero (sütun sınırları)
N1: 9, 10, 11, LSL 0, USL 9.99991: Cp 9.99991/6 = 1.6666517 → 1.6667; Cpk −0.00009/3 = −0.00003 → `0.0000`.
N2: 9, 10, 11, LSL 10.5, USL 12: Cp 1.5/6 = 0.25 → 0.2500; Cpk min(2, −0.5)/3 = −0.16667 → −0.1667.
N3: −0.0001, 0 → μ −0.00005 → tam yarı → −0.0001; s 0.0000707 → 0.0001; LSL −0.0003, USL 0.0003:
Cp 0.0006/0.000424264 = √2 = 1.4142136 → 1.4142; Cpk min(0.00035, 0.00025)/0.000212132 = 1.1785113 → 1.1785.
N4: −0.00003, 0.00002 → μ −0.000005 → `0.0000`; s = 0.000025·√2 = 0.0000354 → 0.0000; LSL −1, USL 1:
1/(3s) = 9428.0904158; Cp 2/(6s) = 9428.0904; Cpk 0.999995 × 9428.0904158 = 9428.0432754 → 9428.0433.

## exact-group-equality (LSL 0, USL 10 sabit)
Satır sırası `A `, `a`, `A`. `A `: 5, 9 → μ 7, V 8, s 2.8284271; Cp 10/16.9705627 = 0.5892557 → 0.5893;
Cpk min(3, 7)/8.4852814 = 0.3535534 → 0.3536. `a`: 2, 4 → μ 3, s √2 = 1.4142; Cp 10/8.4852814 = 1.1785113 → 1.1785;
Cpk 3/4.2426407 = 0.7071. `A`: 1, 3 → μ 2; Cp 1.1785; Cpk 2/4.2426407 = 0.4714045 → 0.4714.

## n-min
4, 6 (n 2) → μ 5, s √2; LSL 2, USL 8: Cp 6/(6√2) = 0.7071; Cpk 3/(3√2) = 0.7071. Bir grupta tek ölçüm → INVALID_INPUT.

## stdev-zero
`10`, `10.0`, `010` → s 0 → INVALID_INPUT. Hemen yanı: 0, 0.00000001 → μ 0.000000005 → 0.0000; V 5e-17;
s 7.0710678e-9 → 0.0000; LSL −1, USL 1: Cp = 1/(3s) = 47140452.0791032 → 47140452.0791; Cpk = 0.999999995/(3s) =
47140451.8434009 → 47140451.8434.

## limit-order
9, 10, 11; LSL 10, USL 10.00000001: Cp 0.00000001/6 → 0.0000; Cpk min(0.00000001, 0)/3 = 0 → 0.0000.
LSL 10, USL 10 → INVALID_INPUT; LSL `10.0`, USL `10` → INVALID_INPUT; LSL 13, USL 7 → INVALID_INPUT; sütun
sınırlarında bir grupta LSL = USL → INVALID_INPUT.

## column-limit-consistency
Grup P: LSL hücreleri `7`, `7.0`, `007.000` (aynı), USL `13`; 9, 10, 11 → Cp 1.0000, Cpk 1.0000. Hücre `7.00000001`
→ INVALID_INPUT.

## constant-limits-no-rows ve no-rows
Satırsız, sabit 0 ve 1 → rows []; grup sütunlu altı, grupsuz beş sütun. Satırsız, sabit 5 ve 5 → INVALID_INPUT;
sabit 6 ve 5 → INVALID_INPUT.

## value-forms
`010.0`, `9.000`, `11` → 10, 9, 11; sabit `07.0`, `13.00` → Cp 6/6 = 1.0000, Cpk 3/3 = 1.0000.

## input-fixed-names
Ölçüm sütunu `n`, ayrıca `mean` ve `cp` sütunları (içerikleri metin): 9, 10, 11; LSL 7, USL 13 → 1.0000, 1.0000.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SB = lambda deger: {"constant": deger}  # noqa: E731
SU = lambda ad: {"column": ad}  # noqa: E731


def C(tablo, lsl, usl, deger="x", grup=None):
    girdi = {"table": tablo, "value_column": deger, "lsl": lsl, "usl": usl}
    if grup is not None:
        girdi["group_column"] = grup
    return girdi


def SONUC(satirlar, grup="g"):
    sutunlar = ([grup] if grup else []) + ["n", "mean", "stdev", "cp", "cpk"]
    return {"table": T(sutunlar, satirlar)}


def GRUPLU(gruplar):
    """[(grup, [değerler], lsl, usl)] → (g, x, lsl, usl) satırları, gruplar arka arkaya."""
    return [[g, x, l, u] for g, xs, l, u in gruplar for x in xs]


GXLU = ["g", "x", "lsl", "usl"]
GX = ["g", "x"]
HAT = [["hat-2", "10.02"], ["hat-1", "10.00"], ["hat-3", "9.97"], ["hat-2", "10.03"], ["hat-1", "10.01"],
       ["hat-3", "9.98"], ["hat-2", "10.01"], ["hat-1", "9.99"], ["hat-3", "9.96"], ["hat-2", "10.04"],
       ["hat-1", "10.02"], ["hat-3", "9.99"], ["hat-2", "10.00"], ["hat-1", "9.98"], ["hat-3", "9.95"]]
TEKGRUP = [["12", "6", "26", "a"], ["14", "6.0", "26.00", "b"], ["16", "06", "026", "c"], ["18", "6", "26", "d"]]
KARISIK = [["K1", "1", "5"], ["K2", "2", "20"], ["K1", "2", "5"], ["K2", "4", "20.0"], ["K1", "3", "5"],
           ["K2", "6", "20"], ["K2", "8", "20"]]
YARI = GRUPLU([("G1", ["9", "10", "11"], "6.99985", "13.00015"), ("G2", ["9", "10", "11"], "0", "6.29665"),
               ("G3", ["10.0000", "10.0001"], "9.9999", "10.0002"),
               ("G4", ["9.99995", "10", "10.00005"], "9.9997", "10.0003")])
EKSI = GRUPLU([("N1", ["9", "10", "11"], "0", "9.99991"), ("N2", ["9", "10", "11"], "10.5", "12"),
               ("N3", ["-0.0001", "0"], "-0.0003", "0.0003"), ("N4", ["-0.00003", "0.00002"], "-1", "1")])
ESIT = [["A ", "5"], ["a", "2"], ["A", "1"], ["A ", "9"], ["a", "4"], ["A", "3"]]
DOKUZ_ON_ON1 = [["9"], ["10"], ["11"]]
VEKTORLER = [
    {"id": "grouped-constant-limits", "case": "typical", "covers": ["constant-limits", "grouped"],
     "oracle": "grouped-constant-limits",
     "input": C(T(GX, HAT), SB("9.95"), SB("10.05"), grup="g"),
     "expected": SONUC([["hat-2", "5", "10.0200", "0.0158", "1.0541", "0.6325"],
                        ["hat-1", "5", "10.0000", "0.0158", "1.0541", "1.0541"],
                        ["hat-3", "5", "9.9700", "0.0158", "1.0541", "0.4216"]])},
    {"id": "ungrouped-column-limits", "case": "typical", "covers": ["column-limits", "ungrouped"],
     "oracle": "ungrouped-column-limits",
     "input": C(T(["x", "lsl", "usl", "parca"], TEKGRUP), SU("lsl"), SU("usl")),
     "expected": SONUC([["4", "15.0000", "2.5820", "1.2910", "1.1619"]], grup=None)},
    {"id": "mixed-limits", "case": "typical", "covers": ["column-limits", "constant-limits", "grouped"],
     "oracle": "column-limits",
     "input": C(T(["g", "x", "usl"], KARISIK), SB("0"), SU("usl"), grup="g"),
     "expected": SONUC([["K1", "3", "2.0000", "1.0000", "0.8333", "0.6667"],
                        ["K2", "4", "5.0000", "2.5820", "1.2910", "0.6455"]])},
    # sınırlar
    {"id": "n-two", "case": "boundary", "covers": ["n-min"], "oracle": "n-min",
     "input": C(T(["x"], [["4"], ["6"]]), SB("2"), SB("8")),
     "expected": SONUC([["2", "5.0000", "1.4142", "0.7071", "0.7071"]], grup=None)},
    {"id": "n-one", "case": "invalid", "covers": ["n-min"], "oracle": "sozlesme",
     "input": C(T(GX, [["A", "4"], ["A", "6"], ["B", "5"]]), SB("2"), SB("8"), grup="g")},
    {"id": "stdev-zero", "case": "invalid", "covers": ["stdev-zero"], "oracle": "sozlesme",
     "input": C(T(["x"], [["10"], ["10.0"], ["010"]]), SB("9"), SB("11"))},
    {"id": "stdev-tiny", "case": "boundary", "covers": ["stdev-zero"], "oracle": "stdev-zero",
     "input": C(T(["x"], [["0"], ["0.00000001"]]), SB("-1"), SB("1")),
     "expected": SONUC([["2", "0.0000", "0.0000", "47140452.0791", "47140451.8434"]], grup=None)},
    {"id": "limit-order-narrow", "case": "boundary", "covers": ["limit-order"], "oracle": "limit-order",
     "input": C(T(["x"], DOKUZ_ON_ON1), SB("10"), SB("10.00000001")),
     "expected": SONUC([["3", "10.0000", "1.0000", "0.0000", "0.0000"]], grup=None)},
    {"id": "limit-equal", "case": "invalid", "covers": ["limit-order"], "oracle": "sozlesme",
     "input": C(T(["x"], DOKUZ_ON_ON1), SB("10"), SB("10"))},
    {"id": "limit-equal-forms", "case": "invalid", "covers": ["limit-order"], "oracle": "sozlesme",
     "input": C(T(["x"], DOKUZ_ON_ON1), SB("10.0"), SB("10"))},
    {"id": "limit-reversed", "case": "invalid", "covers": ["limit-order"], "oracle": "sozlesme",
     "input": C(T(["x"], DOKUZ_ON_ON1), SB("13"), SB("7"))},
    {"id": "limit-equal-in-one-group", "case": "invalid", "covers": ["column-limits", "limit-order"],
     "oracle": "sozlesme",
     "input": C(T(GXLU, GRUPLU([("A", ["9", "10", "11"], "7", "13"), ("B", ["9", "10", "11"], "12", "12")])),
                SU("lsl"), SU("usl"), grup="g")},
    {"id": "column-limit-same-value", "case": "boundary", "covers": ["column-limit-consistency"],
     "oracle": "column-limit-consistency",
     "input": C(T(GXLU, [["P", "9", "7", "13"], ["P", "10", "7.0", "13"], ["P", "11", "007.000", "13"]]),
                SU("lsl"), SU("usl"), grup="g"),
     "expected": SONUC([["P", "3", "10.0000", "1.0000", "1.0000", "1.0000"]])},
    {"id": "column-limit-differs", "case": "invalid", "covers": ["column-limit-consistency"], "oracle": "sozlesme",
     "input": C(T(GXLU, [["P", "9", "7", "13"], ["P", "10", "7.00000001", "13"], ["P", "11", "7", "13"]]),
                SU("lsl"), SU("usl"), grup="g")},
    {"id": "no-rows-grouped", "case": "boundary", "covers": ["constant-limits-no-rows", "no-rows"],
     "oracle": "no-rows", "input": C(T(GX, []), SB("0"), SB("1"), grup="g"), "expected": SONUC([])},
    {"id": "no-rows-ungrouped", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": C(T(["x", "lsl", "usl"], []), SU("lsl"), SU("usl")), "expected": SONUC([], grup=None)},
    {"id": "no-rows-equal-constants", "case": "invalid", "covers": ["constant-limits-no-rows"], "oracle": "sozlesme",
     "input": C(T(GX, []), SB("5"), SB("5"), grup="g")},
    {"id": "no-rows-reversed-constants", "case": "invalid", "covers": ["constant-limits-no-rows"],
     "oracle": "sozlesme", "input": C(T(["x"], []), SB("6"), SB("5"))},
    # uçlar
    {"id": "half-up-ties", "case": "edge", "covers": ["half-up-ties", "negative-cpk"], "oracle": "half-up-ties",
     "input": C(T(GXLU, YARI), SU("lsl"), SU("usl"), grup="g"),
     "expected": SONUC([["G1", "3", "10.0000", "1.0000", "1.0001", "1.0001"],
                        ["G2", "3", "10.0000", "1.0000", "1.0494", "-1.2345"],
                        ["G3", "2", "10.0001", "0.0001", "0.7071", "0.7071"],
                        ["G4", "3", "10.0000", "0.0001", "2.0000", "2.0000"]])},
    {"id": "float-trap", "case": "edge", "covers": ["float-trap", "half-up-ties"], "oracle": "float-trap",
     "input": C(T(["x"], [["0.1"], ["0.2"], ["0.3"]]), SB("-0.1"), SB("0.50003")),
     "expected": SONUC([["3", "0.2000", "0.1000", "1.0001", "1.0000"]], grup=None)},
    {"id": "negative-values", "case": "edge", "covers": ["half-up-ties", "negative-cpk", "negative-zero"],
     "oracle": "negative-cpk",
     "input": C(T(GXLU, EKSI), SU("lsl"), SU("usl"), grup="g"),
     "expected": SONUC([["N1", "3", "10.0000", "1.0000", "1.6667", "0.0000"],
                        ["N2", "3", "10.0000", "1.0000", "0.2500", "-0.1667"],
                        ["N3", "2", "-0.0001", "0.0001", "1.4142", "1.1785"],
                        ["N4", "2", "0.0000", "0.0000", "9428.0904", "9428.0433"]])},
    {"id": "exact-group-equality", "case": "edge", "covers": ["exact-group-equality"],
     "oracle": "exact-group-equality",
     "input": C(T(GX, ESIT), SB("0"), SB("10"), grup="g"),
     "expected": SONUC([["A ", "2", "7.0000", "2.8284", "0.5893", "0.3536"],
                        ["a", "2", "3.0000", "1.4142", "1.1785", "0.7071"],
                        ["A", "2", "2.0000", "1.4142", "1.1785", "0.4714"]])},
    {"id": "value-forms", "case": "edge", "covers": ["value-forms"], "oracle": "value-forms",
     "input": C(T(["x"], [["010.0"], ["9.000"], ["11"]]), SB("07.0"), SB("13.00")),
     "expected": SONUC([["3", "10.0000", "1.0000", "1.0000", "1.0000"]], grup=None)},
    {"id": "input-fixed-names", "case": "edge", "covers": ["input-fixed-names"], "oracle": "input-fixed-names",
     "input": C(T(["n", "mean", "cp"], [["9", "x", "y"], ["10", "x", "y"], ["11", "x", "y"]]), SB("7"), SB("13"),
                deger="n"),
     "expected": SONUC([["3", "10.0000", "1.0000", "1.0000", "1.0000"]], grup=None)},
    # önkoşullar ve şema
    {"id": "group-column-fixed-name", "case": "invalid", "oracle": "sozlesme",
     "input": C(T(["cpk", "x"], [["A", "1"], ["A", "2"]]), SB("0"), SB("3"), grup="cpk")},
    {"id": "group-column-n", "case": "invalid", "oracle": "sozlesme",
     "input": C(T(["n", "x"], [["A", "1"], ["A", "2"]]), SB("0"), SB("3"), grup="n")},
    {"id": "value-not-decimal", "case": "invalid", "oracle": "sozlesme",
     "input": C(T(["x"], [["1"], ["2"], ["1,5"]]), SB("0"), SB("3"))},
    {"id": "value-nine-decimals", "case": "invalid", "oracle": "sozlesme",
     "input": C(T(["x"], [["1"], ["2.000000001"]]), SB("0"), SB("3"))},
    {"id": "value-empty", "case": "invalid", "oracle": "sozlesme",
     "input": C(T(["x"], [["1"], ["2"], [""]]), SB("0"), SB("3"))},
    {"id": "limit-cell-not-decimal", "case": "invalid", "oracle": "sozlesme",
     "input": C(T(["x", "lsl"], [["1", "0"], ["2", "abc"]]), SU("lsl"), SB("3"))},
    {"id": "constant-not-decimal", "case": "invalid", "oracle": "sozlesme",
     "input": C(T(["x"], [["1"], ["2"]]), SB("0"), SB("3e0"))},
    {"id": "unknown-limit-column", "case": "invalid", "oracle": "sozlesme",
     "input": C(T(["x"], [["1"], ["2"]]), SU("lsl"), SB("3"))},
    {"id": "unknown-group-column", "case": "invalid", "oracle": "sozlesme",
     "input": C(T(["x"], [["1"], ["2"]]), SB("0"), SB("3"), grup="hat")},
    {"id": "limit-both-fields", "case": "invalid", "oracle": "sozlesme",
     "input": C(T(["x", "lsl"], [["1", "0"], ["2", "0"]]), {"column": "lsl", "constant": "0"}, SB("3"))},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": C(T(GX, [["A", "1"], ["A"]]), SB("0"), SB("3"), grup="g")},
    {"id": "missing-usl", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(["x"], [["1"], ["2"]]), "value_column": "x", "lsl": SB("0")}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**C(T(["x"], [["1"], ["2"]]), SB("0"), SB("3")), "sigma": "within"}},
]
