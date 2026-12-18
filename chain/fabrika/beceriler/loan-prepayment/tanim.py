from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "loan-prepayment"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the full early payoff of each loan row: prepayment fee from a rate on the remaining principal "
            "and the payoff amount, appended as two new columns of the shared table. Use it for payoff quotes.")
GOVDE = (
    "Her satırda (bir kredi) kalan anapara, işlemiş faiz ve erken ödeme komisyonu oranından tam erken kapamada "
    "ödenecek komisyonu ve kapama tutarını hesaplar ve `fee_column` ile `total_column` adlı iki yeni sütunu "
    "tablonun sonuna ekler. Diğer sütunlar ve satır sırası değişmez.\n\n"
    "Girdi: `table`, `id_column`, `balance_column`, `accrued_column`, `fee_rate` (ondalık metin) ya da "
    "`fee_rate_column` (tam olarak biri; ikisi birden ya da hiçbiri geçersiz), `fee_column`, `total_column`, "
    "`decimals` (0–8 JSON tam sayısı); diğer bütün alanlar zorunludur, başka alan yoktur.\n\n"
    "- Yalnız tam (bütün kalan anaparanın) erken kapaması hesaplanır. İşlemiş faiz girdidir; beceri faiz "
    "hesaplamaz.\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır ve ≥ 0 kuralını "
    "sağlar). Boş hücre ve boşluk içeren hücre geçersizdir. Kalan anapara ve işlemiş faiz ≥ 0.\n"
    "- Komisyon oranı kesirdir (`0.02` = %2), ondalık metin ve 0 ≤ oran ≤ 1. `fee_rate` istekte JSON metnidir "
    "ve satır olmasa da doğrulanır; `fee_rate_column` verilmişse her hücre aynı kurala uyar, satırlar farklı "
    "oran kullanabilir.\n"
    "- Komisyon (kesin) = oran × kalan anapara. Kapama tutarı (kesin) = kalan anapara + işlemiş faiz + kesin "
    "komisyon; yuvarlanmış komisyon toplamda kullanılmaz.\n"
    "- Komisyon ve kapama tutarı ayrı ayrı `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa: "
    "`4.125` → `4.13`) yuvarlanır ve tam `decimals` basamakla yazılır (`decimals` 0 ise nokta yok). Yazılan "
    "toplam, yazılan bileşenlerin toplamından son basamakta farklı olabilir. Sonuçlar ≥ 0; `-0` yazılmaz.\n\n"
    "Önkoşullar: ortak tablo; her satır başlık genişliğinde, bütün hücreler JSON metni. Adlar birebir dizgidir "
    "(kırpma yok, harf duyarlı; `\" \"` geçerli bir addır). Girdi sütunları (`id_column`, `balance_column`, "
    "`accrued_column` ve verilmişse `fee_rate_column`) tabloda vardır ve birbirinden farklıdır; iki yeni sütun "
    "tabloda yoktur ve birbirinden farklıdır. Kimlik hücresi `\"\"` olamaz; kimlikler birebir dizgi olarak "
    "birbirinden farklıdır. Adı geçmeyen sütunlar denetlenmez ve olduğu gibi kopyalanır. Yazılacak değer 32 tam "
    "basamağı aşarsa girdi geçersizdir. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. "
    "Satırsız tablo: yalnız iki sütun adı eklenir (`fee_rate_column` verilmişse yine tabloda bulunmalıdır).\n\n"
    "Kapsam dışı: kısmi erken ödeme, yasal komisyon tavanları, vadeye, faiz türüne ya da kalan süreye göre oran "
    "seçimi, ödeme planının yeniden hesabı, vergi, sigorta ve başka masraflar. Beceri kredi, yatırım, faiz "
    "mevzuatı ya da hukuki görüş vermez; oranın bir sözleşmeye ya da mevzuata uygunluğunu denetlemez.")
