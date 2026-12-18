from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "deposit-interest-net"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute simple-interest gross interest, withholding and net interest per time-deposit row from principal, "
            "annual rate, days, a 360 or 365 day basis and a withholding rate, appended as three new columns.")
GOVDE = (
    "Her satırda vadeli mevduatın anapara (P), yıllık oran (r, kesir olarak), gün sayısı (d), gün tabanı (B) ve "
    "stopaj oranından (w) basit faizle brüt faizi, stopajı ve net faizi hesaplar ve `gross_column`, `tax_column`, "
    "`net_column` adlı üç yeni sütunu tablonun sonuna ekler. Diğer sütunlar, hücreler ve satır sırası değişmez.\n\n"
    "Girdi: `table`, `id_column`, `principal_column`, `rate_column`, `days_column`, `day_basis` (JSON tam sayısı, "
    "yalnız 360 ya da 365), `withholding_rate` (ondalık metin) ya da `withholding_column` (tam olarak biri; anahtarı "
    "yazılmış alan verilmiş sayılır, `null` geçersizdir), `gross_column`, `tax_column`, `net_column`, `decimals` "
    "(0–8 JSON tam sayısı); başka alan yoktur. `day_basis`, `withholding_rate` ve `decimals` satır olmasa da "
    "doğrulanır.\n\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır); boşluk, `+`, virgül, "
    "yüzde, üs ve boş hücre geçersizdir. P ≥ 0, r ≥ 0 (`0.45` = %45; `45` 45 katıdır), 0 ≤ w ≤ 1 (istekte ya da "
    "satır satır sütunda). Gün hücresi `^(0|[1-9][0-9]{0,3})$` desenli tam sayı metni, 0 ≤ d ≤ 3660.\n"
    "- G = P × r × d / B; T = G × w; N = G − T; hepsi kesin kesirle. G, T ve N ayrı ayrı, kesin değerden tek "
    "adımda `decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam `decimals` kesir "
    "basamağıyla yazılır (`decimals` 0 ise nokta yok). Yuvarlanmış G − T, yuvarlanmış N'den bir son basamak "
    "kadar farklı olabilir; bu düzeltilmez.\n\n"
    "Önkoşullar: adlar kırpılmaz, harf duyarlıdır. Girdi sütunları tabloda vardır ve birbirinden farklıdır; yeni "
    "sütunlar tabloda yoktur ve birbirinden farklıdır. Kimlik hücresi boş olamaz, kimlikler birebir dizgi "
    "eşitliğiyle benzersizdir; yalnız boşluktan oluşan kimlik geçerlidir. Adı geçmeyen sütunlar denetlenmez ve "
    "aynen kopyalanır. Yuvarlanmış bir sonuç ≥ 10^32 ise bütün girdi geçersizdir. Kurala uymayan tek bir alan ya "
    "da hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: üç yeni sütun adı eklenir, `rows` boş.\n\n"
    "Kapsam dışı: bileşik faiz, vade bozma, kur farkı, vergi istisnaları ve tarifeleri, masraf kesintileri, "
    "tarihten gün sayımı. Stopaj oranı her zaman istekte ya da sütunda verilir. Beceri yatırım, vergi ya da hukuki "
    "görüş vermez; yalnız verilen değerlerle aritmetik yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "id_column", "principal_column", "rate_column", "days_column", "day_basis",
                 "gross_column", "tax_column", "net_column", "decimals"],
    "oneOf": [{"required": ["withholding_rate"]}, {"required": ["withholding_column"]}],
    "description": "Tablo, kimlik, anapara, yıllık oran ve gün sütunları, gün tabanı, stopaj oranı (istekte ya da "
                   "sütunda), üç yeni sütun adı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "id_column": SUTUN_ADI, "principal_column": SUTUN_ADI, "rate_column": SUTUN_ADI,
        "days_column": SUTUN_ADI,
        "day_basis": {"type": "integer", "enum": [360, 365]},
        "withholding_rate": {"type": "string", "pattern": ONDALIK},
        "withholding_column": SUTUN_ADI,
        "gross_column": SUTUN_ADI, "tax_column": SUTUN_ADI, "net_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["basis-360", "basis-365", "column-withholding", "request-withholding"]
SINIRLAR = ["days-range", "decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows",
            "non-negative-values", "withholding-range"]
