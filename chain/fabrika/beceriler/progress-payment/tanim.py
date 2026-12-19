from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "progress-payment"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the cumulative work amount (cumulative quantity times unit price) and this period's progress "
            "payment (cumulative amount minus previously paid amount) per bill item, exactly, as two new columns.")
GOVDE = (
    "Her satırda (bir iş kalemi/poz) kümülatif gerçekleşen miktar q ile birim fiyat P'yi çarparak kümülatif iş "
    "tutarını (`cumulative_amount`), bundan önceki hakedişlerde ödenmiş kümülatif tutar A'yı düşerek bu dönem "
    "hakediş tutarını (`period_amount`) hesaplar ve bu iki sütunu sırasıyla tablonun sonuna ekler. Diğer sütunlar "
    "ve satır sırası değişmez. Kaynak: birim fiyat hakediş kuralı (FAR 52.232-5 dönemsel ödeme ilkesi; Yapım "
    "İşleri Genel Şartnamesi hakediş hükümleri: kümülatif iş tutarından önceki hakediş tutarı düşülür).\n\n"
    "Girdi: `table`, `contract_quantity_column` (Q), `unit_price_column` (P), `cumulative_quantity_column` (q), "
    "`previous_amount_column` (A) ve `decimals` (0–8 JSON tam sayısı); hepsi zorunlu, başka alan yok. Dört sütun "
    "adı birebir dizgi eşitliğiyle birbirinden farklıdır, boş olamaz ve tabloda bulunmalıdır (harf duyarlı, "
    "kırpma yok; `\" \"` geçerli bir addır).\n\n"
    "- Birim yoktur; para ve miktar birimi girdidekidir. Vergi, stopaj, teminat, avans mahsubu, fiyat farkı "
    "yapılmaz.\n"
    "- Aralıklar (satır başına): Q > 0, P > 0, q ≥ 0, A ≥ 0. q ≤ Q olmalıdır (sayısal değerce, eşitlik geçerli). "
    "A kümülatif tutardan büyük olabilir; dönem tutarı o zaman negatiftir. A × 10^`decimals` tam sayı olmalıdır.\n"
    "- Hesap kesin ondalık/kesirle: `cumulative_amount` = q × P, `decimals` basamağa `half_up` (tam yarıda "
    "sıfırdan uzağa) ile bir kez yuvarlanır; `period_amount` = yuvarlanmış `cumulative_amount` − A (ek yuvarlama "
    "yok). İki değer her zaman tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); `-0` "
    "yazılmaz.\n"
    "- Yazılacak bir değerin tam kısmı 32 basamağı aşarsa girdi geçersizdir. `cumulative_amount` ya da "
    "`period_amount` tabloda zaten varsa girdi geçersizdir. Satırlar bağımsızdır; yinelenen satır ayrı hesaplanır.\n"
    "- Adı geçen dört sütunun hücreleri ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` "
    "sıfırdır); boş, boşluklu, virgüllü, `+` işaretli, `.5`, `5.`, `1e3` geçersizdir. Diğer sütunlar denetlenmez, "
    "olduğu gibi kopyalanır.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; başlıklar boş olmayan, benzersiz metinlerdir; hücreler JSON "
    "metnidir. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: iki sütun adı "
    "eklenir, `rows` boştur; sütun, `decimals` ve çıkış adı kuralları yine denetlenir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "contract_quantity_column", "unit_price_column", "cumulative_quantity_column",
                 "previous_amount_column", "decimals"],
    "description": "Hakediş tablosu, sözleşme miktarı, birim fiyat, kümülatif miktar ve önceki hakediş tutarı "
                   "sütunlarının adları ve kesir basamağı.",
    "properties": {
        "table": TABLO, "contract_quantity_column": SUTUN_ADI, "unit_price_column": SUTUN_ADI,
        "cumulative_quantity_column": SUTUN_ADI, "previous_amount_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["first-payment", "interim-payment"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "no-rows", "positive-values",
            "previous-amount-precision", "previous-amount-range", "quantity-limit"]
UCLAR = ["duplicate-rows", "equal-decimal-forms", "exact-name-match", "half-up-tie", "negative-period",
         "not-a-tie", "zero-result"]
