from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC  # noqa: F401

AD = "seeding-rate"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute pure live seed percent and seeding rate in kg per decare per row from target plant density, "
            "thousand kernel weight, germination, purity and field emergence, exactly with half-up rounding.")
GOVDE = (
    "Her satırda hedef bitki sayısı, bin dane ağırlığı, çimlenme, saflık ve tarla çıkışından kullanım değerini "
    "(saf canlı tohum yüzdesi) ve dekara tohum miktarını hesaplar; `pure_live_seed_pct` ve `seed_kg_da` "
    "sütunlarını bu sırayla tablonun sonuna ekler. Diğer sütunlar, hücreler ve satır sırası değişmez. Tür ekim "
    "normu ve bin dane ağırlığı tabloları gömülü değildir; değerler girdi sütunlarından gelir.\n\n"
    "Girdi: `table`, `target_column`, `tkw_column`, `germination_column`, `purity_column`, `emergence_column` "
    "ve `decimals` (0–8 JSON tam sayısı); yedi alan zorunlu, başka alan yok; beş sütun adı birbirinden farklıdır.\n\n"
    "- Birimler: N hedef bitki (bitki/m², > 0, tam sayı olmak zorunda değil); TKW bin dane ağırlığı "
    "(g/1000 tohum, > 0); G çimlenme, P saflık, E tarla çıkışı (%, 0 < değer ≤ 100). Beşi her satırda zorunlu "
    "hücredir; varsayılan yoktur.\n"
    "- Hesap `Fraction` ile kesin, ara yuvarlama yok: PLS = G × P / 100; seed_kg_da = N × TKW × 1000 / "
    "(G × P × E) (g/m² sayıca kg/da'ya eşittir). `seed_kg_da` girdi değerlerinden doğrudan hesaplanır; "
    "yuvarlanmış PLS kullanılmaz.\n"
    "- Yuvarlama yalnız sonda: iki çıktı da aynı `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan "
    "uzağa) yuvarlanır ve tam o kadar kesir basamağıyla yazılır (`decimals` 0 ise nokta yok). `-0` yazılmaz; "
    "çok küçük sonuç sıfıra yuvarlanabilir.\n"
    "- Yuvarlanmış `seed_kg_da` tam kısmı en çok 32 basamaktır; aşarsa girdi geçersizdir.\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `+`, üs, virgül, boşluk geçersiz; "
    "baştaki sıfırlar geçerli; `-0` sıfırdır). Boş ve yalnız boşluk hücre geçersizdir; kırpma yok.\n"
    "- Sütun adları birebir eşleşir (harf duyarlı, kırpma yok); parametredeki boş ad geçersizdir.\n\n"
    "Önkoşullar: ortak tablo kuralları (benzersiz, boş olmayan sütun adları; her satır başlık genişliğinde metin); "
    "adı geçen beş sütun tabloda var; `pure_live_seed_pct` ve `seed_kg_da` tabloda yok. Adı geçmeyen sütunlar "
    "denetlenmez. Aynı satırlar birleştirilmez. Satırsız tablo: parametreler yine doğrulanır, yalnız iki sütun adı "
    "eklenir. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "target_column", "tkw_column", "germination_column", "purity_column",
                 "emergence_column", "decimals"],
    "description": "Tablo, hedef bitki, bin dane ağırlığı, çimlenme, saflık ve tarla çıkışı sütunlarının adları "
                   "ve kesir basamağı.",
    "properties": {
        "table": TABLO, "target_column": SUTUN_ADI, "tkw_column": SUTUN_ADI, "germination_column": SUTUN_ADI,
        "purity_column": SUTUN_ADI, "emergence_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["contract-example", "field-crops"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows", "percent-lower",
            "percent-upper", "positive-target-tkw"]
UCLAR = ["column-name-exact", "decimal-forms", "duplicate-rows", "exact-seed", "fractional-target", "half-up-tie",
         "not-a-tie", "tiny-result-zero", "unvalidated-columns"]
