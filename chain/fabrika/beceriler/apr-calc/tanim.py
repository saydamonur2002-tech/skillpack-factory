from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "apr-calc"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Find the period rate of a level-payment loan with an upfront fee by internal rate of return and append "
            "the period, annual nominal and annual effective rates as three new columns of the shared table.")
GOVDE = (
    "Her satırda (bir kredi) eşit taksitli, eşit aralıklı ödeme planı ve peşin masraftan iç verim yöntemiyle dönem "
    "oranını bulur; dönem oranını, yıllık nominal oranı ve yıllık efektif oranı `period_rate_column`, "
    "`nominal_column` ve `effective_column` adlı üç yeni sütun olarak tablonun sonuna ekler. Diğer sütunlar ve "
    "satır sırası değişmez.\n\n"
    "Girdi: `table`, `id_column`, `principal_column`, `fee_column`, `payment_column`, `count_column`, "
    "`periods_per_year` (JSON tam sayısı, 1–365), `period_rate_column`, `nominal_column`, `effective_column`, "
    "`decimals` (JSON tam sayısı, 0–8); bütün alanlar zorunludur, başka alan yoktur. `periods_per_year` ve "
    "`decimals` satır olmasa da doğrulanır.\n\n"
    "- Model: net kullanım N = kredi tutarı − peşin masraf; n adet eşit taksit P, ilk taksit kullanımdan bir dönem "
    "sonra, sonrakiler birer dönem arayla. Dönem oranı r, `N = Σ_{k=1..n} P / (1 + r)^k` denkleminin köküdür. "
    "Yıllık nominal oran = r × `periods_per_year`; yıllık efektif oran = (1 + r)^`periods_per_year` − 1. Oranlar "
    "kesir olarak yazılır (`0.0215` = %2,15).\n"
    "- Hücreler: kredi tutarı ondalık metin ve > 0; peşin masraf ondalık metin, ≥ 0 ve kredi tutarından kesin "
    "küçük; taksit tutarı ondalık metin ve > 0; taksit sayısı `^[1-9][0-9]{0,2}$` ve 1–600. Ondalık metin deseni "
    "`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır; boş ya da boşluk içeren hücre geçersiz). "
    "Kimlik hücresi `\"\"` olamaz ve kimlikler birebir dizgi olarak birbirinden farklıdır.\n"
    "- n × P < N ise girdi geçersizdir; n × P = N ise r = 0. n × P > N iken ⌈P / N⌉ > 10^20 ise girdi "
    "geçersizdir.\n"
    "- Kök arama: Python `decimal` bağlamı prec 50, ROUND_HALF_EVEN; lo = 0, hi = ⌈P / N⌉; hi − lo ≥ 10^−20 "
    "oldukça m = (lo + hi) / 2, f(m) = P × Σ (1 + m)^−k − N işareti kesin hesaplanır: f(m) > 0 ise lo = m, "
    "f(m) < 0 ise hi = m, f(m) = 0 ise r̂ = m ve döngü biter; sıfır bulunmazsa r̂ = hi. Yazılan değerler r̂'den "
    "kesin hesaplanır, ayrı ayrı `decimals` basamağa `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam "
    "`decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok). r* ≤ r̂ < r* + 10^−20.\n"
    "- Yazılacak bir değer 32 tam basamağı aşarsa girdi geçersizdir. Kayan nokta kullanılmaz.\n\n"
    "Önkoşullar: beş girdi sütunu tabloda vardır ve birbirinden farklıdır; üç yeni sütun tabloda yoktur ve "
    "birbirinden farklıdır. Adlar birebir dizgidir (kırpma yok, harf duyarlı; yalnız `\"\"` boş). Her satır başlık "
    "genişliğinde, bütün hücreler JSON metni. Adı geçmeyen sütunlar denetlenmez, aynen kopyalanır. Kurala uymayan "
    "tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız üç sütun adı eklenir.\n\n"
    "Kapsam dışı: düzensiz ödeme takvimi, tarihli nakit akışı, farklı uzunlukta ilk dönem, balon ödeme, vergi ve "
    "sigorta ayrıştırması, ülkelerin yasal yıllık maliyet oranı tanımları. Beceri kredi, yatırım, faiz mevzuatı "
    "ya da hukuki görüş vermez; hesaplanan oran yasal bir yıllık maliyet oranı beyanı değildir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "id_column", "principal_column", "fee_column", "payment_column", "count_column",
                 "periods_per_year", "period_rate_column", "nominal_column", "effective_column", "decimals"],
    "description": "Tablo, beş girdi sütununun adları, yıldaki dönem sayısı, üç yeni sütun adı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "id_column": SUTUN_ADI, "principal_column": SUTUN_ADI, "fee_column": SUTUN_ADI,
        "payment_column": SUTUN_ADI, "count_column": SUTUN_ADI,
        "periods_per_year": {"type": "integer", "minimum": 1, "maximum": 365},
        "period_rate_column": SUTUN_ADI, "nominal_column": SUTUN_ADI, "effective_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["irrational-root", "rational-root", "zero-rate"]
