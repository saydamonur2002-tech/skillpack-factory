from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "voltage-divider"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the unloaded voltage divider output Vin*R2/(R1+R2) and the divider current Vin/(R1+R2) exactly, "
            "rounded half-up, as two new columns of the shared table. Use it for bias and sense resistor checks.")
GOVDE = (
    "Her satırda giriş gerilimi Vin ile R1 (üst) ve R2 (alt) dirençlerinden yüksüz gerilim bölücünün çıkış "
    "gerilimini Vout = Vin · R2 / (R1 + R2) ve akımını I = Vin / (R1 + R2) hesaplar; ikisini `vout_column` ve "
    "`current_column` adlarıyla tablonun sonuna bu sırayla ekler. Diğer sütunlar ve satır sırası değişmez.\n\n"
    "Girdi: `table`, `vin`, `r1`, `r2` (her biri `{\"column\": ad}` ya da `{\"constant\": ondalık metin}`, tam bir "
    "alan), `vout_column`, `current_column`, `vout_decimals`, `current_decimals` (0–8 JSON tam sayı); yedisi de "
    "zorunlu, başka alan yok.\n\n"
    "- Değerler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır). Vin her işarette "
    "olabilir; R1 > 0 ve R2 > 0. Sabitler ve basamaklar satır olmasa da doğrulanır.\n"
    "- Birim dönüştürülmez: volt ve ohm → amper; R1 ve R2 kΩ ise Vout değişmez, akım mA olur.\n"
    "- Vout ve I ayrı ayrı kesin kesir olarak hesaplanır (Vout, I'dan türetilmez) ve tek kez `half_up` ile "
    "(tam yarıda sıfırdan uzağa) istenen kesir basamağına yuvarlanır; her zaman tam o kadar basamakla yazılır "
    "(0 basamakta nokta yok). `-0` yazılmaz.\n"
    "- Yuvarlanmış değerin tam kısmı 32 basamağı aşarsa girdi geçersizdir.\n\n"
    "Önkoşullar: `column` adları birbirinden farklı ve tabloda var; iki çıkış adı farklı ve tabloda yok; her satır "
    "başlık genişliğinde; ad eşleşmesi birebir. Kurala uymayan tek bir hücre ya da satır bütün girdiyi "
    "INVALID_INPUT yapar. Satırsız tablo: yalnız iki sütun adı eklenir.")
KAYNAK_SEMA = {"oneOf": [
    {"type": "object", "additionalProperties": False, "required": ["column"], "properties": {"column": SUTUN_ADI}},
    {"type": "object", "additionalProperties": False, "required": ["constant"],
     "properties": {"constant": {"type": "string", "pattern": ONDALIK}}}]}