KAPSAM = {
    "contract-example": "Sözleşmenin 1. örneği: iki satır, `decimals` 2.",
    "field-crops": "Buğday, mısır, kanola, ayçiçeği; sütunlar farklı sırada ve araya karışık, `decimals` 3.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9, -1 ve metin `\"2\"` INVALID_INPUT.",
    "percent-upper": "G, P, E = 100 (ve `100.00000000`) geçerli; her birinde `100.00000001` ya da `101` "
                     "INVALID_INPUT.",
    "percent-lower": "G, P, E = 0.00000001 geçerli; `0`, `-0`, `0.0` INVALID_INPUT.",
    "positive-target-tkw": "N ve TKW = 0.00000001 geçerli; N `0` ve TKW `-0` INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı `seed_kg_da` geçerli; çarpımla ya da yuvarlamayla 33 basamak "
                          "INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı hücreler kesin hesaplanır; 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: iki sütun adı eklenir; `decimals` 9 satırsız da INVALID_INPUT.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: PLS 98.505 → 98.51, seed 0.125 → 0.13, 0.5 → 1.",
    "not-a-tie": "Yarıya yakın ama yarı olmayan değerler (0.12499999875, 0.12500000125, 50.004999, 1/3, 2/3).",
    "exact-seed": "`seed_kg_da` yuvarlanmış PLS ile değil girdilerden kesin hesaplanır (61.666 → 61.7, "
                  "yuvarlanmış PLS 61.6 verirdi).",
    "tiny-result-zero": "Çok küçük sonuç sıfıra yuvarlanır: 0.001 → `0`, 1e-19 → `0.00000000`, PLS 1e-8 → `0.00`.",
    "fractional-target": "N tam sayı olmak zorunda değil: 312.5, 8.5, 5.5 bitki/m².",
    "decimal-forms": "`0400`, `040`, `090.0`, `98.000`, `0085`, `007`, `0100`, `100.000` sayısal değerleriyle; "
                     "hücreler aynen kalır.",
    "column-name-exact": "`TKW` ≠ `tkw`; yalnız boşluk ad `\" \"` tabloda varsa eşleşir; harf farkı "
                         "INVALID_INPUT.",
    "duplicate-rows": "Aynı değerli satırlar birleştirilmez, ayrı ayrı yazılır.",
    "unvalidated-columns": "Adı geçmeyen sütunlardaki `abc`, boş ve `-` hücreler denetlenmez, aynen kopyalanır.",
}
ORNEK_GECERLI = "contract-example"
ORNEK_GECERSIZ = "germination-over"
OGRETI = ("Kullanım değeri PLS = G × P / 100'dür. Dekara tohum, m²'deki hedef bitkinin çimlenme, saflık ve tarla "
          "çıkışı oranlarına bölünüp bin dane ağırlığıyla çarpılmasıdır: N × TKW × 1000 / (G × P × E); g/m² ile kg/da "
          "sayıca eşittir. Hesap kesin kesirle yapılır, yuvarlanmış PLS kullanılmaz ve iki çıktı yalnız sonda aynı "
          "basamağa yarımda sıfırdan uzağa yuvarlanır.")
KAYNAK = ("Saf canlı tohum tanımı PLS = saflık × çimlenme / 100: ABD Tarım Bakanlığı NRCS yayınları (ABD hükümeti "
          "belgesi, kamu malı); tohum miktarının hedef bitki ve bin dane ağırlığından türetimi sözleşmenin kendi "
          "adımlarıyla. Beklenen sonuçlar beceri koşusundan önce elle hesaplandı (pay ve payda çarpımları, uzun "
          "bölme, kesilen kısmın yarıyla karşılaştırılması); yalnız aritmetik denetimi için ayrıca "
          "`fractions.Fraction` ile kesin bölüm karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` "
          "gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: PLS = G × P / 100; seed = N × TKW × 1000 / (G × P × E). Önce pay ve payda kesin çarpıldı, sonra
uzun bölmeyle `decimals` + 1 basamağa kadar açıldı ve kesilen kısım yarıyla karşılaştırıldı (`half_up`: tam yarı
sıfırdan uzağa). Her satırda çıkış = girdi hücreleri + PLS + seed.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da sınanamıyor):
- `decimals` için JSON `2.0` geçersiz olmalıdır, ama vectors.json JCS ile yazıldığından `2.0` → `2` olur ve girdi
  geçerli hâle gelir; bu yüzden `2.0` vektörü yazılmadı. `true` vektörü de yazılmadı (vektör bütçesi); metin
  `"2"` sınandı.
