from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "resistor-color-code"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Decode 4, 5 or 6 band resistor color codes into exact ohms, tolerance percent and temperature "
            "coefficient, appended as three new columns of the shared table. Use it for incoming part checks.")
GOVDE = (
    "Her satırda `bands_column` hücresindeki 4, 5 ya da 6 bantlı direnç renk kodunu ohm değerine, toleransa (%) ve "
    "6 bantta sıcaklık katsayısına (ppm/K) çevirir; üç değeri `ohms_column`, `tolerance_column`, `tempco_column` "
    "adlarıyla tablonun sonuna bu sırayla ekler. Diğer sütunlar ve satır sırası değişmez.\n\n"
    "Girdi: `table`, `bands_column`, `ohms_column`, `tolerance_column`, `tempco_column`; beşi de zorunlu, başka "
    "alan yok. `bands_column` tabloda vardır; üç çıkış adı birbirinden farklıdır ve tabloda yoktur.\n\n"
    "- Hücre: renk adları okuma sırasıyla, tek `-` ile ayrılmış; sabit küme, İngilizce, küçük harf: `black`, "
    "`brown`, `red`, `orange`, `yellow`, `green`, `blue`, `violet`, `grey`, `gray` (eş ad), `white`, `gold`, "
    "`silver`, `none`. Birebir dizgi eşitliği: kırpma ve harf dönüştürme yok; büyük harf, boşluk, başka ayraç, boş "
    "parça ya da boş hücre geçersizdir. Ters okuma denenmez.\n"
    "- Düzen: 4 bant = rakam, rakam, çarpan, tolerans; 5 bant = üç rakam, çarpan, tolerans; 6 bant = 5 bant + "
    "sıcaklık katsayısı. Başka bant sayısı geçersizdir.\n"
    "- Tablo: rakam black 0 … white 9; çarpan black 1, brown 10, … grey 10^8, white 10^9, gold 0.1, silver 0.01; "
    "tolerans brown 1, red 2, orange 0.05, yellow 0.02, green 0.5, blue 0.25, violet 0.1, grey 0.01, gold 5, "
    "silver 10, none 20; sıcaklık katsayısı black 250, brown 100, red 50, orange 15, yellow 25, green 20, blue 10, "
    "violet 5, grey 1.\n"
    "- Geçersiz konumlar: rakam bandında gold, silver, none; 1. bantta black; çarpan bandında none; tolerans "
    "bandında black, white; sıcaklık katsayısı bandında white, gold, silver, none.\n"
    "- Hesap: ohm = rakamların yan yana yazıldığı sayı × çarpan, kesin ondalık (0.1 – 999000000000). Üç değer en "
    "kısa ondalık biçimde yazılır (sondaki kesir sıfırları ve boş nokta atılır; birim, önek, `%` yok). 4 ve 5 "
    "bantta sıcaklık katsayısı hücresi boş dizgidir.\n\n"
    "Önkoşullar: her satır başlık genişliğindedir; ad eşleşmesi birebirdir (yalnız boşluklu ad geçerlidir). Kurala "
    "uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız üç sütun adı eklenir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "bands_column", "ohms_column", "tolerance_column", "tempco_column"],
    "description": "Tablo, renk kodu sütununun adı ve ohm, tolerans, sıcaklık katsayısı için üç yeni sütun adı.",
    "properties": {
        "table": TABLO, "bands_column": SUTUN_ADI, "ohms_column": SUTUN_ADI, "tolerance_column": SUTUN_ADI,
        "tempco_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["five-band", "four-band", "six-band"]
SINIRLAR = ["band-count", "leading-digit", "no-rows", "value-range"]
UCLAR = ["black-inner-digits", "exact-names", "exact-spelling", "fractional-multiplier", "grey-gray",
         "position-colors", "tolerance-none"]
KAPSAM = {
    "four-band": "4 bant: iki rakam, çarpan, tolerans; bütün çarpan ve tolerans renkleri ayrı vektörlerde; "
                 "sıcaklık katsayısı hücresi boş.",
    "five-band": "5 bant: üç rakam, çarpan, tolerans; sıcaklık katsayısı hücresi boş.",
    "six-band": "6 bant: 5 bant + sıcaklık katsayısı; dokuz geçerli sıcaklık katsayısı rengi.",
    "band-count": "4, 5 ve 6 bant geçerli; 3 bant ve 7 bant INVALID_INPUT.",
    "value-range": "En küçük `0.1` (brown-black-silver-silver) ve en büyük `999000000000` (white-white-white-"
                   "white-grey/gray); 4 bantta en büyük `99000000000`.",
    "leading-digit": "1. bant brown geçerli (en küçük değerlerde); 1. bant black 4 ve 6 bantta INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız üç çıkış sütun adı eklenir, `rows` boş.",
    "grey-gray": "`grey` ve `gray` her konumda aynı renk (rakam 8, çarpan 10^8, tolerans 0.01, katsayı 1).",
    "fractional-multiplier": "gold ×0.1 ve silver ×0.01 çarpanlı kesin ondalık sonuçlar, en kısa yazım "
                             "(`1.0` → `1`, `100 × 0.1` → `10`).",
    "black-inner-digits": "2. ve 3. rakam bandında black (0) geçerli.",
    "tolerance-none": "Tolerans bandında `none` 4, 5 ve 6 bantta %20.",
    "exact-names": "Ad eşleşmesi birebir: yalnız boşluklu ad, harf büyüklüğü ya da sondaki boşlukla ayrılan "
                   "çıkış adları geçerli; adı geçmeyen sütunda boş hücre; yinelenen kod satırları ayrı ayrı.",
    "exact-spelling": "Büyük harf, tire çevresinde ya da sonda boşluk, boşluk ayraç, boş parça, boş hücre ve "
                      "tabloda olmayan renk (`purple`) INVALID_INPUT.",
    "position-colors": "Konumda geçersiz renkler: rakamda gold/silver/none, çarpanda none, toleransta "
                       "black/white, sıcaklık katsayısında white/gold/silver/none INVALID_INPUT.",
}
ORNEK_GECERLI = "four-band"
ORNEK_GECERSIZ = "leading-black-four"
OGRETI = ("Renk kodu konumsaldır: bant sayısı düzeni belirler, her renk yalnız kendi konumundaki anlamıyla okunur. "
          "Rakamlar yan yana yazılıp çarpanla kesin çarpılır; tolerans ve sıcaklık katsayısı tablodan doğrudan "
          "okunur. Yazımda sondaki kesir sıfırları atılır. Konumda geçersiz tek bir renk ya da yanlış yazılmış tek "
          "bir hücre bütün girdiyi reddeder.")
KAYNAK = ("Renk → rakam, çarpan ve tolerans eşlemesi: MIL-STD-1285 (ABD hükümeti belgesi, kamu malı) ve IEC 60062 "
          "kod düzeni; turuncu, sarı, gri tolerans ve sıcaklık katsayısı renkleri sözleşmenin normatif tablosundan. "
          "Beklenen değerler beceri koşusundan önce elle, rakamlar yan yana yazılıp çarpanla çarpılarak bulundu; "
          "beceri kodu kullanılmadı. Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: rakam bantlarının rakamları yan yana yazılır (N), ohm = N × çarpan (kesin); tolerans ve sıcaklık
katsayısı sözleşmenin normatif tablosundan okunur. Değerler en kısa ondalık biçimde yazılır. 4 ve 5 bantta sıcaklık
katsayısı hücresi `""`. Sütunlar aksi yazılmadıkça ref, bands; çıkış adları ohm, tol, tc.

Varsayımlar: yok; her beklenti sözleşmenin açık bir maddesine dayanır.

Sözleşmenin sessiz kaldığı ya da vektörle ifade edilemeyen noktalar (bunlar için vektör yazılmadı):
- ASCII dışı karakterler (ör. sekme, bölünmez boşluk, Unicode tire) ayrıca anılmıyor; genel "birebir dizgi
  eşitliği" kuralı gereği geçersiz olmalılar ama ayrı vektör yazılmadı.
- Değer aralığının dışı geçerli renklerle kurulamaz (en küçük ve en büyük değer tablonun uçları); "hemen dışı"
  yalnız tabloda olmayan renk (`purple`) ve konumda geçersiz renkle sınandı.
- Yinelenen JSON anahtarı (`INVALID_JSON`) sözlük vektörle ifade edilemiyor.

## four-band
R1 yellow-violet-red-gold: 47 × 100 = 4700; gold → 5. R2 red-red-brown-brown: 22 × 10 = 220; brown → 1.
R3 brown-black-orange-silver: 10 × 1000 = 10000; silver → 10. R4 green-blue-yellow-red: 56 × 10000 = 560000; red → 2.
R5 orange-white-green-green: 39 × 100000 = 3900000; green → 0.5. R6 violet-grey-blue-blue: 78 × 1000000 = 78000000;
blue → 0.25. `not` sütunu (boş hücreler dahil) denetlenmez. tc hepsinde boş.

## four-band-multipliers
brown-black-X-gold, N = 10, tolerans 5: black 10, brown 100, red 1000, orange 10000, yellow 100000, green 1000000,
blue 10000000, violet 100000000, grey 1000000000, gray 1000000000, white 10000000000, gold 10 × 0.1 = 1.0 → `1`,
silver 10 × 0.01 = 0.10 → `0.1`.

## four-band-tolerances
brown-black-brown-X: 10 × 10 = 100. X: brown 1, red 2, orange 0.05, yellow 0.02, green 0.5, blue 0.25, violet 0.1,
grey 0.01, gray 0.01, gold 5, silver 10, none 20.

## five-band
brown-black-black-brown-brown: 100 × 10 = 1000; 1. orange-orange-violet-black-brown: 337 × 1 = 337; 1.
red-violet-green-red-green: 275 × 100 = 27500; 0.5. blue-grey-white-orange-blue: 689 × 1000 = 689000; 0.25.
yellow-violet-black-yellow-violet: 470 × 10000 = 4700000; 0.1. white-brown-red-green-grey: 912 × 100000 = 91200000;
0.01. green-red-orange-blue-orange: 523 × 1000000 = 523000000; 0.05. violet-yellow-blue-violet-yellow:
746 × 10000000 = 7460000000; 0.02. tc hepsinde boş.

## six-band
brown-black-black-brown-brown-brown: 1000; 1; 100. red-red-black-black-red-red: 220 × 1 = 220; 2; 50.
orange-white-white-gold-green-orange: 399 × 0.1 = 39.9; 0.5; 15. yellow-violet-black-silver-blue-yellow:
470 × 0.01 = 4.70 → 4.7; 0.25; 25. green-blue-black-red-violet-green: 560 × 100 = 56000; 0.1; 20.
blue-grey-brown-brown-grey-blue: 681 × 10 = 6810; 0.01; 10. violet-green-black-black-orange-violet: 750; 0.05; 5.
white-brown-black-green-yellow-grey: 910 × 100000 = 91000000; 0.02; 1. brown-black-black-black-brown-black: 100; 1;
250. grey-red-black-orange-gold-gray: 820 × 1000 = 820000; 5; 1. red-red-black-orange-silver-brown: 220000; 10; 100.

## band-count
3 bant `brown-black-red` ve 7 bant `brown-black-black-brown-brown-brown-brown` (ikinci satırda; ilk satır geçerli) →
INVALID_INPUT.

## value-range
En küçük: brown-black-silver-silver: 10 × 0.01 = 0.10 → `0.1`; 10. brown-black-black-silver-brown: 100 × 0.01 = 1.00 →
`1`; 1. brown-black-black-silver-brown-black: `1`; 1; 250.
En büyük: white-white-white-gold: 99 × 10^9 = 99000000000; 5. white-white-white-white-gray: 999 × 10^9 =
999000000000; 0.01. white-white-white-white-grey-gray: 999000000000; 0.01; 1.

## leading-digit
black-brown-red-gold (4 bant) ve black-red-red-red-red-red (6 bant) → INVALID_INPUT. brown ile başlayan en küçük
değerler value-range vektöründe geçerli.

## no-rows
columns [bands], rows [] → columns [bands, ohm, tol, tc], rows [].

## grey-gray
grey-red-black-gold: 82 × 1 = 82; 5. gray-red-black-gold: 82; 5. red-grey-gray-gray-grey: 288 × 10^8 = 28800000000;
0.01. brown-black-black-brown-gray-grey: 1000; 0.01; 1. brown-black-black-brown-grey-gray: 1000; 0.01; 1.

## fractional-multiplier
red-red-gold-gold: 22 × 0.1 = 2.2; 5. brown-black-gold-gold: 1.0 → `1`; 5. yellow-violet-silver-silver: 47 × 0.01 =
0.47; 10. red-black-silver-gold: 0.20 → `0.2`; 5. white-white-silver-gold: 0.99; 5. brown-black-black-gold-brown:
100 × 0.1 = 10.0 → `10`; 1. orange-orange-white-silver-violet: 339 × 0.01 = 3.39; 0.1. brown-red-black-silver-red:
120 × 0.01 = 1.20 → `1.2`; 2. white-white-white-silver-brown-red: 999 × 0.01 = 9.99; 1; 50.

## black-inner-digits
red-black-red-red: 20 × 100 = 2000; 2. red-black-black-red-red: 200 × 100 = 20000; 2. green-black-black-brown-green:
500 × 10 = 5000; 0.5. brown-black-black-black-brown-brown: 100; 1; 100. white-black-black-white-silver:
900 × 10^9 = 900000000000; 10.

## tolerance-none
brown-black-gold-none: 1; 20. yellow-violet-red-none: 4700; 20. brown-black-black-brown-none: 1000; 20.
brown-black-black-brown-none-red: 1000; 20; 50.

## exact-names
Sütunlar x, kod, y; çıkış adları ` ` (yalnız boşluk), `Kod` (büyük K, tablodaki `kod` değil), `kod ` (sondaki boşluk).
red-red-brown-gold iki satırda: 220; 5; "" (yinelenen kod ayrı ayrı). brown-black-black-brown-brown-red: 1000; 1; 50.
x ve y hücreleri (boş dahil) aynen taşınır.

## exact-spelling
İkinci satır (ilk satır yellow-violet-red-gold geçerli): `Brown-black-red-gold`, `brown - black - red - gold`,
`brown-black-red-gold ` (sondaki boşluk), `brown black red gold`, `brown--red-gold` (boş parça), `""`,
`yellow-purple-red-gold` → hepsi INVALID_INPUT.

## position-colors
İkinci satır: `gold-black-red-gold` (1. rakam gold), `brown-silver-red-gold` (2. rakam silver),
`brown-black-none-red-brown` (3. rakam none), `brown-black-none-gold` (çarpan none), `brown-black-red-black`
(tolerans black), `brown-black-black-red-white` (tolerans white), `brown-black-black-red-brown-white`, `…-gold`,
`…-silver`, `…-none` (sıcaklık katsayısı) → hepsi INVALID_INPUT.

## Ad ve şema koşulları
`ohms_column` = `bands` (tabloda var), `tolerance_column` = `tempco_column`, `bands_column` tabloda yok, fazladan
alan, eksik `tempco_column`, kısa satır → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
RB = ["ref", "bands"]
CIK = ["ref", "bands", "ohm", "tol", "tc"]


def RC(tablo, bands="bands", ohm="ohm", tol="tol", tc="tc"):
    return {"table": tablo, "bands_column": bands, "ohms_column": ohm, "tolerance_column": tol,
            "tempco_column": tc}


def SONUC(sutunlar, satirlar):
    return {"table": T(sutunlar, satirlar)}


def KODLAR(sonuclar):
    """[(kod, ohm, tol, tc)] → (girdi satırları, çıkış satırları); ref R1, R2, …"""
    girdi = [[f"R{i}", s[0]] for i, s in enumerate(sonuclar, 1)]
    cikis = [g + list(s[1:]) for g, s in zip(girdi, sonuclar)]
    return girdi, cikis


def GECERLI(vid, case, covers, sonuclar):
    girdi, cikis = KODLAR(sonuclar)
    return {"id": vid, "case": case, "covers": covers, "oracle": covers[0],
            "input": RC(T(RB, girdi)), "expected": SONUC(CIK, cikis)}


def KOTU(vid, kod, covers):
    return {"id": vid, "case": "invalid", "covers": covers, "oracle": "sozlesme",
            "input": RC(T(RB, [["R1", "yellow-violet-red-gold"], ["R2", kod]]))}


DORT = [["R1", "yellow-violet-red-gold", ""], ["R2", "red-red-brown-brown", "stok"],
        ["R3", "brown-black-orange-silver", ""], ["R4", "green-blue-yellow-red", "x"],
        ["R5", "orange-white-green-green", ""], ["R6", "violet-grey-blue-blue", "-"]]
DORT_SONUC = [["4700", "5", ""], ["220", "1", ""], ["10000", "10", ""], ["560000", "2", ""],
              ["3900000", "0.5", ""], ["78000000", "0.25", ""]]
CARPAN = [("black", "10"), ("brown", "100"), ("red", "1000"), ("orange", "10000"), ("yellow", "100000"),
          ("green", "1000000"), ("blue", "10000000"), ("violet", "100000000"), ("grey", "1000000000"),
          ("gray", "1000000000"), ("white", "10000000000"), ("gold", "1"), ("silver", "0.1")]
TOLERANS = [("brown", "1"), ("red", "2"), ("orange", "0.05"), ("yellow", "0.02"), ("green", "0.5"),
            ("blue", "0.25"), ("violet", "0.1"), ("grey", "0.01"), ("gray", "0.01"), ("gold", "5"),
            ("silver", "10"), ("none", "20")]
TC6 = "brown-black-black-red-brown-"
ADLAR = [["", "red-red-brown-gold", ""], ["?", "red-red-brown-gold", "abc"],
         ["", "brown-black-black-brown-brown-red", ""]]
VEKTORLER = [
    {"id": "four-band", "case": "typical", "covers": ["four-band"], "oracle": "four-band",
     "input": RC(T(["ref", "bands", "not"], DORT)),
     "expected": SONUC(["ref", "bands", "not", "ohm", "tol", "tc"],
                       [s + r for s, r in zip(DORT, DORT_SONUC)])},
    GECERLI("four-band-multipliers", "typical", ["four-band"],
            [(f"brown-black-{renk}-gold", ohm, "5", "") for renk, ohm in CARPAN]),
    GECERLI("four-band-tolerances", "typical", ["four-band", "tolerance-none"],
            [(f"brown-black-brown-{renk}", "100", tol, "") for renk, tol in TOLERANS]),
    GECERLI("five-band", "typical", ["five-band"], [
        ("brown-black-black-brown-brown", "1000", "1", ""), ("orange-orange-violet-black-brown", "337", "1", ""),
        ("red-violet-green-red-green", "27500", "0.5", ""), ("blue-grey-white-orange-blue", "689000", "0.25", ""),
        ("yellow-violet-black-yellow-violet", "4700000", "0.1", ""),
        ("white-brown-red-green-grey", "91200000", "0.01", ""),
        ("green-red-orange-blue-orange", "523000000", "0.05", ""),
        ("violet-yellow-blue-violet-yellow", "7460000000", "0.02", "")]),
    GECERLI("six-band", "typical", ["six-band"], [
        ("brown-black-black-brown-brown-brown", "1000", "1", "100"), ("red-red-black-black-red-red", "220", "2", "50"),
        ("orange-white-white-gold-green-orange", "39.9", "0.5", "15"),
        ("yellow-violet-black-silver-blue-yellow", "4.7", "0.25", "25"),
        ("green-blue-black-red-violet-green", "56000", "0.1", "20"),
        ("blue-grey-brown-brown-grey-blue", "6810", "0.01", "10"),
        ("violet-green-black-black-orange-violet", "750", "0.05", "5"),
        ("white-brown-black-green-yellow-grey", "91000000", "0.02", "1"),
        ("brown-black-black-black-brown-black", "100", "1", "250"),
        ("grey-red-black-orange-gold-gray", "820000", "5", "1"),
        ("red-red-black-orange-silver-brown", "220000", "10", "100")]),
    # sınırlar
    KOTU("band-count-three", "brown-black-red", ["band-count"]),
    KOTU("band-count-seven", "brown-black-black-brown-brown-brown-brown", ["band-count"]),
    GECERLI("value-min", "boundary", ["value-range", "fractional-multiplier", "leading-digit"], [
        ("brown-black-silver-silver", "0.1", "10", ""), ("brown-black-black-silver-brown", "1", "1", ""),
        ("brown-black-black-silver-brown-black", "1", "1", "250")]),
    GECERLI("value-max", "boundary", ["value-range", "grey-gray"], [
        ("white-white-white-gold", "99000000000", "5", ""), ("white-white-white-white-gray", "999000000000", "0.01", ""),
        ("white-white-white-white-grey-gray", "999000000000", "0.01", "1")]),
    KOTU("leading-black-four", "black-brown-red-gold", ["leading-digit"]),
    KOTU("leading-black-six", "black-red-red-red-red-red", ["leading-digit"]),
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": RC(T(["bands"], [])), "expected": SONUC(["bands", "ohm", "tol", "tc"], [])},
    # uçlar
    GECERLI("grey-gray", "edge", ["grey-gray"], [
        ("grey-red-black-gold", "82", "5", ""), ("gray-red-black-gold", "82", "5", ""),
        ("red-grey-gray-gray-grey", "28800000000", "0.01", ""),
        ("brown-black-black-brown-gray-grey", "1000", "0.01", "1"),
        ("brown-black-black-brown-grey-gray", "1000", "0.01", "1")]),
    GECERLI("fractional-multiplier", "edge", ["fractional-multiplier"], [
        ("red-red-gold-gold", "2.2", "5", ""), ("brown-black-gold-gold", "1", "5", ""),
        ("yellow-violet-silver-silver", "0.47", "10", ""), ("red-black-silver-gold", "0.2", "5", ""),
        ("white-white-silver-gold", "0.99", "5", ""), ("brown-black-black-gold-brown", "10", "1", ""),
        ("orange-orange-white-silver-violet", "3.39", "0.1", ""), ("brown-red-black-silver-red", "1.2", "2", ""),
        ("white-white-white-silver-brown-red", "9.99", "1", "50")]),
    GECERLI("black-inner-digits", "edge", ["black-inner-digits"], [
        ("red-black-red-red", "2000", "2", ""), ("red-black-black-red-red", "20000", "2", ""),
        ("green-black-black-brown-green", "5000", "0.5", ""),
        ("brown-black-black-black-brown-brown", "100", "1", "100"),
        ("white-black-black-white-silver", "900000000000", "10", "")]),
    GECERLI("tolerance-none", "edge", ["tolerance-none"], [
        ("brown-black-gold-none", "1", "20", ""), ("yellow-violet-red-none", "4700", "20", ""),
        ("brown-black-black-brown-none", "1000", "20", ""), ("brown-black-black-brown-none-red", "1000", "20", "50")]),
    {"id": "exact-names", "case": "edge", "covers": ["exact-names"], "oracle": "exact-names",
     "input": RC(T(["x", "kod", "y"], ADLAR), "kod", " ", "Kod", "kod "),
     "expected": SONUC(["x", "kod", "y", " ", "Kod", "kod "],
                       [s + r for s, r in zip(ADLAR, [["220", "5", ""], ["220", "5", ""], ["1000", "1", "50"]])])},
    # yazım
    KOTU("uppercase", "Brown-black-red-gold", ["exact-spelling"]),
    KOTU("space-around-dash", "brown - black - red - gold", ["exact-spelling"]),
    KOTU("trailing-space", "brown-black-red-gold ", ["exact-spelling"]),
    KOTU("space-separator", "brown black red gold", ["exact-spelling"]),
    KOTU("empty-part", "brown--red-gold", ["exact-spelling"]),
    KOTU("empty-cell", "", ["exact-spelling"]),
    KOTU("unknown-color", "yellow-purple-red-gold", ["exact-spelling"]),
    # konumda geçersiz renkler
    KOTU("digit-gold-first", "gold-black-red-gold", ["position-colors"]),
    KOTU("digit-silver-second", "brown-silver-red-gold", ["position-colors"]),
    KOTU("digit-none-third", "brown-black-none-red-brown", ["position-colors"]),
    KOTU("multiplier-none", "brown-black-none-gold", ["position-colors"]),
    KOTU("tolerance-black", "brown-black-red-black", ["position-colors"]),
    KOTU("tolerance-white", "brown-black-black-red-white", ["position-colors"]),
    KOTU("tempco-white", TC6 + "white", ["position-colors"]),
    KOTU("tempco-gold", TC6 + "gold", ["position-colors"]),
    KOTU("tempco-silver", TC6 + "silver", ["position-colors"]),
    KOTU("tempco-none", TC6 + "none", ["position-colors"]),
    # ad ve şema koşulları
    {"id": "ohms-column-exists", "case": "invalid", "oracle": "sozlesme",
     "input": RC(T(RB, [["R1", "yellow-violet-red-gold"]]), ohm="bands")},
    {"id": "tolerance-equals-tempco", "case": "invalid", "oracle": "sozlesme",
     "input": RC(T(RB, [["R1", "yellow-violet-red-gold"]]), tol="t", tc="t")},
    {"id": "bands-column-missing", "case": "invalid", "oracle": "sozlesme",
     "input": RC(T(RB, [["R1", "yellow-violet-red-gold"]]), bands="renk")},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**RC(T(RB, [["R1", "yellow-violet-red-gold"]])), "reverse": False}},
    {"id": "missing-field", "case": "invalid", "oracle": "sozlesme",
     "input": {k: v for k, v in RC(T(RB, [["R1", "yellow-violet-red-gold"]])).items() if k != "tempco_column"}},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": RC(T(RB, [["R1", "yellow-violet-red-gold"], ["R2"]]))},
]
