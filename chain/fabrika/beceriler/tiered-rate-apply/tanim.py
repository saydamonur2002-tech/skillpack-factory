from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "tiered-rate-apply"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Apply a user-supplied block (tiered) rate table to a quantity column, exactly, and append the charge "
            "rounded half-up as a new column of the shared table. Use it for tiered utility or volume pricing.")
GOVDE = (
    "Her satırda `quantity_column` miktarına istekte verilen kademe tablosunu (`tiers`) uygular ve kademeli tutarı "
    "(her kademeye düşen miktar × o kademenin birim fiyatı, kademeler üzerinden toplam) `output_column` adıyla "
    "tablonun sonuna ekler. Diğer sütunlar ve satır sırası değişmez. Gömülü tarife yoktur; tarife tamamen "
    "kullanıcıdan gelir. Kapsam dışı: sabit bedel, vergi, gün oranlaması, sezon/saat tarifesi, birim dönüşümü.\n\n"
    "Girdi: `table`, `quantity_column`, `tiers`, `output_column`, `decimals` (0–8 JSON tam sayısı); beşi de "
    "zorunlu, başka alan yok. Her kademe nesnesinde yalnız `up_to` ve `price` bulunur.\n\n"
    "- `tiers` en az 1 öğelidir. `up_to` birikimli üst sınırdır (genişlik değil). Son öğenin `up_to` değeri JSON "
    "`null`'dır (sınırsız); diğerleri ondalık metin, > 0 ve bir öncekinden sayısal değerce kesin büyüktür (`100` ile "
    "`100.0` eşittir → geçersiz). Tek öğeli tablo düz fiyattır. `price` ondalık metin ve ≥ 0'dır; fiyatların "
    "artan olması gerekmez. `tiers` ve `decimals` satır olmasa da doğrulanır.\n"
    "- Miktar q ondalık metin ve q ≥ 0'dır; tek bir eksi hücre bütün girdiyi geçersiz kılar; `-0` sıfırdır.\n"
    "- Kademe i (b(i−1), bi] aralığını kapsar (alt sınır hariç, üst sınır dahil); mi = max(0, min(q, bi) − b(i−1)), "
    "tutar = Σ mi × pi; q = 0 → 0.\n"
    "- Tutar kesin kesirle hesaplanır, sonda bir kez `decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) "
    "yuvarlanır ve tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise noktasız); `-0` yazılmaz. Yuvarlanmış "
    "tutarın tam kısmı 32 basamağı aşarsa (≥ 10^32) bütün girdi geçersizdir.\n"
    "- Satırlar bağımsızdır: aynı ad birden çok satırda geçse de her satır ayrı ücretlendirilir.\n\n"
    "Önkoşullar: ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç). `quantity_column` tabloda "
    "vardır, `output_column` tabloda yoktur; ad eşleşmesi birebir ve harf duyarlıdır. Adı geçmeyen sütunlar "
    "denetlenmez ve aynen taşınır. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: "
    "yalnız `output_column` adı eklenir.")