BASAMAK = {"type": "integer", "minimum": 0, "maximum": 8}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "vin", "r1", "r2", "vout_column", "current_column", "vout_decimals", "current_decimals"],
    "description": "Tablo, Vin, R1 ve R2 kaynakları (sütun ya da sabit), iki yeni sütun adı ve kesir basamakları.",
    "properties": {
        "table": TABLO, "vin": KAYNAK_SEMA, "r1": KAYNAK_SEMA, "r2": KAYNAK_SEMA, "vout_column": SUTUN_ADI,
        "current_column": SUTUN_ADI, "vout_decimals": BASAMAK, "current_decimals": BASAMAK,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["column-sources", "constant-sources"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows", "resistance-positive"]
UCLAR = ["decimal-forms", "exact-names", "half-up-tie", "independent-rounding", "near-tie", "negative-zero"]
KAPSAM = {
    "column-sources": "Vin, R1, R2 aynı satırdaki sütunlardan; adı geçmeyen sütun denetlenmez.",
    "constant-sources": "Sabit ve sütun karışık kaynaklar; üçü de sabit olabilir.",
    "decimals-range": "`vout_decimals`/`current_decimals` 0 (noktasız) ve 8 geçerli; 9, -1, `\"2\"` ve `true` "
                      "INVALID_INPUT.",
    "resistance-positive": "R1 ve R2 `0.00000001` geçerli; `0`, `-0`, `-4700` hücrede ve sabit `0` satırsız tabloda "
                           "INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı yuvarlanmış sonuç geçerli; akımda 33 basamak ya da Vout'un "
                          "yuvarlanınca 10^32 olması INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı girdi kesin hesaplanır; 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: iki çıkış sütun adı eklenir, `rows` boş; sabitler yine doğrulanır.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 0.75 → 0.8, -0.25 → -0.3, 0.5 → 1, -0.5 → -1.",
    "near-tie": "Yarıya çok yakın ama yarı olmayan değerler (0.624999995, 0.625000005) en yakına.",
    "negative-zero": "Sıfıra yuvarlanan negatif sonuç ve `-0`, `-0.00` Vin `0.00` yazılır; -0.005 → `-0.01`.",
    "independent-rounding": "Vout, yuvarlanmış I'dan türetilmez: 2/3 V → 0.67 iken I 0.33 (0.33 × 2 = 0.66 değil).",
    "decimal-forms": "`05.0`, `0100`, `100.00`, `001`, `-0.0` gibi yazımlar sayısal değeriyle; hücreler olduğu gibi "
                     "kalır. `+5`, `4k7`, boş hücre INVALID_INPUT.",
    "exact-names": "Çıkış adı yalnız harf büyüklüğüyle ayrı (`vin` ↔ `Vin`) ya da yalnız boşluk; yinelenen satırlar.",
}
ORNEK_GECERLI = "column-sources"
ORNEK_GECERSIZ = "r2-zero"
OGRETI = ("Bölücü bağıntısı Vout = Vin · R2 / (R1 + R2) ve I = Vin / (R1 + R2) kesin kesirle hesaplanır; her değer "
          "girdiden ayrı ayrı bulunur ve yalnız sonda bir kez `half_up` ile yuvarlanır. Direnç sıfır ya da negatifse, "
          "tek satırda bile olsa, bütün girdi geçersizdir. Sonuç her zaman istenen kesir basamağıyla yazılır.")
KAYNAK = ("Gerilim bölücü bağıntısı: Ohm yasası ve seri dirençler (NAVEDTRA 14173, NEETS Module 1, seri devreler ve "
          "gerilim bölücüler; ABD hükümeti belgesi, kamu malı). Yuvarlama: tam yarıda sıfırdan uzağa (IEEE 754-2008 "
          "roundTiesToAway, ondalık basamağa). Beklenen değerler beceri koşusundan önce elle kesir hesabıyla bulundu; "
          "yalnız aritmetik denetimi için `fractions.Fraction` ile ayrı bir kesin hesap karşılaştırıldı (beceri "
          "kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: S = R1 + R2; Vout = Vin · R2 / S ve I = Vin / S kesin kesir; her biri kendi basamağında, kesilen
kısım yarıyla karşılaştırılarak `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır. Çıkış sütunları aksi yazılmadıkça
vout, i; sütunlar vin, r1, r2. Gösterim: (Vin, R1, R2) → Vout; I.

Varsayımlar: yok; her beklenti sözleşmenin açık bir maddesine dayanır.

Sözleşmenin sessiz kaldığı, yanlış yazdığı ya da vektörle ifade edilemeyen noktalar (bunlar için vektör yazılmadı):
- Sözleşmedeki örnek "aynı Vin (32 dokuz) ile `vout_decimals` 0 → Vout yuvarlanınca 33 basamak" aritmetik olarak
  yanlıştır: R1 = R2 iken Vout = Vin/2 = 49999…9.5 (32 basamak), yuvarlanınca 5 × 10^31, yine 32 basamaktır. O örnek
  girdisi yalnız akım (≈ 5 × 10^39) yüzünden geçersizdir. Vout'un yuvarlanınca 33 basamağa çıktığı durum burada ayrı
  bir girdiyle (Vin = 32 dokuz + `.99999999`, R1 = 0.00000001, R2 = 32 dokuz) sınandı.
- `vout_decimals` için `2.0`: sözleşme geçersiz diyor ama RFC 8785 (JCS) gösteriminde `2.0` sayısı `2` yazılır ve
  JSON Schema `integer` tipi `2.0`'ı kabul eder; sözlük vektörle ifade edilemiyor.
- Yinelenen JSON anahtarı (`INVALID_JSON`) sözlük vektörle ifade edilemiyor.

## column-sources
Sütunlar devre, vin, r1, r2, not; çıkış vout_v (3 basamak), i_a (5 basamak).
A (9, 1000, 2000): S 3000; Vout 18000/3000 = 6 → 6.000; I 9/3000 = 0.003 → 0.00300.
B (3.3, 6800, 10000): S 16800; Vout 33000/16800 = 1.9642857… → 1.964; I 3.3/16800 = 0.000196428… → 5. basamaktan
sonra 6 → 0.00020.
C (12, 4700, 4700): Vout 6 → 6.000; I 12/9400 = 0.0012765957… → 0.00128.
D (5, 2200, 3300): S 5500; Vout 16500/5500 = 3 → 3.000; I 5/5500 = 0.000909090… → 0.00091.
`not` hücreleri (boş dahil) denetlenmez.

## constant-sources
Vin sabit 24, R1 sütun, R2 sabit 1000; Vout 2, I 4 basamak. R1 1000: S 2000, Vout 24000/2000 = 12 → 12.00,
I 0.012 → 0.0120. R1 3000: 6 → 6.00; 0.006 → 0.0060. R1 2000: 8 → 8.00; 0.008 → 0.0080. R1 500: 24000/1500 = 16 →
16.00; 0.016 → 0.0160. R1 7000: 3 → 3.00; 0.003 → 0.0030.
Üçü sabit (10, 1, 4), Vout 1, I 3 basamak, iki satır: Vout 40/5 = 8 → 8.0; I 10/5 = 2 → 2.000.

## decimals-range
0 basamak: (10, 1, 2) → 20/3 = 6.67 → 7; 10/3 = 3.33 → 3. (1, 1, 1) → 0.5 → 1; 0.5 → 1. (-1, 1, 1) → -1; -1.
(7, 3, 4) → 4; 1. (-0.8, 1, 1) → -0.4 → 0; -0.4 → 0 (`-0` değil). Ondalık nokta yazılmaz.
8 basamak: (1, 1, 2) → 2/3 = 0.66666666|67 → 0.66666667; 1/3 → 0.33333333. (1, 3, 4) → 4/7 = 0.57142857|14 →
0.57142857; 1/7 = 0.14285714|28 → 0.14285714. (1, 1, 1) → 0.50000000; 0.50000000.
`vout_decimals` 9, `current_decimals` -1, `"2"`, `true` → INVALID_INPUT.

## resistance-positive
Vout 2, I 0 basamak. (1, 0.00000001, 0.00000001) → 0.5 → 0.50; I = 1/0.00000002 = 50000000.
(-3, 0.00000001, 2) → -6/2.00000001 = -2.9999999850… → -3.00; I = -3/2.00000001 = -1.4999999925… → -1 (yarı değil).
r2 hücresi `0`, r1 hücresi `-0`, r2 hücresi `-4700`, satırsız tabloda r1 sabit `0` → INVALID_INPUT.

## integer-digits-max
N = 32 dokuz. 0/0 basamak: (N, 1, 1) → N/2 = 4999…9.5 → 50000000000000000000000000000000 (32 basamak); I aynı.
(N, 0.5, 0.5) → Vout N/2 → 5 × 10^31; I = N/1 = N. (-N, 1, 1) → -5 × 10^31; -5 × 10^31.
(N, 0.4, 0.5): Vout = 0.5N/0.9 = 55555555555555555555555555555555 (32 basamak) ama I = N/0.9 =
111111111111111111111111111111110 (33 basamak) → INVALID_INPUT.
V = N.99999999 (= 10^32 − 10^-8), R1 0.00000001, R2 N: S = N + 10^-8. Vout = V · N / S = V − V · 10^-8 / S;
V/S biraz büyüktür 1'den (≈ 1 + 10^-32), bu yüzden Vout = 10^32 − 2 × 10^-8 − ε (ε ≈ 10^-40).
`vout_decimals` 0 → 10^32 (33 basamak) → INVALID_INPUT. `vout_decimals` 8 →
99999999999999999999999999999999.99999998 (32 basamak), geçerli; I = V/S ≈ 1 + 10^-32 → 8 basamak 1.00000000.

## fraction-digits-max
8/8 basamak: (0.00000001, 0.00000001, 0.00000003): S 0.00000004; Vout = 0.00000001 · 3/4 = 0.0000000075 → tam yarı
→ 0.00000001; I = 1/4 = 0.25 → 0.25000000. r1 `1.000000001` → INVALID_INPUT.

## no-rows
columns [vin, r2], rows []; vin sütun, r1 sabit 1000, r2 sütun → columns [vin, r2, vout, i], rows [].

## half-up-tie
1/1 basamak: (1, 1, 3) → 0.75 → 0.8; 0.25 → 0.3. (-1, 1, 3) → -0.8; -0.3. (3, 1, 4) → 2.4; 0.6 (yarı değil).
(0.5, 1, 1) → 0.25 → 0.3; 0.3. (1.5, 1, 1) → 0.75 → 0.8; 0.8. (-0.5, 1, 1) → -0.3; -0.3.

## near-tie
2/2 basamak: (1.24999999, 1, 1) → 0.624999995 → 0.62; 0.62. (1.25000001, 1, 1) → 0.625000005 → 0.63; 0.63.
(-1.25000001, 1, 1) → -0.63; -0.63.

## negative-zero
2/2 basamak: (-0.009, 1, 1) → -0.0045 → 0.00; 0.00. (-0.01, 1, 1) → -0.005 tam yarı → -0.01; -0.01.
(-0, 5, 5) → 0.00; 0.00. (-0.00, 1, 3) → 0.00; 0.00. (0, 2, 3) → 0.00; 0.00.

## independent-rounding
2/2 basamak: (1, 1, 2) → 2/3 → 0.67; 1/3 → 0.33. (2, 1, 2) → 4/3 → 1.33; 2/3 → 0.67 (0.67 × 2 = 1.34 değil).
(5, 2, 7) → 35/9 = 3.888… → 3.89; 5/9 = 0.555… → 0.56 (0.56 × 7 = 3.92 değil).

## decimal-forms
3/3 basamak: (`05.0`, `0100`, `100.00`) → 5 · 100 / 200 = 2.5 → 2.500; 5/200 = 0.025 → 0.025.
(`1.10`, `001`, `1.0`) → 0.55 → 0.550; 0.550. (`-0.0`, `07`, `3`) → 0.000; 0.000. Hücreler olduğu gibi kalır.
Vin `+5`, r2 `4k7`, Vin `""` → INVALID_INPUT.

## exact-names
Sütunlar Vin, r1, r2, not; çıkış adları `vin` (küçük harf, tabloda yok) ve ` ` (yalnız boşluk); 1/1 basamak.
(10, 4, 6) iki satırda → Vout 60/10 = 6 → 6.0; I 1 → 1.0.

## Ad ve şema koşulları
Sabit JSON sayısı (`{"constant": 5}`), iki alanlı kaynak, tabloda olmayan kaynak sütunu, r1 ve r2 aynı sütun,
`vout_column` tabloda var, `vout_column` = `current_column`, fazladan alan (`mode`), eksik `current_decimals`,
kısa satır → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SUT = lambda ad: {"column": ad}  # noqa: E731
SAB = lambda deger: {"constant": deger}  # noqa: E731
VRR = ["vin", "r1", "r2"]
CIK = VRR + ["vout", "i"]


def VD(tablo, dv, dc, vin=None, r1=None, r2=None, vout="vout", akim="i"):
    return {"table": tablo, "vin": vin or SUT("vin"), "r1": r1 or SUT("r1"), "r2": r2 or SUT("r2"),
            "vout_column": vout, "current_column": akim, "vout_decimals": dv, "current_decimals": dc}


def GECERLI(vid, case, covers, dv, dc, satirlar, oracle=None):
    """satirlar: [(vin, r1, r2, vout, i)]; sütunlar vin, r1, r2."""
    girdi = [list(s[:3]) for s in satirlar]
    return {"id": vid, "case": case, "covers": covers, "oracle": oracle or covers[0],
            "input": VD(T(VRR, girdi), dv, dc), "expected": {"table": T(CIK, [list(s) for s in satirlar])}}


def KOTU(vid, satir, covers, dv=2, dc=2, **kw):
    return {"id": vid, "case": "invalid", "covers": covers, "oracle": "sozlesme",
            "input": VD(T(VRR, [["5", "1000", "1000"], satir]), dv, dc, **kw)}


N = "9" * 32
DEVRE = [["A", "9", "1000", "2000", ""], ["B", "3.3", "6800", "10000", "x"], ["C", "12", "4700", "4700", ""],
         ["D", "5", "2200", "3300", "?"]]
KANAL = [["K1", "1000"], ["K2", "3000"], ["K3", "2000"], ["K4", "500"], ["K5", "7000"]]
ADLAR = [["10", "4", "6", ""], ["10", "4", "6", "x"]]
TEK = T(VRR, [["5", "1000", "1000"]])
VEKTORLER = [
    {"id": "column-sources", "case": "typical", "covers": ["column-sources"], "oracle": "column-sources",
     "input": VD(T(["devre", "vin", "r1", "r2", "not"], DEVRE), 3, 5, vout="vout_v", akim="i_a"),
     "expected": {"table": T(["devre", "vin", "r1", "r2", "not", "vout_v", "i_a"],
                             [s + r for s, r in zip(DEVRE, [["6.000", "0.00300"], ["1.964", "0.00020"],
                                                            ["6.000", "0.00128"], ["3.000", "0.00091"]])])}},
    {"id": "constant-sources", "case": "typical", "covers": ["constant-sources"], "oracle": "constant-sources",
     "input": VD(T(["kanal", "r1"], KANAL), 2, 4, vin=SAB("24"), r2=SAB("1000")),
     "expected": {"table": T(["kanal", "r1", "vout", "i"],
                             [s + r for s, r in zip(KANAL, [["12.00", "0.0120"], ["6.00", "0.0060"], ["8.00", "0.0080"],
                                                            ["16.00", "0.0160"], ["3.00", "0.0030"]])])}},
    {"id": "all-constants", "case": "typical", "covers": ["constant-sources"], "oracle": "constant-sources",
     "input": VD(T(["etiket"], [["a"], ["b"]]), 1, 3, vin=SAB("10"), r1=SAB("1"), r2=SAB("4")),
     "expected": {"table": T(["etiket", "vout", "i"], [["a", "8.0", "2.000"], ["b", "8.0", "2.000"]])}},
    # sınırlar
    GECERLI("decimals-zero", "boundary", ["decimals-range", "half-up-tie", "negative-zero"], 0, 0, [
        ("10", "1", "2", "7", "3"), ("1", "1", "1", "1", "1"), ("-1", "1", "1", "-1", "-1"), ("7", "3", "4", "4", "1"),
        ("-0.8", "1", "1", "0", "0")]),
    GECERLI("decimals-eight", "boundary", ["decimals-range"], 8, 8, [
        ("1", "1", "2", "0.66666667", "0.33333333"), ("1", "3", "4", "0.57142857", "0.14285714"),
        ("1", "1", "1", "0.50000000", "0.50000000")]),
    KOTU("vout-decimals-nine", ["5", "1000", "1000"], ["decimals-range"], dv=9),
    KOTU("current-decimals-negative", ["5", "1000", "1000"], ["decimals-range"], dc=-1),
    KOTU("decimals-string", ["5", "1000", "1000"], ["decimals-range"], dv="2"),
    KOTU("decimals-boolean", ["5", "1000", "1000"], ["decimals-range"], dc=True),
    GECERLI("tiny-resistance", "boundary", ["resistance-positive"], 2, 0, [
        ("1", "0.00000001", "0.00000001", "0.50", "50000000"), ("-3", "0.00000001", "2", "-3.00", "-1")]),
    KOTU("r2-zero", ["12", "10000", "0"], ["resistance-positive"]),
    KOTU("r1-negative-zero", ["12", "-0", "4700"], ["resistance-positive"]),
    KOTU("r2-negative", ["12", "10000", "-4700"], ["resistance-positive"]),
    {"id": "no-rows-r1-constant-zero", "case": "invalid", "covers": ["no-rows", "resistance-positive"],
     "oracle": "sozlesme", "input": VD(T(["vin", "r2"], []), 2, 2, r1=SAB("0"))},
    GECERLI("integer-digits-max", "boundary", ["integer-digits-max"], 0, 0, [
        (N, "1", "1", "5" + "0" * 31, "5" + "0" * 31), (N, "0.5", "0.5", "5" + "0" * 31, N),
        ("-" + N, "1", "1", "-5" + "0" * 31, "-5" + "0" * 31)]),
    KOTU("integer-digits-over-current", [N, "0.4", "0.5"], ["integer-digits-max"], dv=0, dc=0),
    KOTU("integer-digits-over-by-rounding", [N + ".99999999", "0.00000001", N], ["integer-digits-max"], dv=0, dc=8),
    GECERLI("integer-digits-near-max", "boundary", ["integer-digits-max", "fraction-digits-max"], 8, 8, [
        (N + ".99999999", "0.00000001", N, N + ".99999998", "1.00000000")]),
    GECERLI("fraction-digits-max", "boundary", ["fraction-digits-max", "half-up-tie"], 8, 8, [
        ("0.00000001", "0.00000001", "0.00000003", "0.00000001", "0.25000000")]),
    KOTU("fraction-digits-over", ["5", "1.000000001", "1000"], ["fraction-digits-max"]),
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": VD(T(["vin", "r2"], []), 2, 2, r1=SAB("1000")), "expected": {"table": T(["vin", "r2", "vout", "i"], [])}},
    # uçlar
    GECERLI("half-up-tie", "edge", ["half-up-tie"], 1, 1, [
        ("1", "1", "3", "0.8", "0.3"), ("-1", "1", "3", "-0.8", "-0.3"), ("3", "1", "4", "2.4", "0.6"),
        ("0.5", "1", "1", "0.3", "0.3"), ("1.5", "1", "1", "0.8", "0.8"), ("-0.5", "1", "1", "-0.3", "-0.3")]),
    GECERLI("near-tie", "edge", ["near-tie"], 2, 2, [
        ("1.24999999", "1", "1", "0.62", "0.62"), ("1.25000001", "1", "1", "0.63", "0.63"),
        ("-1.25000001", "1", "1", "-0.63", "-0.63")]),
    GECERLI("negative-zero", "edge", ["negative-zero"], 2, 2, [
        ("-0.009", "1", "1", "0.00", "0.00"), ("-0.01", "1", "1", "-0.01", "-0.01"), ("-0", "5", "5", "0.00", "0.00"),
        ("-0.00", "1", "3", "0.00", "0.00"), ("0", "2", "3", "0.00", "0.00")]),
    GECERLI("independent-rounding", "edge", ["independent-rounding"], 2, 2, [
        ("1", "1", "2", "0.67", "0.33"), ("2", "1", "2", "1.33", "0.67"), ("5", "2", "7", "3.89", "0.56")]),
    GECERLI("decimal-forms", "edge", ["decimal-forms"], 3, 3, [
        ("05.0", "0100", "100.00", "2.500", "0.025"), ("1.10", "001", "1.0", "0.550", "0.550"),
        ("-0.0", "07", "3", "0.000", "0.000")]),
    {"id": "exact-names", "case": "edge", "covers": ["exact-names"], "oracle": "exact-names",
     "input": VD(T(["Vin", "r1", "r2", "not"], ADLAR), 1, 1, vin=SUT("Vin"), vout="vin", akim=" "),
     "expected": {"table": T(["Vin", "r1", "r2", "not", "vin", " "], [s + ["6.0", "1.0"] for s in ADLAR])}},
    # desen
    KOTU("vin-plus-sign", ["+5", "1000", "1000"], ["decimal-forms"]),
    KOTU("r2-unit-suffix", ["5", "1000", "4k7"], ["decimal-forms"]),
    KOTU("vin-empty", ["", "1000", "1000"], ["decimal-forms"]),
    # ad ve şema koşulları
    {"id": "constant-number", "case": "invalid", "oracle": "sozlesme", "input": VD(TEK, 2, 2, vin={"constant": 5})},
    {"id": "source-both-fields", "case": "invalid", "oracle": "sozlesme",
     "input": VD(TEK, 2, 2, r1={"column": "r1", "constant": "1000"})},
    {"id": "source-column-missing", "case": "invalid", "oracle": "sozlesme", "input": VD(TEK, 2, 2, r2=SUT("R2"))},
    {"id": "same-source-columns", "case": "invalid", "oracle": "sozlesme", "input": VD(TEK, 2, 2, r2=SUT("r1"))},
    {"id": "vout-column-exists", "case": "invalid", "oracle": "sozlesme", "input": VD(TEK, 2, 2, vout="vin")},
    {"id": "vout-equals-current", "case": "invalid", "oracle": "sozlesme",
     "input": VD(TEK, 2, 2, vout="out", akim="out")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**VD(TEK, 2, 2), "mode": "loaded"}},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in VD(TEK, 2, 2).items() if k != "current_decimals"}},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": VD(T(VRR, [["5", "1000", "1000"], ["5", "1000"]]), 2, 2)},
]