SINIRLAR = ["count-range", "decimals-range", "fee-below-principal", "fraction-digits-max", "integer-digits-max",
            "no-rows", "payments-vs-net", "periods-per-year-range", "positive-amounts", "search-bound"]
UCLAR = ["equal-decimal-forms", "exact-names", "half-up-tie", "near-duplicate-ids", "unchecked-columns"]
KAPSAM = {
    "zero-rate": "n × P = N tam eşit: dönem, nominal ve efektif oran sıfır (sözleşme Örnek 1, K1).",
    "rational-root": "Tek taksitte r = P/N − 1, iki taksitte 121 + 121 → 210'da r = 0.1 gibi kesin kökler "
                     "(sözleşme Örnek 1).",
    "irrational-root": "Aylık 12 taksit, masraflı (sözleşme Örnek 2) ve üç aylık 4 ve 12 taksit: kök elle Newton "
                       "yöntemiyle 10^−100 duyarlıkla bulunup yuvarlandı.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "periods-per-year-range": "`periods_per_year` 1 (nominal = efektif = r) ve 365 geçerli; 0 ve 366 (satırsız "
                              "tabloda da) INVALID_INPUT.",
    "count-range": "Taksit sayısı `1` ve `600` geçerli; `601`, `0` ve `012` INVALID_INPUT.",
    "fee-below-principal": "Masraf = tutar − 0.00000001 ve `-0` masraf geçerli; masraf = tutar ve -0.00000001 "
                           "INVALID_INPUT.",
    "positive-amounts": "Tutar ve taksit `0.00000001` geçerli; tutar `0` ve taksit `0` INVALID_INPUT.",
    "payments-vs-net": "n × P = N sıfır oran, N + 0.00000001 kesin r = 0.00000001; n × P = N − 0.00000001 "
                       "INVALID_INPUT.",
    "search-bound": "⌈P/N⌉ = 10^20 geçerli (r = 10^20 − 1); P/N = 10^20 + 0.00000001 INVALID_INPUT.",
    "integer-digits-max": "r̂ = 1 (ilk orta noktada f = 0) ve `periods_per_year` 106: efektif 2^106 − 1, 32 tam "
                          "basamak geçerli; 107'de 33 basamak INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı tutar, masraf ve taksit kesin işlenir; 9 kesir basamaklı masraf "
                           "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız üç yeni sütun adı eklenir; geçersiz `periods_per_year` satırsız tabloda da "
               "INVALID_INPUT.",
    "half-up-tie": "Kesin kök, nominal ya da efektif tam yarıda sıfırdan uzağa: 0.0005 → 0.001, 0.5625 → 0.563, "
                   "0.5 → 1, 0.0125 → 0.013.",
    "exact-names": "Yalnız boşluktan oluşan `\" \"` sütun adı ve kimliği geçerli; `Tutar` ile `tutar` ayrı "
                   "sütunlar; sütun sırası değişik tabloda yeni sütunlar en sona.",
    "near-duplicate-ids": "`a` ve `A` birebir dizgi olarak farklı kimliklerdir, yinelenen sayılmaz.",
    "unchecked-columns": "Adı geçmeyen sütunlardaki `abc`, boş, `-1e5` denetlenmez ve aynen kopyalanır.",
    "equal-decimal-forms": "`01000.00`, `000`, `1050.000`, `-0.0`, `0121` sayısal değeriyle hesaplanır; hücreler "
                           "aynen kalır.",
}
ORNEK_GECERLI = "contract-example-2"
ORNEK_GECERSIZ = "fee-equals-principal"
OGRETI = ("Dönem oranı, net kullanımın (tutar − peşin masraf) taksitlerin bugünkü değerine eşit olduğu iç verim "
          "oranıdır; kök, kesin işaret denetimli ikiye bölmeyle 10^−20 içinde ve kesin kökün üstünde bulunur. "
          "Nominal oran dönem oranının yıldaki dönem sayısıyla çarpımı, efektif oran bileşik faizdir; üçü ayrı ayrı "
          "`half_up` yuvarlanır. Taksit toplamı net kullanımdan küçükse ya da arama aralığı 10^20'yi aşarsa girdi "
          "geçersizdir.")
KAYNAK = ("Anüite bugünkü değer denklemi ve iç verim oranının genel finans matematiği tanımı; nominal oranın "
          "birim dönem oranı × yıldaki dönem sayısı biçimi 12 CFR Part 1026 Ek J aktüeryal yöntem tanımına dayanır "
          "(kamu malı ABD hükümeti metni), efektif oran bileşik faizin genel tanımıdır. Metin, tablo ya da kod "
          "kopyalanmadı. Beklenen sonuçlar beceri koşusundan önce elle hesaplandı: kesin kökler cebirle; "
          "irrasyonel kökler yalnız aritmetik denetimi için `decimal` (prec 120) Newton yöntemiyle 10^−100 "
          "duyarlıkla bulundu ve r* ile r* + 10^−20'nin aynı yuvarlandığı denetlendi (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. N = tutar − masraf (kesin), n × P ile karşılaştırılır. Kesin kökler cebirle bulundu
(n = 1'de r = P/N − 1; n = 2'de kesin çözüm). İrrasyonel kökler, bisection'dan farklı bir yöntemle (Newton,
`decimal` prec 120, 10^−100 duyarlık) hesaplandı. Sözleşmeye göre r* ≤ r̂ < r* + 10^−20; her başarılı vektörde
dönem, nominal ve efektif oranın r* ve r* + 10^−20 için aynı `half_up` sonuca yuvarlandığı denetlendi, yani
beklenen değerler bisection'ın tam izine bağlı değildir. Kök tam yarıda ise (0.0005, 0.5, 0.25) r̂ ≥ r* olduğundan
sonuç yukarıdır.

Notlar:
- `decimals` ya da `periods_per_year` için JSON `2.0` / `12.0` değeriyle geçersiz vektör yazılmadı: vectors.json
  JCS ile yazıldığından `2.0` → `2` olur ve girdi geçerli hâle gelir. Sözleşme bu değerleri geçersiz sayar.
- Büyük efektif değerlerde (örn. r = 9, `periods_per_year` 32) r̂ − r* < 10^−20 farkı efektifte
  ~ppy × (1 + r)^(ppy−1) × 10^−20'ye büyür ve tam sayı basamaklarını etkiler; beklenen değer bisection izine
  bağlı olacağından böyle vektör yazılmadı. 32 basamak sınırı, ilk orta noktada f(m) = 0 olan (r̂ = 1 kesin)
  durumla sınandı.

## zero-rate
Örnek 1 K1: N = 1250 − 50 = 1200, n × P = 12 × 100 = 1200 → r = 0 → `0.0000` (üçü de).
zero-rate-forms (decimals 2, ppy 12): Z1 600/0/1/600 → 600 = 600; Z2 0.00000001/0/0.00000001/1 → eşit;
Z3 100/-0/25/4 → 100 = 100. Hepsi `0.00`, `0.00`, `0.00`.

## rational-root
Örnek 1 K2: N = 1000, 1000 = 1050 / (1 + r) → r = 0.05 → `0.0500`; nominal 0.6 → `0.6000`;
1.05^12 = 1.795856326022129150390625 → efektif 0.795856… → `0.7959`.
K3: N = 210; r = 0.1: 121/1.1 + 121/1.21 = 110 + 100 = 210 → `0.1000`; nominal 1.2 → `1.2000`;
1.1^12 − 1 = 2.138428376721 → `2.1384`.

## irrational-root
Örnek 2 (ppy 12, decimals 6): N = 9900, 12 × 880 = 10560 > N. r* = 0.01007142379531617469… → `0.010071`;
nominal 0.12085708554379… → `0.120857`; efektif 0.12778162534609… → `0.127782`. Sözleşmedeki değerlerle aynı.
irrational-quarterly (ppy 4, decimals 6):
Q1 5000/0/1400/4: r* = 0.04692472613569501… → `0.046925`; nominal 0.18769890454278… → `0.187699`;
efektif 0.20132863241003… → `0.201329`.
Q2 20000/300/1800/12: N = 19700, nP = 21600; r* = 0.01445767562580514… → `0.014458`; nominal
0.05783070250322… → `0.057831`; efektif 0.05909698052841… → `0.059097`.

## decimals-range
decimals 0, ppy 12: K2 (1000/0/1050/1) r 0.05 → `0`, nominal 0.6 → `1`, efektif 0.7958… → `1`.
S2 (200/0/250/1) r 0.25 → `0`, nominal 3 → `3`, efektif 1.25^12 − 1 = 13.551915228366851806640625 → `14`.
H1 (100/0/150/1) r 0.5 tam yarı → `1`, nominal 6 → `6`, efektif 1.5^12 − 1 = 128.746337890625 → `129`.
decimals 8, ppy 12: K2 → `0.05000000`, `0.60000000`, 0.79585632|6022… → `0.79585633`.
K3 (220/10/121/2) → `0.10000000`, `1.20000000`, 2.13842837|6721 → `2.13842838`.
decimals 9 ve -1 şema dışında → INVALID_INPUT.

## periods-per-year-range
ppy 1, decimals 4: nominal = r, efektif = (1 + r) − 1 = r. K2 → `0.0500` ×3; S2 → `0.2500` ×3.
ppy 365, decimals 8: D1 10000/0/10001/1 → r = 0.0001 → `0.00010000`; nominal 0.0365 → `0.03650000`;
1.0001^365 − 1 = 0.0371724113025519… → `0.03717241`.
ppy 0 ve 366 → INVALID_INPUT (satırsız tabloda 0 da).

## count-range
decimals 6, ppy 12: M1 600/0/1/600 → nP = 600 = N → üçü `0.000000`.
M2 1000/0/2/600 → nP = 1200 > 1000; r* = 0.00062647932433025595… → `0.000626`; nominal 0.00751775189196… →
`0.007518`; efektif 0.00754370950020… → `0.007544`.
Adet `601`, `0`, `012` → INVALID_INPUT.

## fee-below-principal
decimals 2, ppy 12: F1 tutar 1000, masraf 999.99999999 → N = 0.00000001; P = 0.00000002, n = 1 → hi = ⌈2⌉ = 2,
ilk orta nokta m = 1'de f(1) = 0.00000002/2 − 0.00000001 = 0 → r̂ = 1 kesin → `1.00`; nominal `12.00`;
2^12 − 1 = 4095 → `4095.00`.
F2 100/-0/110/1 → `-0` masraf sıfırdır, N = 100, r = 0.1 → `0.10`, `1.20`, 2.138428376721 → `2.14`.
Masraf = tutar (1000/1000) ve masraf -0.00000001 → INVALID_INPUT.

## positive-amounts
zero-rate-forms Z2: tutar ve taksit 0.00000001 geçerli (r = 0). Tutar `0` ve taksit `0` → INVALID_INPUT.

## payments-vs-net
decimals 8, ppy 12: 1/0/1.00000001/1 → r = 0.00000001 kesin → `0.00000001`; nominal 12 × 10^−8 →
`0.00000012`; (1 + 10^−8)^12 − 1 = 0.000000120000006600… → `0.00000012`.
1.00000001/0/1/1 → nP = 1 < N = 1.00000001 → INVALID_INPUT.

## search-bound
1/0/100000000000000000000/1, ppy 1, decimals 0: P/N = 10^20 → ⌈⌉ = 10^20, sınırı aşmaz. r* = 10^20 − 1,
r̂ − r* < 10^−20 → `99999999999999999999`; ppy 1 olduğundan nominal ve efektif aynı.
Taksit 100000000000000000000.00000001 → P/N = 10^20 + 10^−8 → ⌈⌉ = 10^20 + 1 > 10^20 → INVALID_INPUT.

## integer-digits-max
1/0/2/1, decimals 0: hi = ⌈2/1⌉ = 2, ilk orta nokta m = 1, f(1) = 2/2 − 1 = 0 → r̂ = 1 kesin.
ppy 106: r `1`, nominal `106`, efektif 2^106 − 1 = 81129638414606681695789005144063 (32 tam basamak) → geçerli.
ppy 107: efektif 2^107 − 1 = 162259276829213363391578010288127 (33 basamak) → INVALID_INPUT.

## fraction-digits-max
decimals 4, ppy 12: X1 100.00000008/0.00000008/110.00000000/1 → N = 100, P = 110, r = 0.1 → `0.1000`,
`1.2000`, `2.1384`. Masraf 0.000000001 (9 kesir basamağı) → INVALID_INPUT.

## no-rows
columns [kredi, tutar, masraf, taksit, adet], rows [] → üç yeni sütun adı eklenir, rows []. Satırsızken
`periods_per_year` 0 → INVALID_INPUT.

## half-up-tie
ppy 2, decimals 3:
T1 1000/0/1000.5/1 → r = 0.0005 tam yarı → `0.001`; nominal 0.001 → `0.001`; efektif 1.0005^2 − 1 =
0.00100025 → `0.001`.
T2 4000/0/4001/1 → r = 0.00025 → `0.000`; nominal 0.0005 tam yarı → `0.001`; efektif 0.0005000625 → `0.001`.
T3 100/0/125/1 → r = 0.25 → `0.250`; nominal 0.5 → `0.500`; efektif 1.25^2 − 1 = 0.5625 tam yarı → `0.563`.
T4 80/0/81/1 → r = 0.0125 tam yarı → `0.013`; nominal 0.025 → `0.025`; efektif 1.0125^2 − 1 = 0.02515625 →
`0.025`.
decimals 0'da H1 r = 0.5 → `1` (decimals-range).

## exact-names
Sütunlar [adet, " ", Tutar, tutar, masraf, taksit, not]; id_column `" "`, principal_column `tutar`;
yeni sütunlar `Tutar ` (sonda boşluk; tabloda yok), `r`, `R`. ppy 12, decimals 4.
Satır kimliği `" "`: 1000/0/1050/1 → `0.0500`, `0.6000`, `0.7959`.
Kimlik `a`: 210 (tutar) /10/121/2 → N = 210 − 10 = 200 (kök tutar 210 üzerinden değil, net kullanım
üzerinden). v = 1/(1 + r): 121v² + 121v − 200 = 0 → v = (−121 + √111441)/242, r* = 1/v − 1 =
0.13706949980214350030… (irrasyonel; Newton ile de aynı). Fraction ile kesin işaret: f(0.1370694) > 0,
f(0.1370696) < 0. Bu aralığın iki ucunda dönem `0.1371`; nominal 12r ∈ (1.6448328, 1.6448352) → `1.6448`;
efektif (1 + r)^12 − 1 ∈ (3.6713635, 3.6713735) → `3.6714`. r* ile r* + 10^−20 aynı yuvarlanır.
Kimlik `A`: 1200/0/100/12 → `0.0000` ×3. `Tutar` sütunundaki `abc`, boş, `x` ve `not` sütunu denetlenmez.

## equal-decimal-forms
ppy 12, decimals 4: E1 `01000.00`/`000`/`1050.000`/1 → 1000, 0, 1050 → r 0.05 → `0.0500`, `0.6000`, `0.7959`.
E2 `0220`/`010.0`/`0121`/2 → N = 210, P = 121 → r 0.1 → `0.1000`, `1.2000`, `2.1384`.
E3 `100.0`/`-0.0`/`25.00`/4 → N = 100 = 4 × 25 → `0.0000` ×3. Hücreler aynen kalır.
"""

KOLON = ["kredi", "tutar", "masraf", "taksit", "adet"]
YENI = ["donem_orani", "nominal", "efektif"]


def B(satirlar, ppy=12, ondalik=4, kolonlar=None, adlar=None, yeni=None):
    kolonlar = kolonlar or KOLON
    i, t, m, p, n = adlar or KOLON
    d, no, e = yeni or YENI
    return {"table": {"columns": kolonlar, "rows": satirlar}, "id_column": i, "principal_column": t,
            "fee_column": m, "payment_column": p, "count_column": n, "periods_per_year": ppy,
            "period_rate_column": d, "nominal_column": no, "effective_column": e, "decimals": ondalik}


def S(satirlar, ekler, kolonlar=None, yeni=None):
    return {"table": {"columns": (kolonlar or KOLON) + (yeni or YENI),
                      "rows": [s + e for s, e in zip(satirlar, ekler)]}}


ORNEK1 = [["K1", "1250", "50", "100", "12"], ["K2", "1000", "0", "1050", "1"], ["K3", "220", "10", "121", "2"]]
ORNEK2_K = ["id", "tutar", "masraf", "taksit", "adet", "not"]
ORNEK2_Y = ["r", "yillik_nominal", "yillik_efektif"]
ORNEK2 = [["A-7", "10000", "100", "880", "12", "x"]]
CEYREK = [["Q1", "5000", "0", "1400", "4"], ["Q2", "20000", "300", "1800", "12"]]
SIFIR = [["Z1", "600", "0", "1", "600"], ["Z2", "0.00000001", "0", "0.00000001", "1"], ["Z3", "100", "-0", "25", "4"]]
OND0 = [["K2", "1000", "0", "1050", "1"], ["S2", "200", "0", "250", "1"], ["H1", "100", "0", "150", "1"]]
OND8 = [["K2", "1000", "0", "1050", "1"], ["K3", "220", "10", "121", "2"]]
PPY1 = [["K2", "1000", "0", "1050", "1"], ["S2", "200", "0", "250", "1"]]
PPY365 = [["D1", "10000", "0", "10001", "1"]]
ADET = [["M1", "600", "0", "1", "600"], ["M2", "1000", "0", "2", "600"]]
MASRAF = [["F1", "1000", "999.99999999", "0.00000002", "1"], ["F2", "100", "-0", "110", "1"]]
USTU = [["U1", "1", "0", "1.00000001", "1"]]
ARAMA = [["B1", "1", "0", "100000000000000000000", "1"]]
BASAMAK = [["G1", "1", "0", "2", "1"]]
KESIR = [["X1", "100.00000008", "0.00000008", "110.00000000", "1"]]
YARI = [["T1", "1000", "0", "1000.5", "1"], ["T2", "4000", "0", "4001", "1"], ["T3", "100", "0", "125", "1"],
        ["T4", "80", "0", "81", "1"]]
AD_K = ["adet", " ", "Tutar", "tutar", "masraf", "taksit", "not"]
AD_A = [" ", "tutar", "masraf", "taksit", "adet"]
AD_Y = ["Tutar ", "r", "R"]
ADLAR = [["1", " ", "abc", "1000", "0", "1050", ""], ["2", "a", "", "210", "10", "121", "-1e5"],
         ["12", "A", "x", "1200", "0", "100", "not"]]
BICIM = [["E1", "01000.00", "000", "1050.000", "1"], ["E2", "0220", "010.0", "0121", "2"],
         ["E3", "100.0", "-0.0", "25.00", "4"]]
TEK = [["K2", "1000", "0", "1050", "1"]]


def tek(satir):
    return B([satir])


VEKTORLER = [
    # bölümler
    {"id": "contract-example-1", "case": "typical", "covers": ["rational-root", "zero-rate"],
     "oracle": "rational-root", "input": B(ORNEK1),
     "expected": S(ORNEK1, [["0.0000", "0.0000", "0.0000"], ["0.0500", "0.6000", "0.7959"],
                            ["0.1000", "1.2000", "2.1384"]])},
    {"id": "contract-example-2", "case": "typical", "covers": ["irrational-root"], "oracle": "irrational-root",
     "input": B(ORNEK2, 12, 6, ORNEK2_K, ORNEK2_K[:5], ORNEK2_Y),
     "expected": S(ORNEK2, [["0.010071", "0.120857", "0.127782"]], ORNEK2_K, ORNEK2_Y)},
    {"id": "irrational-quarterly", "case": "typical", "covers": ["irrational-root"], "oracle": "irrational-root",
     "input": B(CEYREK, 4, 6),
     "expected": S(CEYREK, [["0.046925", "0.187699", "0.201329"], ["0.014458", "0.057831", "0.059097"]])},
    {"id": "zero-rate-forms", "case": "typical", "covers": ["count-range", "positive-amounts", "zero-rate"],
     "oracle": "zero-rate", "input": B(SIFIR, 12, 2),
     "expected": S(SIFIR, [["0.00", "0.00", "0.00"]] * 3)},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range", "input": B(OND0, 12, 0),
     "expected": S(OND0, [["0", "1", "1"], ["0", "3", "14"], ["1", "6", "129"]])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": B(OND8, 12, 8),
     "expected": S(OND8, [["0.05000000", "0.60000000", "0.79585633"], ["0.10000000", "1.20000000", "2.13842838"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(TEK, 12, 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(TEK, 12, -1)},
    {"id": "periods-per-year-one", "case": "boundary", "covers": ["periods-per-year-range"],
     "oracle": "periods-per-year-range", "input": B(PPY1, 1, 4),
     "expected": S(PPY1, [["0.0500", "0.0500", "0.0500"], ["0.2500", "0.2500", "0.2500"]])},
    {"id": "periods-per-year-max", "case": "boundary", "covers": ["periods-per-year-range"],
     "oracle": "periods-per-year-range", "input": B(PPY365, 365, 8),
     "expected": S(PPY365, [["0.00010000", "0.03650000", "0.03717241"]])},
    {"id": "periods-per-year-zero", "case": "invalid", "covers": ["periods-per-year-range"], "oracle": "sozlesme",
     "input": B(TEK, 0)},
    {"id": "periods-per-year-over", "case": "invalid", "covers": ["periods-per-year-range"], "oracle": "sozlesme",
     "input": B(TEK, 366)},
    {"id": "count-max", "case": "boundary", "covers": ["count-range"], "oracle": "count-range",
     "input": B(ADET, 12, 6),
     "expected": S(ADET, [["0.000000", "0.000000", "0.000000"], ["0.000626", "0.007518", "0.007544"]])},
    {"id": "count-over", "case": "invalid", "covers": ["count-range"], "oracle": "sozlesme",
     "input": tek(["C1", "1000", "0", "2", "601"])},
    {"id": "count-zero", "case": "invalid", "covers": ["count-range"], "oracle": "sozlesme",
     "input": tek(["C1", "1000", "0", "2", "0"])},
    {"id": "count-leading-zero", "case": "invalid", "covers": ["count-range"], "oracle": "sozlesme",
     "input": tek(["C1", "1200", "0", "100", "012"])},
    {"id": "fee-just-below-principal", "case": "boundary", "covers": ["fee-below-principal"],
     "oracle": "fee-below-principal", "input": B(MASRAF, 12, 2),
     "expected": S(MASRAF, [["1.00", "12.00", "4095.00"], ["0.10", "1.20", "2.14"]])},
    {"id": "fee-equals-principal", "case": "invalid", "covers": ["fee-below-principal"], "oracle": "sozlesme",
     "input": tek(["F1", "1000", "1000", "100", "12"])},
    {"id": "fee-negative", "case": "invalid", "covers": ["fee-below-principal"], "oracle": "sozlesme",
     "input": tek(["F1", "1000", "-0.00000001", "1050", "1"])},
    {"id": "principal-zero", "case": "invalid", "covers": ["positive-amounts"], "oracle": "sozlesme",
     "input": tek(["P1", "0", "0", "100", "1"])},
    {"id": "payment-zero", "case": "invalid", "covers": ["positive-amounts"], "oracle": "sozlesme",
     "input": tek(["P1", "1000", "0", "0", "12"])},
    {"id": "payments-just-above-net", "case": "boundary", "covers": ["payments-vs-net"],
     "oracle": "payments-vs-net", "input": B(USTU, 12, 8),
     "expected": S(USTU, [["0.00000001", "0.00000012", "0.00000012"]])},
    {"id": "payments-below-net", "case": "invalid", "covers": ["payments-vs-net"], "oracle": "sozlesme",
     "input": tek(["U1", "1.00000001", "0", "1", "1"])},
    {"id": "search-bound-max", "case": "boundary", "covers": ["search-bound"], "oracle": "search-bound",
     "input": B(ARAMA, 1, 0),
     "expected": S(ARAMA, [["99999999999999999999"] * 3])},
    {"id": "search-bound-over", "case": "invalid", "covers": ["search-bound"], "oracle": "sozlesme",
     "input": B([["B1", "1", "0", "100000000000000000000.00000001", "1"]], 1, 0)},
    {"id": "effective-32-digits", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": B(BASAMAK, 106, 0),
     "expected": S(BASAMAK, [["1", "106", "81129638414606681695789005144063"]])},
    {"id": "effective-33-digits", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(BASAMAK, 107, 0)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": B(KESIR),
     "expected": S(KESIR, [["0.1000", "1.2000", "2.1384"]])},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": tek(["X1", "100", "0.000000001", "110", "1"])},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B([]), "expected": S([], [])},
    {"id": "no-rows-bad-periods", "case": "invalid", "covers": ["no-rows", "periods-per-year-range"],
     "oracle": "sozlesme", "input": B([], 0)},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": B(YARI, 2, 3),
     "expected": S(YARI, [["0.001", "0.001", "0.001"], ["0.000", "0.001", "0.001"], ["0.250", "0.500", "0.563"],
                          ["0.013", "0.025", "0.025"]])},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names", "near-duplicate-ids", "unchecked-columns"],
     "oracle": "exact-names", "input": B(ADLAR, 12, 4, AD_K, AD_A, AD_Y),
     "expected": S(ADLAR, [["0.0500", "0.6000", "0.7959"], ["0.1371", "1.6448", "3.6714"],
                           ["0.0000", "0.0000", "0.0000"]], AD_K, AD_Y)},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": B(BICIM),
     "expected": S(BICIM, [["0.0500", "0.6000", "0.7959"], ["0.1000", "1.2000", "2.1384"],
                           ["0.0000", "0.0000", "0.0000"]])},
    # önkoşullar ve şema
    {"id": "duplicate-ids", "case": "invalid", "covers": ["near-duplicate-ids"], "oracle": "sozlesme",
     "input": B([["K2", "1000", "0", "1050", "1"], ["K2", "220", "10", "121", "2"]])},
    {"id": "empty-id", "case": "invalid", "oracle": "sozlesme", "input": tek(["", "1000", "0", "1050", "1"])},
    {"id": "principal-with-space", "case": "invalid", "oracle": "sozlesme",
     "input": tek(["K2", " 1000", "0", "1050", "1"])},
    {"id": "new-column-exists", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": B(TEK, yeni=["adet", "nominal", "efektif"])},
    {"id": "input-columns-same", "case": "invalid", "oracle": "sozlesme",
     "input": B(TEK, adlar=["kredi", "tutar", "masraf", "tutar", "adet"])},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": {**B(TEK), "rounding": "half_up"}},
]
