from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "marketplace-fee-net"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Apply a percentage commission and a fixed service fee to each sale amount of the shared table and "
            "append the half-up rounded commission and the seller net payout as two new columns.")
GOVDE = (
    "Ortak tablonun her satırında tutar A'ya yüzde komisyon oranı r'yi ve sabit hizmet bedeli F'yi uygular; "
    "yuvarlanmış komisyonu `commission_column`, net hakedişi `net_column` adıyla bu sırayla tablonun sonuna ekler. "
    "Diğer sütunlar, hücreler ve satır sırası değişmez.\n\n"
    "Girdi: `table`, `amount_column`, `rate_column`, `fee_column`, `commission_column`, `net_column`, `decimals` "
    "(0–8 JSON tam sayı); yedi alan zorunludur, başka alan yoktur.\n\n"
    "Hesap (kesin kesir, kayan nokta yok): c = A × r / 100; C = c'nin `decimals` basamağına `half_up` "
    "yuvarlanmışı; n = A − C − F (yuvarlanmış komisyonla); N = n'nin `decimals` basamağına `half_up` "
    "yuvarlanmışı. `half_up` tam yarıda sıfırdan uzağa (`0.025` → `0.03`, `-0.5` → `-1`). C ve N tam `decimals` "
    "kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); `-0` yazılmaz. Net eksi olabilir.\n\n"
    "Önkoşullar: hücreler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır; "
    "baştaki sıfır geçerli); A ≥ 0, 0 ≤ r ≤ 100 (r yüzdedir: `12` = %12), F ≥ 0; boş ya da yalnız boşluklu hücre "
    "geçersizdir. Ad eşleşmesi birebirdir (harf duyarlı, kırpma yok). Üç girdi sütunu tabloda vardır ve farklıdır; "
    "iki yeni sütun tabloda yoktur ve farklıdır. C ya da N'nin tam kısmı 32 basamağı aşarsa girdi geçersizdir. Adı "
    "geçmeyen sütunlar denetlenmez. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız "
    "tablo: iki sütun adı eklenir; ad kuralları ve `decimals` yine denetlenir.\n\n"
    "Kapsam dışı: KDV, stopaj, kargo, iade, kademeli komisyon, en az/en çok komisyon, kur çevirisi.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "amount_column", "rate_column", "fee_column", "commission_column", "net_column",
                 "decimals"],
    "description": "Tablo, tutar/oran/bedel sütun adları, yeni komisyon ve net sütun adları, kesir basamağı.",
    "properties": {
        "table": TABLO, "amount_column": SUTUN_ADI, "rate_column": SUTUN_ADI, "fee_column": SUTUN_ADI,
        "commission_column": SUTUN_ADI, "net_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["excess-precision", "standard-invoice"]
SINIRLAR = ["amount-min", "decimals-range", "fee-min", "fraction-digits-max", "integer-digits-max", "no-rows",
            "rate-range"]
UCLAR = ["decimal-forms", "duplicate-rows", "exact-names", "half-up-tie", "negative-net", "negative-zero",
         "not-a-tie", "rounded-commission-net", "untouched-columns"]
KAPSAM = {
    "standard-invoice": "Tutar ve bedel en çok `decimals` kesir basamağı taşır; yazılan değerlerle A − C − F = N.",
    "excess-precision": "Tutar ya da bedel `decimals`'tan fazla kesir basamağı taşır; net ikinci kez yuvarlanır.",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; 9 ve -1 INVALID_INPUT (satırsız tabloda da).",
    "rate-range": "Oran `0`, `-0`, `0.00000001`, `99.99999999`, `100`, `100.00000000` geçerli; `100.00000001` ve "
                  "`-0.00000001` INVALID_INPUT.",
    "amount-min": "Tutar `0`, `-0`, `0.00000001` geçerli; `-0.00000001` INVALID_INPUT.",
    "fee-min": "Bedel `0`, `-0`, `-0.0`, `0.00000001` geçerli; `-0.00000001` INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı C ve N (artı ve eksi) geçerli; yuvarlamayla 10^32 ya da -10^32 olan "
                          "N ve 10^32 olan C INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı tutar, oran ve bedel kesin hesaplanır; 9 kesir basamağı "
                           "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: iki sütun adı eklenir; geçersiz `decimals` ya da tabloda var olan komisyon adı "
               "yine INVALID_INPUT.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: komisyon 0.025 → 0.03, 0.045 → 0.05, 0.325 → 0.33; net 0.125 → "
                   "0.13, -0.125 → -0.13, 7.05 → 7.1.",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan komisyon (0.024999999, 0.025000001) en yakına yuvarlanır.",
    "rounded-commission-net": "Net yuvarlanmış komisyondan hesaplanır: 0.35 × %10 → C 0.04, N 0.31 (kesin c'den "
                              "0.32 olurdu).",
    "negative-net": "Bedel ve komisyon tutardan büyükse net eksi işaretle yazılır (`-7.44`, `-2.50`).",
    "negative-zero": "Sıfıra yuvarlanan eksi net `0.00` yazılır; -0.005 tam yarıda `-0.01`; `-0` hücreler sıfırdır.",
    "decimal-forms": "`007`, `012.50`, `8.000`, `00`, `-0.0` sayısal değeriyle hesaplanır, hücreler aynen kalır.",
    "untouched-columns": "Adı geçmeyen sütunlardaki boş, boşluklu ya da sayı olmayan hücreler denetlenmez ve "
                         "aynen taşınır; girdi sütun sırası korunur.",
    "duplicate-rows": "Aynı sipariş kimliği ve aynı satır tekrarı hata değildir; her satır ayrı hesaplanır.",
    "exact-names": "Ad eşleşmesi harf duyarlı ve kırpmasız: `Tutar` ≠ `tutar`, `oran ` ≠ `oran`; yalnız boşluk "
                   "olan ad (`\" \"`) geçerli bir sütundur.",
}
ORNEK_GECERLI = "marketplace-orders"
ORNEK_GECERSIZ = "rate-over-hundred"
OGRETI = ("Komisyon önce kesin hesaplanır ve faturadaki gibi para basamağına yarımda yukarı yuvarlanır; net, bu "
          "yuvarlanmış komisyon ve sabit bedel tutardan düşülerek bulunur. Böylece yazılan tutar, komisyon, bedel "
          "ve net birbirini tam tutar. Oran yüzdedir (`12` = %12); boş oran ya da bedel sıfır sayılmaz.")
KAYNAK = ("Yüzde tanımı (tutarın yüzde r'si = tutar × r / 100) ve satıcı hakedişi (net = tutar − komisyon − "
          "sabit bedel) genel ticari aritmetik; yuvarlama IEEE 754-2008 roundTiesToAway tanımının ondalık basamağa "
          "uygulanışı. Hiçbir pazar yerinin oran tablosu ya da yazılımı kullanılmadı. Beklenen değerler beceri "
          "koşusundan önce elle hesaplandı; ayrıca yalnız aritmetik denetimi için `fractions.Fraction` ile kesin "
          "çarpım ve yarım karşılaştırması yapıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satırda: c = A × r / 100 (kesin); C = c'nin `decimals` basamağına yuvarlanmışı (kesilen kısım
yarıya eşit ya da büyükse sıfırdan uzağa); n = A − C − F (kesin, yuvarlanmış C ile); N = n'nin aynı kuralla
yuvarlanmışı. C ve N tam `decimals` kesir basamağıyla yazılır; sıfıra yuvarlanan değer işaretsiz yazılır.
Bütün vektörlerde yeni sütunlar girdi sütunlarından sonra, önce komisyon sonra net olarak eklenir.

Notlar:
- `decimals` için JSON `2.0` sözleşmeye göre geçersizdir; ancak vectors.json JCS ile yazıldığından `2.0` değeri
  `2` olarak kaydedilir ve girdi geçerli hâle gelir. Bu yüzden bu durum için vektör yazılmadı.
- Sözleşmenin sessiz kaldığı noktalar için vektör yazılmadı (ör. sütun adlarında Unicode normalleştirmesi).

## contract-example-1
Sözleşme örnek 1, `decimals` 2:
S1 100 × 12 / 100 = 12 → 12.00; 100 − 12.00 − 4.99 = 83.01.
S2 19.99 × 15 / 100 = 2.9985 → 3.00; 19.99 − 3.00 − 0 = 16.99.
S3 10.50 × 17.5 / 100 = 1.8375 → 1.84; 10.50 − 1.84 − 2.50 = 6.16.
S4 0.25 × 10 / 100 = 0.025 tam yarı → 0.03; 0.25 − 0.03 = 0.22.
S5 5 × 20 / 100 = 1 → 1.00; 5 − 1 − 6 = −2 → -2.00.
S6 0 → 0.00; 0.00.

## contract-example-2
Sözleşme örnek 2, `decimals` 0:
1: 1000.40 × 8 / 100 = 80.032 → 80; 1000.40 − 80 − 1.30 = 919.10 → 919.
2: 0 → 0; 99.5 tam yarı → 100.
3: 0; 1 − 0 − 1.5 = −0.5 tam yarı → -1.
4: 0; −0.4 → 0 (işaretsiz).
5: 2.5 × 10 / 100 = 0.25 → 0; 2.5 → 3.

## marketplace-orders
`decimals` 2, beş sütun (siparis, urun, tutar, oran, bedel):
A-1 249.90 × 18 / 100 = 44.982 → 44.98 (3. basamak 2); 249.90 − 44.98 − 7.49 = 197.43.
A-2 59.99 × 21.5 / 100 = 12.89785 → 12.90 (kesilen 0.00785 ≥ 0.005); 59.99 − 12.90 − 3.99 = 43.10.
A-3 1200 × 9.75 / 100 = 117 → 117.00; 1200 − 117 − 0 = 1083.00.
A-4 35.40 × 100 / 100 = 35.40; 35.40 − 35.40 − 0 = 0.00. urun hücresi boş, denetlenmez.

## excess-precision
`decimals` 1:
10.25 × 10 / 100 = 1.025 → 1.0 (kesilen 0.025 < 0.05); 10.25 − 1.0 − 0.05 = 9.20 → 9.2.
3.333 × 50 / 100 = 1.6665 → 1.7; 3.333 − 1.7 − 0.111 = 1.522 → 1.5.
0.95 × 0 = 0 → 0.0; 0.95 − 0 − 0.04 = 0.91 → 0.9.
7.05 × 0 = 0 → 0.0; 7.05 tam yarı → 7.1.

## decimals-range
`decimals` 0 (nokta yazılmaz):
150 × 12.5 / 100 = 18.75 → 19; 150 − 19 − 2 = 129.
99 × 1 / 100 = 0.99 → 1; 99 − 1 = 98.
10 × 5 / 100 = 0.5 tam yarı → 1; 10 − 1 = 9.
0.49 × 100 / 100 = 0.49 → 0; 0.49 − 0 − 0 = 0.49 → 0.
`decimals` 8:
1 × 33.33333333 / 100 = 0.3333333333 → 0.33333333; 1 − 0.33333333 = 0.66666667.
0.00000003 × 50 / 100 = 0.000000015 tam yarı → 0.00000002; 0.00000003 − 0.00000002 = 0.00000001.
12.5 × 7 / 100 = 0.875 → 0.87500000; 12.5 − 0.875 − 0.12345678 = 11.50154322.
`decimals` 9 ve -1 aralık dışı → INVALID_INPUT.

## rate-range
`decimals` 2, tutar 80:
oran 100 → 80.00, net 0.00; oran 100.00000000 (= 100), bedel 1 → 80.00, -1.00;
oran 99.99999999 → c = 79.999999992 → 80.00, net 0.00; oran 0 → 0.00, 80.00; oran -0 → 0.00, 80.00;
oran 0.00000001 → c = 0.000000008 → 0.00, 80.00.
Oran 100.00000001 > 100 ve -0.00000001 < 0 → INVALID_INPUT.

## amount-fee-min
`decimals` 2:
0 × 15 → 0.00; net 0.00. -0 × 15 → 0.00; 0 − 0 − 2 = -2.00.
0.00000001 × 100 / 100 = 0.00000001 → 0.00; net 0.00000001 → 0.00.
5 × 10 / 100 = 0.5 → 0.50; bedel -0 → 4.50. Bedel 0.00000001 → 5 − 0.50 − 0.00000001 = 4.49999999 → 4.50.
Tutar -0.00000001 ve bedel -0.00000001 → INVALID_INPUT.

## integer-digits-max
M = 32 dokuz. `decimals` 0:
M, 0, 0 → C 0, N M. M, 100, 0 → C M, N 0. 0, 0, M → C 0, N -M.
M.4, 0, 0 → N = M.4 → M (0.4 < 0.5).
M.49999999, 100, 0 → c = M.49999999 → C M; n = 0.49999999 → 0.
0, 0, M.4 → n = -M.4 → -M.
INVALID_INPUT: M.5, 0, 0 → N = 10^32 (33 basamak). 0, 0, M.9 → N = -10^32.
M.5, 100, 0 → C = 10^32.

## fraction-digits-max
`decimals` 2: 0.12345678 × 10.12345678 / 100 = 0.0124980937… → 0.01;
0.12345678 − 0.01 − 0.00000001 = 0.11345677 → 0.11.
Tutar 0.123456789 (9 kesir basamağı) → INVALID_INPUT.

## no-rows
Sözleşme örnek 3: columns [tutar, oran, bedel] → [tutar, oran, bedel, komisyon, net], rows [].
Satırsızken `decimals` 9 ya da `commission_column` tabloda var → INVALID_INPUT.

## half-up-tie
`decimals` 2:
0.50 × 5 / 100 = 0.025 → 0.03; 0.50 − 0.03 = 0.47.
4.50 × 1 / 100 = 0.045 → 0.05 (çifte yuvarlama 0.04 olurdu); 4.50 − 0.05 = 4.45.
1.30 × 25 / 100 = 0.325 → 0.33 (çifte 0.32 olurdu); 1.30 − 0.33 = 0.97.
0, 0, 0.125 → n = -0.125 → -0.13. 0.125, 0, 0 → n = 0.125 → 0.13.

## not-a-tie
`decimals` 2:
0.24999999 × 10 / 100 = 0.024999999 → 0.02; 0.24999999 − 0.02 = 0.22999999 → 0.23.
0.25000001 × 10 / 100 = 0.025000001 → 0.03; 0.25000001 − 0.03 = 0.22000001 → 0.22.

## rounded-commission-net
`decimals` 2:
0.35 × 10 / 100 = 0.035 → 0.04; 0.35 − 0.04 = 0.31 (kesin c ile 0.315 → 0.32 olurdu).
1.45 × 10 / 100 = 0.145 → 0.15; 1.45 − 0.15 − 0.10 = 1.20 (kesin c ile 1.205 → 1.21 olurdu).
0.25 × 10 / 100 = 0.025 → 0.03; 0.22.

## negative-net
`decimals` 2:
3.00 × 15 / 100 = 0.45; 3.00 − 0.45 − 9.99 = -7.44.
0 × 50 = 0 → 0.00; 0 − 0 − 2.5 = -2.50.
5 × 20 / 100 = 1 → 1.00; 5 − 1 − 6 = -2.00.

## negative-zero
`decimals` 2:
0, 0, 0.004 → n = -0.004 → 0.00 (işaretsiz). 0.01, 0, 0.014 → n = -0.004 → 0.00.
0.01, 0, 0.015 → n = -0.005 tam yarı → -0.01. -0, -0, -0 → 0.00, 0.00; hücreler aynen kalır.

## decimal-forms
`decimals` 2:
007 × 010 / 100 = 0.7 → 0.70; 7 − 0.70 − 0.50 = 5.80.
012.50 × 8.000 / 100 = 1 → 1.00; 12.5 − 1 − 0 = 11.50.
3.10000000 × 0.5 / 100 = 0.0155 → 0.02; 3.1 − 0.02 − 0 (-0.0) = 3.08.

## untouched-columns
`decimals` 2, sütunlar siparis, not, tutar, oran, bedel, kod (tutar ortada; sıra korunur):
S1 20 × 10 / 100 = 2 → 2.00; 20 − 2 − 1 = 17.00 (iki kez, aynı satır).
S2 8.80 × 12.5 / 100 = 1.1 → 1.10; 8.80 − 1.10 = 7.70.
not ve kod hücreleri (boş, boşluk, `abc`, `1e3`) denetlenmez, aynen kalır.

## exact-names
Sütunlar Tutar, tutar, `oran `, oran, ` ` (tek boşluk). amount `tutar`, rate `oran`, fee ` `.
Satır 1: 40 × 25 / 100 = 10 → 10.00; 40 − 10 − 1 = 29.00 (`Tutar` hücresi `abc`, `oran ` hücresi `x` denetlenmez).
Satır 2: 0.10 × 50 / 100 = 0.05 → 0.05; 0.10 − 0.05 − 0 = 0.05.
amount_column `tutar ` (sonda boşluk) tabloda yok → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
B = lambda tablo, ondalik, tutar="tutar", oran="oran", bedel="bedel", kom="komisyon", net="net": {  # noqa: E731
    "table": tablo, "amount_column": tutar, "rate_column": oran, "fee_column": bedel,
    "commission_column": kom, "net_column": net, "decimals": ondalik}
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
U = ["tutar", "oran", "bedel"]
UKN = U + ["komisyon", "net"]
M = "9" * 32
ORNEK1_SUT = ["siparis", "tutar", "oran", "bedel", "not"]
ORNEK1 = [["S1", "100", "12", "4.99", ""], ["S2", "19.99", "15", "0", "x"], ["S3", "10.50", "17.5", "2.50", ""],
          ["S4", "0.25", "10", "0", ""], ["S5", "5", "20", "6", ""], ["S6", "0", "0", "0", ""]]
ORNEK2 = [["1", "1000.40", "8", "1.30"], ["2", "99.5", "0", "0"], ["3", "1", "0", "1.5"], ["4", "0", "0", "0.4"],
          ["5", "2.5", "10", "0"]]
SIPARIS_SUT = ["siparis", "urun", "tutar", "oran", "bedel"]
SIPARIS = [["A-1", "kalem", "249.90", "18", "7.49"], ["A-2", "defter", "59.99", "21.5", "3.99"],
           ["A-3", "canta", "1200", "9.75", "0"], ["A-4", "", "35.40", "100", "0"]]
FAZLA = [["10.25", "10", "0.05"], ["3.333", "50", "0.111"], ["0.95", "0", "0.04"], ["7.05", "0", "0"]]
SIFIR_D = [["150", "12.5", "2"], ["99", "1", "0"], ["10", "5", "0"], ["0.49", "100", "0"]]
SEKIZ_D = [["1", "33.33333333", "0"], ["0.00000003", "50", "0"], ["12.5", "7", "0.12345678"]]
ORAN = [["80", "100", "0"], ["80", "100.00000000", "1"], ["80", "99.99999999", "0"], ["80", "0", "0"],
        ["80", "-0", "0"], ["80", "0.00000001", "0"]]
ALT = [["0", "15", "0"], ["-0", "15", "2"], ["0.00000001", "100", "0"], ["5", "10", "-0"],
       ["5", "10", "0.00000001"]]
BUYUK = [[M, "0", "0"], [M, "100", "0"], ["0", "0", M], [M + ".4", "0", "0"], [M + ".49999999", "100", "0"],
         ["0", "0", M + ".4"]]
YARI = [["0.50", "5", "0"], ["4.50", "1", "0"], ["1.30", "25", "0"], ["0", "0", "0.125"], ["0.125", "0", "0"]]
YAKIN = [["0.24999999", "10", "0"], ["0.25000001", "10", "0"]]
YUVK = [["0.35", "10", "0"], ["1.45", "10", "0.10"], ["0.25", "10", "0"]]
EKSI = [["3.00", "15", "9.99"], ["0", "50", "2.5"], ["5", "20", "6"]]
EKSI_SIFIR = [["0", "0", "0.004"], ["0.01", "0", "0.014"], ["0.01", "0", "0.015"], ["-0", "-0", "-0"]]
BICIM = [["007", "010", "0.50"], ["012.50", "8.000", "00"], ["3.10000000", "0.5", "-0.0"]]
DOKUNMA_SUT = ["siparis", "not", "tutar", "oran", "bedel", "kod"]
DOKUNMA = [["S1", "", "20", "10", "1", "abc"], ["S1", "", "20", "10", "1", "abc"], ["S2", " ", "8.80", "12.5", "0", "1e3"]]
AD_SUT = ["Tutar", "tutar", "oran ", "oran", " "]
AD_SATIR = [["abc", "40", "x", "25", "1"], ["", "0.10", "", "50", "0"]]
TEK = lambda a, r, f: T(U, [["1", "1", "0"], [a, r, f]])  # noqa: E731

VEKTORLER = [
    # bölümler
    {"id": "contract-example-1", "case": "typical", "covers": ["half-up-tie", "negative-net", "standard-invoice"],
     "oracle": "contract-example-1", "input": B(T(ORNEK1_SUT, ORNEK1), 2),
     "expected": SONUC(ORNEK1_SUT + ["komisyon", "net"],
                       EK(ORNEK1, [("12.00", "83.01"), ("3.00", "16.99"), ("1.84", "6.16"), ("0.03", "0.22"),
                                   ("1.00", "-2.00"), ("0.00", "0.00")]))},
    {"id": "contract-example-2", "case": "typical", "covers": ["excess-precision", "negative-zero"],
     "oracle": "contract-example-2", "input": B(T(["id", "A", "r", "F"], ORNEK2), 0, "A", "r", "F", "C", "N"),
     "expected": SONUC(["id", "A", "r", "F", "C", "N"],
                       EK(ORNEK2, [("80", "919"), ("0", "100"), ("0", "-1"), ("0", "0"), ("0", "3")]))},
    {"id": "marketplace-orders", "case": "typical", "covers": ["standard-invoice"], "oracle": "marketplace-orders",
     "input": B(T(SIPARIS_SUT, SIPARIS), 2),
     "expected": SONUC(SIPARIS_SUT + ["komisyon", "net"],
                       EK(SIPARIS, [("44.98", "197.43"), ("12.90", "43.10"), ("117.00", "1083.00"),
                                    ("35.40", "0.00")]))},
    {"id": "excess-precision", "case": "typical", "covers": ["excess-precision", "half-up-tie"],
     "oracle": "excess-precision", "input": B(T(U, FAZLA), 1),
     "expected": SONUC(UKN, EK(FAZLA, [("1.0", "9.2"), ("1.7", "1.5"), ("0.0", "0.9"), ("0.0", "7.1")]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": B(T(U, SIFIR_D), 0),
     "expected": SONUC(UKN, EK(SIFIR_D, [("19", "129"), ("1", "98"), ("1", "9"), ("0", "0")]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "fraction-digits-max"],
     "oracle": "decimals-range", "input": B(T(U, SEKIZ_D), 8),
     "expected": SONUC(UKN, EK(SEKIZ_D, [("0.33333333", "0.66666667"), ("0.00000002", "0.00000001"),
                                         ("0.87500000", "11.50154322")]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(U, [["1", "1", "0"]]), 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": B(T(U, [["1", "1", "0"]]), -1)},
    {"id": "rate-limits", "case": "boundary", "covers": ["rate-range"], "oracle": "rate-range",
     "input": B(T(U, ORAN), 2),
     "expected": SONUC(UKN, EK(ORAN, [("80.00", "0.00"), ("80.00", "-1.00"), ("80.00", "0.00"), ("0.00", "80.00"),
                                      ("0.00", "80.00"), ("0.00", "80.00")]))},
    {"id": "rate-over-hundred", "case": "invalid", "covers": ["rate-range"], "oracle": "sozlesme",
     "input": B(TEK("80", "100.00000001", "0"), 2)},
    {"id": "rate-negative", "case": "invalid", "covers": ["rate-range"], "oracle": "sozlesme",
     "input": B(TEK("80", "-0.00000001", "0"), 2)},
    {"id": "amount-fee-min", "case": "boundary", "covers": ["amount-min", "fee-min"], "oracle": "amount-fee-min",
     "input": B(T(U, ALT), 2),
     "expected": SONUC(UKN, EK(ALT, [("0.00", "0.00"), ("0.00", "-2.00"), ("0.00", "0.00"), ("0.50", "4.50"),
                                     ("0.50", "4.50")]))},
    {"id": "amount-negative", "case": "invalid", "covers": ["amount-min"], "oracle": "sozlesme",
     "input": B(TEK("-0.00000001", "10", "0"), 2)},
    {"id": "fee-negative", "case": "invalid", "covers": ["fee-min"], "oracle": "sozlesme",
     "input": B(TEK("5", "10", "-0.00000001"), 2)},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": B(T(U, BUYUK), 0),
     "expected": SONUC(UKN, EK(BUYUK, [("0", M), (M, "0"), ("0", "-" + M), ("0", M), (M, "0"), ("0", "-" + M)]))},
    {"id": "net-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(TEK(M + ".5", "0", "0"), 0)},
    {"id": "net-digits-over-negative", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(TEK("0", "0", M + ".9"), 0)},
    {"id": "commission-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(TEK(M + ".5", "100", "0"), 0)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max",
     "input": B(T(U, [["0.12345678", "10.12345678", "0.00000001"]]), 2),
     "expected": SONUC(UKN, [["0.12345678", "10.12345678", "0.00000001", "0.01", "0.11"]])},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(TEK("0.123456789", "10", "0"), 2)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(U, []), 2), "expected": SONUC(UKN, [])},
    {"id": "no-rows-decimals-nine", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": B(T(U, []), 9)},
    {"id": "no-rows-commission-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(U + ["komisyon"], []), 2)},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": B(T(U, YARI), 2),
     "expected": SONUC(UKN, EK(YARI, [("0.03", "0.47"), ("0.05", "4.45"), ("0.33", "0.97"), ("0.00", "-0.13"),
                                      ("0.00", "0.13")]))},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": B(T(U, YAKIN), 2), "expected": SONUC(UKN, EK(YAKIN, [("0.02", "0.23"), ("0.03", "0.22")]))},
    {"id": "rounded-commission-net", "case": "edge", "covers": ["half-up-tie", "rounded-commission-net"],
     "oracle": "rounded-commission-net", "input": B(T(U, YUVK), 2),
     "expected": SONUC(UKN, EK(YUVK, [("0.04", "0.31"), ("0.15", "1.20"), ("0.03", "0.22")]))},
    {"id": "negative-net", "case": "edge", "covers": ["negative-net"], "oracle": "negative-net",
     "input": B(T(U, EKSI), 2),
     "expected": SONUC(UKN, EK(EKSI, [("0.45", "-7.44"), ("0.00", "-2.50"), ("1.00", "-2.00")]))},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": B(T(U, EKSI_SIFIR), 2),
     "expected": SONUC(UKN, EK(EKSI_SIFIR, [("0.00", "0.00"), ("0.00", "0.00"), ("0.00", "-0.01"),
                                            ("0.00", "0.00")]))},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": B(T(U, BICIM), 2),
     "expected": SONUC(UKN, EK(BICIM, [("0.70", "5.80"), ("1.00", "11.50"), ("0.02", "3.08")]))},
    {"id": "untouched-columns", "case": "edge", "covers": ["duplicate-rows", "untouched-columns"],
     "oracle": "untouched-columns", "input": B(T(DOKUNMA_SUT, DOKUNMA), 2),
     "expected": SONUC(DOKUNMA_SUT + ["komisyon", "net"],
                       EK(DOKUNMA, [("2.00", "17.00"), ("2.00", "17.00"), ("1.10", "7.70")]))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names"], "oracle": "exact-names",
     "input": B(T(AD_SUT, AD_SATIR), 2, "tutar", "oran", " ", "Komisyon", "Net"),
     "expected": SONUC(AD_SUT + ["Komisyon", "Net"], EK(AD_SATIR, [("10.00", "29.00"), ("0.05", "0.05")]))},
    {"id": "name-trailing-space", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": B(T(AD_SUT, AD_SATIR), 2, "tutar ", "oran", " ", "Komisyon", "Net")},
    # önkoşullar ve şema
    {"id": "fee-same-as-amount", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(U, [["1", "1", "0"]]), 2, bedel="tutar")},
    {"id": "commission-same-as-net", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(U, [["1", "1", "0"]]), 2, kom="net")},
    {"id": "empty-rate-cell", "case": "invalid", "oracle": "sozlesme", "input": B(TEK("10", "", "0"), 2)},
    {"id": "blank-fee-cell", "case": "invalid", "oracle": "sozlesme", "input": B(TEK("10", "5", "  "), 2)},
    {"id": "comma-rate-cell", "case": "invalid", "oracle": "sozlesme", "input": B(TEK("10", "12,5", "0"), 2)},
    {"id": "non-string-cell", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["not"] + U, [["a", "1", "1", "0"], [5, "1", "1", "0"]]), 2)},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in B(T(U, []), 2).items() if k != "fee_column"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**B(T(U, []), 2), "vat_rate": "20"}},
]
