from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "seating-capacity"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute seating capacity per row: net area (area minus unusable area) divided by the per-person area "
            "norm of the row layout, floored to whole persons, appended as three new columns of the shared table.")
GOVDE = (
    "Her satırda (bir salon ya da alan) salon alanından oturmaya kullanılamayan alanı düşerek net alanı bulur, net "
    "alanı satırın düzen tipine istekte eşlenen kişi başı alan normuna böler ve kapasiteyi aşağı yuvarlanmış tam "
    "kişi sayısı olarak hesaplar. `net_area_column`, `norm_column` ve `capacity_column` sırasıyla tablonun sonuna "
    "eklenir; diğer sütunlar, hücreler ve satır sırası değişmez.\n\n"
    "Uyarı: hiçbir çıktı resmî yangın, güvenlik ya da kapasite onayı değildir; salonun yasal kapasitesi yetkili "
    "makamca belirlenir. Beceri çıkış genişliği, kapı sayısı, kaçış mesafesi ya da yönetmelik üst sınırı denetlemez "
    "(çıkış genişliği ayrı beceridir: egress-width-calc).\n\n"
    "Girdi: `table`, `area_column`, `layout_column`, isteğe bağlı `unusable_column`, `norms` (düzen tipi → kişi "
    "başı alan, ondalık metin), `net_area_column`, `norm_column`, `capacity_column`; başka alan yoktur.\n\n"
    "- Birim girdideki birimdir (ör. m² ve m²/kişi); birim dönüşümü yoktur. Becerinin içinde gömülü norm tablosu "
    "yoktur; norm istekte verilir.\n"
    "- `norms` en az bir anahtarlıdır; anahtar boş olmayan ve Python `str.isspace()` doğru dönmeyen metindir; değer "
    "ondalık metin ve > 0. Kullanılmayan anahtarlar da satır olmasa da doğrulanır.\n"
    "- Düzen tipi eşleşmesi birebir dizgi eşitliğidir: harf duyarlı, kırpma yok, Unicode normalleştirmesi ve Türkçe "
    "harf katlaması yok. Hücre bir anahtar değilse (boş hücre dahil) girdi geçersizdir; varsayılan norm yoktur.\n"
    "- Alan hücresi ondalık metin ve > 0. Kullanılamayan alan: sütun verilmemişse 0; verilmişse boş hücre `\"\"` 0 "
    "sayılır, değilse ondalık metin ve ≥ 0 (`-0` kabul); yalnız boşluklu hücre geçersizdir.\n"
    "- Net alan = alan − kullanılamayan alan, kesin; net alan ≤ 0 ise girdi geçersizdir. Kapasite = ⌊net alan / "
    "norm⌋ kesin kesirle; net alan normdan küçükse kapasite `0`, normun tam katıysa bölüm aynen. Üst sınır yoktur.\n"
    "- Net alan ve norm en kısa ondalık biçimde yazılır (`75.40` → `75.4`, `138.00` → `138`, `0.80` → `0.8`); "
    "`-0` yazılmaz. Kapasite ondalıksız tam sayı metnidir; 32 tam basamaktan uzunsa girdi geçersizdir. Kayan nokta "
    "kullanılmaz.\n"
    "- Yinelenen satırlar birleştirilmez; adı geçmeyen sütunlar denetlenmez ve aynen kopyalanır.\n\n"
    "Önkoşullar: ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; binlik ayraç, virgül, `+`, "
    "üs geçersiz). Altı ad alanı boş olmayan ve yalnız boşluktan oluşmayan metindir, eşleşme birebir. "
    "`area_column`, `layout_column` ve verilmişse `unusable_column` tabloda vardır ve birbirinden farklıdır; üç "
    "çıkış adı tabloda yoktur ve birbirinden farklıdır. Her satır başlık genişliğindedir. Kurala uymayan tek bir "
    "hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Satırsız tablo: üç sütun adı eklenir, `rows` boş; "
    "sütun adları ve `norms` yine doğrulanır.")
