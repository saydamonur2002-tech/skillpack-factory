from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "chain-discount"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Apply sequential (chain) discount percentages to a list price column, exactly, and append the net price "
            "and optionally the total effective discount as new columns of the shared table.")
GOVDE = (
    "Her satırda liste fiyatına sıralı (zincir) iskonto oranlarını uygulayarak net fiyatı hesaplar ve `net_column` "
    "adıyla tablonun sonuna ekler; `effective_column` verilmişse toplam etkin iskonto yüzdesini ikinci yeni sütun "
    "olarak ekler. Her oran, bir önceki iskontodan sonra kalan fiyata uygulanır.\n\n"
    "Girdi: `table`, `price_column`, `discount_columns` (1–10 farklı ad, sırası uygulama sırası; `price_column` "
    "içinde yer almaz), `net_column`, isteğe bağlı `effective_column` (dizgi; tabloda yok, `net_column`'dan farklı) "
    "ve `decimals` (JSON tam sayısı, 0–8); başka alan yoktur. Adlar birebir dizgi eşitliğiyle eşleşir (harf duyarlı, "
    "boşluk kırpılmaz); boş ad geçersiz, yalnız boşluktan oluşan ad geçerlidir. Ad ve `decimals` kuralları satır "
    "olmasa da doğrulanır.\n\n"
    "Hücreler: fiyat P ve iskonto d ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; baştaki "
    "sıfırlar geçerli; `-0` sıfırdır). P ≥ 0; 0 ≤ d ≤ 100. Boş hücre geçersizdir (boş iskonto sıfır sayılmaz). Adı "
    "geçmeyen sütunlar denetlenmez ve olduğu gibi taşınır.\n\n"
    "Hesap (kesin kesir, kayan nokta yok): K = Π (1 − dᵢ/100); Net = P × K; E = (1 − K) × 100. Yalnız son adımda "
    "`decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır ve tam `decimals` kesir "
    "basamağıyla yazılır (`decimals` 0 ise nokta yok); negatif sıfır yazılmaz. Yuvarlanmış Net'in tam kısmı 32 "
    "basamağı aşarsa girdi geçersizdir.\n\n"
    "Çıkış: girdi sütunları aynen, ardından `net_column`, ardından (verilmişse) `effective_column`; satır sırası ve "
    "girdi hücreleri aynen korunur. Satırsız tablo: yeni sütun adları eklenmiş satırsız tablo. Kurala uymayan tek "
    "bir hücre bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "price_column", "discount_columns", "net_column", "decimals"],
    "description": "Tablo, liste fiyatı sütunu, sıralı iskonto sütunları, net ve isteğe bağlı etkin iskonto sütun "
                   "adları, kesir basamağı.",
    "properties": {
        "table": TABLO, "price_column": SUTUN_ADI, "net_column": SUTUN_ADI, "effective_column": SUTUN_ADI,
        "discount_columns": {"type": "array", "minItems": 1, "maxItems": 10, "uniqueItems": True,
                             "items": SUTUN_ADI},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["net-and-effective", "net-only"]
SINIRLAR = ["decimals-range", "discount-count", "discount-range", "fraction-digits-max", "integer-digits-max",
            "no-rows", "price-zero"]
UCLAR = ["chain-vs-sum", "equal-decimal-forms", "exact-names", "full-discount", "half-up-tie", "negative-zero",
         "not-a-tie", "order-independence", "unchecked-columns"]
KAPSAM = {
    "net-and-effective": "Net ve etkin iskonto sütunları birlikte; 1–3 iskonto sütunu, 2 kesir basamağı.",
    "net-only": "`effective_column` verilmez; yalnız net sütunu eklenir.",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "discount-count": "10 iskonto sütunu geçerli; 11 sütun ve boş dizi INVALID_INPUT.",
    "discount-range": "İskonto `0`, `-0`, `0.00000001`, `99.99999999`, `100` geçerli; `100.00000001` ve "
                      "`-0.00000001` INVALID_INPUT; boş iskonto hücresi sıfır sayılmaz, INVALID_INPUT.",
    "price-zero": "Fiyat `0`, `-0` ve `0.00000001` geçerli; `-0.00000001` INVALID_INPUT.",
    "integer-digits-max": "Yuvarlanmış Net 32 tam basamak geçerli; yuvarlamayla 10³² olan Net INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı fiyat ve iskonto kesin hesaplanır; 9 kesir basamağı INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yeni sütun adları eklenir; ad kuralları satırsız da doğrulanır.",
    "chain-vs-sum": "%10 ardından %5 etkin %14.5'tir, %15 değil; %20 ardından %30 etkin %44'tür, %50 değil.",
    "half-up-tie": "Tam yarıda sıfırdan uzağa: 2.125 → 2.13, 0.5 → 1, 9.995 → 10.00, E 0.005 → 0.01.",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan değerler en yakına (0.12499999 → 0.12, 0.9949999999 → 0.99).",
    "order-independence": "`discount_columns` tablo sırasından farklı sırada verilse de sonuç aynıdır; yeni "
                          "sütunlar yine en sonda.",
    "negative-zero": "`-0` fiyat ve iskonto sıfırdır; sonuç `0.00`, hücre `-0` olarak kalır.",
    "equal-decimal-forms": "`007`, `010.50`, `0010`, `100.0`, `1.50000000` sayısal değeriyle hesaplanır; hücreler "
                           "olduğu gibi kalır.",
    "exact-names": "`price`, `price `, `Price` ve `\" \"` ayrı adlardır; yalnız boşluk adı geçerli ve birebir "
                   "eşleşir.",
    "full-discount": "Bir iskonto 100 ise K = 0: Net 0, E 100, öteki oranlardan bağımsız.",
    "unchecked-columns": "Adı geçmeyen sütunlardaki boş, `abc`, `1e3` hücreleri denetlenmez ve aynen taşınır.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "discount-over-100"
OGRETI = ("Zincir iskontoda her oran, bir önceki iskontodan kalan fiyata uygulanır; kalan oranlar çarpılır, "
          "toplanmaz. Hesap kesin kesirle yapılır ve yalnız sonda bir kez `half_up` ile yuvarlanır; bu yüzden "
          "sütun sırası sonucu değiştirmez. Tek bir kurala uymayan fiyat ya da iskonto hücresi bütün girdiyi "
          "geçersiz kılar.")
KAYNAK = ("Zincir (ardışık, series/chain) iskonto tanımı: ticari aritmetikteki kamuya açık genel tanım, kendi "
          "sözlerimizle. Yuvarlama: ondalık basamağa uygulanan roundTiesToAway (`half_up`). Beklenen sonuçlar beceri "
          "koşusundan önce elle çarpılarak hesaplandı; ayrıca yalnız aritmetik denetimi için `fractions.Fraction` "
          "ile kesin çarpım ve yarım karşılaştırması yapıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: her satırda K = Π (1 − dᵢ/100) kesin çarpıldı, Net = P × K ve E = (1 − K) × 100 kesin bulundu,
sonra `decimals` basamağından sonraki kısım yarıyla karşılaştırılarak `half_up` yuvarlandı (tam yarıda sıfırdan
uzağa; değerler ≥ 0 olduğundan yukarı). N = 32 dokuz (99999999999999999999999999999999).

Varsayımlar (sözleşme açıkça söylemiyor):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- 1'den küçük sonuçlar tam kısmı `0` ile yazılır (`0.75`, `0.0020`); sözleşmedeki `0.00` yazımı ve "tam kısım"
  ifadesinden çıkarıldı. Tam kısımda baştaki sıfır yazılmaz.
- `-0.0` fiyat hücresi sayısal olarak sıfırdır, P ≥ 0 koşulunu sağlar ve geçerlidir (sözleşme yalnız `-0`'ı
  adıyla anar).
- `decimals` için `2.0` geçersiz vektörü yazılmadı: vectors.json JCS ile yazıldığında `2.0` değeri `2` olur ve
  girdi geçerli hâle gelir. Bu kural yalnız burada not edildi.
- INPUT_TOO_LARGE ve yinelenen JSON anahtarı (INVALID_JSON) vektör nesnesiyle ifade edilemediğinden yazılmadı.

## ornek-1
Sözleşme Örnek 1. A: K = 0.90 × 0.95 = 0.855; 200 × 0.855 = 171 → 171.00; E 14.5 → 14.50.
B: K 0.85; 2.5 × 0.85 = 2.125 → tam yarı → 2.13; E 15.00. C: K = 0 × 0.80 = 0 → 0.00; E 100.00.
D: tek %15 → 170.00; E 15.00. 10+5 ≠ 15: 171.00 ≠ 170.00, 14.50 ≠ 15.00.

## ornek-2
Sözleşme Örnek 2, `decimals` 0, etkin sütun yok. x: 1999 × 0.975 = 1949.025 → 1949. y: 0.5 × 1 = 0.5 → tam yarı
→ 1.

## tipik-uc-iskonto
Üç iskonto, 2 kesir, `not` sütunu denetlenmez (`abc`, boş, `1e3`, `-`).
K-1: 0.8 × 0.7 × 1 = 0.56 → 1000 × 0.56 = 560.00; E 44.00. K-2: tek %50 → 500.00; E 50.00 (20+30 = 50 ama 44).
K-3: 0.9³ = 0.729; 249.90 × 0.729 = 182.1771 → 182.18; E 27.1 → 27.10.
K-4: 0.95 × 0.975 = 0.92625; × 0.9875 = 0.914671875; 59.99 × 0.914671875 = 54.871165… → 54.87;
E = 8.5328125 → 8.53.

## decimals-sifir
`decimals` 0, etkin sütunlu, tek iskonto. 100 × (1 − 0.145) = 85.5 → tam yarı → 86; E 14.5 → 15.
3 × 0.5 = 1.5 → 2; E 50. 7 × 0.67 = 4.69 → 5; E 33. Nokta yazılmaz.
`decimals` 9 ve -1 şema aralığı dışında → INVALID_INPUT (satırlı tabloda).

## decimals-sekiz
`decimals` 8, iki iskonto. 1 × 0.875² = 0.765625 → 0.76562500; E 23.4375 → 23.43750000.
10 × (1 − 10⁻¹⁰)² = 10 × (1 − 2·10⁻¹⁰ + 10⁻²⁰) = 9.999999998000…0001 → 9. basamak 8 → 10.00000000;
E = 2·10⁻⁸ − 10⁻¹⁸ = 0.0000000199999… → 0.00000002. 3 × 0.25 = 0.75 → 0.75000000; E 75.00000000.

## on-iskonto
10 iskonto sütunu, `decimals` 4. 0.9¹⁰ = 0.3486784401; 1000 × K = 348.6784401 → 348.6784;
E = 65.13215599 → 5. basamak 5 ardından 599 (yarının üstü) → 65.1322.
100, dokuz `0` ve son `100` → K 0 → 0.0000; E 100.0000.
2, on kez %50 → K = 1/1024 = 0.0009765625; Net 0.001953125 → 0.0020; E 99.90234375 → 99.9023.
11 iskonto sütunu ve boş dizi → INVALID_INPUT.

## iskonto-araligi
P 50, `decimals` 8, etkin sütunlu, tek iskonto.
100 → K 0 → 0.00000000; E 100.00000000. 0 ve -0 → 50.00000000; E 0.00000000.
99.99999999 → K = 10⁻¹⁰; 50 × 10⁻¹⁰ = 0.000000005 → tam yarı → 0.00000001; E 99.99999999.
0.00000001 → K = 1 − 10⁻¹⁰; 50 − 0.000000005 = 49.999999995 → tam yarı → 50.00000000; E 0.00000001.
100.00000001, -0.00000001, boş iskonto → INVALID_INPUT.

## fiyat-sifir
Tek %50, `decimals` 2. 0 ve -0 → 0.00 (hücre `-0` kalır); 0.00000001 × 0.5 = 0.000000005 → 0.00; E her satırda
50.00. Fiyat -0.00000001 → INVALID_INPUT.

## tam-basamak-sinir
`decimals` 0, etkin sütun yok. N, iskonto 0 → N. N.4 → N (0.4 < yarı).
N.9 ve iskonto 0.00000001: (10³² − 0.1)(1 − 10⁻¹⁰) = 10³² − 10²² − 0.1 + 10⁻¹¹
= (10³² − 10²² − 1) + 0.9 + 10⁻¹¹; kesir kısmı yarının üstü → yukarı → 10³² − 10²² = 9999999999 ve 22 sıfır
(32 basamak).
N.9 ve iskonto 0 → 10³² (33 basamak) → INVALID_INPUT (sözleşme örneği).

## tam-basamak-sinir-sekiz
`decimals` 8, etkin sütunlu, iskonto 0. N.99999999 → aynen N.99999999; N → N.00000000; E 0.00000000.
Aynı N.99999999 `decimals` 7 ile: 7. basamaktan sonra 9 → yukarı → 10³² → INVALID_INPUT.

## kesir-basamak-sinir
`decimals` 8, 8 kesir basamaklı hücreler. 1.23456789 × (1 − 10⁻¹⁰) = 1.2345678898765432110 → 1.23456789;
E 0.00000001. 0.00000001 × (1 − 10⁻¹⁰) = 0.0000000099999999990 → 0.00000001; E 0.00000001.
0.00000001 × 0.5 = 0.000000005 → tam yarı → 0.00000001; E 50.00000000.
Fiyat `1.000000001` (9 kesir basamağı) → INVALID_INPUT.

## satirsiz
columns [p, d], rows []. Etkin sütunlu: [p, d, n, e]; etkin sütunsuz (sözleşme Örnek 3): [p, d, n].
Satırsızken `net_column` tabloda var (`d`) ya da `discount_columns` aynı adı iki kez içerir → INVALID_INPUT.

## yari
Tek iskonto, `decimals` 2, etkin sütunlu. 0.25 × 0.5 = 0.125 → 0.13; E 50.00. 1 × 0.995 = 0.995 → 1.00 (taşma);
E 0.50. 10 × 0.9995 = 9.995 → 10.00; E 0.05. 2 × 0.99995 = 1.9999 → 2.00; E 0.005 → tam yarı → 0.01.

## yari-degil
Tek iskonto, `decimals` 2, etkin sütunlu. 0.12499999 × 1 → 0.12; 0.12500001 → 0.13; E 0.00.
3 × (1 − 0.3333333333) = 3 × 0.6666666667 = 2.0000000001 → 2.00; E 33.33333333 → 33.33.
1 × (1 − 0.0050000001) = 0.9949999999 → yarının altı → 0.99; E 0.50000001 → 0.50.

## sira
Tablo [p, d1, d2], `discount_columns` [d2, d1]. 200: 0.95 × 0.90 = 0.855 → 171.00; E 14.50 (Örnek 1 A ile aynı).
99.99: K = 0.875 × 0.925 = 0.809375; 99.99 × 0.809375 = 80.92940625 → 80.93; E 19.0625 → 19.06.
Yeni sütunlar n, e yine en sonda.

## eksi-sifir
`decimals` 2, iki iskonto. -0, %10, %0 → 0.00; E 10.00. -0.0, -0, -0 → 0.00; E 0.00 (`-0.00` değil).
5, -0, 0 → 5.00; E 0.00. 0.001 → 0.00. Hücreler aynen.

## ondalik-yazim
`decimals` 2, tek iskonto. 007 × (1 − 0.105) = 7 × 0.895 = 6.265 → tam yarı → 6.27; E 10.50.
0200.00 ve 100.0 → 0.00; E 100.00. 1.50000000 ve 0010 → 1.35; E 10.00. Hücreler aynen.

## adlar
Sütunlar Price, `price `, price, `" "`. `price_column` price, `discount_columns` [`" "`], `net_column` iki boşluk,
`effective_column` PRICE. 40 × 0.75 = 30.00; E 25.00. 8 × 0.875 = 7.00; E 12.50. Price ve `price ` sütunları
denetlenmez (`x`, `abc`, boş, `-5`). Örnek 2 tablosunda `price_column` Price (tabloda yalnız price var) →
INVALID_INPUT; `effective_column` boş ad `""` → INVALID_INPUT.

## tam-iskonto
`decimals` 2, iki iskonto. N, 100, 50 → K 0 → 0.00; E 100.00. 5, 50, 100 → 0.00; E 100.00.
5, 99.99999999, 99.99999999 → K = 10⁻²⁰; Net 5·10⁻²⁰ → 0.00; E = 100 − 10⁻¹⁸ → 100.00.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731


def ZI(tablo, fiyat, iskontolar, net, ondalik, etkin=None):
    girdi = {"table": tablo, "price_column": fiyat, "discount_columns": iskontolar, "net_column": net,
             "decimals": ondalik}
    if etkin is not None:
        girdi["effective_column"] = etkin
    return girdi


SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
N = "9" * 32
PD = ["p", "d"]
PDD = ["p", "d1", "d2"]
D10 = [f"d{i}" for i in range(1, 11)]

ORNEK1_SUT = ["sku", "list_price", "d1", "d2"]
ORNEK1 = [["A", "200", "10", "5"], ["B", "2.5", "15", "0"], ["C", "1000", "100", "20"], ["D", "200", "15", "0"]]
ORNEK2_SUT = ["item", "price", "disc"]
ORNEK2 = [["x", "1999", "2.5"], ["y", "0.5", "0"]]
O2 = lambda **degisen: {**ZI(T(ORNEK2_SUT, ORNEK2), "price", ["disc"], "net", 0), **degisen}  # noqa: E731
TIPIK_SUT = ["sku", "liste", "isk1", "isk2", "isk3", "not"]
TIPIK = [["K-1", "1000", "20", "30", "0", "abc"], ["K-2", "1000", "50", "0", "0", ""],
         ["K-3", "249.90", "10", "10", "10", "1e3"], ["K-4", "59.99", "5", "2.5", "1.25", "-"]]
SIFIR = [["100", "14.5"], ["3", "50"], ["7", "33"]]
SEKIZ = [["1", "12.5", "12.5"], ["10", "0.00000001", "0.00000001"], ["3", "50", "50"]]
ON = [["1000"] + ["10"] * 10, ["100"] + ["0"] * 9 + ["100"], ["2"] + ["50"] * 10]
ARALIK = [["50", "100"], ["50", "0"], ["50", "-0"], ["50", "99.99999999"], ["50", "0.00000001"]]
FSIFIR = [["0", "50"], ["-0", "50"], ["0.00000001", "50"]]
TAM = [[N, "0"], [N + ".4", "0"], [N + ".9", "0.00000001"]]
TAM8 = [[N + ".99999999", "0"], [N, "0"]]
KESIR = [["1.23456789", "0.00000001"], ["0.00000001", "0.00000001"], ["0.00000001", "50"]]
YARI = [["0.25", "50"], ["1", "0.5"], ["10", "0.05"], ["2", "0.005"]]
YARIDEGIL = [["0.12499999", "0"], ["0.12500001", "0"], ["3", "33.33333333"], ["1", "0.50000001"]]
SIRA = [["200", "10", "5"], ["99.99", "7.5", "12.5"]]
EKSI = [["-0", "10", "0"], ["-0.0", "-0", "-0"], ["5", "-0", "0"], ["0.001", "0", "0"]]
YAZIM = [["007", "010.50"], ["0200.00", "100.0"], ["1.50000000", "0010"]]
AD_SUT = ["Price", "price ", "price", " "]
ADLAR = [["x", "abc", "40", "25"], ["", "-5", "8", "12.5"]]
TAMISK = [[N, "100", "50"], ["5", "50", "100"], ["5", "99.99999999", "99.99999999"]]

VEKTORLER = [
    {"id": "contract-example-1", "case": "typical",
     "covers": ["chain-vs-sum", "full-discount", "half-up-tie", "net-and-effective"], "oracle": "ornek-1",
     "input": ZI(T(ORNEK1_SUT, ORNEK1), "list_price", ["d1", "d2"], "net_price", 2, "effective_pct"),
     "expected": SONUC(ORNEK1_SUT + ["net_price", "effective_pct"],
                       EK(ORNEK1, [["171.00", "14.50"], ["2.13", "15.00"], ["0.00", "100.00"],
                                   ["170.00", "15.00"]]))},
    {"id": "contract-example-2", "case": "typical", "covers": ["decimals-range", "half-up-tie", "net-only"],
     "oracle": "ornek-2", "input": O2(),
     "expected": SONUC(ORNEK2_SUT + ["net"], EK(ORNEK2, [["1949"], ["1"]]))},
    {"id": "three-discounts", "case": "typical", "covers": ["chain-vs-sum", "net-and-effective", "unchecked-columns"],
     "oracle": "tipik-uc-iskonto",
     "input": ZI(T(TIPIK_SUT, TIPIK), "liste", ["isk1", "isk2", "isk3"], "net", 2, "etkin"),
     "expected": SONUC(TIPIK_SUT + ["net", "etkin"],
                       EK(TIPIK, [["560.00", "44.00"], ["500.00", "50.00"], ["182.18", "27.10"],
                                  ["54.87", "8.53"]]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-sifir", "input": ZI(T(PD, SIFIR), "p", ["d"], "n", 0, "e"),
     "expected": SONUC(PD + ["n", "e"], EK(SIFIR, [["86", "15"], ["2", "50"], ["5", "33"]]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "not-a-tie"],
     "oracle": "decimals-sekiz", "input": ZI(T(PDD, SEKIZ), "p", ["d1", "d2"], "n", 8, "e"),
     "expected": SONUC(PDD + ["n", "e"], EK(SEKIZ, [["0.76562500", "23.43750000"], ["10.00000000", "0.00000002"],
                                                   ["0.75000000", "75.00000000"]]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": ZI(T(PD, SIFIR), "p", ["d"], "n", 9, "e")},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": ZI(T(PD, SIFIR), "p", ["d"], "n", -1, "e")},
    {"id": "ten-discounts", "case": "boundary", "covers": ["discount-count", "full-discount"],
     "oracle": "on-iskonto", "input": ZI(T(["p"] + D10, ON), "p", D10, "n", 4, "e"),
     "expected": SONUC(["p"] + D10 + ["n", "e"], EK(ON, [["348.6784", "65.1322"], ["0.0000", "100.0000"],
                                                       ["0.0020", "99.9023"]]))},
    {"id": "eleven-discounts", "case": "invalid", "covers": ["discount-count"], "oracle": "sozlesme",
     "input": ZI(T(["p"] + D10 + ["d11"], [["1000"] + ["10"] * 11]), "p", D10 + ["d11"], "n", 4, "e")},
    {"id": "discount-columns-empty", "case": "invalid", "covers": ["discount-count"], "oracle": "sozlesme",
     "input": O2(discount_columns=[])},
    {"id": "discount-range", "case": "boundary", "covers": ["discount-range", "full-discount", "half-up-tie",
                                                          "negative-zero"],
     "oracle": "iskonto-araligi", "input": ZI(T(PD, ARALIK), "p", ["d"], "n", 8, "e"),
     "expected": SONUC(PD + ["n", "e"], EK(ARALIK, [["0.00000000", "100.00000000"], ["50.00000000", "0.00000000"],
                                                   ["50.00000000", "0.00000000"], ["0.00000001", "99.99999999"],
                                                   ["50.00000000", "0.00000001"]]))},
    {"id": "discount-over-100", "case": "invalid", "covers": ["discount-range"], "oracle": "sozlesme",
     "input": ZI(T(PD, [["50", "100"], ["50", "100.00000001"]]), "p", ["d"], "n", 8, "e")},
    {"id": "discount-below-zero", "case": "invalid", "covers": ["discount-range"], "oracle": "sozlesme",
     "input": ZI(T(PD, [["50", "0"], ["50", "-0.00000001"]]), "p", ["d"], "n", 8, "e")},
    {"id": "discount-empty-cell", "case": "invalid", "covers": ["discount-range"], "oracle": "sozlesme",
     "input": O2(table=T(ORNEK2_SUT, [["x", "1999", "2.5"], ["y", "0.5", ""]]))},
    {"id": "price-zero", "case": "boundary", "covers": ["negative-zero", "price-zero"], "oracle": "fiyat-sifir",
     "input": ZI(T(PD, FSIFIR), "p", ["d"], "n", 2, "e"),
     "expected": SONUC(PD + ["n", "e"], EK(FSIFIR, [["0.00", "50.00"], ["0.00", "50.00"], ["0.00", "50.00"]]))},
    {"id": "price-below-zero", "case": "invalid", "covers": ["price-zero"], "oracle": "sozlesme",
     "input": ZI(T(PD, [["0", "50"], ["-0.00000001", "50"]]), "p", ["d"], "n", 2, "e")},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max", "net-only"],
     "oracle": "tam-basamak-sinir", "input": ZI(T(PD, TAM), "p", ["d"], "n", 0),
     "expected": SONUC(PD + ["n"], EK(TAM, [[N], [N], ["9999999999" + "0" * 22]]))},
    {"id": "integer-digits-max-eight", "case": "boundary", "covers": ["fraction-digits-max", "integer-digits-max"],
     "oracle": "tam-basamak-sinir-sekiz", "input": ZI(T(PD, TAM8), "p", ["d"], "n", 8, "e"),
     "expected": SONUC(PD + ["n", "e"], EK(TAM8, [[N + ".99999999", "0.00000000"],
                                                 [N + ".00000000", "0.00000000"]]))},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": ZI(T(PD, [[N + ".9", "0"]]), "p", ["d"], "n", 0)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": ZI(T(PD, [[N + ".99999999", "0"]]), "p", ["d"], "n", 7, "e")},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "kesir-basamak-sinir", "input": ZI(T(PD, KESIR), "p", ["d"], "n", 8, "e"),
     "expected": SONUC(PD + ["n", "e"], EK(KESIR, [["1.23456789", "0.00000001"], ["0.00000001", "0.00000001"],
                                                  ["0.00000001", "50.00000000"]]))},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": ZI(T(PD, [["1.000000001", "0"]]), "p", ["d"], "n", 8, "e")},
    {"id": "no-rows-effective", "case": "boundary", "covers": ["net-and-effective", "no-rows"],
     "oracle": "satirsiz", "input": ZI(T(PD, []), "p", ["d"], "n", 2, "e"),
     "expected": SONUC(PD + ["n", "e"], [])},
    {"id": "no-rows-net-only", "case": "boundary", "covers": ["net-only", "no-rows"], "oracle": "satirsiz",
     "input": ZI(T(PD, []), "p", ["d"], "n", 2), "expected": SONUC(PD + ["n"], [])},
    {"id": "no-rows-net-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": ZI(T(PD, []), "p", ["d"], "d", 2)},
    {"id": "no-rows-duplicate-discount", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": ZI(T(PD, []), "p", ["d", "d"], "n", 2)},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "yari",
     "input": ZI(T(PD, YARI), "p", ["d"], "n", 2, "e"),
     "expected": SONUC(PD + ["n", "e"], EK(YARI, [["0.13", "50.00"], ["1.00", "0.50"], ["10.00", "0.05"],
                                                 ["2.00", "0.01"]]))},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "yari-degil",
     "input": ZI(T(PD, YARIDEGIL), "p", ["d"], "n", 2, "e"),
     "expected": SONUC(PD + ["n", "e"], EK(YARIDEGIL, [["0.12", "0.00"], ["0.13", "0.00"], ["2.00", "33.33"],
                                                      ["0.99", "0.50"]]))},
    {"id": "order-independence", "case": "edge", "covers": ["order-independence"], "oracle": "sira",
     "input": ZI(T(PDD, SIRA), "p", ["d2", "d1"], "n", 2, "e"),
     "expected": SONUC(PDD + ["n", "e"], EK(SIRA, [["171.00", "14.50"], ["80.93", "19.06"]]))},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "eksi-sifir",
     "input": ZI(T(PDD, EKSI), "p", ["d1", "d2"], "n", 2, "e"),
     "expected": SONUC(PDD + ["n", "e"], EK(EKSI, [["0.00", "10.00"], ["0.00", "0.00"], ["5.00", "0.00"],
                                                  ["0.00", "0.00"]]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms", "half-up-tie"],
     "oracle": "ondalik-yazim", "input": ZI(T(PD, YAZIM), "p", ["d"], "n", 2, "e"),
     "expected": SONUC(PD + ["n", "e"], EK(YAZIM, [["6.27", "10.50"], ["0.00", "100.00"], ["1.35", "10.00"]]))},
    {"id": "exact-names", "case": "edge", "covers": ["exact-names", "unchecked-columns"], "oracle": "adlar",
     "input": ZI(T(AD_SUT, ADLAR), "price", [" "], "  ", 2, "PRICE"),
     "expected": SONUC(AD_SUT + ["  ", "PRICE"], EK(ADLAR, [["30.00", "25.00"], ["7.00", "12.50"]]))},
    {"id": "name-case", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": O2(price_column="Price")},
    {"id": "full-discount", "case": "edge", "covers": ["full-discount", "not-a-tie"], "oracle": "tam-iskonto",
     "input": ZI(T(PDD, TAMISK), "p", ["d1", "d2"], "n", 2, "e"),
     "expected": SONUC(PDD + ["n", "e"], EK(TAMISK, [["0.00", "100.00"], ["0.00", "100.00"],
                                                    ["0.00", "100.00"]]))},
    # önkoşullar ve şema
    {"id": "price-in-discounts", "case": "invalid", "oracle": "sozlesme",
     "input": O2(discount_columns=["price"])},
    {"id": "effective-same-as-net", "case": "invalid", "oracle": "sozlesme",
     "input": O2(effective_column="net")},
    {"id": "effective-null", "case": "invalid", "oracle": "sozlesme", "input": O2(effective_column=None)},
    {"id": "effective-empty-name", "case": "invalid", "covers": ["exact-names"], "oracle": "sozlesme",
     "input": O2(effective_column="")},
    {"id": "discount-cell-comma", "case": "invalid", "oracle": "sozlesme",
     "input": O2(table=T(ORNEK2_SUT, [["x", "1999", "2,5"], ["y", "0.5", "0"]]))},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": O2(rounding="half_up")},
]