- N ve TKW için sözleşmede tarımsal üst sınır yok; yalnız desen (32 tam basamak) ve sonuç sınırı sınandı.
- Sütun adlarında Unicode normalleştirmesi hakkında sözleşme sessiz; sınanmadı.
- Ortak sarmalayıcı işleri (bozuk JSON, çift anahtar, boyut) bu dosyada sınanmadı.

## contract-example
decimals 2. c1: PLS 90 × 98 / 100 = 88.2 → 88.20; seed 400 × 40 × 1000 / (90 × 98 × 85) = 16 000 000 / 749 700 =
21.341870… → 3. basamak 1 → 21.34. c2: PLS 92.5 × 99 / 100 = 91.575 → tam yarı → 91.58; seed 250 × 45.5 × 1000 /
(92.5 × 99 × 80) = 11 375 000 / 732 600 = 15.526890… → 15.53.

## field-crops
decimals 3. Sütunlar parsel, tur, hedef, bda, cim, saf, cikis, not; not sütunu denetlenmez.
P1 buğday N 312.5, TKW 42, G 95, P 98, E 85: PLS 9310 / 100 = 93.1 → 93.100; pay 312.5 × 42 × 1000 = 13 125 000,
payda 9310 × 85 = 791 350 → 16.585581… → 16.586.
P2 mısır N 8.5, TKW 320, G 96, P 99, E 92: PLS 95.04 → 95.040; 2 720 000 / (9504 × 92 = 874 368) = 3.110818… → 3.111.
P3 kanola N 60, TKW 4.5, G 92, P 99.5, E 70: PLS 9154 / 100 = 91.54 → 91.540; 270 000 / (9154 × 70 = 640 780) =
0.421361… → 0.421.
P4 ayçiçeği N 5.5, TKW 65, G 90, P 98, E 88: PLS 88.2 → 88.200; 357 500 / (8820 × 88 = 776 160) = 0.460600… → 0.461.

## decimals-range
decimals 0 (sözleşme 2. örneği): 1. satır PLS 100 → `100`; seed 50 × 8 × 1000 / (100 × 100 × 80) = 400 000 /
800 000 = 0.5 → tam yarı → `1`. 2. satır PLS `100`; seed 1 × 1 × 1000 / 1 000 000 = 0.001 → `0`. Nokta yok.
decimals 8 (1. örneğin verisi): c1 PLS 88.20000000; seed 160000 / 7497 = 21.34187008|136… → 21.34187008.
c2 PLS 91.575 → 91.57500000; seed 56875 / 3663 = 15.52689052|689… → 9. basamak 6 → 15.52689053.
decimals 9, -1 ve `"2"` → INVALID_INPUT; satırsız tabloda decimals 9 → INVALID_INPUT.

## percent-upper
decimals 2, N 400, TKW 40 (pay 16 000 000).
G = P = E = 100: PLS 100.00; 16 000 000 / 1 000 000 = 16.00.
G `100.00000000` (= 100), P 98, E 85: PLS 98.00; 16 000 000 / 833 000 = 19.207683… → 19.21.
G 90, P 100, E 85: PLS 90.00; 16 000 000 / 765 000 = 20.915032… → 20.92.
G 90, P 98, E 100: PLS 88.20; 16 000 000 / 882 000 = 18.140589… → 18.14.
G `100.00000001`, P `100.00000001`, E `101` (her biri ayrı vektörde) → INVALID_INPUT.

## percent-lower
decimals 2, N 1, TKW 1 (pay 1000).
G = P = E = 0.00000001: PLS 10^-16 / 100 = 10^-18 → 0.00; payda 10^-24 → seed 10^27 → 1 ve 27 sıfır, `.00`.
Yalnız G = 0.00000001 (P = E = 100): PLS 10^-8 → 0.00; payda 10^-8 × 10^4 = 10^-4 → seed 10 000 000.00.
Yalnız P = 0.00000001: aynı, PLS 0.00, seed 10 000 000.00.
Yalnız E = 0.00000001: PLS 100.00; payda 10^4 × 10^-8 = 10^-4 → seed 10 000 000.00.
G `0`, P `-0`, E `0.0` (her biri ayrı vektörde) → INVALID_INPUT (> 0 koşulu; `-0` ve `0.0` sıfırdır).

