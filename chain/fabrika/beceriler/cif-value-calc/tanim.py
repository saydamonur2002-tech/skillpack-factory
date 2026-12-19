from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "cif-value-calc"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute CIF value per row as FOB plus freight plus insurance, with insurance from a column or as a rate "
            "of FOB plus freight, appended as two new columns of the shared table. Use it for import value sheets.")
GOVDE = (
    "Her satırda FOB bedeli, navlun ve sigortayı toplayarak CIF kıymetini hesaplar ve sigortayı "
    "(`insurance_out_column`) sonra CIF'i (`cif_column`) iki yeni sütun olarak tablonun en sonuna ekler. Satır "
    "sayısı ve sırası, girdi sütunları ve hücreleri değişmez.\n\n"
    "Girdi: `table`, `id_column`, `fob_column`, `freight_column`, `insurance_column` ya da `insurance_rate` (tam "
    "olarak biri; ikisi birden, hiçbiri ya da `null` değer geçersiz), `insurance_out_column`, `cif_column`, "
    "`decimals` (0–8 JSON tam sayısı); başka alan yoktur.\n\n"
    "- Sigorta oranla verilirse sigorta = oran × (FOB + navlun); oran ondalık metin, kesir olarak (`\"0.002\"` "
    "binde 2), 0 ≤ oran ≤ 1, iki uç dahil. Sütundan verilirse sigorta hücrenin değeridir.\n"
    "- CIF = FOB + navlun + kesin sigorta. Hesap kesindir; kayan nokta yoktur.\n"
    "- Sigorta ve CIF ayrı ayrı `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam "
    "`decimals` basamakla yazılır (`decimals` 0 ise nokta yok). CIF yuvarlanmış sigortadan değil kesin sigortadan "
    "bulunur. `-0` yazılmaz.\n"
    "- Bütün tutarlar aynı para birimindedir; döviz çevrimi, ek maliyetler, indirimler ve gümrük kıymeti "
    "düzeltmeleri kapsam dışıdır. Beceri gümrük kıymeti tespiti, vergi ya da hukuki görüş vermez.\n\n"
    "Önkoşullar: ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç, binlik ayracı ve boşluk yok; "
    "JSON sayısı yerine geçmez); FOB, navlun ve sigorta hücreleri ≥ 0 (`-0` sıfırdır). Sütun adı alanları boş ya da "
    "yalnız boşluk (`str.isspace()`) olamaz; adlar birebir, harf duyarlı eşleşir. `id_column`, `fob_column`, "
    "`freight_column` ve `insurance_column` tabloda vardır ve birbirinden farklıdır; `insurance_out_column` ve "
    "`cif_column` tabloda yoktur ve birbirinden farklıdır. Kimlik hücresi boş ya da yalnız boşluk olamaz; kimlikler "
    "birebir dizgi eşitliğiyle benzersizdir. Her hücre JSON metnidir; adı geçmeyen sütunlar denetlenmez. `decimals` "
    "ve oran satır olmasa da doğrulanır. Yazılan bir değer 32 tam basamağı aşarsa bütün girdi geçersizdir. Kurala "
    "uymayan tek bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: iki yeni sütun adı eklenir, "
    "`rows` boş.")
_ONDALIK = {"type": "string", "pattern": ONDALIK}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "id_column", "fob_column", "freight_column", "insurance_out_column", "cif_column",
                 "decimals"],
    "oneOf": [{"required": ["insurance_column"]}, {"required": ["insurance_rate"]}],
    "description": "Tablo, kimlik, FOB ve navlun sütunları, sigorta (sütun ya da oran), iki yeni sütun adı ve "
                   "kesir basamağı.",
    "properties": {
        "table": TABLO, "id_column": SUTUN_ADI, "fob_column": SUTUN_ADI, "freight_column": SUTUN_ADI,
        "insurance_column": SUTUN_ADI, "insurance_rate": _ONDALIK,
        "insurance_out_column": SUTUN_ADI, "cif_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["column-insurance", "rate-insurance"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows", "non-negative-amounts",
            "rate-range"]
UCLAR = ["equal-decimal-forms", "exact-ids", "exact-names", "half-up-tie", "negative-zero", "separate-rounding",
         "unused-columns"]