_ONDALIK = {"type": "string", "pattern": ONDALIK}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "id_column", "balance_column", "accrued_column", "fee_column", "total_column",
                 "decimals"],
    "oneOf": [{"required": ["fee_rate"]}, {"required": ["fee_rate_column"]}],
    "description": "Tablo, kimlik, kalan anapara ve işlemiş faiz sütunları, komisyon oranı (istekte ya da "
                   "sütunda), iki yeni sütun adı ve kesir basamağı.",
    "properties": {
        "table": TABLO, "id_column": SUTUN_ADI, "balance_column": SUTUN_ADI, "accrued_column": SUTUN_ADI,
        "fee_rate": _ONDALIK, "fee_rate_column": SUTUN_ADI,
        "fee_column": SUTUN_ADI, "total_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["column-fee-rate", "request-fee-rate"]
SINIRLAR = ["decimals-range", "fee-rate-range", "fraction-digits-max", "integer-digits-max", "no-rows",
            "non-negative-values"]
UCLAR = ["equal-decimal-forms", "exact-names", "half-up-tie", "negative-zero", "separate-rounding",
         "unchecked-columns"]
KAPSAM = {
    "request-fee-rate": "İstekte tek `fee_rate`, bütün satırlara aynı oran (sözleşme Örnek 1 ve üç kredilik tablo).",
    "column-fee-rate": "Satır başına `fee_rate_column`, satırlar farklı oran kullanır (sözleşme Örnek 2).",
    "fee-rate-range": "Oran `0`, `-0`, `0.00000001`, `0.99999999`, `1` ve `1.00000000` geçerli; `1.00000001`, "
                      "`1.5`, `-0.00000001` (istekte ya da hücrede) INVALID_INPUT.",
    "non-negative-values": "Kalan anapara ve işlemiş faiz `0` ve `-0` geçerli; `-0.00000001` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı kapama tutarı geçerli; toplamla ya da `half_up` yuvarlamayla 33 "
                          "basamak INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı anapara, faiz ve oran kesin çarpılır; 9 kesir basamaklı oran "
                           "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: iki yeni sütun adı, `rows` boş; geçersiz `fee_rate` ya da tabloda olmayan "
               "`fee_rate_column` satırsız tabloda da INVALID_INPUT.",
    "separate-rounding": "Kapama tutarı kesin komisyonla toplanır: yazılan toplam, yazılan bileşenlerin "
                         "toplamından iki yönde de farklı olabilir.",
    "half-up-tie": "Komisyon ve kapama tam yarıda sıfırdan uzağa: 0.125 → 0.13, 0.375 → 0.38; yarıya 0.00000001 "
                   "uzaklık en yakına.",
    "negative-zero": "`-0` anapara, faiz ve oran sıfırdır; sonuç `0.00` yazılır, `-0.00` değil.",
    "equal-decimal-forms": "`007`, `02.50`, `00.10`, `0100`, `1.00000000` sayısal değeriyle hesaplanır; hücreler "
                           "aynen kalır.",
    "exact-names": "Sütun adları harf duyarlı birebir eşleşir (`kalan` ile `Kalan`, `id` ile `ID` ayrı); yeni "
                   "sütun adı `\" \"` geçerli; `K1` ile `k1` farklı kimliklerdir.",
    "unchecked-columns": "Adı geçmeyen sütunlardaki ondalık olmayan ya da boş metinler denetlenmez ve aynen "
                         "kopyalanır.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "fee-rate-both"
OGRETI = ("Erken kapama tutarı kalan anapara, kapama gününe dek işlemiş faiz ve komisyonun toplamıdır; komisyon "
          "kalan anapara üzerinden bir oranla bulunur. Komisyon ve toplam kesin kesirle hesaplanır ve ayrı ayrı "
          "yalnız sonda `half_up` ile yuvarlanır; toplamda yuvarlanmış değil kesin komisyon kullanılır. Tek bir "
          "kural dışı hücre bütün girdiyi geçersiz kılar.")
KAYNAK = ("Erken kapama tanımı: genel kredi matematiği (kapama tutarı = kalan anapara + işlemiş faiz + erken "
          "ödeme komisyonu; komisyon kalan anapara × oran). \"Payoff amount\" ve \"prepayment penalty\" "
          "kavramları ABD Tüketici Finansal Koruma Bürosu'nun (CFPB) kamu malı tüketici açıklamalarında aynı "
          "biçimde anlatılır; tanım kendi sözlerimizle yazıldı. Beklenen sonuçlar beceri koşusundan önce elle "
          "hesaplandı; yalnız aritmetik denetimi için ayrı bir `fractions.Fraction` hesabıyla karşılaştırıldı "
          "(beceri kodu değil). Sözleşmenin iki elle hesaplanmış örneği aynen vektördür. Ortak `fabrika/tablo.py` "
          "gömülü.")

N = "9" * 32
U31 = "3" + "0" * 31
D31 = "9" + "0" * 31
B31 = "5" + "0" * 31

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satırda komisyon f = oran × kalan anapara (kesin), kapama T = kalan + faiz + f (kesin);
ikisi ayrı ayrı `decimals` basamağına `half_up` yuvarlanır ve tam o kadar kesir basamağıyla yazılır
(`decimals` 0 ise nokta yok). Yeni sütunlar en sona, önce `fee_column` sonra `total_column`.

Varsayımlar ve notlar:
- Sonuç `{"table": {...}}` biçimindedir (sözleşmenin Çıkış bölümü).
- `decimals` için JSON `2.0` değeri sözleşmeye göre geçersizdir; ama vectors.json JCS ile yazıldığından `2.0`
  `2` olarak yazılır ve girdi geçerli hâle gelir. Bu yüzden bu durum için vektör yazılmadı; yalnız burada not
  edildi.
- `-0.0` gibi eksi işaretli sıfır yazımları da sayısal değeri 0 olduğundan ≥ 0 sayıldı (yalnız `-0` ve `-0`
  oran vektörlerde kullanıldı).
- `N` = 32 dokuz (99999999999999999999999999999999); `3·10^31`, `9·10^31`, `5·10^31` 32 basamaklıdır.

## contract-example-1
Sözleşme Örnek 1 aynen. Oran 0.0125; decimals 2.
P1 f = 0.0125 × 333.33 = 4.166625 → `4.17`; T = 333.33 + 1.105 + 4.166625 = 338.601625 → `338.60`
(yuvarlanmış komisyonla 338.605 → 338.61 olurdu). P2 f = 1000 → `1000.00`; T = 80000 + 1500.75 + 1000 =
82500.75 → `82500.75`.

## contract-example-2
Sözleşme Örnek 2 aynen. Oran sütunu; decimals 2.
R1 0 × 50000 = 0 → `0.00`; 50812.4 → `50812.40`. R2 1 × 1200 → `1200.00`; 2400 → `2400.00`.
R3 0.02 × 0 → `0.00`; 15.5 → `15.50`.

## request-fee-rate
Oran 0.02; decimals 2; `sube` sütunu (`Merkez`, boş, `%5`) denetlenmez.
L1 f = 0.02 × 125000 = 2500 → `2500.00`; T = 125000 + 2310.55 + 2500 = 129810.55 → `129810.55`.
L2 f = 0.02 × 48750.40 = 975.008 → `975.01`; T = 48750.40 + 0 + 975.008 = 49725.408 → `49725.41`.
L3 f = 0.02 × 9999.99 = 199.9998 → `200.00`; T = 9999.99 + 12.345 + 199.9998 = 10212.3348 → `10212.33`.

## column-fee-rate
Oran sütunu; decimals 2; `not` sütunu (`abc`, boş, `-`) denetlenmez.
K1 0.01 × 200000 = 2000 → `2000.00`; T = 200000 + 1234.56 + 2000 = 203234.56 → `203234.56`.
K2 0.035 × 15000.5 = 525.0175 → `525.02`; T = 15000.5 + 87.3 + 525.0175 = 15612.8175 → `15612.82`.
K3 0.025 × 777.77 = 19.44425 → `19.44`; T = 777.77 + 3.33 + 19.44425 = 800.54425 → `800.54`.

## fee-rate-near-edges
Oran sütunu; decimals 8.
A 0.00000001 × 1000 = 0.00001 → `0.00001000`; T = 1000.00001 → `1000.00001000`.
B 0.99999999 × 100 = 99.999999 → `99.99999900`; T = 100 + 0.5 + 99.999999 = 200.499999 → `200.49999900`.
C 1.00000000 × 3 = 3 → `3.00000000`; T = 6 → `6.00000000`.
D `-0` × 50 = 0 → `0.00000000`; T = 52 → `52.00000000`.

## zero-values
Oran 0.05; decimals 2.
Z1 0, 0 → `0.00`, `0.00`. Z2 `-0`, 7.5 → `0.00`, `7.50`. Z3 20, `-0` → 1 → `1.00`, 21 → `21.00`.
Z4 0.00000001, 0.00000001 → f = 0.0000000005 → `0.00`; T = 0.0000000205 → `0.00`.

## decimals-zero
Oran 0.015; decimals 0.
D1 f = 15 → `15`; T = 1000 + 0.4 + 15 = 1015.4 → `1015`.
D2 f = 1.5 → tam yarı → `2`; T = 100 + 0 + 1.5 = 101.5 → tam yarı → `102`.
D3 f = 0.015 × 33.33 = 0.49995 → `0`; T = 33.33 + 0.49 + 0.49995 = 34.31995 → `34`.

## decimals-eight
Oran 0.00012345; decimals 8.
E1 f = 12345.6789 × 0.00012345 = 152407406.0205 × 10⁻⁸ = 1.524074060205 → `1.52407406`;
T = 12345.6789 + 0.00000001 + 1.524074060205 = 12347.202974070205 → `12347.20297407`.
E2 f = 0.00012345 → `0.00012345`; T = 1.00012345 → `1.00012345`.

## integer-digits-max
Oran sütunu; decimals 0.
M1 N, 0, oran 0 → `0`, `N`. M2 3·10^31, 3·10^31, oran 1 → f = 3·10^31; T = 9·10^31 (32 basamak) geçerli.
M3 N, 0.4, oran 0 → `0`; T = N.4 → 0.4 < 0.5 → `N`.
Geçersiz: oran 1, kalan 5·10^31, faiz 0 → f = 5·10^31 (32 basamak) ama T = 10^32 (33 basamak).
Oran 0, kalan N, faiz 0.5, decimals 0 → T = N.5 → `half_up` → N + 1 = 10^32 (33 basamak).

## fraction-digits-max
Oran 0.5; decimals 8.
F1 f = 0.12345678 / 2 = 0.06172839 → `0.06172839`; T = 0.12345678 + 0.00000001 + 0.06172839 = 0.18518518
→ `0.18518518`.
F2 f = 1.00000001 / 2 = 0.500000005 → 9. basamakta tam yarı → `0.50000001`; T = 1.500000015 → `1.50000002`.
Geçersiz: istekte oran `0.000000001` (9 kesir basamağı).

## no-rows-column
columns [id, kalan, faiz, oran], rows [] → columns [id, kalan, faiz, oran, komisyon, kapama], rows [].
Geçersiz: satırsız tabloda `fee_rate` `1.5`; satırsız tabloda tabloda olmayan `fee_rate_column` `oran`.

## separate-rounding
Oran sütunu; decimals 2.
S1 f = 0.0004 × 10 = 0.004 → `0.00`; T = 10 + 0.001 + 0.004 = 10.005 → tam yarı → `10.01`
(yazılan bileşenler 10 + 0.001 + 0.00 = 10.001 → 10.00 olurdu).
S2 f = 0.0024 × 2.49 = 0.005976 → `0.01`; T = 2.49 + 0.008 + 0.005976 = 2.503976 → `2.50`
(yazılan bileşenler 2.49 + 0.008 + 0.01 = 2.508 → 2.51 olurdu).

## half-up-tie
Oran 0.5; decimals 2.
H1 f = 0.125 → `0.13`; T = 0.375 → `0.38`. H2 f = 2.125 → `2.13`; T = 4.25 + 0.0025 + 2.125 = 6.3775 → `6.38`.
H3 f = 0.005 → `0.01`; T = 0.015 → `0.02`. H4 f = 0.12499999 → `0.12`; T = 0.37499997 → `0.37`.
H5 f = 0.12500001 → `0.13`; T = 0.37500003 → `0.38`.

## negative-zero
Oran sütunu; decimals 2.
N1 `-0`, `-0`, `-0` → `0.00`, `0.00`. N2 `-0`, 5, 0.5 → `0.00`, `5.00`. N3 10, `-0`, `-0` → `0.00`, `10.00`.

## equal-decimal-forms
Oran sütunu; decimals 2.
Q1 `007`, `02.50`, `00.10` → f = 0.7 → `0.70`; T = 7 + 2.5 + 0.7 = 10.2 → `10.20`.
Q2 `1000.00000000`, `0`, `1.00000000` → `1000.00`, `2000.00`.
Q3 `0100`, `0.0`, `0.020` → f = 2 → `2.00`; T = 102 → `102.00`.

## exact-names
Sütunlar Kalan, kalan, ID, id, faiz; `balance_column` kalan, `id_column` id; yeni sütunlar `" "` ve `Kapama`.
Oran 0.1; decimals 2. `Kalan` ve `ID` (`abc`, boş, `zz`) denetlenmez; `K1` ile `k1` farklı kimliklerdir.
K1 f = 20 → `20.00`; T = 200 + 3 + 20 = 223 → `223.00`. k1 f = 5.05 → `5.05`; T = 50.5 + 0.25 + 5.05 = 55.8 →
`55.80`.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731


def B(tablo, ondalik, oran=None, oran_sutun=None, kimlik="id", kalan="kalan", faiz="faiz", komisyon="komisyon",
      kapama="kapama"):
    girdi = {"table": tablo, "id_column": kimlik, "balance_column": kalan, "accrued_column": faiz}
    if oran is not None:
        girdi["fee_rate"] = oran
    if oran_sutun is not None:
        girdi["fee_rate_column"] = oran_sutun
    girdi.update({"fee_column": komisyon, "total_column": kapama, "decimals": ondalik})
    return girdi


SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, ekler: [s + e for s, e in zip(satirlar, ekler)]  # noqa: E731
IKF = ["id", "kalan", "faiz"]
IKFO = ["id", "kalan", "faiz", "oran"]
IKFKK = IKF + ["komisyon", "kapama"]
IKFOKK = IKFO + ["komisyon", "kapama"]

ORNEK1 = [["P1", "333.33", "1.105"], ["P2", "80000", "1500.75"]]
ORNEK2 = [["R1", "50000", "812.4", "0"], ["R2", "1200", "0", "1"], ["R3", "0", "15.5", "0.02"]]
ISTEK = [["L1", "Merkez", "125000", "2310.55"], ["L2", "", "48750.40", "0"], ["L3", "%5", "9999.99", "12.345"]]
SUTUN = [["K1", "200000", "1234.56", "0.01", "abc"], ["K2", "15000.5", "87.3", "0.035", ""],
         ["K3", "777.77", "3.33", "0.025", "-"]]
KENAR = [["A", "1000", "0", "0.00000001"], ["B", "100", "0.5", "0.99999999"], ["C", "3", "0", "1.00000000"],
         ["D", "50", "2", "-0"]]
SIFIR = [["Z1", "0", "0"], ["Z2", "-0", "7.5"], ["Z3", "20", "-0"], ["Z4", "0.00000001", "0.00000001"]]
ONDALIK0 = [["D1", "1000", "0.4"], ["D2", "100", "0"], ["D3", "33.33", "0.49"]]
ONDALIK8 = [["E1", "12345.6789", "0.00000001"], ["E2", "1", "0"]]
BUYUK = [["M1", N, "0", "0"], ["M2", U31, U31, "1"], ["M3", N, "0.4", "0"]]
KESIR = [["F1", "0.12345678", "0.00000001"], ["F2", "1.00000001", "0"]]
AYRI = [["S1", "10", "0.001", "0.0004"], ["S2", "2.49", "0.008", "0.0024"]]
YARI = [["H1", "0.25", "0"], ["H2", "4.25", "0.0025"], ["H3", "0.01", "0"], ["H4", "0.24999998", "0"],
        ["H5", "0.25000002", "0"]]
EKSI = [["N1", "-0", "-0", "-0"], ["N2", "-0", "5", "0.5"], ["N3", "10", "-0", "-0"]]
BICIM = [["Q1", "007", "02.50", "00.10"], ["Q2", "1000.00000000", "0", "1.00000000"], ["Q3", "0100", "0.0", "0.020"]]
ADLAR = [["abc", "200", "", "K1", "3"], ["", "50.5", "zz", "k1", "0.25"]]
BIR = [["P1", "100", "1"]]

VEKTORLER = [
    {"id": "contract-example-1", "case": "typical", "covers": ["request-fee-rate", "separate-rounding"],
     "oracle": "contract-example-1",
     "input": B(T(["kredi", "kalan", "faiz"], ORNEK1), 2, oran="0.0125", kimlik="kredi"),
     "expected": SONUC(["kredi", "kalan", "faiz", "komisyon", "kapama"],
                       EK(ORNEK1, [["4.17", "338.60"], ["1000.00", "82500.75"]]))},
    {"id": "contract-example-2", "case": "typical", "covers": ["column-fee-rate", "fee-rate-range"],
     "oracle": "contract-example-2",
     "input": B(T(IKFO, ORNEK2), 2, oran_sutun="oran", kapama="toplam"),
     "expected": SONUC(IKFO + ["komisyon", "toplam"],
                       EK(ORNEK2, [["0.00", "50812.40"], ["1200.00", "2400.00"], ["0.00", "15.50"]]))},
    {"id": "request-fee-rate", "case": "typical", "covers": ["request-fee-rate", "unchecked-columns"],
     "oracle": "request-fee-rate",
     "input": B(T(["id", "sube", "kalan", "faiz"], ISTEK), 2, oran="0.02"),
     "expected": SONUC(["id", "sube", "kalan", "faiz", "komisyon", "kapama"],
                       EK(ISTEK, [["2500.00", "129810.55"], ["975.01", "49725.41"], ["200.00", "10212.33"]]))},
    {"id": "column-fee-rate", "case": "typical", "covers": ["column-fee-rate", "unchecked-columns"],
     "oracle": "column-fee-rate",
     "input": B(T(IKFO + ["not"], SUTUN), 2, oran_sutun="oran"),
     "expected": SONUC(IKFO + ["not", "komisyon", "kapama"],
                       EK(SUTUN, [["2000.00", "203234.56"], ["525.02", "15612.82"], ["19.44", "800.54"]]))},
    # sınırlar
    {"id": "fee-rate-near-edges", "case": "boundary", "covers": ["decimals-range", "fee-rate-range"],
     "oracle": "fee-rate-near-edges", "input": B(T(IKFO, KENAR), 8, oran_sutun="oran"),
     "expected": SONUC(IKFOKK, EK(KENAR, [["0.00001000", "1000.00001000"], ["99.99999900", "200.49999900"],
                                          ["3.00000000", "6.00000000"], ["0.00000000", "52.00000000"]]))},
    {"id": "fee-rate-over", "case": "invalid", "covers": ["fee-rate-range"], "oracle": "sozlesme",
     "input": B(T(IKF, BIR), 2, oran="1.00000001")},
    {"id": "fee-rate-negative", "case": "invalid", "covers": ["fee-rate-range"], "oracle": "sozlesme",
     "input": B(T(IKF, BIR), 2, oran="-0.00000001")},
    {"id": "fee-rate-cell-over", "case": "invalid", "covers": ["fee-rate-range"], "oracle": "sozlesme",
     "input": B(T(IKFO, [["P1", "100", "1", "0.5"], ["P2", "100", "1", "1.00000001"]]), 2, oran_sutun="oran")},
    {"id": "zero-values", "case": "boundary", "covers": ["negative-zero", "non-negative-values"],
     "oracle": "zero-values", "input": B(T(IKF, SIFIR), 2, oran="0.05"),
     "expected": SONUC(IKFKK, EK(SIFIR, [["0.00", "0.00"], ["0.00", "7.50"], ["1.00", "21.00"],
                                         ["0.00", "0.00"]]))},
    {"id": "balance-negative", "case": "invalid", "covers": ["non-negative-values"], "oracle": "sozlesme",
     "input": B(T(IKF, [["P1", "100", "1"], ["P2", "-0.00000001", "1"]]), 2, oran="0.01")},
    {"id": "accrued-negative", "case": "invalid", "covers": ["non-negative-values"], "oracle": "sozlesme",
     "input": B(T(IKF, [["P1", "100", "-0.00000001"]]), 2, oran="0.01")},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-zero", "input": B(T(IKF, ONDALIK0), 0, oran="0.015"),
     "expected": SONUC(IKFKK, EK(ONDALIK0, [["15", "1015"], ["2", "102"], ["0", "34"]]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "fraction-digits-max"],
     "oracle": "decimals-eight", "input": B(T(IKF, ONDALIK8), 8, oran="0.00012345"),
     "expected": SONUC(IKFKK, EK(ONDALIK8, [["1.52407406", "12347.20297407"], ["0.00012345", "1.00012345"]]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(IKF, BIR), 9, oran="0.01")},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(IKF, BIR), -1, oran="0.01")},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": B(T(IKFO, BUYUK), 0, oran_sutun="oran"),
     "expected": SONUC(IKFOKK, EK(BUYUK, [["0", N], [U31, D31], ["0", N]]))},
    {"id": "integer-digits-over-total", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(IKF, [["P1", B31, "0"]]), 0, oran="1")},
    {"id": "integer-digits-over-rounding", "case": "invalid", "covers": ["half-up-tie", "integer-digits-max"],
     "oracle": "sozlesme", "input": B(T(IKF, [["P1", N, "0.5"]]), 0, oran="0")},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max", "half-up-tie"],
     "oracle": "fraction-digits-max", "input": B(T(IKF, KESIR), 8, oran="0.5"),
     "expected": SONUC(IKFKK, EK(KESIR, [["0.06172839", "0.18518518"], ["0.50000001", "1.50000002"]]))},
    {"id": "fraction-digits-over-rate", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(T(IKF, BIR), 2, oran="0.000000001")},
    {"id": "no-rows-column", "case": "boundary", "covers": ["column-fee-rate", "no-rows"], "oracle": "no-rows-column",
     "input": B(T(IKFO, []), 2, oran_sutun="oran"), "expected": SONUC(IKFOKK, [])},
    {"id": "no-rows-bad-rate", "case": "invalid", "covers": ["fee-rate-range", "no-rows"], "oracle": "sozlesme",
     "input": B(T(IKF, []), 2, oran="1.5")},
    {"id": "no-rows-unknown-rate-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(IKF, []), 2, oran_sutun="oran")},
    # uçlar
    {"id": "separate-rounding", "case": "edge", "covers": ["half-up-tie", "separate-rounding"],
     "oracle": "separate-rounding", "input": B(T(IKFO, AYRI), 2, oran_sutun="oran"),
     "expected": SONUC(IKFOKK, EK(AYRI, [["0.00", "10.01"], ["0.01", "2.50"]]))},
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": B(T(IKF, YARI), 2, oran="0.5"),
     "expected": SONUC(IKFKK, EK(YARI, [["0.13", "0.38"], ["2.13", "6.38"], ["0.01", "0.02"], ["0.12", "0.37"],
                                        ["0.13", "0.38"]]))},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": B(T(IKFO, EKSI), 2, oran_sutun="oran"),
     "expected": SONUC(IKFOKK, EK(EKSI, [["0.00", "0.00"], ["0.00", "5.00"], ["0.00", "10.00"]]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": B(T(IKFO, BICIM), 2, oran_sutun="oran"),
     "expected": SONUC(IKFOKK, EK(BICIM, [["0.70", "10.20"], ["1000.00", "2000.00"], ["2.00", "102.00"]]))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names", "unchecked-columns"], "oracle": "exact-names",
     "input": B(T(["Kalan", "kalan", "ID", "id", "faiz"], ADLAR), 2, oran="0.1", komisyon=" ", kapama="Kapama"),
     "expected": SONUC(["Kalan", "kalan", "ID", "id", "faiz", " ", "Kapama"],
                       EK(ADLAR, [["20.00", "223.00"], ["5.05", "55.80"]]))},
    # önkoşullar ve şema
    {"id": "fee-rate-both", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(IKFO, [["P1", "100", "1", "0.01"]]), 2, oran="0.01", oran_sutun="oran")},
    {"id": "fee-rate-neither", "case": "invalid", "oracle": "sozlesme", "input": B(T(IKF, BIR), 2)},
    {"id": "fee-rate-json-number", "case": "invalid", "oracle": "sozlesme", "input": B(T(IKF, BIR), 2, oran=0.02)},
    {"id": "accrued-empty", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(IKF, [["P1", "100", "1"], ["P2", "100", ""]]), 2, oran="0.01")},
    {"id": "balance-cell-space", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(IKF, [["P1", " 100", "1"]]), 2, oran="0.01")},
    {"id": "total-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(IKF + ["kapama"], [["P1", "100", "1", "x"]]), 2, oran="0.01")},
    {"id": "new-columns-same", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(IKF, BIR), 2, oran="0.01", kapama="komisyon")},
    {"id": "input-columns-same", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(IKF, BIR), 2, oran="0.01", faiz="kalan")},
    {"id": "duplicate-id", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(IKF, [["P1", "100", "1"], ["P1", "200", "2"]]), 2, oran="0.01")},
    {"id": "id-cell-empty", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(IKF, [["P1", "100", "1"], ["", "200", "2"]]), 2, oran="0.01")},
    {"id": "non-string-cell", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(IKF + ["not"], [["P1", "100", "1", 5]]), 2, oran="0.01")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(IKF, BIR), 2, oran="0.01"), "partial": "0"}},
]