## positive-target-tkw
decimals 8, G = P = E = 100 (payda 10^6), PLS 100.00000000.
N 0.00000001, TKW 1000: 10^-8 × 10^6 / 10^6 = 0.00000001. N 1000, TKW 0.00000001: aynı, 0.00000001.
N = TKW = 0.00000001: 10^-16 × 1000 / 10^6 = 10^-19 → 0.00000000.
N `0` ve TKW `-0` (ayrı vektörlerde) → INVALID_INPUT.

## integer-digits-max
M = 32 dokuz. G = P = E = 100, TKW 1000 → seed = N × 1000 × 1000 / 10^6 = N. decimals 1, PLS 100.0.
N = M → M.0 (32 tam basamak, geçerli). N = M.44 → M.4 (0.04 < 0.05). N = M.5 → M.5.
TKW 10000, N = M → seed 10 × M = 33 basamak → INVALID_INPUT.
N = M.95, TKW 1000 → M.95 → 2. kesir basamağı 5 tam yarı → M + 1 = 10^32 → `100…0.0` 33 tam basamak →
INVALID_INPUT (sınır yuvarlanmış değere uygulanır, sözleşmede açık).

## fraction-digits-max
decimals 8. N 250.00000001, TKW 40.12345678, G 99.99999999, P 98.00000001, E 85.5.
G × P = (100 − 10^-8)(98 + 10^-8) = 9800 + 10^-6 − 98·10^-8 − 10^-16 = 9800.0000000199999999;
PLS = 98.000000000199999999 → 98.00000000.
Pay = 250.00000001 × 40.12345678 × 1000 = 10 030 864.1954012345678; payda = 9800.0000000199999999 × 85.5 =
837 900.00000170999999145; bölüm 11.97143357|8447… → 9. basamak 8 → 11.97143358.
TKW `40.123456789` (9 kesir basamağı) → INVALID_INPUT.

## no-rows
columns n, tkw, g, p, e, yorum; rows [] → columns + pure_live_seed_pct, seed_kg_da; rows [].

## half-up-tie
decimals 2.
N 125, TKW 1, G = P = E = 100: seed 125 000 / 10^6 = 0.125 → tam yarı → 0.13; PLS 100.00.
N 250, TKW 40.5: 10 125 000 / 10^6 = 10.125 → 10.13.
N 469, TKW 4, G 80, P = E = 100: PLS 80.00; 1 876 000 / 800 000 = 2.345 → 2.35.
N 400, TKW 40, G 99.5, P 99, E 85: PLS 9850.5 / 100 = 98.505 → tam yarı → 98.51; 16 000 000 / 837 292.5 =
19.109212… → 19.11.
N 400, TKW 40, G 85, P 99.9, E 85: PLS 8491.5 / 100 = 84.915 → 84.92; 16 000 000 / 721 777.5 = 22.167496… → 22.17.