_ONDALIK = {"type": "string", "pattern": ONDALIK}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "area_column", "layout_column", "norms", "net_area_column", "norm_column",
                 "capacity_column"],
    "description": "Tablo, alan, düzen tipi ve isteğe bağlı kullanılamayan alan sütunları, düzen tipi → kişi başı "
                   "alan normları ve üç yeni sütun adı.",
    "properties": {
        "table": TABLO, "area_column": SUTUN_ADI, "layout_column": SUTUN_ADI, "unusable_column": SUTUN_ADI,
        "norms": {"type": "object", "minProperties": 1, "propertyNames": {"minLength": 1},
                  "additionalProperties": _ONDALIK},
        "net_area_column": SUTUN_ADI, "norm_column": SUTUN_ADI, "capacity_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["with-unusable-column", "without-unusable-column"]
SINIRLAR = ["area-positive", "capacity-digits-max", "fraction-digits-max", "integer-digits-max", "net-area-positive",
            "net-vs-norm", "no-rows", "norm-positive", "norms-count", "unusable-non-negative"]
UCLAR = ["duplicate-rows", "empty-unusable-cell", "equal-decimal-forms", "exact-layout-match", "floor-not-round",
         "shortest-form", "untouched-columns", "unused-norms-validated"]
KAPSAM = {
    "without-unusable-column": "`unusable_column` verilmez, kullanılamayan alan 0 (sözleşme Örnek 1 ve 2).",
    "with-unusable-column": "Kullanılamayan alan sütunu: alan − kullanılamayan alan, boş hücre 0 (sözleşme Örnek 3).",
    "net-vs-norm": "Net alan normun hemen altında 0, norma eşit 1, hemen üstünde 1; 2×norm'un hemen altında 1, "
                   "eşitinde 2.",
    "area-positive": "Alan `0.00000001` geçerli; `0`, `-0` ve boş hücre INVALID_INPUT.",
    "unusable-non-negative": "Kullanılamayan alan `-0`, `0`, boş ve `0.00000001` geçerli; `-0.00000001` ve `\" \"` "
                             "INVALID_INPUT.",
    "net-area-positive": "Net alan `0.00000001` geçerli (kapasite 0); net alan 0 ve -0.00000001 INVALID_INPUT.",
    "norm-positive": "Norm `0.00000001` geçerli; kullanılan `0`, `-1.2` ve kullanılmayan `-0` INVALID_INPUT.",
    "norms-count": "Tek anahtarlı `norms` geçerli; boş `norms` INVALID_INPUT.",
    "capacity-digits-max": "32 tam basamaklı kapasite geçerli; 10^32 kapasite (33 basamak) INVALID_INPUT.",
    "integer-digits-max": "32 tam basamaklı alan geçerli; 33 tam basamaklı alan INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı alan, kullanılamayan alan ve norm kesin hesaplanır; 9 kesir basamaklı "
                           "alan INVALID_INPUT.",
    "no-rows": "Satırsız tablo: üç sütun adı, `rows` boş; kullanılmayan norm `0` satırsız tabloda da INVALID_INPUT.",
    "floor-not-round": "Kesirli bölüm her zaman aşağı yuvarlanır: 83 1/3 → 83, 125 2/3 → 125, 64 2/7 → 64.",
    "shortest-form": "Net alan ve norm en kısa biçimde: `75.40` → `75.4`, `138.00` sonucu `138`, `0.80` → `0.8`.",
    "empty-unusable-cell": "Kullanılamayan alan hücresi `\"\"` 0 sayılır ve aynen kopyalanır.",
    "exact-layout-match": "Birebir eşleşme: `tiyatro`, `Tiyatro` ve `tiyatro ` ayrı anahtarlar; `Tiyatro`, `SINIF`, "
                          "`tiyatro ` ve boş hücre anahtar değilse INVALID_INPUT.",
    "equal-decimal-forms": "`0120`, `020.0`, `14.000`, `0.80`, `01.40` sayısal değeriyle hesaplanır; girdi hücreleri "
                           "aynen kalır, net alan ve norm en kısa biçimde yazılır.",
    "duplicate-rows": "Aynı salon kodlu ve birebir aynı satırlar ayrı ayrı hesaplanır ve ayrı satır kalır.",
    "untouched-columns": "Adı geçmeyen sütunlardaki boş, yalnız boşluklu ve sayı olmayan hücreler aynen kopyalanır.",
    "unused-norms-validated": "Kullanılmayan norm anahtarı `-0` ya da yalnız boşluk (NBSP) anahtar, satırlar geçerli "
                              "olsa da INVALID_INPUT.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "contract-example-5-uppercase"
OGRETI = ("Oturma kapasitesi kullanım yükü tanımıyla bulunur: kişi sayısı = net alan / kişi başı alan. Net alan, "
          "salon alanından sahne, büfe, koridor gibi kullanılamayan alan düşülerek kesin hesaplanır ve sıfırdan büyük "
          "olmalıdır. Bölüm kesin kesirle alınır ve her zaman aşağı yuvarlanır; yukarı yuvarlama kişi başına normun "
          "öngördüğü alanı sağlamaz. Norm istekte verilir ve düzen tipi birebir eşleşir. Sonuç resmî kapasite onayı "
          "değildir.")
KAYNAK = ("Kullanım yükü (occupant load) tanımı, kişi sayısı = alan / kişi başı alan faktörü; kamu malı eşdeğeri "
          "ABD Savunma Bakanlığı belgesi UFC 3-600-01 (Unified Facilities Criteria, Fire Protection Engineering for "
          "Facilities; ABD hükümeti eseri). Hiçbir yönetmelik tablosu gömülmedi ya da kopyalanmadı; norm değerleri "
          "sözleşmedeki uydurma değerlerdir. Beklenen sonuçlar beceri koşusundan önce elle hesaplandı ve yalnız "
          "aritmetik denetimi için ayrı bir `fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu değil). "
          "Sözleşmenin elle hesaplanmış örnekleri vektördür. Ortak `fabrika/tablo.py` gömülü.")

N = "9" * 32          # 32 dokuz
N31 = "9" * 31        # 31 dokuz
ON31 = "1" + "0" * 31  # 10^31, 32 tam basamak
ON32 = "1" + "0" * 32  # 10^32, 33 tam basamak

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satırda net = alan − kullanılamayan alan (sütun yoksa ya da hücre `""` ise 0); kapasite =
⌊net / norm⌋, kesin kesirle. Net alan ve uygulanan norm en kısa ondalık biçimde yazılır (sondaki kesir sıfırları ve
boş kalan nokta atılır, baştaki gereksiz sıfırlar yazılmaz). Yeni sütunlar en sona: net_alan_m2, norm_m2, kapasite.
Aksi yazılmadıkça `norms` = tiyatro 0.8, sınıf 1.4, ziyafet 1.2, kokteyl 0.6 (sözleşmedeki uydurma değerler).

Notlar:
- Sonuç `{"table": {...}}` biçimindedir (sözleşmenin Zincir bölümü).
- Bu becerinin tam sayı (integer) alanı yoktur; JSON `2.0` gibi bir değerle geçersiz vektör bu yüzden yazılmadı
  (vectors.json JCS ile yazıldığından `2.0` zaten `2` olurdu).
- Aynı `norms` anahtarının JSON içinde iki kez yazılması (`INVALID_JSON`) vektör girdisi olarak ifade edilemez
  (girdi bir JSON nesnesi olarak saklanır); vektör yazılmadı.
- "En kısa ondalık biçim" baştaki sıfırları da atar diye okundu (`01.40` → `1.4`); sözleşme örnekleri yalnız
  sondaki sıfırları gösterir.
- `N` = 32 dokuz, `N31` = 31 dokuz, `10^31` = 1 ve 31 sıfır (32 basamak), `10^32` = 1 ve 32 sıfır (33 basamak).

## contract-example-1
Sözleşme Örnek 1 aynen. SL-12: 120 / 0.8 = 1200 / 8 = 150. SL-14: 84 / 1.4 = 840 / 14 = 60. Net = alan.

## contract-example-2
Sözleşme Örnek 2 aynen. SL-21: 100 / 1.2 = 1000 / 12 = 83 1/3 → 83. SL-22: 75.40 → net `75.4`;
75.4 / 0.6 = 754 / 6 = 125 2/3 → 125 (yukarı yuvarlanmaz).

## contract-example-3
Sözleşme Örnek 3 aynen. SL-31: 260 − 36.8 = 223.2; 2232 / 8 = 279. SL-32: boş hücre 0; 90 / 1.4 = 900 / 14 =
64 2/7 → 64. SL-33: 150.25 − 12.25 = 138 → `138`; 1380 / 12 = 115.

## contract-example-4
Sözleşme Örnek 4 aynen. SL-41: 1 − 0.2 = 0.8 < 1.4 → 0. SL-42: 2.4 − 1.2 = 1.2 = norm → 1.

## net-vs-norm-fine
tiyatro 0.8, sınıf 1.4. SL-51: 1 − 0.20000001 = 0.79999999 < 0.8 → 0. SL-52: 1 − 0.19999999 = 0.80000001 →
⌊1.0000000125⌋ = 1. SL-53: 2 − 0.40000001 = 1.59999999 → ⌊1.9999999875⌋ = 1. SL-54: 2 − 0.4 = 1.6 = 2 × 0.8 →
2. SL-55: 3 − 0.2 = 2.8 = 2 × 1.4 → 2.

## area-min
`norms` = mikro 0.00000001, tiyatro 0.8. SL-61: alan 0.00000001 / 0.00000001 = 1. SL-62: 0.00000001 / 0.8
= 1/80000000 → 0. Net `0.00000001`.

## unusable-zero-forms
kokteyl 0.6, alan 50. Kullanılamayan `-0`, `0`, `""`: net 50; 500 / 6 = 83 1/3 → 83. `0.00000001`: net
49.99999999; 49.99999999 / 0.6 = 83.33333331… → 83.

## net-area-min
40 − 39.99999999 = 0.00000001 > 0 → geçerli; 0.00000001 / 0.6 < 1 → kapasite 0.

## norm-min
`norms` = yogun 0.00000001. 1 / 0.00000001 = 100000000. 0.5 / 0.00000001 = 50000000.

## capacity-digits-max
`norms` = bir 1, onda 0.1. A: N / 1 = N (32 basamak). B: N.99999999 / 1 = N.99999999 → ⌊⌋ = N; net
`N.99999999`. C: N31.9 / 0.1 = N (31 dokuz ve .9, on katı 32 dokuz) → 32 basamak, geçerli.
Hemen dışı (geçersiz vektör): 10^31 / 0.1 = 10^32, 33 basamak → INVALID_INPUT.

## fraction-digits-max
`norms` = mikro 0.00000001. F: 0.00000003 − 0.00000001 = 0.00000002 → 2. G: 1.12345678 − 0.12345678 = 1 → `1`;
1 / 0.00000001 = 100000000. 9 kesir basamaklı alan `1.000000001` → INVALID_INPUT.

## integer-digits-max
`norms` = bir 1. 10^31 (32 tam basamak) / 1 = 10^31 → net `10^31`, kapasite `10^31`. 10^32 (33 tam basamak) alan
desene uymaz → INVALID_INPUT.

## no-rows
Sözleşme Örnek 7 aynen: columns salon, alan_m2, duzen + üç çıkış adı; rows boş. Aynı istekte kokteyl `0` →
INVALID_INPUT.

## norms-single-key
`norms` = tiyatro 0.8 tek anahtar. 120 / 0.8 = 150.

## exact-layout-match
`norms` = tiyatro 0.8, Tiyatro 1, `tiyatro ` (sonda boşluk) 2, `u düzen` 1.5; alan 12.
tiyatro: 12 / 0.8 = 15. Tiyatro: 12 / 1 = 12. `tiyatro `: 12 / 2 = 6. `u düzen`: 12 / 1.5 = 8.

## equal-decimal-forms
`norms` = tiyatro `0.80`, sınıf `01.40`, ziyafet `1.20000000`, kokteyl `0.6`.
E1: 0120 − 020.0 = 100 → `100`; norm `0.8`; 100 / 0.8 = 125. E2: 150.25 − 12.25 = 138 → `138`; norm `1.2`;
115. E3: 75.40 − 0 = 75.4 → `75.4`; `0.6`; 125. E4: 14.000 − (−0) = 14 → `14`; norm `1.4`; 14 / 1.4 = 10.
Girdi hücreleri olduğu gibi kalır.

## duplicate-rows-untouched
Sütunlar salon, alan_m2, not, duzen. İki SL-12 satırı birebir aynı: her biri 120 / 0.8 = 150, ayrı satır.
SL-13: 84 / 1.4 = 60. Salon kodu boş satır: 9 / 0.6 = 15. `not` sütunundaki `" "`, `abc`, `1e3`, `""` aynen.
"""

NORMS = {"tiyatro": "0.8", "sınıf": "1.4", "ziyafet": "1.2", "kokteyl": "0.6"}
C3 = ["salon", "alan_m2", "duzen"]
C4 = C3 + ["kullanilamaz_m2"]
CIK = ["net_alan_m2", "norm_m2", "kapasite"]
T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, ekler: [s + e for s, e in zip(satirlar, ekler)]  # noqa: E731


def B(tablo, norms=None, unusable=None, area="alan_m2", layout="duzen", net="net_alan_m2", norm="norm_m2",
      cap="kapasite"):
    istek = {"table": tablo, "area_column": area, "layout_column": layout}
    if unusable is not None:
        istek["unusable_column"] = unusable
    istek.update({"norms": NORMS if norms is None else norms, "net_area_column": net, "norm_column": norm,
                  "capacity_column": cap})
    return istek


U = "kullanilamaz_m2"
R1 = [["SL-12", "120", "tiyatro"], ["SL-14", "84", "sınıf"]]
R2 = [["SL-21", "100", "ziyafet"], ["SL-22", "75.40", "kokteyl"]]
R3 = [["SL-31", "260", "tiyatro", "36.8"], ["SL-32", "90", "sınıf", ""], ["SL-33", "150.25", "ziyafet", "12.25"]]
R4 = [["SL-41", "1", "sınıf", "0.2"], ["SL-42", "2.4", "ziyafet", "1.2"]]
R5 = [["SL-51", "1", "tiyatro", "0.20000001"], ["SL-52", "1", "tiyatro", "0.19999999"],
      ["SL-53", "2", "tiyatro", "0.40000001"], ["SL-54", "2", "tiyatro", "0.4"], ["SL-55", "3", "sınıf", "0.2"]]
R_SIFIR = [["SL-A", "50", "kokteyl", "-0"], ["SL-B", "50", "kokteyl", "0"], ["SL-C", "50", "kokteyl", ""],
           ["SL-D", "50", "kokteyl", "0.00000001"]]
R_HANE = [["A", N, "bir"], ["B", N + ".99999999", "bir"], ["C", N31 + ".9", "onda"]]
R_KESIR = [["F", "0.00000003", "mikro", "0.00000001"], ["G", "1.12345678", "mikro", "0.12345678"]]
R_YAZIM = [["E1", "0120", "tiyatro", "020.0"], ["E2", "150.25", "ziyafet", "12.25"], ["E3", "75.40", "kokteyl", ""],
           ["E4", "14.000", "sınıf", "-0"]]
YAZIM_NORMS = {"tiyatro": "0.80", "sınıf": "01.40", "ziyafet": "1.20000000", "kokteyl": "0.6"}
EXACT_NORMS = {"tiyatro": "0.8", "Tiyatro": "1", "tiyatro ": "2", "u düzen": "1.5"}
R_EXACT = [["A", "12", "tiyatro"], ["B", "12", "Tiyatro"], ["C", "12", "tiyatro "], ["D", "12", "u düzen"]]
C_NOT = ["salon", "alan_m2", "not", "duzen"]
R_NOT = [["SL-12", "120", " ", "tiyatro"], ["SL-12", "120", " ", "tiyatro"], ["SL-13", "84", "abc", "sınıf"],
         ["", "9", "1e3", "kokteyl"], ["SL-14", "84", "", "sınıf"]]

VEKTORLER = [
    # bölümler
    {"id": "contract-example-1", "case": "typical", "covers": ["without-unusable-column"],
     "oracle": "contract-example-1", "input": B(T(C3, R1)),
     "expected": SONUC(C3 + CIK, EK(R1, [["120", "0.8", "150"], ["84", "1.4", "60"]]))},
    {"id": "contract-example-2", "case": "typical", "covers": ["floor-not-round", "shortest-form",
                                                               "without-unusable-column"],
     "oracle": "contract-example-2", "input": B(T(C3, R2)),
     "expected": SONUC(C3 + CIK, EK(R2, [["100", "1.2", "83"], ["75.4", "0.6", "125"]]))},
    {"id": "contract-example-3", "case": "typical", "covers": ["empty-unusable-cell", "floor-not-round",
                                                               "shortest-form", "with-unusable-column"],
     "oracle": "contract-example-3", "input": B(T(C4, R3), unusable=U),
     "expected": SONUC(C4 + CIK, EK(R3, [["223.2", "0.8", "279"], ["90", "1.4", "64"], ["138", "1.2", "115"]]))},
    # sınırlar
    {"id": "contract-example-4", "case": "boundary", "covers": ["net-vs-norm"], "oracle": "contract-example-4",
     "input": B(T(C4, R4), unusable=U),
     "expected": SONUC(C4 + CIK, EK(R4, [["0.8", "1.4", "0"], ["1.2", "1.2", "1"]]))},
    {"id": "net-vs-norm-fine", "case": "boundary", "covers": ["fraction-digits-max", "net-vs-norm"],
     "oracle": "net-vs-norm-fine", "input": B(T(C4, R5), unusable=U),
     "expected": SONUC(C4 + CIK, EK(R5, [["0.79999999", "0.8", "0"], ["0.80000001", "0.8", "1"],
                                         ["1.59999999", "0.8", "1"], ["1.6", "0.8", "2"], ["2.8", "1.4", "2"]]))},
    {"id": "area-min", "case": "boundary", "covers": ["area-positive", "norm-positive"], "oracle": "area-min",
     "input": B(T(C3, [["SL-61", "0.00000001", "mikro"], ["SL-62", "0.00000001", "tiyatro"]]),
                norms={"mikro": "0.00000001", "tiyatro": "0.8"}),
     "expected": SONUC(C3 + CIK, [["SL-61", "0.00000001", "mikro", "0.00000001", "0.00000001", "1"],
                                  ["SL-62", "0.00000001", "tiyatro", "0.00000001", "0.8", "0"]])},
    {"id": "area-zero", "case": "invalid", "covers": ["area-positive"], "oracle": "sozlesme",
     "input": B(T(C3, [["SL-12", "120", "tiyatro"], ["SL-71", "0", "tiyatro"]]))},
    {"id": "area-negative-zero", "case": "invalid", "covers": ["area-positive"], "oracle": "sozlesme",
     "input": B(T(C3, [["SL-72", "-0", "kokteyl"]]))},
    {"id": "area-empty", "case": "invalid", "covers": ["area-positive"], "oracle": "sozlesme",
     "input": B(T(C3, [["SL-73", "", "kokteyl"]]))},
    {"id": "unusable-zero-forms", "case": "boundary", "covers": ["empty-unusable-cell", "unusable-non-negative"],
     "oracle": "unusable-zero-forms", "input": B(T(C4, R_SIFIR), unusable=U),
     "expected": SONUC(C4 + CIK, EK(R_SIFIR, [["50", "0.6", "83"], ["50", "0.6", "83"], ["50", "0.6", "83"],
                                              ["49.99999999", "0.6", "83"]]))},
    {"id": "unusable-negative", "case": "invalid", "covers": ["unusable-non-negative"], "oracle": "sozlesme",
     "input": B(T(C4, [["SL-81", "50", "kokteyl", "-0.00000001"]]), unusable=U)},
    {"id": "unusable-whitespace", "case": "invalid", "covers": ["unusable-non-negative"], "oracle": "sozlesme",
     "input": B(T(C4, [["SL-82", "50", "kokteyl", " "]]), unusable=U)},
    {"id": "net-area-min", "case": "boundary", "covers": ["net-area-positive", "net-vs-norm"],
     "oracle": "net-area-min", "input": B(T(C4, [["SL-91", "40", "kokteyl", "39.99999999"]]), unusable=U),
     "expected": SONUC(C4 + CIK, [["SL-91", "40", "kokteyl", "39.99999999", "0.00000001", "0.6", "0"]])},
    {"id": "contract-example-6", "case": "invalid", "covers": ["net-area-positive"], "oracle": "sozlesme",
     "input": B(T(C4, [["SL-61", "40", "kokteyl", "40"]]), unusable=U)},
    {"id": "net-area-negative", "case": "invalid", "covers": ["net-area-positive"], "oracle": "sozlesme",
     "input": B(T(C4, [["SL-92", "40", "kokteyl", "40.00000001"]]), unusable=U)},
    {"id": "norm-min", "case": "boundary", "covers": ["norm-positive"], "oracle": "norm-min",
     "input": B(T(C3, [["SL-1", "1", "yogun"], ["SL-2", "0.5", "yogun"]]), norms={"yogun": "0.00000001"}),
     "expected": SONUC(C3 + CIK, [["SL-1", "1", "yogun", "1", "0.00000001", "100000000"],
                                  ["SL-2", "0.5", "yogun", "0.5", "0.00000001", "50000000"]])},
    {"id": "norm-zero", "case": "invalid", "covers": ["norm-positive"], "oracle": "sozlesme",
     "input": B(T(C3, [["SL-12", "120", "tiyatro"]]), norms={"tiyatro": "0"})},
    {"id": "norm-negative", "case": "invalid", "covers": ["norm-positive"], "oracle": "sozlesme",
     "input": B(T(C3, [["SL-21", "100", "ziyafet"]]), norms={"ziyafet": "-1.2"})},
    {"id": "norm-unused-negative-zero", "case": "invalid", "covers": ["norm-positive", "unused-norms-validated"],
     "oracle": "sozlesme", "input": B(T(C3, R1), norms={**NORMS, "bos": "-0"})},
    {"id": "capacity-digits-max", "case": "boundary", "covers": ["capacity-digits-max", "integer-digits-max"],
     "oracle": "capacity-digits-max", "input": B(T(C3, R_HANE), norms={"bir": "1", "onda": "0.1"}),
     "expected": SONUC(C3 + CIK, EK(R_HANE, [[N, "1", N], [N + ".99999999", "1", N], [N31 + ".9", "0.1", N]]))},
    {"id": "capacity-digits-over", "case": "invalid", "covers": ["capacity-digits-max"], "oracle": "sozlesme",
     "input": B(T(C3, [["A", ON31, "onda"]]), norms={"bir": "1", "onda": "0.1"})},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": B(T(C4, R_KESIR), norms={"mikro": "0.00000001"}, unusable=U),
     "expected": SONUC(C4 + CIK, EK(R_KESIR, [["0.00000002", "0.00000001", "2"],
                                              ["1", "0.00000001", "100000000"]]))},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": B(T(C3, [["A", "1.000000001", "bir"]]), norms={"bir": "1"})},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": B(T(C3, [["A", ON31, "bir"]]), norms={"bir": "1"}),
     "expected": SONUC(C3 + CIK, [["A", ON31, "bir", ON31, "1", ON31]])},
    {"id": "integer-digits-over", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": B(T(C3, [["A", ON32, "bir"]]), norms={"bir": "1"})},
    {"id": "contract-example-7", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(C3, [])), "expected": SONUC(C3 + CIK, [])},
    {"id": "no-rows-bad-norm", "case": "invalid", "covers": ["no-rows", "unused-norms-validated"],
     "oracle": "sozlesme", "input": B(T(C3, []), norms={**NORMS, "kokteyl": "0"})},
    {"id": "norms-single-key", "case": "boundary", "covers": ["norms-count"], "oracle": "norms-single-key",
     "input": B(T(C3, [["SL-12", "120", "tiyatro"]]), norms={"tiyatro": "0.8"}),
     "expected": SONUC(C3 + CIK, [["SL-12", "120", "tiyatro", "120", "0.8", "150"]])},
    {"id": "norms-empty", "case": "invalid", "covers": ["norms-count"], "oracle": "sozlesme",
     "input": B(T(C3, [["SL-12", "120", "tiyatro"]]), norms={})},
    # uçlar
    {"id": "exact-layout-match", "case": "edge", "covers": ["exact-layout-match"], "oracle": "exact-layout-match",
     "input": B(T(C3, R_EXACT), norms=EXACT_NORMS),
     "expected": SONUC(C3 + CIK, EK(R_EXACT, [["12", "0.8", "15"], ["12", "1", "12"], ["12", "2", "6"],
                                              ["12", "1.5", "8"]]))},
    {"id": "contract-example-5-uppercase", "case": "invalid", "covers": ["exact-layout-match"], "oracle": "sozlesme",
     "input": B(T(C3, [["SL-12", "120", "tiyatro"], ["SL-14", "84", "Tiyatro"]]))},
    {"id": "layout-turkish-case", "case": "invalid", "covers": ["exact-layout-match"], "oracle": "sozlesme",
     "input": B(T(C3, [["SL-14", "84", "SINIF"]]))},
    {"id": "layout-trailing-space", "case": "invalid", "covers": ["exact-layout-match"], "oracle": "sozlesme",
     "input": B(T(C3, [["SL-12", "120", "tiyatro "]]))},
    {"id": "layout-empty", "case": "invalid", "covers": ["exact-layout-match"], "oracle": "sozlesme",
     "input": B(T(C3, [["SL-12", "120", ""]]))},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms", "shortest-form"],
     "oracle": "equal-decimal-forms", "input": B(T(C4, R_YAZIM), norms=YAZIM_NORMS, unusable=U),
     "expected": SONUC(C4 + CIK, EK(R_YAZIM, [["100", "0.8", "125"], ["138", "1.2", "115"], ["75.4", "0.6", "125"],
                                              ["14", "1.4", "10"]]))},
    {"id": "duplicate-rows-untouched", "case": "edge", "covers": ["duplicate-rows", "untouched-columns"],
     "oracle": "duplicate-rows-untouched", "input": B(T(C_NOT, R_NOT)),
     "expected": SONUC(C_NOT + CIK, EK(R_NOT, [["120", "0.8", "150"], ["120", "0.8", "150"], ["84", "1.4", "60"],
                                               ["9", "0.6", "15"], ["84", "1.4", "60"]]))},
    {"id": "norm-key-whitespace", "case": "invalid", "covers": ["unused-norms-validated"], "oracle": "sozlesme",
     "input": B(T(C3, R1), norms={**NORMS, "\u00a0": "1"})},
    # önkoşullar ve şema
    {"id": "contract-example-8-exists", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(C3, R1), cap="alan_m2")},
    {"id": "contract-example-8-duplicate", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(C3, R1), norm="net_alan_m2")},
    {"id": "name-whitespace", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(["salon", " ", "duzen"], [["SL-12", "120", "tiyatro"]]), area=" ")},
]
