from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "rent-indexation"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Apply a one-period index increase to each rent row, capped per row at min(index rate, cap rate), exactly, "
            "and append the applied rate and the new rent rounded half-up. Use it for rent escalation tables.")
GOVDE = (
    "Her satırda mevcut kiraya, endeks oranı ile tavan oranının küçüğünü uygulayarak yeni kirayı hesaplar ve "
    "`applied_rate` ile `new_rent` sütunlarını bu sırayla tablonun sonuna ekler. Bir satır bir kira sözleşmesidir; "
    "yalnız tek dönemlik artış uygulanır (kademeli, birikimli, aylık bölüştürülmüş ya da geriye dönük artış, endeks "
    "hesabı, depozito ve gider yoktur). Endeks ve tavan değerleri gömülü değildir, hepsi girdidir.\n\n"
    "Girdi: `table`, `rent_column`, `index_rate_column`, `cap_rate_column` ve `decimals` (0–8 JSON tam sayısı); beş "
    "alan zorunlu, başka alan yok; üç sütun adı birbirinden farklıdır.\n\n"
    "- Hücreler ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç; `-0` sıfırdır; baştaki sıfırlar "
    "geçerlidir). Oranlar yüzde değil orandır (`0.25` = %25). Boş hücre, boşluk, `+`, virgül, binlik ayraç, `%` ve "
    "üslü gösterim geçersizdir.\n"
    "- Kira > 0 (`0`, `-0` ve negatif geçersiz); endeks ≥ −1 (negatif endeks geçerlidir ve kirayı düşürür; üst sınır "
    "yok); tavan ≥ 0 (satır başına sütun; `0` artışı sıfırlar ama negatif endeksi engellemez).\n"
    "- Hesap kesindir: a = min(endeks, tavan) sayısal değerle; yeni kira = kira × (1 + a), ara yuvarlama yok.\n"
    "- `applied_rate`: a, yuvarlanmadan en kısa biçimde (sondaki kesir sıfırları ve boş nokta atılır, tam kısımda "
    "baştaki sıfırlar atılır, `-0` yazılmaz). `new_rent`: `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan "
    "uzağa) yuvarlanır ve her zaman tam `decimals` basamakla yazılır (`decimals` 0 ise nokta yok).\n"
    "- Yuvarlanmış `new_rent` 32'den fazla tam basamak taşırsa bütün girdi geçersizdir.\n"
    "- Girdi sütunları ve satırları aynen kalır; adı geçmeyen sütunlar denetlenmez. Sütun adları birebir dizgi "
    "eşitliğiyle eşlenir (harf duyarlı, kırpma yok). Tabloda `applied_rate` ya da `new_rent` adlı sütun varsa girdi "
    "geçersizdir. Satırsız tablo: `decimals` doğrulanır, üç sütunun varlığı denetlenir, yalnız iki ad eklenir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; adı geçen üç sütun tabloda vardır. Kurala uymayan tek bir hücre "
    "bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yazılmaz.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "rent_column", "index_rate_column", "cap_rate_column", "decimals"],
    "description": "Kira tablosu, kira, endeks oranı ve tavan oranı sütunlarının adları, yeni kiranın kesir basamağı.",
    "properties": {
        "table": TABLO, "rent_column": SUTUN_ADI, "index_rate_column": SUTUN_ADI, "cap_rate_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["cap-binds", "index-below-cap"]
SINIRLAR = ["cap-zero", "decimals-range", "fraction-digits-max", "index-equals-cap", "index-floor",
            "integer-digits-max", "no-rows", "rent-positive"]
UCLAR = ["column-name-exact", "duplicate-rows", "half-up-tie", "large-rate", "negative-index", "negative-zero",
         "rate-forms", "untouched-columns"]
KAPSAM = {
    "cap-binds": "Endeks tavanı aşar; uygulanan oran tavandır (0.6477 > 0.25 → 0.25).",
    "index-below-cap": "Endeks tavanın altındadır; endeks olduğu gibi uygulanır (0.0312, -0.02).",
    "cap-zero": "Tavan `0` geçerli ve artışı sıfırlar, negatif endeksi engellemez; `0.00000001` tavan; "
                "`-0.00000001` INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız yazım) ve 8 geçerli; 9 ve -1 INVALID_INPUT; satırsız tabloda `\"2\"` "
                      "INVALID_INPUT; alanın eksikliği INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı kira, endeks ve tavan geçerli; kirada ya da tavanda 9 kesir basamağı "
                           "INVALID_INPUT.",
    "index-equals-cap": "Endeks tavana eşit (farklı yazımla da) ve hemen üstü/altı: 0.25000001 → 0.25, 0.24999999 "
                        "olduğu gibi.",
    "index-floor": "Endeks `-1` ve `-0.99999999` geçerli (kira 0 ya da 1/10^8 katı); `-1.00000001` "
                   "INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı `new_rent` geçerli; çarpımla ya da yuvarlamayla 33 basamak INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız iki sütun adı eklenir; bilinmeyen sütun ya da var olan `applied_rate` "
               "INVALID_INPUT.",
    "rent-positive": "Kira `0.00000001` geçerli; `0` ve `-0` INVALID_INPUT.",
    "column-name-exact": "Yalnız boşluktan oluşan ad (`\" \"`) birebir eşlenir; `New_Rent`, `Applied_Rate` tabloda "
                         "olabilir; harf ve boşluk farkı (`\"kira \"`) eşleşmez.",
    "duplicate-rows": "Aynı sözleşme kimlikli, aynı değerli satırlar ayrı ayrı işlenir.",
    "half-up-tie": "`new_rent` tam yarıda sıfırdan uzağa (105.105 → 105.11, 975.195 → 975.20, 1000.5 → 1001); yarıya "
                   "yakın ama yarı olmayan 105.1049895 → 105.10.",
    "large-rate": "Endeksin üst sınırı yok: 32 basamaklı oran ve 3 gibi büyük oranlar uygulanır.",
    "negative-index": "Negatif endeks tavandan bağımsız olarak uygulanır ve kirayı düşürür; sıfıra kırpılmaz.",
    "negative-zero": "Endeks `-0`/`-0.000` ya da tavan `-0` sıfırdır; `applied_rate` `0` yazılır, `-0` değil.",
    "rate-forms": "Oranlar sayısal değerle karşılaştırılır ve en kısa biçimde yazılır (`0.250` → `0.25`, `00.5` → "
                  "`0.5`, `0.0` → `0`, `0010` → `10`, `100.000` → `100`); kira `010000` = 10000.",
    "untouched-columns": "Adı geçmeyen sütunlardaki boş, `abc`, `1e3`, `%25` hücreleri denetlenmez ve aynen kalır; "
                         "yeni sütunlar en sona eklenir.",
}
ORNEK_GECERLI = "mixed-contracts"
ORNEK_GECERSIZ = "index-below-floor"
OGRETI = ("Uygulanan oran endeks ile tavanın küçüğüdür; tavan yalnız artışı sınırlar, düşüşü engellemez. Yeni kira "
          "kira × (1 + oran) kesin çarpımıdır ve yalnız sonda bir kez `half_up` ile yuvarlanır. Oran yuvarlanmaz, "
          "yalnız en kısa biçimde yazılır. Oranlar yüzde değil orandır.")
KAYNAK = ("Endekse bağlı ayarlama: ABD Çalışma İstatistikleri Bürosu (BLS), \"How to Use the Consumer Price Index "
          "for Escalation\" (federal hükümet yayını, kamu malı): yeni tutar = taban tutar × (1 + endeks değişim "
          "oranı). Tavan kuralı yalnız tanım olarak (uygulanan oran = min(endeks, tavan)); örn. Türk Borçlar Kanunu "
          "md. 344'teki genel ilke. Hiçbir resmî endeks ya da tavan değeri kullanılmadı; vektörlerdeki oranlar "
          "yalnız örnek değerleridir. Beklenen sonuçlar beceri koşusundan önce elle hesaplandı ve yalnız aritmetik "
          "denetimi için ayrı bir `fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: a = min(endeks, tavan) sayısal değerle; yeni kira = kira × (1 + a) kesin çarpım; sonra `decimals`
basamağında kalan kısım yarıyla karşılaştırılır, tam yarıda sıfırdan uzağa (`half_up`). `applied_rate` en kısa
biçim, `new_rent` tam `decimals` kesir basamağı. Aksi yazılmadıkça sütunlar sozlesme, kira, endeks, tavan ve
`decimals` 2.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da vektörle sınanamıyor):
- Tavan `-0`: sözleşme `-0`'ı sıfır sayar ve tavanı ≥ 0 ister; bu yüzden tavan `-0` geçerli sayıldı (sıfır tavan).
- `decimals` için JSON `2.0` geçersizdir (sözleşme), ama vectors.json JCS ile yazıldığından `2.0` `2` olur ve girdi
  geçerli hâle gelir; bu yüzden vektör yazılmadı, yalnız burada not edildi. `"2"` (metin) vektörle sınandı.
- JSON'da yinelenen anahtar (`INVALID_JSON`) ve boyut sınırı vektör nesnesiyle ifade edilemediğinden sınanmadı.
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.

## mixed-contracts
Sözleşmedeki Örnek 1. D1: min(0.6477, 0.25) = 0.25; 10000 × 1.25 = 12500 → `12500.00`.
D2: a = 0.0312; 8500.50 × 1.0312 = 8500.50 + 265.2156 = 8765.7156 → `8765.72`.
D3: a = −0.02; 7000 × 0.98 = 6860 → `6860.00`. D4: `0.250` = `0.25` → `0.25`; 12000 × 1.25 = 15000 → `15000.00`.

## zero-cap-and-floor
Sözleşmedeki Örnek 2 (sütunlar k, r, e, t). A: a = 0.05 (endeks = tavan `0.050`); 100.1 × 1.05 = 105.105 → tam
yarı → `105.11`. B: min(0.30, 0) = 0 → `0`; 100 → `100.00`. C: min(−1, 0.25) = −1 → `-1`; 2500 × 0 = 0 → `0.00`.

## decimals-range
`decimals` 0 (sütunlar r, e, t): 1001 × 1.0005 = 1001.5005 → `1002`; 1000 × 1.0005 = 1000.5 → tam yarı → `1001`;
999 × 1.0005 = 999.4995 → `999`; 2500 × (1 − 1) = 0 → `0` (nokta yok).
`decimals` 8: 0.00000001 × 1.5 = 0.000000015 → tam yarı → `0.00000002`; 123.45678901 × 1.03 = 123.45678901 +
3.7037036703 = 127.1604926803 → `127.16049268`; 10 × 1.12345678 = 11.2345678 → `11.23456780`.
`decimals` 9 ve −1 → INVALID_INPUT; satırsız tabloda `"2"` → INVALID_INPUT; `decimals` alanı yok → INVALID_INPUT.

## rent-positive
`decimals` 8: kira 0.00000001, endeks 0, tavan 0 → a = 0 → `0`; yeni kira 0.00000001 → `0.00000001`.
Kira `0` ve `-0` → INVALID_INPUT.

## index-floor
2500, endeks −1, tavan 0.25 → a = −1 → `-1`; 0 → `0.00`. 100000000, endeks −0.99999999, tavan 0 → a = −0.99999999;
100000000 × 0.00000001 = 1 → `1.00`. 2500, endeks `-1.0`, tavan 0 → `-1`, `0.00`.
Endeks −1.00000001 → INVALID_INPUT.

## cap-zero
100, 0.30, 0 → `0`, `100.00`. 100, −0.1, 0 → min = −0.1 → `-0.1`; 100 × 0.9 = 90 → `90.00` (sıfır tavan düşüşü
engellemez). 100000000, 0.5, 0.00000001 → a = 0.00000001; 100000000 × 1.00000001 = 100000001 → `100000001.00`.
100, 0, 0 → `0`, `100.00`. Tavan −0.00000001 → INVALID_INPUT.

## index-equals-cap
`decimals` 4, kira 10000, tavan 0.25 (son satırda `0.25000000`). Endeks 0.25 → `0.25`, 12500 → `12500.0000`.
Endeks 0.25000001 > tavan → a = 0.25 → `12500.0000`. Endeks 0.24999999 < tavan → a = 0.24999999; 10000 ×
1.24999999 = 12499.9999 → `12499.9999`. Endeks `0.250`, tavan `0.25000000` → eşit → `0.25`, `12500.0000`.

## integer-digits-max
6 × 10^31 (32 basamak), endeks 0.5, tavan 1 → a = 0.5; 6 × 10^31 × 1.5 = 9 × 10^31 (32 basamak) →
`90000000000000000000000000000000.00`. 32 dokuz + `.994`, endeks 0, tavan 0 → a = 0 → `.994` → 2 basamakta `.99`
(4 < 5) → 32 dokuz + `.99`.
6 × 10^31 × (1 + 1) = 1.2 × 10^32 (33 basamak) → INVALID_INPUT. 32 dokuz + `.995`, a = 0 → tam yarı → yukarı →
10^32 = 33 basamak → INVALID_INPUT.

## fraction-digits-max
`decimals` 8. Kira 1.23456789, endeks 0.12345678, tavan 0.2 → a = 0.12345678. 1.23456789 × 0.12345678 =
0.1524157763907942 (123456789 × 12345678 uzun çarpımı); + 1.23456789 = 1.3869836663907942 → 8 basamak
1.38698366, sonraki basamak 6 → `1.38698367`. Kira 1, endeks 0.5, tavan 0.12345678 → a = 0.12345678 →
`1.12345678`. Kira `1.234567891` ve tavan `0.000000001` (9 kesir basamağı) → INVALID_INPUT.

## no-rows
Sütunlar r, e, t; satır yok; `decimals` 2 → sütunlar r, e, t, applied_rate, new_rent; rows []. Satırsızken
bilinmeyen sütun adı ya da tabloda `applied_rate` → INVALID_INPUT.

## half-up-tie
100.1 × 1.05 = 105.105 → `105.11`. 100.09999 × 1.05 = 100.09999 + 5.0049995 = 105.1049895 → yarının altında →
`105.10`. 1000.2, endeks −0.025, tavan 0 → a = −0.025; 1000.2 × 0.975 = 1000.2 − 25.005 = 975.195 → tam yarı →
`975.20`. 0.1 × 1.05 = 0.105 → `0.11`. 0.01, endeks −0.5, tavan 0 → 0.01 × 0.5 = 0.005 → tam yarı → `0.01`.

## negative-index
7000, −0.02, 0.25 → `-0.02`, 6860 → `6860.00`. 7000, −0.5, 0 → `-0.5`, 3500 → `3500.00`. 1234.56, −0.1, 0.1 →
`-0.1`, 1234.56 × 0.9 = 1111.104 → `1111.10`. 0.01, −0.99, 0.5 → `-0.99`, 0.01 × 0.01 = 0.0001 → `0.00`.

## negative-zero
Kira 500. Endeks `-0`, tavan 0.25 → min(0, 0.25) = 0 → `0`, `500.00`. Endeks `-0.000`, tavan 0.1 → `0`,
`500.00`. Endeks 0.1, tavan `-0` (sıfır) → a = 0 → `0`, `500.00`. Endeks `-0`, tavan `-0.0` → `0`, `500.00`.

## rate-forms
`010000`, `0.250`, 0.3 → `0.25`; 10000 × 1.25 → `12500.00`. 1000, `00.5`, 1 → `0.5`, `1500.00`. 1000, `0.0`, 1 →
`0`, `1000.00`. 1000, `-0.020`, 0 → `-0.02`, `980.00`. 1000, 12, `0010` → a = 10 → `10`, 1000 × 11 = `11000.00`.
1000, 100, `100.000` → `100`, 1000 × 101 = `101000.00`. 1000, `-00.50`, 0 → `-0.5`, `500.00`. 1000, 2, `1.50` →
`1.5`, `2500.00`. Girdi hücreleri olduğu gibi kalır.

## untouched-columns
Sütunlar sozlesme, not, kira, endeks, tavan, ek. D1 (iki kez): 1000, 0.1, 0.05 → `0.05`, `1050.00`. D2: 2000,
0.02, 0.05 → `0.02`, `2040.00`. not ve ek sütunlarındaki ``, `1e3`, `-`, `abc`, `%25`, ` ` denetlenmez, aynen
kalır; iki yeni sütun ek'ten sonra gelir. Aynı D1 satırları ayrı ayrı işlenir.

## column-name-exact
Sütunlar ` ` (tek boşluk), Endeks, endeks, t, New_Rent, Applied_Rate; kira sütunu ` `, endeks sütunu Endeks,
tavan t. 400, 0.1, 0.2 → `0.1`; 400 × 1.1 = 440 → `440.00`. endeks sütunundaki `x` denetlenmez; New_Rent ve
Applied_Rate birebir `new_rent`/`applied_rate` değildir.

## large-rate
Kira 0.00000001, endeks ve tavan 32 dokuz (10^32 − 1) → a = 10^32 − 1 → 32 dokuz; 10^-8 × 10^32 = 10^24 →
`1000000000000000000000000.00`. 100, 3, 5 → `3`, 100 × 4 → `400.00`.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
YENI = ["applied_rate", "new_rent"]
S4 = ["sozlesme", "kira", "endeks", "tavan"]
RET = ["r", "e", "t"]


def RI(tablo, ondalik=2, kira="kira", endeks="endeks", tavan="tavan"):
    return {"table": tablo, "rent_column": kira, "index_rate_column": endeks, "cap_rate_column": tavan,
            "decimals": ondalik}


def RIS(satirlar, ondalik=2, sutunlar=S4, **k):
    return RI(T(sutunlar, satirlar), ondalik, **k)


def RRET(satirlar, ondalik=2):
    return RI(T(RET, satirlar), ondalik, "r", "e", "t")


def TEK(kira, endeks, tavan, ondalik=2):
    return RIS([["X", kira, endeks, tavan]], ondalik)


N = "9" * 32
M6 = "6" + "0" * 31
ORNEK1 = [["D1", "10000", "0.6477", "0.25"], ["D2", "8500.50", "0.0312", "0.25"], ["D3", "7000", "-0.02", "0.25"],
          ["D4", "12000", "0.250", "0.25"]]
ORNEK2 = [["A", "100.1", "0.05", "0.050"], ["B", "100", "0.30", "0"], ["C", "2500", "-1", "0.25"]]
ONDALIK0 = [["1001", "0.0005", "0.1"], ["1000", "0.0005", "0.1"], ["999", "0.0005", "0.1"], ["2500", "-1", "0"]]
ONDALIK8 = [["0.00000001", "0.5", "1"], ["123.45678901", "0.03", "0.05"], ["10", "0.12345678", "0.2"]]
TABAN = [["F1", "2500", "-1", "0.25"], ["F2", "100000000", "-0.99999999", "0"], ["F3", "2500", "-1.0", "0"]]
SIFIR_TAVAN = [["Z1", "100", "0.30", "0"], ["Z2", "100", "-0.1", "0"], ["Z3", "100000000", "0.5", "0.00000001"],
               ["Z4", "100", "0", "0"]]
ESIT = [["E1", "10000", "0.25", "0.25"], ["E2", "10000", "0.25000001", "0.25"], ["E3", "10000", "0.24999999", "0.25"],
        ["E4", "10000", "0.250", "0.25000000"]]
BUYUK = [["B1", M6, "0.5", "1"], ["B2", N + ".994", "0", "0"]]
KESIR = [["K1", "1.23456789", "0.12345678", "0.2"], ["K2", "1", "0.5", "0.12345678"]]
YARI = [["H1", "100.1", "0.05", "0.050"], ["H2", "100.09999", "0.05", "0.05"], ["H3", "1000.2", "-0.025", "0"],
        ["H4", "0.1", "0.05", "1"], ["H5", "0.01", "-0.5", "0"]]
DUSUS = [["N1", "7000", "-0.02", "0.25"], ["N2", "7000", "-0.5", "0"], ["N3", "1234.56", "-0.1", "0.1"],
         ["N4", "0.01", "-0.99", "0.5"]]
EKSI_SIFIR = [["S1", "500", "-0", "0.25"], ["S2", "500", "-0.000", "0.1"], ["S3", "500", "0.1", "-0"],
              ["S4", "500", "-0", "-0.0"]]
BICIM = [["R1", "010000", "0.250", "0.3"], ["R2", "1000", "00.5", "1"], ["R3", "1000", "0.0", "1"],
         ["R4", "1000", "-0.020", "0"], ["R5", "1000", "12", "0010"], ["R6", "1000", "100", "100.000"],
         ["R7", "1000", "-00.50", "0"], ["R8", "1000", "2", "1.50"]]
S6 = ["sozlesme", "not", "kira", "endeks", "tavan", "ek"]
DOKUNMA = [["D1", "", "1000", "0.1", "0.05", "abc"], ["D1", "1e3", "1000", "0.1", "0.05", "%25"],
           ["D2", "-", "2000", "0.02", "0.05", " "], ["D1", "", "1000", "0.1", "0.05", "abc"]]
ADLAR = [" ", "Endeks", "endeks", "t", "New_Rent", "Applied_Rate"]
AD_SATIR = [["400", "0.1", "x", "0.2", "y", "z"]]
GENIS = [["G1", "0.00000001", N, N], ["G2", "100", "3", "5"]]

VEKTORLER = [
    {"id": "mixed-contracts", "case": "typical", "covers": ["cap-binds", "index-below-cap", "negative-index"],
     "oracle": "mixed-contracts", "input": RIS(ORNEK1),
     "expected": SONUC(S4 + YENI, EK(ORNEK1, [("0.25", "12500.00"), ("0.0312", "8765.72"), ("-0.02", "6860.00"),
                                               ("0.25", "15000.00")]))},
    {"id": "zero-cap-and-floor", "case": "typical", "covers": ["cap-binds", "cap-zero", "half-up-tie",
                                                               "index-below-cap", "index-floor"],
     "oracle": "zero-cap-and-floor", "input": RI(T(["k", "r", "e", "t"], ORNEK2), 2, "r", "e", "t"),
     "expected": SONUC(["k", "r", "e", "t"] + YENI, EK(ORNEK2, [("0.05", "105.11"), ("0", "100.00"),
                                                                 ("-1", "0.00")]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range", "input": RRET(ONDALIK0, 0),
     "expected": SONUC(RET + YENI, EK(ONDALIK0, [("0.0005", "1002"), ("0.0005", "1001"), ("0.0005", "999"),
                                                  ("-1", "0")]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range", "input": RRET(ONDALIK8, 8),
     "expected": SONUC(RET + YENI, EK(ONDALIK8, [("0.5", "0.00000002"), ("0.03", "127.16049268"),
                                                  ("0.12345678", "11.23456780")]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": TEK("1000", "0.1", "0.2", 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": TEK("1000", "0.1", "0.2", -1)},
    {"id": "decimals-string-no-rows", "case": "invalid", "covers": ["decimals-range", "no-rows"],
     "oracle": "sozlesme", "input": RRET([], "2")},
    {"id": "decimals-missing", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": {k: v for k, v in TEK("1000", "0.1", "0.2").items() if k != "decimals"}},
    {"id": "rent-min", "case": "boundary", "covers": ["rent-positive"], "oracle": "rent-positive",
     "input": TEK("0.00000001", "0", "0", 8),
     "expected": SONUC(S4 + YENI, [["X", "0.00000001", "0", "0", "0", "0.00000001"]])},
    {"id": "rent-zero", "case": "invalid", "covers": ["rent-positive"], "oracle": "sozlesme",
     "input": TEK("0", "0.1", "0.2")},
    {"id": "rent-negative-zero", "case": "invalid", "covers": ["rent-positive"], "oracle": "sozlesme",
     "input": TEK("-0", "0.1", "0.2")},
    {"id": "index-floor", "case": "boundary", "covers": ["index-floor"], "oracle": "index-floor",
     "input": RIS(TABAN),
     "expected": SONUC(S4 + YENI, EK(TABAN, [("-1", "0.00"), ("-0.99999999", "1.00"), ("-1", "0.00")]))},
    {"id": "index-below-floor", "case": "invalid", "covers": ["index-floor"], "oracle": "sozlesme",
     "input": TEK("2500", "-1.00000001", "0.25")},
    {"id": "cap-zero", "case": "boundary", "covers": ["cap-zero", "negative-index"], "oracle": "cap-zero",
     "input": RIS(SIFIR_TAVAN),
     "expected": SONUC(S4 + YENI, EK(SIFIR_TAVAN, [("0", "100.00"), ("-0.1", "90.00"),
                                                    ("0.00000001", "100000001.00"), ("0", "100.00")]))},
    {"id": "cap-negative", "case": "invalid", "covers": ["cap-zero"], "oracle": "sozlesme",
     "input": TEK("100", "0.3", "-0.00000001")},
    {"id": "index-equals-cap", "case": "boundary", "covers": ["index-equals-cap", "rate-forms"],
     "oracle": "index-equals-cap", "input": RIS(ESIT, 4),
     "expected": SONUC(S4 + YENI, EK(ESIT, [("0.25", "12500.0000"), ("0.25", "12500.0000"),
                                            ("0.24999999", "12499.9999"), ("0.25", "12500.0000")]))},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": RIS(BUYUK),
     "expected": SONUC(S4 + YENI, EK(BUYUK, [("0.5", "9" + "0" * 31 + ".00"), ("0", N + ".99")]))},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": TEK(M6, "1", "1")},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": TEK(N + ".995", "0", "0")},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": RIS(KESIR, 8),
     "expected": SONUC(S4 + YENI, EK(KESIR, [("0.12345678", "1.38698367"), ("0.12345678", "1.12345678")]))},
    {"id": "fraction-digits-over-rent", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": TEK("1.234567891", "0.1", "0.2", 8)},
    {"id": "fraction-digits-over-cap", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": TEK("1", "0.5", "0.000000001", 8)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows", "input": RRET([]),
     "expected": SONUC(RET + YENI, [])},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": RI(T(RET, []), 2, "r", "e", "cap")},
    {"id": "no-rows-applied-rate-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": RI(T(RET + ["applied_rate"], []), 2, "r", "e", "t")},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie", "negative-index"], "oracle": "half-up-tie",
     "input": RIS(YARI),
     "expected": SONUC(S4 + YENI, EK(YARI, [("0.05", "105.11"), ("0.05", "105.10"), ("-0.025", "975.20"),
                                            ("0.05", "0.11"), ("-0.5", "0.01")]))},
    {"id": "negative-index", "case": "edge", "covers": ["negative-index"], "oracle": "negative-index",
     "input": RIS(DUSUS),
     "expected": SONUC(S4 + YENI, EK(DUSUS, [("-0.02", "6860.00"), ("-0.5", "3500.00"), ("-0.1", "1111.10"),
                                             ("-0.99", "0.00")]))},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": RIS(EKSI_SIFIR),
     "expected": SONUC(S4 + YENI, EK(EKSI_SIFIR, [("0", "500.00")] * 4))},
    {"id": "rate-forms", "case": "edge", "covers": ["rate-forms"], "oracle": "rate-forms", "input": RIS(BICIM),
     "expected": SONUC(S4 + YENI, EK(BICIM, [("0.25", "12500.00"), ("0.5", "1500.00"), ("0", "1000.00"),
                                             ("-0.02", "980.00"), ("10", "11000.00"), ("100", "101000.00"),
                                             ("-0.5", "500.00"), ("1.5", "2500.00")]))},
    {"id": "untouched-columns", "case": "edge", "covers": ["duplicate-rows", "untouched-columns"],
     "oracle": "untouched-columns", "input": RIS(DOKUNMA, sutunlar=S6),
     "expected": SONUC(S6 + YENI, EK(DOKUNMA, [("0.05", "1050.00"), ("0.05", "1050.00"), ("0.02", "2040.00"),
                                               ("0.05", "1050.00")]))},
    {"id": "column-name-exact", "case": "edge", "covers": ["column-name-exact"], "oracle": "column-name-exact",
     "input": RI(T(ADLAR, AD_SATIR), 2, " ", "Endeks", "t"),
     "expected": SONUC(ADLAR + YENI, EK(AD_SATIR, [("0.1", "440.00")]))},
    {"id": "large-rate", "case": "edge", "covers": ["large-rate"], "oracle": "large-rate", "input": RIS(GENIS),
     "expected": SONUC(S4 + YENI, EK(GENIS, [(N, "1" + "0" * 24 + ".00"), ("3", "400.00")]))},
    # önkoşullar ve şema
    {"id": "rent-empty-later-row", "case": "invalid", "oracle": "sozlesme",
     "input": RIS([["X", "1000", "0.1", "0.2"], ["Y", "", "0.1", "0.2"]])},
    {"id": "index-percent", "case": "invalid", "oracle": "sozlesme", "input": TEK("1000", "25%", "0.25")},
    {"id": "index-leading-space", "case": "invalid", "oracle": "sozlesme", "input": TEK("1000", " 0.25", "0.25")},
    {"id": "index-exponent", "case": "invalid", "oracle": "sozlesme", "input": TEK("1000", "2.5e-1", "0.25")},
    {"id": "new-rent-exists", "case": "invalid", "covers": ["column-name-exact"], "oracle": "sozlesme",
     "input": RIS([["X", "1000", "0.1", "0.2", "1100"]], sutunlar=S4 + ["new_rent"])},
    {"id": "same-index-cap-name", "case": "invalid", "oracle": "sozlesme",
     "input": RIS([["X", "1000", "0.1", "0.2"]], tavan="endeks")},
    {"id": "rent-name-trailing-space", "case": "invalid", "covers": ["column-name-exact"], "oracle": "sozlesme",
     "input": RIS([["X", "1000", "0.1", "0.2"]], kira="kira ")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**TEK("1000", "0.1", "0.2"), "cap_rate": "0.25"}},
]