KAPSAM = {
    "first-payment": "İlk hakediş: bütün kalemlerde A = 0, dönem tutarı kümülatif tutara eşit.",
    "interim-payment": "Ara hakediş: A > 0, dönem tutarı = yuvarlanmış kümülatif tutar − A.",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; 9, -1 ve `\"2\"` INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı P, q, Q ve A hücreleri kesin hesaplanır; 9 kesir basamağı "
                           "INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı kümülatif ve dönem tutarı (negatif dahil) geçerli; çarpımla ya da "
                          "yuvarlamayla 10^32 (33 basamak) INVALID_INPUT.",
    "no-rows": "Satırsız tablo: iki çıkış adı eklenir; çıkış adı tabloda varsa ya da sütun yoksa INVALID_INPUT.",
    "positive-values": "Q ve P için en küçük `0.00000001` geçerli; `0` ve `-0` INVALID_INPUT.",
    "previous-amount-precision": "A × 10^decimals tam sayı: `1710.000`, `9.99000000` (decimals 2) ve `20.0` "
                                 "(decimals 0) geçerli; `1710.005` (decimals 2) ve `20.5` (decimals 0) "
                                 "INVALID_INPUT.",
    "previous-amount-range": "A `0`, `-0`, `0.00` geçerli; `-0.01` INVALID_INPUT.",
    "quantity-limit": "q = Q (`120` = `120.00` = `0120`) ve q = 0 (`0`, `-0`) geçerli; q = Q + 0.00000001 ve "
                      "q = -0.00000001 INVALID_INPUT.",
    "half-up-tie": "Kümülatif tutar tam yarıda sıfırdan uzağa: 6.125 → 6.13, 0.005 → 0.01, 37.5 → 38, "
                   "0.833333325 → 0.83333333.",
    "not-a-tie": "Yarıya yakın ama yarı olmayan çarpımlar (6.12499999, 6.12500001, 0.33333333, 0.66666666) "
                 "en yakına.",
    "negative-period": "A kümülatif tutardan büyük: dönem tutarı eksi işaretle yazılır (`-400.00`, `-0.01`).",
    "zero-result": "q = 0 ya da A = kümülatif tutar: `0.00` ve decimals 0'da `0` yazılır, `-0` yazılmaz.",
    "equal-decimal-forms": "`0120`, `085.50`, `045.50`, `30.000`, `37500.00000000` sayısal değeriyle hesaplanır; "
                           "hücreler olduğu gibi kalır.",
    "duplicate-rows": "Aynı pozlu ve aynı değerli satırlar ayrı ayrı hesaplanır; birleştirme yok.",
    "exact-name-match": "`Q` ile `q` farklı sütun; `\" \"` geçerli sütun adı; adı geçmeyen `p` ve `P` "
                        "sütunlarındaki `abc` ve boş hücre denetlenmez.",
}
ORNEK_GECERLI = "example-interim"
ORNEK_GECERSIZ = "quantity-exceeds-contract"
OGRETI = ("Bu dönem hakedişi, kümülatif iş tutarından önceki hakedişlerde ödenen kümülatif tutarın düşülmesidir. "
          "Kümülatif tutar q × P kesin hesaplanıp bir kez `half_up` ile yuvarlanır; önceki tutar zaten aynı "
          "basamakta olduğundan fark yeniden yuvarlanmaz ve A + dönem tutarı = kümülatif tutar her satırda tam "
          "sağlanır. Gerçekleşen miktar sözleşme miktarını aşamaz; önceki ödeme fazlaysa dönem tutarı negatif olur.")