UCLAR = ["equal-decimal-forms", "exact-names", "half-up-tie", "id-exact", "rate-as-fraction", "rounding-gap",
         "zero-days"]
KAPSAM = {
    "basis-360": "Gün tabanı 360 (Actual/360): G = P × r × d / 360; d = 360 bir tam yıl faizidir.",
    "basis-365": "Gün tabanı 365 (Actual/365 Fixed): G = P × r × d / 365; d = 365 bir tam yıl faizidir.",
    "request-withholding": "Stopaj oranı istekte tek değer (`withholding_rate`), bütün satırlara aynı uygulanır.",
    "column-withholding": "Stopaj oranı satır satır sütundan (`withholding_column`); satırdan satıra değişir.",
    "days-range": "Gün 0, 1 ve 3660 geçerli; 3661 ve -1 INVALID_INPUT; `32.0` gün deseni dışında.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9, -1 ve `\"2\"` INVALID_INPUT, satırsız tabloda da.",
    "withholding-range": "w = 0, `-0`, 0.00000001, 0.99999999 ve 1 geçerli (istekte ve hücrede); 1.00000001, "
                         "-0.00000001 ve hücrede 1.5 INVALID_INPUT.",
    "non-negative-values": "Anapara ve oran `0` ve `-0` geçerli (sonuç sıfır); anapara -0.00000001 ve oran -0.01 "
                           "INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı anapara ve 32 tam basamaklı sonuç geçerli; 33 basamaklı anapara, "
                          "çarpımla ya da `half_up` yuvarlamayla 10^32'ye ulaşan sonuç INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı anapara, oran ve stopaj kesin çarpılır; 9 kesir basamaklı anapara "
                           "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: üç yeni sütun adı, `rows` boş; geçersiz `decimals` ya da tabloda olmayan stopaj "
               "sütunu satırsız tabloda da INVALID_INPUT.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 10.005 → 10.01, 2.5 → 3, 666.125 → 666.13; yarının altı (2.45) "
                   "aşağı.",
    "rounding-gap": "G, T, N kesin değerden ayrı yuvarlanır; yuvarlanmış G − T ile yazılan N son basamakta "
                    "farklı olabilir ve düzeltilmez.",
    "zero-days": "d = 0 → G = T = N = 0, `decimals` basamakla yazılır.",
    "rate-as-fraction": "Oran kesirdir: `45` yüzde değil 45 katı sayılır, `0.45` %45'tir; dönüşüm yoktur.",
    "equal-decimal-forms": "`0100.00`, `00.45`, `0.1500`, `-0.0`, `-0.00` sayısal değeriyle hesaplanır; girdi "
                           "hücreleri bayt bayt aynen kalır.",
    "id-exact": "Kimlikler kırpılmaz ve harf duyarlıdır: `V1`, `v1`, `\" V1\"`, `\"V1 \"` ve `\" \"` ayrı ve "
                "geçerli kimliklerdir.",
    "exact-names": "Sütun adları birebir eşleşir (`Gun` ile `gun`, `brut` ile `Brut` ayrı); yeni sütun adı "
                   "`\" \"` geçerli; adı geçmeyen sütunlar denetlenmez.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "days-over"
OGRETI = ("Basit faiz anaparanın, yıllık oranın ve yıl kesrinin (gün / gün tabanı) çarpımıdır. Stopaj brüt faizin "
          "verilen oranla çarpımı, net faiz brüt faizden stopajın düşülmesidir. Üç değer de kesin kesirden ayrı ayrı "
          "ve yalnız bir kez `half_up` ile yuvarlanır; bu yüzden yuvarlanmış brüt eksi yuvarlanmış stopaj, "
          "yuvarlanmış netten bir son basamak farklı olabilir. Tek bir kural dışı alan ya da hücre bütün girdiyi "
          "geçersiz kılar.")
KAYNAK = ("Basit faiz tanımı (faiz = anapara × yıllık oran × gün / gün tabanı; 360 ve 365 tabanları Actual/360 ve "
          "Actual/365 Fixed gün sayım gelenekleri) genel finans matematiğidir; kamu malı başvuru 12 CFR Part 1030 "
          "(Regulation DD) Ek A faiz hesap tanımları. Tanım kendi sözlerimizle yazıldı. Beklenen sonuçlar beceri "
          "koşusundan önce elle hesaplandı; yalnız aritmetik denetimi için ayrı bir `fractions.Fraction` hesabıyla "
          "karşılaştırıldı (beceri kodu değil). Sözleşmenin üç elle hesaplanmış örneği aynen vektördür. Ortak "
          "`fabrika/tablo.py` gömülü.")

N = "9" * 32
YARIM = "4" + "9" * 31 + ".500"

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satırda G = P × r × d / B, T = G × w, N = G − T = G × (1 − w), kesin kesirle. G, T ve N
ayrı ayrı, kesin değerden tek adımda `decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve
tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok). Yeni sütunlar en sona: brüt, stopaj, net.

Varsayımlar ve notlar:
- Sonuç `{"table": {...}}` biçimindedir (sözleşmenin Çıkış bölümü).
- `decimals` için JSON `2.0` ve `day_basis` için `365.0` sözleşmeye göre geçersizdir; ama vectors.json JCS ile
  yazıldığından `2.0` `2`, `365.0` `365` olarak yazılır ve girdi geçerli hâle gelir. Bu yüzden bu iki durum için
  vektör yazılmadı; yalnız burada not edildi.
- `N` = 32 dokuz (99999999999999999999999999999999).
- Örneklerdeki oranlar yalnız örnektir; gerçek bir faiz ya da stopaj oranını yansıtmaz.

## contract-example-1
Sözleşme Örnek 1 aynen. B 365, w 0.15 (istekte), decimals 2.
V1 G = 100000 × 0.45 × 32 / 365 = 1440000 / 365 = 3945.20547945… → `3945.21`; T = 591.78082191… → `591.78`;
N = 3353.42465753… → `3353.42` (3945.21 − 591.78 = 3353.43 olurdu; 0.01 fark düzeltilmez).
V2 G = 9200000 / 365 = 25205.47945205… → `25205.48`; T = 3780.82191780… → `3780.82`; N = 21424.65753424… →
`21424.66`.
V3 d = 0 → `0.00`, `0.00`, `0.00`.

## contract-example-2
Sözleşme Örnek 2 aynen. B 360, w sütundan, decimals 2.
T1 G = 1000.5 × 0.12 × 30 / 360 = 3601.8 / 360 = 10.005 (tam yarı) → `10.01`; T = 1.50075 → `1.50`;
N = 8.50425 → `8.50` (10.01 − 1.50 = 8.51 olurdu).
T2 G = 1520400 / 360 = 4223.333… → `4223.33`; w 0.10 → T = 422.333… → `422.33`; N = 3801 → `3801.00`.
T3 w 0 → `4223.33`, `0.00`, `4223.33`.

## contract-example-3
Sözleşme Örnek 3: Örnek 1'in isteği, `rows` boş → columns [mevduat, anapara, oran, gun, brut, stopaj, net],
rows [].

## basis-360-plain
B 360, w 0.1 (istekte), decimals 2.
H1 G = 36500 × 0.1 × 73 / 360 = 266450 / 360 = 740.13888… → `740.14`; T = 74.013888… → `74.01`;
N = 740.13888… × 0.9 = 239805 / 360 = 666.125 (tam yarı) → `666.13`.
H2 d = B: G = 1000 × 0.05 × 360 / 360 = 50 → `50.00`; T = 5 → `5.00`; N = 45 → `45.00`.

## no-rows-column-withholding
Sözleşme Örnek 2'nin sütunları, `rows` boş, stopaj sütundan, decimals 0 → columns [no, tutar, faiz_orani,
vade_gun, stopaj_orani, brut, stopaj, net], rows [].

## days-range
B 365, w 0.2, decimals 2; P 365000, r 0.1.
D1 d 3660 (üst sınır): G = 36500 × 3660 / 365 = 100 × 3660 = 366000 → `366000.00`; T = 73200 → `73200.00`;
N = 292800 → `292800.00`.
D2 d 1: G = 36500 / 365 = 100 → `100.00`; T `20.00`; N `80.00`.
D3 d 0: `0.00`, `0.00`, `0.00`.
Hemen dışı: d `3661` ve `-1` → INVALID_INPUT (ayrı vektörler).

## decimals-zero
B 365, w 0.1, decimals 0 (nokta yazılmaz).
Z1 G = 1825 × 0.01 × 50 / 365 = 912.5 / 365 = 2.5 (tam yarı) → `3`; T = 0.25 → `0`; N = 2.25 → `2`
(3 − 0 = 3 olurdu; fark düzeltilmez).
Z2 G = 1000 × 0.15 × 73 / 365 = 10950 / 365 = 30 → `30`; T = 3 → `3`; N = 27 → `27`.
Z3 G = 1825 × 0.01 × 49 / 365 = 894.25 / 365 = 2.45 (yarının altı) → `2`; T = 0.245 → `0`; N = 2.205 → `2`.

## decimals-eight
B 360, w 0.5, decimals 8.
E1 G = 1 × 1 × 1 / 360 = 0.00277777|777… → 9. basamak 7 → `0.00277778`; T = N = 1/720 = 0.00138888|888… →
`0.00138889`.
E2 G = 100 × 0.07 × 1 / 360 = 7/360 = 0.01944444|444… → `0.01944444`; T = N = 7/720 = 0.00972222|222… →
`0.00972222`.
E3 G = 3 × 1 × 120 / 360 = 1 → `1.00000000`; T = N = 0.5 → `0.50000000`.

## withholding-range
B 365, w sütundan, decimals 2; her satırda P 36500, r 0.1, d 365 → G = 3650 → `3650.00`.
W1 w 1 → T = 3650 → `3650.00`; N = 0 → `0.00`.
W2 w 0 → T `0.00`; N `3650.00`. W3 w `-0` (sıfır) → T `0.00`; N `3650.00`.
W4 w 0.99999999 → T = 3649.9999635 → `3650.00`; N = 0.0000365 → `0.00`.
W5 w 0.00000001 → T = 0.0000365 → `0.00`; N = 3649.9999635 → `3650.00`.

## withholding-request-one
B 360, w `1` (istekte), decimals 2.
R1 G = 1000 × 0.12 × 30 / 360 = 3600 / 360 = 10 → `10.00`; T = 10 → `10.00`; N = 0 → `0.00`.
R2 G = 1000.5 × 0.12 × 30 / 360 = 10.005 (tam yarı) → `10.01`; T = 10.005 → `10.01`; N = 0 → `0.00`.

## non-negative-values
B 365, w 0.15, decimals 2. Her satırda G = 0 ya da çok küçük:
N1 P `0` → 0. N2 P `-0` → 0. N3 r `0` → 0. N4 r `-0` → 0. N5 P `-0.0`, r `-0`, d 0 → 0.
N6 P 0.00000001, r 0.00000001, d 365 → G = 10^-16 → `0.00`; T, N → `0.00`.
Bütün satırlarda `0.00`, `0.00`, `0.00`; girdi hücreleri aynen kalır.

## integer-digits-max
B 360, w sütundan, decimals 3.
I1 P = N (32 basamak), r 1, d 360 → G = N → `N.000`; w 0.5 → T = N / 2 = 49999999999999999999999999999999.5 →
`49999999999999999999999999999999.500`; N = aynı değer → aynı yazım.
I2 P = N.995, r 1, d 360 → G = N.995 → `N.995` (32 tam basamak, yuvarlama gerekmez); w 0 → T `0.000`;
N `N.995`.
Geçersiz: P = N, d 361 → G = N × 361 / 360 > 10^32 (33 basamak). P = N.995, decimals 2 → `half_up` ile
N + 1 = 10^32 (33 basamak). P = 10^32 (33 basamaklı anapara, r 0) desen dışı.

## fraction-digits-max
B 365, w 0.12345678 (istekte), decimals 8.
F1 P 1000.12345678, r 0.12345678, d 365 → G = P × r = 123.45678 + 0.12345678², 0.12345678² =
152415765279684 × 10^-16; G = 123.47202157|65279684 (kesin, 16 kesir basamağı) → 9. basamak 6 → `123.47202158`.
T = G × 0.12345678 = 15.24345820|39286665… (kesin değer 24 kesir basamaklı) → 9. basamak 3 → `15.24345820`.
N = G − T = 108.22856337|25993018… → 9. basamak 2 → `108.22856337`
(123.47202158 − 15.24345820 = 108.22856338 olurdu; fark düzeltilmez).
F2 P 0.00000001, r 1, d 365 → G = 0.00000001 → `0.00000001`; T = 1.2345678 × 10^-9 → `0.00000000`;
N = 8.7654322 × 10^-9 → `0.00000001`.
Geçersiz: P `1.123456789` (9 kesir basamağı).

## rate-as-fraction
B 365, w 0.15, decimals 2.
Y1 r `45` (45 katı): G = 100 × 45 × 365 / 365 = 4500 → `4500.00`; T = 675 → `675.00`; N = 3825 → `3825.00`.
Y2 r `0.45`: G = 45 → `45.00`; T = 6.75 → `6.75`; N = 38.25 → `38.25`.

## equal-decimal-forms
B 365, w sütundan, decimals 2.
Q1 `0100.00` × `00.45` × 365 / 365 = 45 → `45.00`; w `0.1500` → `6.75`, `38.25`.
Q2 `100` × `0.450`, w `000.15` → aynı: `45.00`, `6.75`, `38.25`.
Q3 P `-0.0` → `0.00`, `0.00`, `0.00`. Q4 d 0, w `-0.00` → `0.00`, `0.00`, `0.00`.
Q5 G = 100 × 0.45 × 10 / 365 = 450 / 365 = 1.23287671… → `1.23`; w `-0.00` → T `0.00`; N `1.23`.

## id-exact
B 360, w 0.1, decimals 2; P 3600, r 0.1 → G = 360 × d / 360 = d.
`V1` d 10 → `10.00`, `1.00`, `9.00`. `v1` d 20 → `20.00`, `2.00`, `18.00`. `" V1"` d 30 → `30.00`, `3.00`,
`27.00`. `"V1 "` d 40 → `40.00`, `4.00`, `36.00`. `" "` d 50 → `50.00`, `5.00`, `45.00`.

## exact-names
Sütunlar no, Gun, gun, anapara, oran, brut; `days_column` gun; yeni sütunlar `Brut`, `" "`, `NET`. B 365, w 0.15,
decimals 2. `Gun` ve `brut` denetlenmez.
A: G = 1000 × 0.1 × 73 / 365 = 20 → `20.00`; T = 3 → `3.00`; N = 17 → `17.00`.
B: G = 1000 × 0.1 × 365 / 365 = 100 → `100.00`; T = 15 → `15.00`; N = 85 → `85.00`.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, ekler: [s + e for s, e in zip(satirlar, ekler)]  # noqa: E731
YENI = ["brut", "stopaj", "net"]
_YOK = object()


def B(tablo, taban, ondalik, stopaj=_YOK, stopaj_sutun=_YOK, kimlik="id", anapara="P", oran="r", gun="d",
      brut="brut", vergi="stopaj", net="net"):
    girdi = {"table": tablo, "id_column": kimlik, "principal_column": anapara, "rate_column": oran,
             "days_column": gun, "day_basis": taban}
    if stopaj is not _YOK:
        girdi["withholding_rate"] = stopaj
    if stopaj_sutun is not _YOK:
        girdi["withholding_column"] = stopaj_sutun
    girdi.update({"gross_column": brut, "tax_column": vergi, "net_column": net, "decimals": ondalik})
    return girdi


IPRD = ["id", "P", "r", "d"]
IPRDW = ["id", "P", "r", "d", "w"]
ORNEK1_S = ["mevduat", "anapara", "oran", "gun"]
ORNEK1 = [["V1", "100000", "0.45", "32"], ["V2", "250000", "0.40", "92"], ["V3", "50000", "0.38", "0"]]
O1 = dict(kimlik="mevduat", anapara="anapara", oran="oran", gun="gun")
ORNEK2_S = ["no", "tutar", "faiz_orani", "vade_gun", "stopaj_orani"]
ORNEK2 = [["T1", "1000.5", "0.12", "30", "0.15"], ["T2", "20000", "0.42", "181", "0.10"],
          ["T3", "20000", "0.42", "181", "0"]]
O2 = dict(kimlik="no", anapara="tutar", oran="faiz_orani", gun="vade_gun", stopaj_sutun="stopaj_orani")
TEMEL = [["S1", "100000", "0.45", "32"]]
TEMELW = [["S1", "100000", "0.45", "32", "0.15"]]
H360 = [["H1", "36500", "0.1", "73"], ["H2", "1000", "0.05", "360"]]
GUN = [["D1", "365000", "0.1", "3660"], ["D2", "365000", "0.1", "1"], ["D3", "365000", "0.1", "0"]]
SIFIR_ONDALIK = [["Z1", "1825", "0.01", "50"], ["Z2", "1000", "0.15", "73"], ["Z3", "1825", "0.01", "49"]]
SEKIZ = [["E1", "1", "1", "1"], ["E2", "100", "0.07", "1"], ["E3", "3", "1", "120"]]
STOPAJ = [["W1", "36500", "0.1", "365", "1"], ["W2", "36500", "0.1", "365", "0"], ["W3", "36500", "0.1", "365", "-0"],
          ["W4", "36500", "0.1", "365", "0.99999999"], ["W5", "36500", "0.1", "365", "0.00000001"]]
BIR = [["R1", "1000", "0.12", "30"], ["R2", "1000.5", "0.12", "30"]]
NEGATIFSIZ = [["N1", "0", "0.45", "32"], ["N2", "-0", "0.45", "32"], ["N3", "100000", "0", "32"],
              ["N4", "100000", "-0", "32"], ["N5", "-0.0", "-0", "0"], ["N6", "0.00000001", "0.00000001", "365"]]
BUYUK = [["I1", N, "1", "360", "0.5"], ["I2", N + ".995", "1", "360", "0"]]
KESIR = [["F1", "1000.12345678", "0.12345678", "365"], ["F2", "0.00000001", "1", "365"]]
KAT = [["Y1", "100", "45", "365"], ["Y2", "100", "0.45", "365"]]
BICIM = [["Q1", "0100.00", "00.45", "365", "0.1500"], ["Q2", "100", "0.450", "365", "000.15"],
         ["Q3", "-0.0", "0.45", "365", "0.15"], ["Q4", "100", "0.45", "0", "-0.00"],
         ["Q5", "100", "0.45", "10", "-0.00"]]
KIMLIK = [["V1", "3600", "0.1", "10"], ["v1", "3600", "0.1", "20"], [" V1", "3600", "0.1", "30"],
          ["V1 ", "3600", "0.1", "40"], [" ", "3600", "0.1", "50"]]
ADLAR_S = ["no", "Gun", "gun", "anapara", "oran", "brut"]
ADLAR = [["A", "999", "73", "1000", "0.1", "abc"], ["B", "x", "365", "1000", "0.1", ""]]
SIFIRLAR = [["0.00", "0.00", "0.00"]]

VEKTORLER = [
    {"id": "contract-example-1", "case": "typical",
     "covers": ["basis-365", "request-withholding", "rounding-gap", "zero-days"], "oracle": "contract-example-1",
     "input": B(T(ORNEK1_S, ORNEK1), 365, 2, stopaj="0.15", **O1),
     "expected": SONUC(ORNEK1_S + YENI, EK(ORNEK1, [["3945.21", "591.78", "3353.42"],
                                                   ["25205.48", "3780.82", "21424.66"], ["0.00", "0.00", "0.00"]]))},
    {"id": "contract-example-2", "case": "typical",
     "covers": ["basis-360", "column-withholding", "half-up-tie", "rounding-gap", "withholding-range"],
     "oracle": "contract-example-2", "input": B(T(ORNEK2_S, ORNEK2), 360, 2, **O2),
     "expected": SONUC(ORNEK2_S + YENI, EK(ORNEK2, [["10.01", "1.50", "8.50"], ["4223.33", "422.33", "3801.00"],
                                                   ["4223.33", "0.00", "4223.33"]]))},
    {"id": "basis-360-plain", "case": "typical", "covers": ["basis-360", "half-up-tie", "request-withholding"],
     "oracle": "basis-360-plain", "input": B(T(IPRD, H360), 360, 2, stopaj="0.1"),
     "expected": SONUC(IPRD + YENI, EK(H360, [["740.14", "74.01", "666.13"], ["50.00", "5.00", "45.00"]]))},
    # sınırlar
    {"id": "contract-example-3", "case": "boundary", "covers": ["basis-365", "no-rows"],
     "oracle": "contract-example-3", "input": B(T(ORNEK1_S, []), 365, 2, stopaj="0.15", **O1),
     "expected": SONUC(ORNEK1_S + YENI, [])},
    {"id": "no-rows-column-withholding", "case": "boundary", "covers": ["column-withholding", "no-rows"],
     "oracle": "no-rows-column-withholding", "input": B(T(ORNEK2_S, []), 360, 0, **O2),
     "expected": SONUC(ORNEK2_S + YENI, [])},
    {"id": "no-rows-bad-decimals", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": B(T(ORNEK1_S, []), 365, 9, stopaj="0.15", **O1)},
    {"id": "no-rows-missing-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(ORNEK1_S, []), 365, 2, stopaj_sutun="stopaj_orani", **O1)},
    {"id": "days-range", "case": "boundary", "covers": ["days-range", "zero-days"], "oracle": "days-range",
     "input": B(T(IPRD, GUN), 365, 2, stopaj="0.2"),
     "expected": SONUC(IPRD + YENI, EK(GUN, [["366000.00", "73200.00", "292800.00"], ["100.00", "20.00", "80.00"],
                                            ["0.00", "0.00", "0.00"]]))},
    {"id": "days-over", "case": "invalid", "covers": ["days-range"], "oracle": "sozlesme",
     "input": B(T(IPRD, [["S1", "100000", "0.45", "3661"]]), 365, 2, stopaj="0.15")},
    {"id": "days-negative", "case": "invalid", "covers": ["days-range"], "oracle": "sozlesme",
     "input": B(T(IPRD, [["S1", "100000", "0.45", "32"], ["S2", "100000", "0.45", "-1"]]), 365, 2, stopaj="0.15")},
    {"id": "days-decimal-form", "case": "invalid", "covers": ["days-range"], "oracle": "sozlesme",
     "input": B(T(IPRD, [["S1", "100000", "0.45", "32.0"]]), 365, 2, stopaj="0.15")},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie", "rounding-gap"],
     "oracle": "decimals-zero", "input": B(T(IPRD, SIFIR_ONDALIK), 365, 0, stopaj="0.1"),
     "expected": SONUC(IPRD + YENI, EK(SIFIR_ONDALIK, [["3", "0", "2"], ["30", "3", "27"], ["2", "0", "2"]]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["basis-360", "decimals-range"],
     "oracle": "decimals-eight", "input": B(T(IPRD, SEKIZ), 360, 8, stopaj="0.5"),
     "expected": SONUC(IPRD + YENI, EK(SEKIZ, [["0.00277778", "0.00138889", "0.00138889"],
                                              ["0.01944444", "0.00972222", "0.00972222"],
                                              ["1.00000000", "0.50000000", "0.50000000"]]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(IPRD, TEMEL), 365, 9, stopaj="0.15")},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(IPRD, TEMEL), 365, -1, stopaj="0.15")},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(IPRD, TEMEL), 365, "2", stopaj="0.15")},
    {"id": "withholding-range", "case": "boundary", "covers": ["column-withholding", "withholding-range"],
     "oracle": "withholding-range", "input": B(T(IPRDW, STOPAJ), 365, 2, stopaj_sutun="w"),
     "expected": SONUC(IPRDW + YENI, EK(STOPAJ, [["3650.00", "3650.00", "0.00"], ["3650.00", "0.00", "3650.00"],
                                                ["3650.00", "0.00", "3650.00"], ["3650.00", "3650.00", "0.00"],
                                                ["3650.00", "0.00", "3650.00"]]))},
    {"id": "withholding-request-one", "case": "boundary", "covers": ["request-withholding", "withholding-range"],
     "oracle": "withholding-request-one", "input": B(T(IPRD, BIR), 360, 2, stopaj="1"),
     "expected": SONUC(IPRD + YENI, EK(BIR, [["10.00", "10.00", "0.00"], ["10.01", "10.01", "0.00"]]))},
    {"id": "withholding-over", "case": "invalid", "covers": ["withholding-range"], "oracle": "sozlesme",
     "input": B(T(IPRD, TEMEL), 365, 2, stopaj="1.00000001")},
    {"id": "withholding-negative", "case": "invalid", "covers": ["withholding-range"], "oracle": "sozlesme",
     "input": B(T(IPRD, TEMEL), 365, 2, stopaj="-0.00000001")},
    {"id": "withholding-cell-over", "case": "invalid", "covers": ["withholding-range"], "oracle": "sozlesme",
     "input": B(T(ORNEK2_S, [ORNEK2[0], ["T2", "20000", "0.42", "181", "1.5"]]), 360, 2, **O2)},
    {"id": "non-negative-values", "case": "boundary", "covers": ["non-negative-values"],
     "oracle": "non-negative-values", "input": B(T(IPRD, NEGATIFSIZ), 365, 2, stopaj="0.15"),
     "expected": SONUC(IPRD + YENI, EK(NEGATIFSIZ, SIFIRLAR * 6))},
    {"id": "principal-negative", "case": "invalid", "covers": ["non-negative-values"], "oracle": "sozlesme",
     "input": B(T(IPRD, [["S1", "-0.00000001", "0.45", "32"]]), 365, 2, stopaj="0.15")},
    {"id": "rate-negative", "case": "invalid", "covers": ["non-negative-values"], "oracle": "sozlesme",
     "input": B(T(IPRD, [["S1", "100000", "-0.01", "32"]]), 365, 2, stopaj="0.15")},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["column-withholding", "integer-digits-max"],
     "oracle": "integer-digits-max", "input": B(T(IPRDW, BUYUK), 360, 3, stopaj_sutun="w"),
     "expected": SONUC(IPRDW + YENI, EK(BUYUK, [[N + ".000", YARIM, YARIM], [N + ".995", "0.000", N + ".995"]]))},
    {"id": "integer-digits-over-product", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(IPRDW, [["I1", N, "1", "361", "0.5"]]), 360, 3, stopaj_sutun="w")},
    {"id": "integer-digits-over-rounding", "case": "invalid", "covers": ["half-up-tie", "integer-digits-max"],
     "oracle": "sozlesme", "input": B(T(IPRDW, [["I2", N + ".995", "1", "360", "0"]]), 360, 2, stopaj_sutun="w")},
    {"id": "principal-33-digits", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(IPRD, [["S1", "1" + "0" * 32, "0", "32"]]), 365, 2, stopaj="0.15")},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max", "rounding-gap"],
     "oracle": "fraction-digits-max", "input": B(T(IPRD, KESIR), 365, 8, stopaj="0.12345678"),
     "expected": SONUC(IPRD + YENI, EK(KESIR, [["123.47202158", "15.24345820", "108.22856337"],
                                              ["0.00000001", "0.00000000", "0.00000001"]]))},
    {"id": "principal-nine-fraction", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(T(IPRD, [["S1", "1.123456789", "0.45", "32"]]), 365, 2, stopaj="0.15")},
    # uçlar
    {"id": "rate-as-fraction", "case": "edge", "covers": ["rate-as-fraction"], "oracle": "rate-as-fraction",
     "input": B(T(IPRD, KAT), 365, 2, stopaj="0.15"),
     "expected": SONUC(IPRD + YENI, EK(KAT, [["4500.00", "675.00", "3825.00"], ["45.00", "6.75", "38.25"]]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms", "zero-days"],
     "oracle": "equal-decimal-forms", "input": B(T(IPRDW, BICIM), 365, 2, stopaj_sutun="w"),
     "expected": SONUC(IPRDW + YENI, EK(BICIM, [["45.00", "6.75", "38.25"], ["45.00", "6.75", "38.25"],
                                               ["0.00", "0.00", "0.00"], ["0.00", "0.00", "0.00"],
                                               ["1.23", "0.00", "1.23"]]))},
    {"id": "id-exact", "case": "edge", "covers": ["id-exact"], "oracle": "id-exact",
     "input": B(T(IPRD, KIMLIK), 360, 2, stopaj="0.1"),
     "expected": SONUC(IPRD + YENI, EK(KIMLIK, [["10.00", "1.00", "9.00"], ["20.00", "2.00", "18.00"],
                                               ["30.00", "3.00", "27.00"], ["40.00", "4.00", "36.00"],
                                               ["50.00", "5.00", "45.00"]]))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names"], "oracle": "exact-names",
     "input": B(T(ADLAR_S, ADLAR), 365, 2, stopaj="0.15", kimlik="no", anapara="anapara", oran="oran", gun="gun",
                brut="Brut", vergi=" ", net="NET"),
     "expected": SONUC(ADLAR_S + ["Brut", " ", "NET"], EK(ADLAR, [["20.00", "3.00", "17.00"],
                                                                 ["100.00", "15.00", "85.00"]]))},
    # önkoşullar ve şema
    {"id": "withholding-both", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(IPRDW, TEMELW), 365, 2, stopaj="0.15", stopaj_sutun="w")},
    {"id": "withholding-neither", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(IPRD, TEMEL), 365, 2)},
    {"id": "withholding-null", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(IPRD, TEMEL), 365, 2, stopaj=None)},
    {"id": "duplicate-ids", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(ORNEK1_S, [ORNEK1[0], ["V1", "250000", "0.40", "92"]]), 365, 2, stopaj="0.15", **O1)},
    {"id": "net-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(IPRD + ["net"], [["S1", "100000", "0.45", "32", "x"]]), 365, 2, stopaj="0.15")},
    {"id": "day-basis-366", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(IPRD, TEMEL), 366, 2, stopaj="0.15")},
]