KADEME = {
    "type": "object", "additionalProperties": False, "required": ["up_to", "price"],
    "properties": {"up_to": {"type": ["string", "null"], "pattern": ONDALIK},
                   "price": {"type": "string", "pattern": ONDALIK}},
}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "quantity_column", "tiers", "output_column", "decimals"],
    "description": "Tablo, miktar sütunu, kademe tablosu (birikimli üst sınır ve birim fiyat), yeni sütun adı ve "
                   "kesir basamağı.",
    "properties": {
        "table": TABLO, "quantity_column": SUTUN_ADI, "output_column": SUTUN_ADI,
        "tiers": {"type": "array", "minItems": 1, "items": KADEME},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["declining-block", "flat-rate", "increasing-block"]
SINIRLAR = ["decimals-range", "first-up-to", "fraction-digits-max", "integer-digits-max", "no-rows",
            "tier-boundary", "tier-count", "zero-price", "zero-quantity"]
UCLAR = ["decimal-forms", "half-up-tie", "independent-rows", "name-matching", "negative-zero", "not-a-tie",
         "strict-increase", "unnamed-columns"]
KAPSAM = {
    "increasing-block": "Üç kademe 0–100 × 0.5, 100–300 × 0.8, 300 üstü × 1.2 (artan blok); sınırda tam eşitlik.",
    "declining-block": "Azalan blok: 0–50 × 2, 50–150 × 1.5, 150 üstü × 1; fiyatların artması gerekmez.",
    "flat-rate": "Tek sınırsız kademe düz fiyattır; `decimals` 0 ile tam yarılar sıfırdan uzağa.",
    "tier-boundary": "q = 100 ve 300 sınırda; hemen altı (99.99999999, 299.99999999) ve hemen üstü (100.00000001, "
                     "300.00000001) tutarı sürekli değiştirir.",
    "tier-count": "Tek öğeli kademe tablosu geçerli; boş `tiers` (`[]`) INVALID_INPUT.",
    "first-up-to": "İlk `up_to` 0.00000001 geçerli; `0` ve `-0` (> 0 değil) INVALID_INPUT.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9, -1 ve alanın yokluğu INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı tutar geçerli; çarpımla ya da yuvarlamayla 10^32'ye ulaşan tutar "
                          "INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı miktar, sınır ve fiyat kesin çarpılır (1e-16 payı yarıyı belirler); "
                           "9 kesir basamaklı miktar INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız `output_column` eklenir; bozuk `tiers` satırsız tabloda da INVALID_INPUT.",
    "zero-quantity": "q `0`, `-0`, `0.00000000`, `-0.0` → `0.00`; `-0.00000001` INVALID_INPUT.",
    "zero-price": "Fiyat `0` ve `0.00` (ücretsiz kademe) geçerli; `-0.00000001` INVALID_INPUT.",
    "half-up-tie": "Tam yarı sıfırdan uzağa: 0.125 → 0.13, 0.005 → 0.01, 2.5 → 3, 0.5 → 1.",
    "not-a-tie": "Yarıya çok yakın ama yarı olmayan tutarlar (0.12499999, 0.12500001) en yakına.",
    "strict-increase": "Genişliği 0.00000001 olan kademe geçerli; azalan `up_to` ya da `100` ile `100.0` "
                       "INVALID_INPUT.",
    "decimal-forms": "`0100`, `100.000`, `00.5`, `0100.0`, `00.8` gibi yazımlar sayısal değeriyle kullanılır; "
                     "hücreler olduğu gibi kalır.",
    "negative-zero": "`-0` miktar ve `-0` fiyat sıfırdır; çıkışta `-0.00` yazılmaz.",
    "independent-rows": "Aynı ad iki satırda: her satır kademe tablosuna baştan uygulanır, toplanmaz.",
    "name-matching": "Yalnız boşluktan oluşan ad (`\" \"`) eşlenir; `Tutar` ile `tutar` farklıdır; `KWH` ile `kwh` "
                     "eşleşmez.",
    "unnamed-columns": "Adı geçmeyen sütunlarda boş ya da sayı olmayan hücreler denetlenmez ve aynen taşınır.",
}
ORNEK_GECERLI = "increasing-block"
ORNEK_GECERSIZ = "quantity-negative"
OGRETI = ("Kademe tablosundaki `up_to` birikimli üst sınırdır. Miktar ardışık bloklara bölünür; her bloğa düşen "
          "miktar yalnız o bloğun fiyatıyla çarpılır ve çarpımlar toplanır. Tutar kesin kesirle hesaplanır, en sonda "
          "bir kez yarımda sıfırdan uzağa yuvarlanır. Sınırdaki miktar alttaki kademeye aittir; tutar sınırda "
          "süreklidir. Eksi miktar ya da kesin artmayan sınırlar bütün girdiyi reddeder.")
KAYNAK = ("Blok (kademeli) tarife genel tanımı: tüketim ardışık bloklara bölünür, her blok kendi birim fiyatıyla "
          "ücretlendirilir (ABD Enerji Bilgi İdaresi EIA yayınlarındaki \"block rate\" yapısı; kamu malı). Tarife "
          "değeri alınmamıştır. Beklenen tutarlar beceri koşusundan önce elle, her satır için kademe payları tek tek "
          "yazılarak hesaplandı; yalnız aritmetik denetimi için `fractions.Fraction` ile ayrıca çarpıldı ve "
          "yuvarlandı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: her satırda q, sınırlara göre kademelere bölündü (mi = max(0, min(q, bi) − b(i−1))), Σ mi × pi
kesin olarak toplandı, sonra `decimals` basamağında kalan kısım yarıyla karşılaştırıldı (tam yarıda sıfırdan uzağa).
Aritmetiğin doğruluğu ayrıca `fractions.Fraction` ile denetlendi.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da çıkarımla bağlanan noktalar):
- `-0` her ondalık metin için sıfırdır (sözleşmenin ortak kuralı); bu yüzden `-0` fiyat ≥ 0 koşulunu sağlar,
  `-0` ilk `up_to` ise > 0 koşulunu sağlamaz. `-0.0`, `-0.00` da sıfır sayıldı.
- Baştaki/sondaki sıfırlı yazımlar (`0100`, `100.000`, `00.8`) desene uyar ve sayısal değeriyle kullanılır.
- `decimals` için JSON `2.0` geçersiz vektörü yazılmadı: vectors.json JCS ile yazıldığından `2.0` `2` olur ve girdi
  geçerli hâle gelir. Sözleşme `2.0`'ı geçersiz sayar; bu yalnız ham JSON düzeyinde sınanabilir.
- Hangi kademeye ait olduğu (sınır kuralı) tutarı değiştirmediğinden çıktıdan ayrıca sınanamaz; yalnız tutarın
  sınırın iki yanında sürekli olduğu sınandı.

## increasing-block
Sözleşme Örnek 1. Kademeler 0–100 × 0.5, 100–300 × 0.8, 300 üstü × 1.2; decimals 2.
A 0 → 0.00. B 100 (sınır) → 100 × 0.5 = 50 → 50.00. C 100.5 → 50 + 0.5 × 0.8 = 50.4 → 50.40.
D 250 → 50 + 150 × 0.8 = 170 → 170.00. E 300 (sınır) → 50 + 200 × 0.8 = 210 → 210.00.
F 450.25 → 210 + 150.25 × 1.2 = 210 + 180.3 = 390.3 → 390.30.

## declining-block
Kademeler 0–50 × 2, 50–150 × 1.5, 150 üstü × 1; decimals 2.
30 → 60 → 60.00. 50 → 100 → 100.00. 120 → 100 + 70 × 1.5 = 205 → 205.00. 150 → 100 + 100 × 1.5 = 250 → 250.00.
200.4 → 250 + 50.4 × 1 = 300.4 → 300.40.

## flat-rate
Sözleşme Örnek 3. Tek kademe {null, 2.5}; decimals 0. 1 → 2.5 → 3; 3 → 7.5 → 8; 0.2 → 0.5 → 1 (tam yarılar
sıfırdan uzağa); -0 → 0 → 0. İki K satırı ayrı ücretlendirilir (toplansaydı 4 × 2.5 = 10 tek değer olurdu).

## tier-boundary
Kademeler 0–100 × 1, 100–300 × 3, 300 üstü × 7; decimals 8.
99.99999999 → 99.99999999. 100 → 100.00000000. 100.00000001 → 100 + 0.00000001 × 3 = 100.00000003.
299.99999999 → 100 + 199.99999999 × 3 = 100 + 599.99999997 = 699.99999997. 300 → 100 + 600 = 700.00000000.
300.00000001 → 700 + 0.00000001 × 7 = 700.00000007.

## decimals-range
Örnek 1 kademeleri, decimals 0: 100.5 → 50.4 → 50; 101 → 50 + 0.8 = 50.8 → 51; 450.25 → 390.3 → 390;
1 → 0.5 → 1 (tam yarı); 3 → 1.5 → 2 (tam yarı). Nokta yazılmaz. decimals 9 ve -1 aralık dışı, decimals alanı
yok → INVALID_INPUT. (decimals 8 tier-boundary ve fraction-digits-max vektörlerinde.)

## integer-digits-max
N = 32 dokuz = 10^32 − 1. Tek kademe {null, 1}, decimals 0: N → N (32 basamak); N.4 → N (0.4 < 0.5).
Geçersiz: N × 10 = 10^33 − 10 (33 basamak); ilk satır 1 geçerli olsa da bütün girdi INVALID_INPUT.
Geçersiz: N.5 × 1 = N.5 → half_up → 10^32 (33 basamak) → INVALID_INPUT.

## fraction-digits-max
Kademeler {0.00000001, 0.00000001}, {null, 2.00000001}; decimals 8. a = 0.00000001.
q 0.00000001 → a × a = 1e-16 → 0.00000000.
q 1.00000001 → 1e-16 + (1.00000001 − a) × 2.00000001 = 2.00000001 + 1e-16 → 2.00000001.
q 0.5 → 1e-16 + 0.49999999 × 2.00000001 = 1e-16 + 0.99999998 + 0.0000000049999999 = 0.999999985 tam yarı →
0.99999999. (1. kademenin 1e-16 payı atlanırsa 0.9999999849999999 → 0.99999998 olurdu; ara yuvarlama yanlış verir.)
İlk up_to 0.00000001 > 0 → geçerli (first-up-to). Miktar 1.000000001 (9 kesir basamağı) → INVALID_INPUT.

## no-rows
Örnek 1, rows [] → columns abone, kwh, tutar; rows []. Satırsız tabloda ortadaki kademe up_to null →
INVALID_INPUT.

## zero-quantity
Örnek 1 kademeleri, decimals 2: 0, -0, 0.00000000, -0.0 → 0.00 (−0.00 değil). 0.01 → 0.005 tam yarı → 0.01.
Miktar -0.00000001 → eksi → INVALID_INPUT.

## zero-price
Kademeler 0–10 × 0, 10–20 × 1.5, 20 üstü × 0.00; decimals 2. 5 → 0 → 0.00; 10 → 0.00; 15 → 5 × 1.5 = 7.5 → 7.50;
20 → 15 → 15.00; 1000 → 15 + 980 × 0 = 15 → 15.00; 10.00000001 → 0.000000015 → 0.00.
Fiyat -0.00000001 → INVALID_INPUT.

## half-up-tie
Sözleşme Örnek 2. Kademeler 0–50 × 0.125, 50 üstü × 0.3333; decimals 2. 1 → 0.125 → 0.13; 50 → 6.25;
51 → 6.25 + 0.3333 = 6.5833 → 6.58; 0.04 → 0.005 → 0.01; 120 → 6.25 + 70 × 0.3333 = 29.581 → 29.58.
not sütunundaki boş hücreler denetlenmez.

## not-a-tie
Tek kademe {null, 1}; decimals 2. 0.12499999 → 0.12; 0.12500001 → 0.13; 0.13499999 → 0.13; 0.00499999 → 0.00.

## strict-increase
Kademeler 0–100 × 1, 100–100.00000001 × 1000, üstü × 2; decimals 8. 100 → 100.00000000 (2. kademeye 0);
100.00000001 → 100 + 0.00000001 × 1000 = 100.00001000; 101 → 100.00001 + 0.99999999 × 2 = 102.00000998.
up_to 300 sonra 100 (azalan) ve 100 sonra 100.0 (eşit değer) → INVALID_INPUT.

## decimal-forms
Kademeler {0100.0, 0.50}, {300.00000000, 00.8}, {null, 1.20} = Örnek 1; decimals 2. q 0100 → 50.00;
100.000 → 50.00; 00.5 → 0.25; 0300.0 → 210.00; 450.250 → 390.30. Miktar hücreleri olduğu gibi kalır.

## negative-zero
Kademeler 0–10 × -0 (= 0), 10 üstü × 2; decimals 2. -0 → 0.00; -0.00 → 0.00; 5 → 5 × 0 → 0.00; 12 → 2 × 2 =
4 → 4.00. İlk up_to -0 (= 0, > 0 değil) → INVALID_INPUT.

## independent-rows
Sütunlar " " (miktar), tutar, abone; output_column Tutar (tutar'dan farklı, harf duyarlı). Örnek 1 kademeleri,
decimals 2. A 200 → 50 + 100 × 0.8 = 130 → 130.00; A 200 → 130.00 (ayrı; toplu 400 olsaydı 330); B 50 → 25.00.
tutar ve abone sütunlarındaki x, boş, abc denetlenmez.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
K = lambda ust, fiyat: {"up_to": ust, "price": fiyat}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731


def B(tablo, miktar, kademeler, ondalik, cikis="tutar"):
    return {"table": tablo, "quantity_column": miktar, "tiers": kademeler, "output_column": cikis,
            "decimals": ondalik}


N = "9" * 32
K1 = [K("100", "0.5"), K("300", "0.8"), K(None, "1.2")]
ORNEK1 = [["A", "0"], ["B", "100"], ["C", "100.5"], ["D", "250"], ["E", "300"], ["F", "450.25"]]
AK = ["abone", "kwh"]
AKT = ["abone", "kwh", "tutar"]


def O1(**degisen):
    girdi = B(T(AK, ORNEK1), "kwh", K1, 2)
    girdi.update(degisen)
    return girdi


def O1_HUCRE(deger):
    satirlar = [list(s) for s in ORNEK1]
    satirlar[3][1] = deger
    return O1(table=T(AK, satirlar))


def O1_KADEME(kademeler):
    return O1(tiers=kademeler)


ORNEK2 = [["1", ""], ["50", "x"], ["51", ""], ["0.04", ""], ["120", ""]]
ORNEK3 = [["K", "1"], ["K", "3"], ["L", "0.2"], ["M", "-0"]]
AZALAN = [["S1", "30"], ["S2", "50"], ["S3", "120"], ["S4", "150"], ["S5", "200.4"]]
SINIR = [["99.99999999"], ["100"], ["100.00000001"], ["299.99999999"], ["300"], ["300.00000001"]]
SIFIR0 = [["100.5"], ["101"], ["450.25"], ["1"], ["3"]]
KESIR = [["0.00000001"], ["1.00000001"], ["0.5"]]
SIFIRQ = [["0"], ["-0"], ["0.00000000"], ["-0.0"], ["0.01"]]
BEDAVA = [["5"], ["10"], ["15"], ["20"], ["1000"], ["10.00000001"]]
YAKIN = [["0.12499999"], ["0.12500001"], ["0.13499999"], ["0.00499999"]]
DAR = [["100"], ["100.00000001"], ["101"]]
BICIM = [["0100"], ["100.000"], ["00.5"], ["0300.0"], ["450.250"]]
EKSI0 = [["-0"], ["-0.00"], ["5"], ["12"]]
ADLAR = [["200", "x", "A"], ["200", "", "A"], ["50", "abc", "B"]]
Q = ["q"]
QT = ["q", "tutar"]

VEKTORLER = [
    # bölümler
    {"id": "increasing-block", "case": "typical", "covers": ["increasing-block", "tier-boundary"],
     "oracle": "increasing-block", "input": O1(),
     "expected": SONUC(AKT, EK(ORNEK1, ["0.00", "50.00", "50.40", "170.00", "210.00", "390.30"]))},
    {"id": "declining-block", "case": "typical", "covers": ["declining-block"], "oracle": "declining-block",
     "input": B(T(["sayac", "m3"], AZALAN), "m3", [K("50", "2"), K("150", "1.5"), K(None, "1")], 2, "bedel"),
     "expected": SONUC(["sayac", "m3", "bedel"], EK(AZALAN, ["60.00", "100.00", "205.00", "250.00", "300.40"]))},
    {"id": "flat-rate", "case": "typical",
     "covers": ["decimals-range", "flat-rate", "half-up-tie", "independent-rows", "negative-zero", "tier-count"],
     "oracle": "flat-rate", "input": B(T(["ad", "q"], ORNEK3), "q", [K(None, "2.5")], 0, "t"),
     "expected": SONUC(["ad", "q", "t"], EK(ORNEK3, ["3", "8", "1", "0"]))},
    # sınırlar
    {"id": "tier-boundary", "case": "boundary", "covers": ["decimals-range", "tier-boundary"],
     "oracle": "tier-boundary", "input": B(T(Q, SINIR), "q", [K("100", "1"), K("300", "3"), K(None, "7")], 8),
     "expected": SONUC(QT, EK(SINIR, ["99.99999999", "100.00000000", "100.00000003", "699.99999997",
                                      "700.00000000", "700.00000007"]))},
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range", "input": B(T(Q, SIFIR0), "q", K1, 0),
     "expected": SONUC(QT, EK(SIFIR0, ["50", "51", "390", "1", "2"]))},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": B(T(Q, [[N], [N + ".4"]]), "q", [K(None, "1")], 0),
     "expected": SONUC(QT, [[N, N], [N + ".4", N]])},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["first-up-to", "fraction-digits-max"],
     "oracle": "fraction-digits-max",
     "input": B(T(Q, KESIR), "q", [K("0.00000001", "0.00000001"), K(None, "2.00000001")], 8),
     "expected": SONUC(QT, EK(KESIR, ["0.00000000", "2.00000001", "0.99999999"]))},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": O1(table=T(AK, [])), "expected": SONUC(AKT, [])},
    {"id": "zero-quantity", "case": "boundary", "covers": ["negative-zero", "zero-quantity"],
     "oracle": "zero-quantity", "input": B(T(Q, SIFIRQ), "q", K1, 2),
     "expected": SONUC(QT, EK(SIFIRQ, ["0.00", "0.00", "0.00", "0.00", "0.01"]))},
    {"id": "zero-price", "case": "boundary", "covers": ["zero-price"], "oracle": "zero-price",
     "input": B(T(Q, BEDAVA), "q", [K("10", "0"), K("20", "1.5"), K(None, "0.00")], 2),
     "expected": SONUC(QT, EK(BEDAVA, ["0.00", "0.00", "7.50", "15.00", "15.00", "0.00"]))},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie", "unnamed-columns"], "oracle": "half-up-tie",
     "input": B(T(["m3", "not"], ORNEK2), "m3", [K("50", "0.125"), K(None, "0.3333")], 2, "bedel"),
     "expected": SONUC(["m3", "not", "bedel"], EK(ORNEK2, ["0.13", "6.25", "6.58", "0.01", "29.58"]))},
    {"id": "not-a-tie", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": B(T(Q, YAKIN), "q", [K(None, "1")], 2),
     "expected": SONUC(QT, EK(YAKIN, ["0.12", "0.13", "0.13", "0.00"]))},
    {"id": "narrow-tier", "case": "edge", "covers": ["strict-increase"], "oracle": "strict-increase",
     "input": B(T(Q, DAR), "q", [K("100", "1"), K("100.00000001", "1000"), K(None, "2")], 8),
     "expected": SONUC(QT, EK(DAR, ["100.00000000", "100.00001000", "102.00000998"]))},
    {"id": "decimal-forms", "case": "edge", "covers": ["decimal-forms"], "oracle": "decimal-forms",
     "input": B(T(Q, BICIM), "q", [K("0100.0", "0.50"), K("300.00000000", "00.8"), K(None, "1.20")], 2),
     "expected": SONUC(QT, EK(BICIM, ["50.00", "50.00", "0.25", "210.00", "390.30"]))},
    {"id": "negative-zero", "case": "edge", "covers": ["negative-zero"], "oracle": "negative-zero",
     "input": B(T(Q, EKSI0), "q", [K("10", "-0"), K(None, "2")], 2),
     "expected": SONUC(QT, EK(EKSI0, ["0.00", "0.00", "0.00", "4.00"]))},
    {"id": "independent-rows", "case": "edge", "covers": ["independent-rows", "name-matching", "unnamed-columns"],
     "oracle": "independent-rows", "input": B(T([" ", "tutar", "abone"], ADLAR), " ", K1, 2, "Tutar"),
     "expected": SONUC([" ", "tutar", "abone", "Tutar"], EK(ADLAR, ["130.00", "130.00", "25.00"]))},
    # geçersiz: miktar hücresi
    {"id": "quantity-negative", "case": "invalid", "oracle": "sozlesme", "input": O1_HUCRE("-5")},
    {"id": "quantity-negative-tiny", "case": "invalid", "covers": ["zero-quantity"], "oracle": "sozlesme",
     "input": O1_HUCRE("-0.00000001")},
    {"id": "quantity-empty", "case": "invalid", "oracle": "sozlesme", "input": O1_HUCRE("")},
    {"id": "quantity-padded", "case": "invalid", "oracle": "sozlesme", "input": O1_HUCRE(" 100")},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": O1_HUCRE("1.000000001")},
    # geçersiz: kademe tablosu
    {"id": "tiers-empty", "case": "invalid", "covers": ["tier-count"], "oracle": "sozlesme", "input": O1_KADEME([])},
    {"id": "last-tier-bounded", "case": "invalid", "oracle": "sozlesme",
     "input": O1_KADEME([K("100", "0.5"), K("300", "0.8"), K("500", "1.2")])},
    {"id": "middle-tier-null", "case": "invalid", "oracle": "sozlesme",
     "input": O1_KADEME([K("100", "0.5"), K(None, "0.8"), K(None, "1.2")])},
    {"id": "up-to-decreasing", "case": "invalid", "covers": ["strict-increase"], "oracle": "sozlesme",
     "input": O1_KADEME([K("300", "0.5"), K("100", "0.8"), K(None, "1.2")])},
    {"id": "up-to-equal-value", "case": "invalid", "covers": ["decimal-forms", "strict-increase"],
     "oracle": "sozlesme", "input": O1_KADEME([K("100", "0.5"), K("100.0", "0.8"), K(None, "1.2")])},
    {"id": "first-up-to-zero", "case": "invalid", "covers": ["first-up-to"], "oracle": "sozlesme",
     "input": O1_KADEME([K("0", "0.5"), K("300", "0.8"), K(None, "1.2")])},
    {"id": "first-up-to-negative-zero", "case": "invalid", "covers": ["first-up-to", "negative-zero"],
     "oracle": "sozlesme", "input": O1_KADEME([K("-0", "0.5"), K("300", "0.8"), K(None, "1.2")])},
    {"id": "up-to-json-number", "case": "invalid", "oracle": "sozlesme",
     "input": O1_KADEME([K(100, "0.5"), K("300", "0.8"), K(None, "1.2")])},
    {"id": "tier-extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": O1_KADEME([{"up_to": "100", "price": "0.5", "unit": "kWh"}, K("300", "0.8"), K(None, "1.2")])},
    {"id": "price-negative-tiny", "case": "invalid", "covers": ["zero-price"], "oracle": "sozlesme",
     "input": O1_KADEME([K("100", "0.5"), K("300", "-0.00000001"), K(None, "1.2")])},
    {"id": "no-rows-bad-tiers", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": O1(table=T(AK, []), tiers=[K("100", "0.5"), K(None, "0.8"), K(None, "1.2")])},
    # geçersiz: adlar, decimals, sınır, şema
    {"id": "output-column-exists", "case": "invalid", "oracle": "sozlesme", "input": O1(output_column="kwh")},
    {"id": "quantity-column-case", "case": "invalid", "covers": ["name-matching"], "oracle": "sozlesme",
     "input": O1(quantity_column="KWH")},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": O1(decimals=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": O1(decimals=-1)},
    {"id": "decimals-missing", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": {k: v for k, v in O1().items() if k != "decimals"}},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(Q, [["1"], [N]]), "q", [K(None, "10")], 2)},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": B(T(Q, [[N + ".5"]]), "q", [K(None, "1")], 0)},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme", "input": O1(mode="block")},
]