KAPSAM = {
    "rate-insurance": "Sigorta oranla: oran × (FOB + navlun); sözleşme Örnek 1 ve üç satırlı tipik tablo.",
    "column-insurance": "Sigorta sütundan: hücre değeri yuvarlanarak yeni sütuna yazılır; sözleşme Örnek 2 ve "
                        "farklı sütun sırası.",
    "rate-range": "Oran `0`, `0.99999999` ve `1` geçerli; `1.00000001` ve `-0.00000001` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı sigorta ve CIF geçerli; toplamla, yalnız CIF'te ya da `half_up` "
                          "yuvarlamayla 10^32'ye ulaşan değer INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı oran ve tutarlar kesin çarpılır; 9 kesir basamaklı FOB "
                           "INVALID_INPUT.",
    "no-rows": "Satırsız tablo (sözleşme Örnek 4): iki yeni sütun adı, `rows` boş; aralık dışı oran satırsız "
               "tabloda da INVALID_INPUT.",
    "non-negative-amounts": "`0`, `-0`, `-0.00`, `-0.00000000` ve 0.00000001 tutarlar geçerli; FOB -0.00000001 "
                            "INVALID_INPUT.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 3.125 → 3.13, 12.345 → 12.35, 0.5 → 1, 2.5 → 3; yarının hemen "
                   "altı aşağı.",
    "separate-rounding": "CIF kesin sigortadan bulunur; yuvarlanmış sigorta ile toplam farklı sonuç verirdi "
                         "(sözleşme Örnek 3 ve sütundan sigorta).",
    "negative-zero": "`-0` girdileri ve sıfıra yuvarlanan değerler `0.00` yazılır, `-0.00` değil.",
    "exact-names": "Sütun adları harf duyarlı birebir: `fob` ile `FOB`, `id` ile `ID`, `sigorta` ile `Sigorta` "
                   "ayrı; tabloda olmayan `FOB` adı INVALID_INPUT.",
    "exact-ids": "`K1`, `k1`, `K1 ` ve ` K1` ayrı kimliklerdir; `-5` gibi kimlik içeriği denetlenmez.",
    "equal-decimal-forms": "`007`, `02.50`, `000.125`, `1.00000000`, `0010` sayısal değeriyle hesaplanır; "
                           "hücreler aynen kalır.",
    "unused-columns": "Adı geçmeyen sütunlar (yükleme masrafı, açıklama, para birimi) denetlenmez, hesaba "
                      "girmez ve aynen taşınır.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "insurance-both"
OGRETI = ("CIF kıymeti FOB bedeline varış yerine kadarki navlun ve sigortanın eklenmesidir. Sigorta oranla "
          "verildiğinde oran FOB + navlun toplamına uygulanır. Hesap kesin kesirle yapılır; sigorta ve CIF ayrı ayrı, "
          "yalnız sonda bir kez `half_up` ile yuvarlanır ve CIF yuvarlanmış sigortadan değil kesin sigortadan "
          "bulunur. Tek bir kural dışı hücre ya da alan bütün girdiyi geçersiz kılar.")
KAYNAK = ("CIF tipi kıymetin genel tanımı: ABD Census Bureau dış ticaret istatistiklerindeki \"CIF value\" tanımı "
          "(ABD hükümeti belgesi, kamu malı) ve BM \"International Merchandise Trade Statistics: Concepts and "
          "Definitions 2010\" CIF tipi değerleme tanımı; tanım kendi sözlerimizle yazıldı. Beklenen sonuçlar beceri "
          "koşusundan önce elle hesaplandı; yalnız aritmetik denetimi için ayrı bir `fractions.Fraction` hesabıyla "
          "karşılaştırıldı (beceri kodu değil). Sözleşmenin dört elle hesaplanmış örneği aynen vektördür. Ortak "
          "`fabrika/tablo.py` gömülü.")

N = "9" * 32

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satırda oranla sigorta_kesin = oran × (FOB + navlun), sütundan sigorta_kesin = hücre değeri;
cif_kesin = FOB + navlun + sigorta_kesin. İki değer ayrı ayrı `decimals` basamağına `half_up` yuvarlanır ve tam o
kadar basamakla yazılır. Yeni sütunlar en sona, önce `insurance_out_column` sonra `cif_column`.

Notlar:
- Sonuç `{"table": {...}}` biçimindedir (sözleşmenin Çıkış bölümü).
- `decimals` için JSON `2.0` değeri sözleşmeye göre geçersizdir; ama vectors.json JCS ile yazıldığından `2.0`
  `2` olarak yazılır ve girdi geçerli hâle gelir. Bu yüzden bu durum için vektör yazılmadı; yalnız burada not
  edildi.
- `N` = 32 dokuz (99999999999999999999999999999999).
- Oran `-0` için vektör yazılmadı (desen ve aralık kuralından türetilebilir ama `-0` kabulü sözleşmede yalnız
  hücreler için açıkça yazılı).

## contract-example-1
Sözleşme Örnek 1 aynen. Oran 0.002, decimals 2.
K1: 10000 + 1250.50 = 11250.50; sigorta 0.002 × 11250.50 = 22.501 → `22.50`; CIF 11273.001 → `11273.00`.
K2: 1500 + 62.50 = 1562.50; sigorta 3.125 → tam yarı → `3.13`; CIF 1565.625 → `1565.63`. `not` aynen.

## contract-example-2
Sözleşme Örnek 2 aynen. Sigorta sütunu `sig`, decimals 2.
B1: sigorta 12.345 → `12.35`; CIF 8000 + 400 + 12.345 = 8412.345 → `8412.35`.
B2: 0 + (-0) + 0 = 0 → `0.00`, `0.00`.

## contract-example-3
Sözleşme Örnek 3 aynen. Oran 0.003, decimals 0.
K7: 12000.40 + 850.30 = 12850.70; sigorta 0.003 × 12850.70 = 38.5521 → `39`; CIF 12889.2521 → `12889`
(yuvarlanmış sigortayla 12889.70 → 12890 olurdu).

## contract-example-4
Sözleşme Örnek 4 aynen. Satırsız tablo, oran 0 → columns [kalem, fob, navlun, sigorta, cif], rows [].

## rate-insurance
Oran 0.0035, decimals 2. `yukleme` ve `aciklama` kullanılmaz.
A1: 25000 + 1800 = 26800; sigorta 0.0035 × 26800 = 93.8 → `93.80`; CIF 26893.8 → `26893.80`.
A2: 1234.56 + 78.9 = 1313.46; sigorta 0.0035 × 1313.46 = 4.59711 → `4.60`; CIF 1318.05711 → `1318.06`.
A3: 0.99 + 0.01 = 1; sigorta 0.0035 → `0.00`; CIF 1.0035 → `1.00`.

## column-insurance
Sigorta sütunu `sig`, sütun sırası beyan, sig, navlun, fob, para; decimals 3. `para` kullanılmaz.
D1: sigorta 45.5 → `45.500`; CIF 15000 + 320.75 + 45.5 = 15366.25 → `15366.250`.
D2: sigorta 0.0004 → `0.000`; CIF 1 + 0 + 0.0004 = 1.0004 → `1.000`.
D3: sigorta 7.12345678 → 4. basamak 3 → `7.123`; CIF 999.9995 + 100.0005 + 7.12345678 = 1107.12345678 →
`1107.123`.

## rate-one
Oran 1 (üst uç dahil), decimals 2.
R1: 100 + 50 = 150; sigorta 150 → `150.00`; CIF 300 → `300.00`.
R2: 0.01 + 0 = 0.01; sigorta 0.01 → `0.01`; CIF 0.02 → `0.02`.
R3: 0.005 + 0 = 0.005; sigorta 0.005 → tam yarı → `0.01`; CIF 0.01 → `0.01`.

## rate-zero
Oran 0 (alt uç dahil), decimals 2.
Z1: 10 + 5; sigorta 0 → `0.00`; CIF 15 → `15.00`. Z2: 0.125 + 0; sigorta `0.00`; CIF 0.125 → tam yarı → `0.13`.

## rate-below-one
Oran 0.99999999, decimals 4.
P1: 100 + 0; sigorta 99.999999 → 5. basamak 9 → `100.0000`; CIF 199.999999 → `200.0000`.
P2: 1 + 0; sigorta 0.99999999 → `1.0000`; CIF 1.99999999 → `2.0000`.

## integer-digits-max
Oran 0, decimals 2.
I1: N + 0 → sigorta `0.00`, CIF `N.00` (32 tam basamak). I2: N.994 + 0.00000001 = N.99400001 → `N.99`.
I3: 0 + N → `N.00`.

## integer-digits-max-rate
Oran 1, decimals 0. FOB 2·10^31, navlun 10^31 → taban 3·10^31; sigorta 3·10^31 (32 basamak); CIF 6·10^31
(32 basamak).
Geçersiz komşular: oran 0, N + 1 = 10^32 (toplamla 33 basamak); sigorta sütunu 0, FOB N.995, decimals 2 →
`half_up` N + 1 = 10^32; oran 1, FOB 5·10^31 → sigorta 5·10^31 geçerli ama CIF 10^32.

## fraction-digits-max
Oran 0.12345678, decimals 8.
F1: 123.45678901 + 0.00000009 = 123.4567891; sigorta 0.12345678 × 123.4567891 = 14.814814692 +
0.4267629594249… = 15.2415776514… → 9. basamak 1 → `15.24157765`; CIF 138.6983667514… → `138.69836675`.
F2: 0.00000001 + 0; sigorta 1.2345678 × 10⁻⁹ → `0.00000000`; CIF 1.12345678 × 10⁻⁸ → `0.00000001`.
Geçersiz komşu: FOB `1.000000001` (9 kesir basamağı).

## zero-amounts
Sigorta sütunu, decimals 2.
Z1: -0 + -0.00 + -0 = 0 → `0.00`, `0.00` (`-0.00` değil).
Z2: 0 + 0, sigorta 0.00000001 → `0.00`; CIF 0.00000001 → `0.00`.
Z3: 0.00000001 + -0, sigorta 0 → `0.00`; CIF 0.00000001 → `0.00`.
Z4: -0.00000000 + 0.004, sigorta 0.001 → `0.00`; CIF 0.005 → tam yarı → `0.01`.
Geçersiz komşu: FOB `-0.00000001`.

## half-up-tie
Sigorta sütunu, decimals 0.
T1: 0.5 + 0, sigorta 0 → `0`; CIF 0.5 → `1`. T2: 1 + 1, sigorta 0.5 → `1`; CIF 2.5 → `3`.
T3: 2 + 0.49999999, sigorta 0 → `0`; CIF 2.49999999 → `2` (yarının altı). T4: 0 + 0, sigorta 1.5 → `2`; CIF `2`.

## separate-rounding
Sigorta sütunu, decimals 2.
S1: 10.001 + 0, sigorta 0.004 → `0.00`; CIF 10.005 → tam yarı → `10.01` (yuvarlanmış sigortayla 10.001 → 10.00).
S2: 100 + 0.002, sigorta 0.004 → `0.00`; CIF 100.006 → `100.01` (yuvarlanmış sigortayla 100.002 → 100.00).

## exact-names
Sütunlar FOB, fob, Navlun, navlun, ID, id, sigorta; `id_column` id, `fob_column` fob, `freight_column` navlun;
yeni sütunlar `Sigorta` ve `CIF` (tablodaki `sigorta` ile aynı değil). Oran 0.01, decimals 2. FOB, Navlun, ID,
sigorta denetlenmez.
E1: 200 + 100 = 300; sigorta 3 → `3.00`; CIF `303.00`. E2: 50 + 0; sigorta 0.5 → `0.50`; CIF `50.50`.

## exact-ids
Oran 0.5, decimals 1. Kimlikler `K1`, `k1`, `K1 `, ` K1`, `-5` birbirinden farklı.
`K1`: 1 + 1 = 2; sigorta 1 → `1.0`; CIF `3.0`. `k1`: 2 + 0; sigorta `1.0`; CIF `3.0`.
`K1 `: 0.1 + 0; sigorta 0.05 → tam yarı → `0.1`; CIF 0.15 → `0.2`. ` K1`: 4 + 0; sigorta `2.0`; CIF `6.0`.
`-5`: 0 + 0 → `0.0`, `0.0`.

## equal-decimal-forms
Sigorta sütunu, decimals 2.
Q1: 007 + 02.50 = 9.5, sigorta 000.125 → `0.13`; CIF 9.625 → `9.63`.
Q2: 1.00000000 + 0010 = 11, sigorta 0.50 → `0.50`; CIF 11.5 → `11.50`. Hücreler aynen kalır.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, ekler: [s + e for s, e in zip(satirlar, ekler)]  # noqa: E731


def B(tablo, ondalik, oran=None, sig=None, kimlik="kalem", fob="fob", navlun="navlun", sig_out="sigorta",
      cif="cif", **ek):
    girdi = {"table": tablo, "id_column": kimlik, "fob_column": fob, "freight_column": navlun}
    if sig is not None:
        girdi["insurance_column"] = sig
    if oran is not None:
        girdi["insurance_rate"] = oran
    girdi.update({"insurance_out_column": sig_out, "cif_column": cif, "decimals": ondalik})
    girdi.update(ek)
    return girdi


KFN = ["kalem", "fob", "navlun"]
KFNS = ["kalem", "fob", "navlun", "sig"]
KFN_C = KFN + ["sigorta", "cif"]
KFNS_C = KFNS + ["sigorta", "cif"]
SATIR = lambda *s: [[f"S{i + 1}"] + list(x) for i, x in enumerate(s)]  # noqa: E731

ORNEK1 = [["K1", "10000", "1250.50", "a"], ["K2", "1500", "62.50", ""]]
ORNEK2 = [["B1", "8000", "400", "12.345"], ["B2", "0", "-0", "0"]]
ORNEK3 = [["K7", "12000.40", "850.30"]]
TIPIK_ORAN = [["A1", "25000", "1800", "350", "konteyner 40"], ["A2", "1234.56", "78.9", "", ""],
              ["A3", "0.99", "0.01", "abc", "-"]]
TIPIK_SUTUN = [["D1", "45.5", "320.75", "15000", "USD"], ["D2", "0.0004", "0", "1", "EUR"],
               ["D3", "7.12345678", "100.0005", "999.9995", ""]]
BIR = SATIR(("100", "50"), ("0.01", "0"), ("0.005", "0"))
SIFIR_ORAN = SATIR(("10", "5"), ("0.125", "0"))
BIRE_YAKIN = SATIR(("100", "0"), ("1", "0"))
BUYUK = SATIR((N, "0"), (N[:-1] + "9.994", "0.00000001"), ("0", N))
BUYUK_ORAN = SATIR(("2" + "0" * 31, "1" + "0" * 31))
KESIR = SATIR(("123.45678901", "0.00000009"), ("0.00000001", "0"))
SIFIRLAR = SATIR(("-0", "-0.00", "-0"), ("0", "0", "0.00000001"), ("0.00000001", "-0", "0"),
                 ("-0.00000000", "0.004", "0.001"))
YARI = SATIR(("0.5", "0", "0"), ("1", "1", "0.5"), ("2", "0.49999999", "0"), ("0", "0", "1.5"))
AYRI = SATIR(("10.001", "0", "0.004"), ("100", "0.002", "0.004"))
ADLAR_SUT = ["FOB", "fob", "Navlun", "navlun", "ID", "id", "sigorta"]
ADLAR = [["x", "200", "-5", "100", "", "e1", "abc"], ["1e3", "50", "", "0", "1", "e2", ""]]
KIMLIK = [["K1", "1", "1"], ["k1", "2", "0"], ["K1 ", "0.1", "0"], [" K1", "4", "0"], ["-5", "0", "0"]]
BICIM = SATIR(("007", "02.50", "000.125"), ("1.00000000", "0010", "0.50"))
TEK = SATIR(("100", "50"))
TEK_S = SATIR(("100", "50", "2"))

VEKTORLER = [
    {"id": "contract-example-1", "case": "typical", "covers": ["half-up-tie", "rate-insurance", "unused-columns"],
     "oracle": "contract-example-1",
     "input": B(T(["kalem", "fob", "navlun", "not"], ORNEK1), 2, oran="0.002"),
     "expected": SONUC(["kalem", "fob", "navlun", "not", "sigorta", "cif"],
                       EK(ORNEK1, [["22.50", "11273.00"], ["3.13", "1565.63"]]))},
    {"id": "contract-example-2", "case": "typical", "covers": ["column-insurance", "half-up-tie", "negative-zero"],
     "oracle": "contract-example-2",
     "input": B(T(["beyan", "fob", "navlun", "sig"], ORNEK2), 2, sig="sig", kimlik="beyan"),
     "expected": SONUC(["beyan", "fob", "navlun", "sig", "sigorta", "cif"],
                       EK(ORNEK2, [["12.35", "8412.35"], ["0.00", "0.00"]]))},
    {"id": "contract-example-3", "case": "edge", "covers": ["decimals-range", "separate-rounding"],
     "oracle": "contract-example-3", "input": B(T(KFN, ORNEK3), 0, oran="0.003"),
     "expected": SONUC(KFN_C, EK(ORNEK3, [["39", "12889"]]))},
    {"id": "contract-example-4", "case": "boundary", "covers": ["no-rows", "rate-range"],
     "oracle": "contract-example-4", "input": B(T(KFN, []), 2, oran="0"), "expected": SONUC(KFN_C, [])},
    {"id": "rate-insurance", "case": "typical", "covers": ["rate-insurance", "unused-columns"],
     "oracle": "rate-insurance",
     "input": B(T(["kalem", "fob", "navlun", "yukleme", "aciklama"], TIPIK_ORAN), 2, oran="0.0035"),
     "expected": SONUC(["kalem", "fob", "navlun", "yukleme", "aciklama", "sigorta", "cif"],
                       EK(TIPIK_ORAN, [["93.80", "26893.80"], ["4.60", "1318.06"], ["0.00", "1.00"]]))},
    {"id": "column-insurance", "case": "typical", "covers": ["column-insurance", "unused-columns"],
     "oracle": "column-insurance",
     "input": B(T(["beyan", "sig", "navlun", "fob", "para"], TIPIK_SUTUN), 3, sig="sig", kimlik="beyan",
                sig_out="sigorta_tutari", cif="cif_kiymeti"),
     "expected": SONUC(["beyan", "sig", "navlun", "fob", "para", "sigorta_tutari", "cif_kiymeti"],
                       EK(TIPIK_SUTUN, [["45.500", "15366.250"], ["0.000", "1.000"], ["7.123", "1107.123"]]))},
    # sınırlar
    {"id": "rate-one", "case": "boundary", "covers": ["half-up-tie", "rate-range"], "oracle": "rate-one",
     "input": B(T(KFN, BIR), 2, oran="1"),
     "expected": SONUC(KFN_C, EK(BIR, [["150.00", "300.00"], ["0.01", "0.02"], ["0.01", "0.01"]]))},
    {"id": "rate-zero", "case": "boundary", "covers": ["rate-range"], "oracle": "rate-zero",
     "input": B(T(KFN, SIFIR_ORAN), 2, oran="0"),
     "expected": SONUC(KFN_C, EK(SIFIR_ORAN, [["0.00", "15.00"], ["0.00", "0.13"]]))},
    {"id": "rate-below-one", "case": "boundary", "covers": ["rate-range"], "oracle": "rate-below-one",
     "input": B(T(KFN, BIRE_YAKIN), 4, oran="0.99999999"),
     "expected": SONUC(KFN_C, EK(BIRE_YAKIN, [["100.0000", "200.0000"], ["1.0000", "2.0000"]]))},
    {"id": "rate-over-one", "case": "invalid", "covers": ["rate-range"], "oracle": "sozlesme",
     "input": B(T(KFN, TEK), 2, oran="1.00000001")},
    {"id": "rate-negative", "case": "invalid", "covers": ["rate-range"], "oracle": "sozlesme",
     "input": B(T(KFN, TEK), 2, oran="-0.00000001")},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(KFN, TEK), 9, oran="0.002")},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(KFN, TEK), -1, oran="0.002")},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": B(T(KFN, BUYUK), 2, oran="0"),
     "expected": SONUC(KFN_C, EK(BUYUK, [["0.00", N + ".00"], ["0.00", N + ".99"], ["0.00", N + ".00"]]))},
    {"id": "integer-digits-max-rate", "case": "boundary", "covers": ["integer-digits-max", "rate-range"],
     "oracle": "integer-digits-max-rate", "input": B(T(KFN, BUYUK_ORAN), 0, oran="1"),
     "expected": SONUC(KFN_C, EK(BUYUK_ORAN, [["3" + "0" * 31, "6" + "0" * 31]]))},
    {"id": "integer-over-sum", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(KFN, SATIR((N, "1"))), 2, oran="0")},
    {"id": "integer-over-rounding", "case": "invalid", "covers": ["half-up-tie", "integer-digits-max"],
     "oracle": "sozlesme", "input": B(T(KFNS, SATIR((N + ".995", "0", "0"))), 2, sig="sig")},
    {"id": "integer-over-cif-only", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(KFN, SATIR(("5" + "0" * 31, "0"))), 0, oran="1")},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["decimals-range", "fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": B(T(KFN, KESIR), 8, oran="0.12345678"),
     "expected": SONUC(KFN_C, EK(KESIR, [["15.24157765", "138.69836675"], ["0.00000000", "0.00000001"]]))},
    {"id": "fob-nine-fraction-digits", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(T(KFN, SATIR(("1.000000001", "0"))), 8, oran="0.002")},
    {"id": "no-rows-bad-rate", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(KFN, []), 2, oran="1.5")},
    {"id": "zero-amounts", "case": "boundary", "covers": ["negative-zero", "non-negative-amounts"],
     "oracle": "zero-amounts", "input": B(T(KFNS, SIFIRLAR), 2, sig="sig"),
     "expected": SONUC(KFNS_C, EK(SIFIRLAR, [["0.00", "0.00"], ["0.00", "0.00"], ["0.00", "0.00"],
                                            ["0.00", "0.01"]]))},
    {"id": "fob-negative", "case": "invalid", "covers": ["non-negative-amounts"], "oracle": "sozlesme",
     "input": B(T(KFN, SATIR(("100", "50"), ("-0.00000001", "0"))), 2, oran="0.002")},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["decimals-range", "half-up-tie"], "oracle": "half-up-tie",
     "input": B(T(KFNS, YARI), 0, sig="sig"),
     "expected": SONUC(KFNS_C, EK(YARI, [["0", "1"], ["1", "3"], ["0", "2"], ["2", "2"]]))},
    {"id": "separate-rounding", "case": "edge", "covers": ["half-up-tie", "separate-rounding"],
     "oracle": "separate-rounding", "input": B(T(KFNS, AYRI), 2, sig="sig"),
     "expected": SONUC(KFNS_C, EK(AYRI, [["0.00", "10.01"], ["0.00", "100.01"]]))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names", "unused-columns"], "oracle": "exact-names",
     "input": B(T(ADLAR_SUT, ADLAR), 2, oran="0.01", kimlik="id", sig_out="Sigorta", cif="CIF"),
     "expected": SONUC(ADLAR_SUT + ["Sigorta", "CIF"], EK(ADLAR, [["3.00", "303.00"], ["0.50", "50.50"]]))},
    {"id": "exact-ids", "case": "edge", "covers": ["exact-ids", "half-up-tie"], "oracle": "exact-ids",
     "input": B(T(["no", "fob", "navlun"], KIMLIK), 1, oran="0.5", kimlik="no"),
     "expected": SONUC(["no", "fob", "navlun", "sigorta", "cif"],
                       EK(KIMLIK, [["1.0", "3.0"], ["1.0", "3.0"], ["0.1", "0.2"], ["2.0", "6.0"], ["0.0", "0.0"]]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": B(T(KFNS, BICIM), 2, sig="sig"),
     "expected": SONUC(KFNS_C, EK(BICIM, [["0.13", "9.63"], ["0.50", "11.50"]]))},
    # önkoşullar ve şema
    {"id": "insurance-both", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KFNS, TEK_S), 2, oran="0.002", sig="sig")},
    {"id": "insurance-neither", "case": "invalid", "oracle": "sozlesme", "input": B(T(KFNS, TEK_S), 2)},
    {"id": "rate-json-number", "case": "invalid", "oracle": "sozlesme", "input": B(T(KFN, TEK), 2, oran=0.002)},
    {"id": "duplicate-id", "case": "invalid", "covers": ["exact-ids"], "oracle": "sozlesme",
     "input": B(T(KFN, [["K1", "100", "50"], ["K2", "10", "5"], ["K1", "1", "1"]]), 2, oran="0.002")},
    {"id": "id-whitespace", "case": "invalid", "covers": ["exact-ids"], "oracle": "sozlesme",
     "input": B(T(KFN, [["K1", "100", "50"], ["  ", "10", "5"]]), 2, oran="0.002")},
    {"id": "cif-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["kalem", "fob", "navlun", "cif"], [["K1", "100", "50", "x"]]), 2, oran="0.002")},
    {"id": "new-columns-same", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KFN, TEK), 2, oran="0.002", sig_out="cif")},
    {"id": "fob-column-case", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": B(T(KFN, TEK), 2, oran="0.002", fob="FOB")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KFN, TEK), 2, oran="0.002", currency="USD")},
    {"id": "name-field-space", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KFN, TEK), 2, oran="0.002", sig_out=" ")},
    {"id": "unused-cell-number", "case": "invalid", "covers": ["unused-columns"], "oracle": "sozlesme",
     "input": B(T(["kalem", "fob", "navlun", "not"], [["K1", "100", "50", 7]]), 2, oran="0.002")},
    {"id": "fob-leading-space", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(KFN, SATIR((" 100", "50"))), 2, oran="0.002")},
]