## not-a-tie
decimals 2.
N 125, TKW 0.99999999, 100/100/100: 0.12499999875 → yarının altında → 0.12.
N 125, TKW 1.00000001: 0.12500000125 → yarının üstünde → 0.13.
N 200, TKW 1, G 60, P = E = 100: PLS 60.00; 200 000 / 600 000 = 1/3 → 0.33. N 400: 2/3 → 0.67.
N 400, TKW 40, G 99.99, P 99.99, E 85: PLS 9998.0001 / 100 = 99.980001 → 99.98; 16 000 000 / 849 830.0085 =
18.827294… → 18.83.
N 400, TKW 40, G 50.01, P 99.99, E 85: PLS 5000.4999 / 100 = 50.004999 (50.005'in altında) → 50.00;
16 000 000 / 425 042.4915 = 37.643295… → 37.64.

## exact-seed
decimals 1, bakla N 40, TKW 1200 (pay 48 000 000), E 85.
R1 G 92.5, P 99: PLS 91.575 → 91.6. Kesin: payda 9157.5 × 85 = 778 387.5 → 61.665944… → 61.7. Yuvarlanmış PLS
kullanılsaydı 48 000 000 / (91.6 × 100 × 85 = 778 600) = 61.649113… → 61.6 olurdu.
R2 G 90.5, P 98.5: PLS 89.1425 → 89.1. Kesin: payda 8914.25 × 85 = 757 711.25 → 63.348670… → 63.3. Yuvarlanmış
PLS ile 48 000 000 / 757 350 = 63.378886… → 63.4 olurdu.

## decimal-forms
decimals 2. `0400`, `040`, `090.0`, `98.000`, `0085` = 400, 40, 90, 98, 85 → 1. örneğin c1'i: 88.20, 21.34.
`007`, `1000`, `100.000`, `0100`, `100.00000000` = 7, 1000, 100, 100, 100: PLS 100.00; 7 000 000 / 10^6 = 7.00.
Girdi hücreleri olduğu gibi kalır.

## column-name-exact
Sütunlar tkw, TKW, " " (tek boşluk), n, g, p, e. target_column " ", tkw_column `TKW`. Kullanılan hücreler
" " = 400, TKW = 40, g 90, p 98, e 85 → 88.20, 21.34. `tkw` (`abc`) ve `n` (`x`) sütunları kullanılmaz ve
denetlenmez. Tabloda yalnız `TKW` varken tkw_column `tkw` → INVALID_INPUT.

## duplicate-rows
decimals 2. İki özdeş satır (400, 40, 90, 98, 85) ve not sütunu `abc` ile `` (boş): ikisi de ayrı satır,
her biri 88.20, 21.34; not hücreleri aynen.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
C5 = ["n", "tkw", "g", "p", "e"]
P2 = ["pure_live_seed_pct", "seed_kg_da"]


def SR(satirlar, ondalik, sutunlar=C5, n="n", tkw="tkw", g="g", p="p", e="e"):
    return {"table": T(sutunlar, satirlar), "target_column": n, "tkw_column": tkw, "germination_column": g,
            "purity_column": p, "emergence_column": e, "decimals": ondalik}


def SONUC(sutunlar, satirlar, ekler):
    return {"table": T(sutunlar + P2, [s + list(x) for s, x in zip(satirlar, ekler)])}


def V(id_, case, covers, oracle, girdi, beklenen=None):
    v = {"id": id_, "case": case, "covers": covers, "oracle": oracle, "input": girdi}
    if beklenen is not None:
        v["expected"] = beklenen
    return v


def GEC(id_, covers, girdi):
    return V(id_, "invalid", covers, "sozlesme", girdi)


M = "9" * 32
EX1C = ["crop", "n", "tkw", "g", "p", "e"]
EX1 = [["c1", "400", "40", "90", "98", "85"], ["c2", "250", "45.5", "92.5", "99", "80"]]
EX2 = [["50", "8", "100", "100", "80"], ["1", "1", "100", "100", "100"]]
FC = ["parsel", "tur", "hedef", "bda", "cim", "saf", "cikis", "not"]
FR = [["P1", "bugday", "312.5", "42", "95", "98", "85", "erken ekim"],
      ["P2", "misir", "8.5", "320", "96", "99", "92", ""],
      ["P3", "kanola", "60", "4.5", "92", "99.5", "70", "x"],
      ["P4", "aycicegi", "5.5", "65", "90", "98", "88", "-"]]
UP = [["400", "40", "100", "100", "100"], ["400", "40", "100.00000000", "98", "85"],
      ["400", "40", "90", "100", "85"], ["400", "40", "90", "98", "100"]]
LO = [["1", "1", "0.00000001", "0.00000001", "0.00000001"], ["1", "1", "0.00000001", "100", "100"],
      ["1", "1", "100", "0.00000001", "100"], ["1", "1", "100", "100", "0.00000001"]]
NT = [["0.00000001", "1000", "100", "100", "100"], ["1000", "0.00000001", "100", "100", "100"],
      ["0.00000001", "0.00000001", "100", "100", "100"]]
IM = [[M, "1000", "100", "100", "100"], [M + ".44", "1000", "100", "100", "100"],
      [M + ".5", "1000", "100", "100", "100"]]
FD = [["250.00000001", "40.12345678", "99.99999999", "98.00000001", "85.5"]]
TIE = [["125", "1", "100", "100", "100"], ["250", "40.5", "100", "100", "100"], ["469", "4", "80", "100", "100"],
       ["400", "40", "99.5", "99", "85"], ["400", "40", "85", "99.9", "85"]]
NOT = [["125", "0.99999999", "100", "100", "100"], ["125", "1.00000001", "100", "100", "100"],
       ["200", "1", "60", "100", "100"], ["400", "1", "60", "100", "100"], ["400", "40", "99.99", "99.99", "85"],
       ["400", "40", "50.01", "99.99", "85"]]
XS = [["40", "1200", "92.5", "99", "85"], ["40", "1200", "90.5", "98.5", "85"]]
DF = [["0400", "040", "090.0", "98.000", "0085"], ["007", "1000", "100.000", "0100", "100.00000000"]]
CNC = ["tkw", "TKW", " ", "n", "g", "p", "e"]
CNR = [["abc", "40", "400", "x", "90", "98", "85"]]
DUC = ["n", "tkw", "g", "p", "e", "not"]
DUR = [["400", "40", "90", "98", "85", "abc"], ["400", "40", "90", "98", "85", ""]]
OK1 = [["400", "40", "90", "98", "85"]]


def BIR(**degis):
    """OK1'in tek hücresi değiştirilmiş hâli (geçersiz vektörler için)."""
    satir = dict(zip(C5, OK1[0]))
    satir.update(degis)
    return [[satir[k] for k in C5]]


VEKTORLER = [
    V("contract-example", "typical", ["contract-example"], "contract-example",
      SR(EX1, 2, EX1C), SONUC(EX1C, EX1, [("88.20", "21.34"), ("91.58", "15.53")])),
    V("field-crops", "typical", ["field-crops", "fractional-target", "unvalidated-columns"], "field-crops",
      SR(FR, 3, FC, "hedef", "bda", "cim", "saf", "cikis"),
      SONUC(FC, FR, [("93.100", "16.586"), ("95.040", "3.111"), ("91.540", "0.421"), ("88.200", "0.461")])),
    # sınırlar
    V("decimals-zero", "boundary", ["decimals-range", "half-up-tie", "tiny-result-zero"], "decimals-range",
      SR(EX2, 0), SONUC(C5, EX2, [("100", "1"), ("100", "0")])),
    V("decimals-eight", "boundary", ["decimals-range"], "decimals-range",
      SR(EX1, 8, EX1C), SONUC(EX1C, EX1, [("88.20000000", "21.34187008"), ("91.57500000", "15.52689053")])),
    GEC("decimals-nine", ["decimals-range"], SR(EX2, 9)),
    GEC("decimals-negative", ["decimals-range"], SR(EX2, -1)),
    GEC("decimals-string", ["decimals-range"], SR(EX2, "2")),
    V("percent-upper", "boundary", ["percent-upper", "decimal-forms"], "percent-upper",
      SR(UP, 2), SONUC(C5, UP, [("100.00", "16.00"), ("98.00", "19.21"), ("90.00", "20.92"), ("88.20", "18.14")])),
    GEC("germination-over", ["percent-upper"], SR(BIR(g="100.00000001"), 2)),
    GEC("purity-over", ["percent-upper"], SR(BIR(p="100.00000001"), 2)),
    GEC("emergence-over", ["percent-upper"], SR(BIR(e="101"), 2)),
    V("percent-lower", "boundary", ["percent-lower", "tiny-result-zero"], "percent-lower",
      SR(LO, 2), SONUC(C5, LO, [("0.00", "1" + "0" * 27 + ".00"), ("0.00", "10000000.00"),
                                ("0.00", "10000000.00"), ("100.00", "10000000.00")])),
    GEC("germination-zero", ["percent-lower"], SR(BIR(g="0"), 2)),
    GEC("purity-negative-zero", ["percent-lower"], SR(BIR(p="-0"), 2)),
    GEC("emergence-zero", ["percent-lower"], SR(BIR(e="0.0"), 2)),
    V("target-tkw-lower", "boundary", ["positive-target-tkw", "tiny-result-zero"], "positive-target-tkw",
      SR(NT, 8), SONUC(C5, NT, [("100.00000000", "0.00000001"), ("100.00000000", "0.00000001"),
                                ("100.00000000", "0.00000000")])),
    GEC("target-zero", ["positive-target-tkw"], SR(BIR(n="0"), 2)),
    GEC("tkw-negative-zero", ["positive-target-tkw"], SR(BIR(tkw="-0"), 2)),
    V("integer-digits-max", "boundary", ["integer-digits-max"], "integer-digits-max",
      SR(IM, 1), SONUC(C5, IM, [("100.0", M + ".0"), ("100.0", M + ".4"), ("100.0", M + ".5")])),
    GEC("integer-digits-over", ["integer-digits-max"], SR([[M, "10000", "100", "100", "100"]], 1)),
    GEC("integer-digits-over-by-rounding", ["integer-digits-max"], SR([[M + ".95", "1000", "100", "100", "100"]], 1)),
    V("fraction-digits-max", "boundary", ["fraction-digits-max"], "fraction-digits-max",
      SR(FD, 8), SONUC(C5, FD, [("98.00000000", "11.97143358")])),
    GEC("fraction-digits-over", ["fraction-digits-max"], SR(BIR(tkw="40.123456789"), 2)),
    V("no-rows", "boundary", ["no-rows"], "no-rows",
      SR([], 2, C5 + ["yorum"]), {"table": T(C5 + ["yorum"] + P2, [])}),
    GEC("no-rows-bad-decimals", ["decimals-range", "no-rows"], SR([], 9)),
    # uçlar
    V("half-up-tie", "edge", ["half-up-tie"], "half-up-tie",
      SR(TIE, 2), SONUC(C5, TIE, [("100.00", "0.13"), ("100.00", "10.13"), ("80.00", "2.35"), ("98.51", "19.11"),
                                  ("84.92", "22.17")])),
    V("not-a-tie", "edge", ["not-a-tie"], "not-a-tie",
      SR(NOT, 2), SONUC(C5, NOT, [("100.00", "0.12"), ("100.00", "0.13"), ("60.00", "0.33"), ("60.00", "0.67"),
                                  ("99.98", "18.83"), ("50.00", "37.64")])),
    V("exact-seed", "edge", ["exact-seed", "half-up-tie"], "exact-seed",
      SR(XS, 1), SONUC(C5, XS, [("91.6", "61.7"), ("89.1", "63.3")])),
    V("decimal-forms", "edge", ["decimal-forms"], "decimal-forms",
      SR(DF, 2), SONUC(C5, DF, [("88.20", "21.34"), ("100.00", "7.00")])),
    V("column-name-exact", "edge", ["column-name-exact", "unvalidated-columns"], "column-name-exact",
      SR(CNR, 2, CNC, n=" ", tkw="TKW"), SONUC(CNC, CNR, [("88.20", "21.34")])),
    GEC("column-name-case-mismatch", ["column-name-exact"],
        SR(OK1, 2, ["n", "TKW", "g", "p", "e"], tkw="tkw")),
    V("duplicate-rows", "edge", ["duplicate-rows", "unvalidated-columns"], "duplicate-rows",
      SR(DUR, 2, DUC), SONUC(DUC, DUR, [("88.20", "21.34"), ("88.20", "21.34")])),
    # önkoşullar ve şema
    GEC("names-not-distinct", [], SR(OK1, 2, g="g", p="g")),
    GEC("output-column-exists", [], SR([OK1[0] + ["1"]], 2, C5 + ["seed_kg_da"])),
    GEC("cell-empty", [], SR(OK1 + [["400", "40", "90", "98", ""]], 2)),
    GEC("cell-whitespace", [], SR(BIR(tkw=" "), 2)),
    GEC("row-width", [], SR(OK1 + [["400", "40", "90", "98"]], 2)),
    GEC("empty-name", [], SR(OK1, 2, n="")),
    GEC("missing-field", [], {k: x for k, x in SR(OK1, 2).items() if k != "emergence_column"}),
    GEC("extra-field", [], {**SR(OK1, 2), "rounding": "half_up"}),
]