KAYNAK = ("Hakediş kuralı tanım düzeyinde: ABD Federal Acquisition Regulation 52.232-5 (Payments under "
          "Fixed-Price Construction Contracts) dönemsel ödeme ilkesi ve Yapım İşleri Genel Şartnamesi hakediş "
          "hükümleri (kümülatif iş tutarı − önceki hakediş tutarı); tablo ya da kod kopyalanmadı. Beklenen "
          "sonuçlar beceri koşusundan önce elle çarpma ve çıkarmayla hesaplandı; yalnız aritmetik denetimi için "
          "ayrı bir `fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` "
          "gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: önce kesin çarpım q × P, sonra `decimals` basamağında kesilen kısım yarıyla karşılaştırılarak
`half_up` (tam yarıda sıfırdan uzağa) bir kez yuvarlanır; dönem tutarı = yuvarlanmış kümülatif tutar − A, ek
yuvarlama yok. Varsayılan sütunlar `poz, Q, P, q, A`; çıkış sonuna `cumulative_amount, period_amount`.
Satırlar `[poz, Q, P, q, A]` sırasıyla verilmiştir.

Notlar ve varsayımlar:
- Sonuç `{"table": {...}}` biçimindedir.
- 32 basamak sınırı yazılacak (yuvarlanmış) değerin tam kısmına uygulanır; eksi işareti basamak sayılmaz.
- `decimals` için JSON `2.0` değeriyle geçersiz vektör yazılmadı: vectors.json JCS ile yazıldığından `2.0`
  `2` olur ve girdi geçerli hâle gelir. `"2"` (metin) şemaya uymaz.
- Sözleşme yalnız `-0` yazımını açıkça sıfır sayar; `-0.0`, `-0.00` gibi yazımlar q ve A için sınanmadı.

## example-interim
Sözleşme Örnek 1, decimals 2.
P1: 45.5 × 85.50 = 3890.25 → 3890.25; 3890.25 − 1710.00 = 2180.25.
P2: 30 × 1250 = 37500 → 37500.00 (q = Q); 37500.00 − 37500 = 0 → 0.00.
P3: 0.5 × 12.25 = 6.125 → tam yarı → 6.13; 6.13 − 0 = 6.13.

## example-decimals-zero
Sözleşme Örnek 2, decimals 0. K1: 50 × 40 = 2000; 2000 − 2400 = -400. K2: 12.5 × 3 = 37.5 → tam yarı → 38;
38 − 20 = 18.

## first-payment
decimals 2, A = 0. B1: 120 × 42.75 = 5130 → 5130.00 / 5130.00. B2: 333.3 × 18.4 = 5999.4 + 133.32 = 6132.72 →
6132.72 / 6132.72 (q < Q = 1200.5). B3: 7.25 × 1375.80 = 9630.6 + 343.95 = 9974.55 → 9974.55 / 9974.55.

## decimals-range
decimals 8: D1 [3, 0.33333333, 2.5, 0.12345678]: 2.5 × 0.33333333 = 0.833333325 → 9. basamak 5, tam yarı →
0.83333333; 0.83333333 − 0.12345678 = 0.70987655. D2 [1, 1.5, 1, 2]: 1.5 → 1.50000000; 1.5 − 2 = -0.50000000.
D3 [0.00000003, 3, 0.00000001, 0.00000002]: 0.00000003; 0.00000003 − 0.00000002 = 0.00000001.
decimals 0: Z1 [10, 2.49, 1, 0]: 2.49 → 2; 2. Z2 [10, 2.5, 1, 3]: 2.5 → tam yarı → 3; 3 − 3 = 0 → `0`.
Z3 [4, 0.75, 3, 20.0]: 2.25 → 2; A = 20.0 (× 1 = 20 tam sayı, geçerli); 2 − 20 = -18. Z4 [10, 0.9, 0.5, 0]:
0.45 → 0; 0.
decimals 9, -1 ve `"2"` → INVALID_INPUT.

## quantity-limit
decimals 2. E1 [120, 85.50, 120, 0]: q = Q; 120 × 85.50 = 10260 → 10260.00 / 10260.00. E2 [0120, 10, 120.00, 0]:
q = Q sayısal değerce (120 = 120); 1200.00 / 1200.00. E3 [0.5, 3, 0.50000000, 1]: q = Q; 1.5 → 1.50; 1.50 − 1 =
0.50.
Sıfır miktar (decimals 2, Q 50, P 12.5): Z1 q 0, A 0 → 0.00 / 0.00. Z2 q -0, A -0 → 0.00 / 0.00. Z3 q 0, A 100 →
0.00 / -100.00. Z4 q 0, A 0.00 → 0.00 / 0.00.
q = 120.00000001 > Q = 120 → INVALID_INPUT. q = -0.00000001 → INVALID_INPUT.

## positive-values
decimals 8. M1 [0.00000001, 0.00000001, 0.00000001, 0]: 10^-16 → 0.00000000; 0.00000000. M2 [100, 0.00000001,
50, 0]: 5 × 10^-7 → 0.00000050 / 0.00000050. M3 [0.00000001, 100, 0.00000001, 0.000001]: 0.000001 → 0.00000100;
0.00000100 − 0.000001 = 0.00000000.
P = 0 ve Q = -0 → INVALID_INPUT.

## previous-amount-precision
decimals 2. A1 [120, 85.50, 45.5, 1710.000]: 3890.25; 3890.25 − 1710 = 2180.25. A2 [10, 1, 10, 0.01]: 10.00;
9.99. A3 [10, 1, 10, 9.99000000]: 10.00; 0.01.
A = 1710.005 (decimals 2: × 100 = 171000.5) ve A = 20.5 (decimals 0) → INVALID_INPUT. A = -0.01 → INVALID_INPUT.

## integer-digits-max
N = 32 dokuz. decimals 2.
I1 [1, N.99, 1, 0]: N.99 → N.99 (32 tam basamak); N.99.
I2 [3·10^15, 33333333333333333, 3·10^15, 99999999999999999·10^15]: 3·10^15 × 33333333333333333 =
99999999999999999·10^15 (32 basamak) → .00; dönem 0.00.
I3 [1, 1, 1, N]: 1.00; 1 − N = -99999999999999999999999999999998.00 (32 tam basamak).
Aynı I1 girdisi decimals 1 ile: N.99 → N.9|9 → yukarı → 10^32 (33 basamak) → INVALID_INPUT.
8·10^15 × 12500000000000000 (1.25·10^16) = 10^32 → 33 basamak → INVALID_INPUT.

## fraction-digits-max
decimals-range D1–D3 ve positive-values M1–M3 vektörlerinde 8 kesir basamaklı P, Q, q ve A. q = 45.500000001
(9 kesir basamağı) → INVALID_INPUT.

## no-rows
Sözleşme Örnek 3: rows [] → columns + [cumulative_amount, period_amount], rows []. Satırsız tabloda
`cumulative_amount` sütunu varsa ya da `previous_amount_column` tabloda yoksa → INVALID_INPUT.

## half-up-tie
decimals 2. H1 [10, 12.25, 0.5, 0]: 6.125 → 6.13; 6.13. H2 [100, 0.01, 0.5, 0]: 0.005 → 0.01; 0.01.
H3 [3, 1.005, 1, 1.00]: 1.005 → 1.01; 1.01 − 1.00 = 0.01. H4 [9, 0.25, 8.5, 2.12]: 2.125 → 2.13; 0.01.

## not-a-tie
decimals 2. N1 [10, 12.24999998, 0.5, 0]: 6.12499999 → 6.12. N2 [10, 12.25000002, 0.5, 0]: 6.12500001 → 6.13.
N3 [3, 1, 0.33333333, 0]: 0.33333333 → 0.33. N4 [3, 2, 0.33333333, 0.66]: 0.66666666 → 0.67; 0.67 − 0.66 = 0.01.

## negative-period
decimals 2. K1 [200, 40, 50, 2400]: 2000.00; -400.00. K2 [100, 7.5, 0, 15.00]: 0.00; -15.00.
K3 [10, 0.03, 0.1, 0.01]: 0.003 → 0.00; 0.00 − 0.01 = -0.01. K4 [25, 99.99, 12.5, 1250.00]: 1249.875 → tam yarı →
1249.88; 1249.88 − 1250.00 = -0.12.

## equal-decimal-forms
decimals 2. F1 [0120, 085.50, 045.50, 01710.00]: 45.5 × 85.5 = 3890.25; 2180.25. F2 [30.000, 1250.0, 30,
37500.00000000]: 37500.00; 0.00. F3 [10, 12.2500, 0.500, 0]: 6.125 → 6.13; 6.13. Hücreler değişmez.

## duplicate-rows
decimals 2. İki özdeş [120, 85.50, 45.5, 1710.00] satırı: her biri 3890.25 / 2180.25. Aynı poz P1,
[120, 85.50, 50, 3890.25]: 50 × 85.5 = 4275 → 4275.00; 4275 − 3890.25 = 384.75.

## exact-name-match
Sütunlar Q, q, " ", p, P, A, not; Q → `Q`, q → `q`, P → `" "`, A → `A`; `p` ve `P` adı geçmez.
R1 Q 100, q 40, " " 2.5, p "", P abc, A 0: 40 × 2.5 = 100 → 100.00; 100.00.
R2 Q 100, q 100, " " 0.1, p -, P "", A 5.5: 10 → 10.00; 10 − 5.5 = 4.50.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
C = ["poz", "Q", "P", "q", "A"]
CO = C + ["cumulative_amount", "period_amount"]


def HP(satirlar, ondalik=2, sutunlar=None, Q="Q", P="P", q="q", A="A"):
    return {"table": T(sutunlar or C, satirlar), "contract_quantity_column": Q, "unit_price_column": P,
            "cumulative_quantity_column": q, "previous_amount_column": A, "decimals": ondalik}


def SONUC(satirlar, sonuclar, sutunlar=None):
    return {"table": T(sutunlar or CO, [s + list(r) for s, r in zip(satirlar, sonuclar)])}


N = "9" * 32
ORNEK1 = [["P1", "120", "85.50", "45.5", "1710.00"], ["P2", "30", "1250", "30", "37500"],
          ["P3", "10", "12.25", "0.5", "0"]]
ORNEK2_S = ["kalem", "sozlesme", "fiyat", "kumulatif", "onceki"]
ORNEK2 = [["K1", "200", "40", "50", "2400"], ["K2", "15", "3", "12.5", "20"]]


def ORNEK2_HP(satirlar=ORNEK2):
    return HP(satirlar, 0, ORNEK2_S, "sozlesme", "fiyat", "kumulatif", "onceki")


def TEK(satir, ondalik=2):
    return HP([satir], ondalik)


ILK = [["B1", "850", "42.75", "120", "0"], ["B2", "1200.5", "18.4", "333.3", "0"],
       ["B3", "64", "1375.80", "7.25", "0"]]
SEKIZ = [["D1", "3", "0.33333333", "2.5", "0.12345678"], ["D2", "1", "1.5", "1", "2"],
         ["D3", "0.00000003", "3", "0.00000001", "0.00000002"]]
SIFIR = [["Z1", "10", "2.49", "1", "0"], ["Z2", "10", "2.5", "1", "3"], ["Z3", "4", "0.75", "3", "20.0"],
         ["Z4", "10", "0.9", "0.5", "0"]]
ESIT = [["E1", "120", "85.50", "120", "0"], ["E2", "0120", "10", "120.00", "0"], ["E3", "0.5", "3", "0.50000000", "1"]]
MIKTAR0 = [["Z1", "50", "12.5", "0", "0"], ["Z2", "50", "12.5", "-0", "-0"], ["Z3", "50", "12.5", "0", "100"],
           ["Z4", "50", "12.5", "0", "0.00"]]
EN_KUCUK = [["M1", "0.00000001", "0.00000001", "0.00000001", "0"], ["M2", "100", "0.00000001", "50", "0"],
            ["M3", "0.00000001", "100", "0.00000001", "0.000001"]]
ONCEKI = [["A1", "120", "85.50", "45.5", "1710.000"], ["A2", "10", "1", "10", "0.01"],
          ["A3", "10", "1", "10", "9.99000000"]]
BUYUK = [["I1", "1", N + ".99", "1", "0"],
         ["I2", "3000000000000000", "33333333333333333", "3000000000000000", "99999999999999999" + "0" * 15],
         ["I3", "1", "1", "1", N]]
YARI = [["H1", "10", "12.25", "0.5", "0"], ["H2", "100", "0.01", "0.5", "0"], ["H3", "3", "1.005", "1", "1.00"],
        ["H4", "9", "0.25", "8.5", "2.12"]]
YARI_DEGIL = [["N1", "10", "12.24999998", "0.5", "0"], ["N2", "10", "12.25000002", "0.5", "0"],
              ["N3", "3", "1", "0.33333333", "0"], ["N4", "3", "2", "0.33333333", "0.66"]]
EKSI = [["K1", "200", "40", "50", "2400"], ["K2", "100", "7.5", "0", "15.00"], ["K3", "10", "0.03", "0.1", "0.01"],
        ["K4", "25", "99.99", "12.5", "1250.00"]]
YAZIM = [["F1", "0120", "085.50", "045.50", "01710.00"], ["F2", "30.000", "1250.0", "30", "37500.00000000"],
         ["F3", "10", "12.2500", "0.500", "0"]]
YINELENEN = [["P1", "120", "85.50", "45.5", "1710.00"], ["P1", "120", "85.50", "45.5", "1710.00"],
             ["P1", "120", "85.50", "50", "3890.25"]]
AD_S = ["Q", "q", " ", "p", "P", "A", "not"]
AD_SATIR = [["100", "40", "2.5", "", "abc", "0", "x"], ["100", "100", "0.1", "-", "", "5.5", ""]]


def P1_ILE(satir):
    return HP([satir] + ORNEK1[1:])


VEKTORLER = [
    {"id": "example-interim", "case": "typical", "covers": ["half-up-tie", "interim-payment", "zero-result"],
     "oracle": "example-interim", "input": HP(ORNEK1),
     "expected": SONUC(ORNEK1, [("3890.25", "2180.25"), ("37500.00", "0.00"), ("6.13", "6.13")])},
    {"id": "example-decimals-zero", "case": "typical",
     "covers": ["decimals-range", "half-up-tie", "interim-payment", "negative-period"],
     "oracle": "example-decimals-zero", "input": ORNEK2_HP(),
     "expected": SONUC(ORNEK2, [("2000", "-400"), ("38", "18")], ORNEK2_S + CO[5:])},
    {"id": "first-payment", "case": "typical", "covers": ["first-payment"], "oracle": "first-payment",
     "input": HP(ILK),
     "expected": SONUC(ILK, [("5130.00", "5130.00"), ("6132.72", "6132.72"), ("9974.55", "9974.55")])},
    # sınırlar
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "fraction-digits-max", "half-up-tie"],
     "oracle": "decimals-range", "input": HP(SEKIZ, 8),
     "expected": SONUC(SEKIZ, [("0.83333333", "0.70987655"), ("1.50000000", "-0.50000000"),
                               ("0.00000003", "0.00000001")])},
    {"id": "decimals-zero", "case": "boundary",
     "covers": ["decimals-range", "half-up-tie", "negative-period", "previous-amount-precision", "zero-result"],
     "oracle": "decimals-range", "input": HP(SIFIR, 0),
     "expected": SONUC(SIFIR, [("2", "2"), ("3", "0"), ("2", "-18"), ("0", "0")])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": HP(ORNEK1, 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": HP(ORNEK1, -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": HP(ORNEK1, "2")},
    {"id": "quantity-equals-contract", "case": "boundary", "covers": ["equal-decimal-forms", "quantity-limit"],
     "oracle": "quantity-limit", "input": HP(ESIT),
     "expected": SONUC(ESIT, [("10260.00", "10260.00"), ("1200.00", "1200.00"), ("1.50", "0.50")])},
    {"id": "quantity-exceeds-contract", "case": "invalid", "covers": ["quantity-limit"], "oracle": "sozlesme",
     "input": P1_ILE(["P1", "120", "85.50", "120.00000001", "1710.00"])},
    {"id": "quantity-zero", "case": "boundary",
     "covers": ["negative-period", "previous-amount-range", "quantity-limit", "zero-result"],
     "oracle": "quantity-limit", "input": HP(MIKTAR0),
     "expected": SONUC(MIKTAR0, [("0.00", "0.00"), ("0.00", "0.00"), ("0.00", "-100.00"), ("0.00", "0.00")])},
    {"id": "quantity-negative", "case": "invalid", "covers": ["quantity-limit"], "oracle": "sozlesme",
     "input": TEK(["Z1", "50", "12.5", "-0.00000001", "0"])},
    {"id": "price-quantity-min", "case": "boundary", "covers": ["fraction-digits-max", "positive-values"],
     "oracle": "positive-values", "input": HP(EN_KUCUK, 8),
     "expected": SONUC(EN_KUCUK, [("0.00000000", "0.00000000"), ("0.00000050", "0.00000050"),
                                  ("0.00000100", "0.00000000")])},
    {"id": "price-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": P1_ILE(["P1", "120", "0", "45.5", "0"])},
    {"id": "contract-negative-zero", "case": "invalid", "covers": ["positive-values"], "oracle": "sozlesme",
     "input": TEK(["P1", "-0", "85.50", "0", "0"])},
    {"id": "previous-amount-precision", "case": "boundary", "covers": ["previous-amount-precision"],
     "oracle": "previous-amount-precision", "input": HP(ONCEKI),
     "expected": SONUC(ONCEKI, [("3890.25", "2180.25"), ("10.00", "9.99"), ("10.00", "0.01")])},
    {"id": "previous-amount-third-decimal", "case": "invalid", "covers": ["previous-amount-precision"],
     "oracle": "sozlesme", "input": P1_ILE(["P1", "120", "85.50", "45.5", "1710.005"])},
    {"id": "previous-amount-fraction-decimals-zero", "case": "invalid", "covers": ["previous-amount-precision"],
     "oracle": "sozlesme", "input": ORNEK2_HP([ORNEK2[0], ["K2", "15", "3", "12.5", "20.5"]])},
    {"id": "previous-amount-negative", "case": "invalid", "covers": ["previous-amount-range"], "oracle": "sozlesme",
     "input": P1_ILE(["P1", "120", "85.50", "45.5", "-0.01"])},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max", "negative-period"],
     "oracle": "integer-digits-max", "input": HP(BUYUK),
     "expected": SONUC(BUYUK, [(N + ".99", N + ".99"), ("99999999999999999" + "0" * 15 + ".00", "0.00"),
                               ("1.00", "-" + "9" * 31 + "8.00")])},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": TEK(["I1", "1", N + ".99", "1", "0"], 1)},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": TEK(["I4", "8000000000000000", "12500000000000000", "8000000000000000", "0"])},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": P1_ILE(["P1", "120", "85.50", "45.500000001", "1710.00"])},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows", "input": HP([]),
     "expected": SONUC([], [])},
    {"id": "no-rows-output-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": HP([], 2, C + ["cumulative_amount"])},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": HP([], 2, A="B")},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie", "input": HP(YARI),
     "expected": SONUC(YARI, [("6.13", "6.13"), ("0.01", "0.01"), ("1.01", "0.01"), ("2.13", "0.01")])},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie", "input": HP(YARI_DEGIL),
     "expected": SONUC(YARI_DEGIL, [("6.12", "6.12"), ("6.13", "6.13"), ("0.33", "0.33"), ("0.67", "0.01")])},
    {"id": "negative-period", "case": "edge", "covers": ["half-up-tie", "negative-period", "zero-result"],
     "oracle": "negative-period", "input": HP(EKSI),
     "expected": SONUC(EKSI, [("2000.00", "-400.00"), ("0.00", "-15.00"), ("0.00", "-0.01"),
                              ("1249.88", "-0.12")])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms", "zero-result"],
     "oracle": "equal-decimal-forms", "input": HP(YAZIM),
     "expected": SONUC(YAZIM, [("3890.25", "2180.25"), ("37500.00", "0.00"), ("6.13", "6.13")])},
    {"id": "duplicate-rows", "case": "edge", "covers": ["duplicate-rows"], "oracle": "duplicate-rows",
     "input": HP(YINELENEN),
     "expected": SONUC(YINELENEN, [("3890.25", "2180.25"), ("3890.25", "2180.25"), ("4275.00", "384.75")])},
    {"id": "exact-name-match", "case": "edge", "covers": ["exact-name-match"], "oracle": "exact-name-match",
     "input": HP(AD_SATIR, 2, AD_S, "Q", " ", "q", "A"),
     "expected": SONUC(AD_SATIR, [("100.00", "100.00"), ("10.00", "4.50")], AD_S + CO[5:])},
    # önkoşullar ve şema
    {"id": "empty-cell", "case": "invalid", "oracle": "sozlesme", "input": P1_ILE(["P1", "", "85.50", "45.5", "0"])},
    {"id": "comma-cell", "case": "invalid", "oracle": "sozlesme",
     "input": P1_ILE(["P1", "120", "85,50", "45.5", "1710.00"])},
    {"id": "same-column", "case": "invalid", "oracle": "sozlesme", "input": HP(ORNEK1, P="Q")},
    {"id": "output-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": HP([r + ["x"] for r in ORNEK1], 2, C + ["period_amount"])},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": HP([ORNEK1[0], ["P2", "30", "1250", "30"]])},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in HP(ORNEK1).items() if k != "decimals"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**HP(ORNEK1), "retention_rate": "0.05"}},
]
