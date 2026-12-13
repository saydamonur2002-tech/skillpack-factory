from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "lactation-305d"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute total milk yield up to a given lactation length per lactation from test-day records "
            "with the Test Interval Method, exactly, as a summary table. Use it for 305-day yield reports.")
GOVDE = (
    "Laktasyon (grup) başına, doğumdan sonraki gün (DIM) ve günlük verim kontrol günü kayıtlarından, verilen "
    "laktasyon uzunluğu L'ye kadarki toplam verimi kontrol aralığı yöntemiyle (Test Interval Method; Sargent, "
    "Lytton ve Wall 1968) hesaplar ve grup başına bir satırlık özet tablo döndürür.\n\n"
    "Girdi: `table`, `dim_column`, `yield_column`, `group_columns` (sütun adları dizisi, boş olabilir), "
    "`lactation_length` (tam sayı değerli ondalık metin, ≥ 1, varsayılanı yok; 305 günlük verim için `\"305\"`) "
    "ve `decimals` (0–8 JSON tam sayısı); beşi de zorunludur, başka alan yoktur.\n\n"
    "Birimler: DIM gündür (doğum günü 0, ilk gün 1); verim girdideki birimdedir (ör. kg/gün); `total_yield` "
    "verim birimi × gün (ör. kg). Birim dönüşümü yapılmaz.\n\n"
    "- DIM hücreleri tam sayı değerli ondalık metin ve ≥ 1 (`10.0` = 10, `045` = 45); verim hücreleri ondalık "
    "metin ve ≥ 0 (`-0` sıfırdır). Desen `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`.\n"
    "- Grup anahtarı `group_columns` hücrelerinin sırasıyla oluşturduğu metin dizisidir; birebir dizgi eşitliği "
    "(kırpma yok, harf duyarlı); boş metin geçerli bir anahtardır. `group_columns` boşsa bütün tablo tek "
    "laktasyondur. Grup satırları ardışık olmak zorunda değildir; tablo sırasıyla alınır ve grup içinde DIM kesin "
    "artan olmalıdır (yinelenen ya da azalan DIM geçersiz; sıralama yapılmaz).\n"
    "- Verim eğrisi: 0–d1 arası y1 sabit; kontroller arası doğrusal; son kontrolden sonra yn sabit. Toplam, "
    "eğrinin 0'dan L'ye integralidir: L ≤ d1 ise y1 × L; aksi hâlde y1 × d1 + L'yi geçmeyen ardışık çiftler için "
    "yamuk kuralı + kuyruk (dn ≤ L ise yn × (L − dn); dn > L ise L'deki doğrusal aradeğerle yarım yamuk). "
    "Kesin kesir aritmetiği; aralık uzunluğu, ilk kontrol günü ve uzatma katsayıları için kural yoktur.\n"
    "- Çıkış: `group_columns` sütunları, sonra `total_yield` (bir kez `decimals` basamağına `half_up`, tam o "
    "kadar kesir basamağıyla), `test_count` (L'den sonrakiler dahil bütün kayıtlar), `first_dim`, `last_dim` "
    "(en kısa tam sayı biçimi). Satırlar grupların ilk görüldüğü sırayla. Satırsız tablo: satırsız sonuç.\n\n"
    "Önkoşullar: her satır başlık genişliğinde; adı geçen sütunlar tabloda var; `dim_column` ile `yield_column` "
    "farklı; `group_columns` öğeleri farklı, bu iki sütundan ve `total_yield`, `test_count`, `first_dim`, "
    "`last_dim` adlarından farklı. Yuvarlanmış `total_yield` 32 tam basamağı aşarsa (≥ 10^32) girdi geçersizdir. "
    "`lactation_length` ve `decimals` satır olmasa da doğrulanır. Kurala uymayan tek bir hücre ya da alan bütün "
    "girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "dim_column", "yield_column", "group_columns", "lactation_length", "decimals"],
    "description": "Kontrol günü tablosu, DIM ve verim sütunlarının adları, grup sütunları, laktasyon uzunluğu (gün) "
                   "ve kesir basamağı.",
    "properties": {
        "table": TABLO, "dim_column": SUTUN_ADI, "yield_column": SUTUN_ADI,
        "group_columns": {"type": "array", "uniqueItems": True, "items": SUTUN_ADI},
        "lactation_length": {"type": "string", "pattern": ONDALIK},
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["grouped", "single-lactation"]
SINIRLAR = ["decimals-range", "dim-minimum", "first-test-vs-length", "fraction-digits-max", "integer-digits-max",
            "last-test-vs-length", "length-minimum", "no-rows", "yield-minimum"]
UCLAR = ["decimal-forms", "fixed-names-allowed", "half-up-tie", "interleaved-groups", "key-exact-equality",
         "key-tuple", "long-interval", "records-after-length", "single-record"]
KAPSAM = {
    "grouped": "İki grup sütunu (inek, laktasyon), üç laktasyon, L 305: L'de kesme, tek kayıt ve tam yarı.",
    "single-lactation": "`group_columns` boş: bütün tablo tek laktasyon; L'den sonraki kayıt etkisiz ama sayılır.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; -1 ve 9 INVALID_INPUT.",
    "dim-minimum": "DIM 1 (`001`) geçerli; `0` INVALID_INPUT.",
    "yield-minimum": "Verim `0` ve `-0` geçerli; `-0.00000001` INVALID_INPUT.",
    "length-minimum": "L `1` geçerli; `0` (satırsız tabloda da), `305.5` ve JSON sayısı INVALID_INPUT.",
    "first-test-vs-length": "İlk kontrol L'de (L = d1), L'den bir gün sonra (y1 × L) ve bir gün önce (aradeğerli "
                            "kuyruk).",
    "last-test-vs-length": "Son kontrol L'de (kuyruk 0), bir gün önce (yn × 1), bir gün sonra (L'de aradeğer); L "
                           "ara bir kontrol gününe eşit.",
    "integer-digits-max": "32 tam basamaklı toplam geçerli; doğrudan ya da yuvarlamayla 10^32 INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı DIM ve verim hücreleri geçerli; 9 kesir basamaklı DIM INVALID_INPUT.",
    "no-rows": "Satırsız tablo: altı çıkış sütunu, `rows` boş; L `0` yine INVALID_INPUT.",
    "half-up-tie": "Toplam tam yarıda sıfırdan uzağa (2.5 → 3, 0.5 → 1, 5293.25 → 5293.3); yarının altı aşağı.",
    "interleaved-groups": "Grupların satırları iç içe; her grup tablo sırasıyla, gruplar ilk görülme sırasıyla.",
    "key-exact-equality": "`A`, `a`, `A `, boş ve yalnız boşluk anahtarı ayrı gruplar; yalnız boşluk sütun adı "
                          "çıkışta aynen; farklı grupların aynı DIM'i sorun değil.",
    "key-tuple": "Aynı inek iki laktasyon ayrı grup; (`A B`, `C`) ile (`A`, `B C`) ayrı anahtar.",
    "decimal-forms": "`045`, `001`, `3.0`, `150.0`, `100.00000000` DIM ve `305.0` L sayısal değeriyle; çıkışta en "
                     "kısa tam sayı.",
    "fixed-names-allowed": "Tabloda `total_yield`, `test_count` adlı kullanılmayan sütunlar ve `Total_Yield` grup "
                           "sütunu geçerli; kullanılmayan hücreler denetlenmez.",
    "long-interval": "Aralık uzunluğu ve ilk kontrol günü için sınır yok: 295 günlük aralık, ilk kontrol 200. gün, "
                     "son kontrol 20. gün.",
    "records-after-length": "L'den sonraki kayıtlar toplamı etkilemez, `test_count` ve `last_dim`'e girer.",
    "single-record": "Tek kayıtlı grupta her zaman y1 × L (d1 L'den küçük ya da büyük).",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "dim-zero"
OGRETI = ("Kontrol günleri arasındaki verim doğrusal kabul edilir; ilk kontrolden önce ilk verim, son kontrolden "
          "sonra son verim sabit sayılır. Toplam bu eğrinin 0'dan L'ye integralidir: ilk dönem dikdörtgen, aralar "
          "yamuk, L bir aralığın içindeyse L'deki aradeğerle yarım yamuk. Hesap kesin kesirle yapılır ve yalnız "
          "sonda bir kez yarımda sıfırdan uzağa yuvarlanır. Grup içinde DIM kesin artan olmalıdır; beceri sıralamaz.")
KAYNAK = ("Yöntem: Sargent, F.D., Lytton, V.H., Wall, O.G. (1968), Test interval method of calculating Dairy Herd "
          "Improvement Association records, Journal of Dairy Science 51:170–179; ilk dönem, ara yamuklar ve kuyruk "
          "sözleşmedeki açık formülle. Beklenen sonuçlar beceri koşusundan önce elle hesaplandı; yalnız aritmetik "
          "denetimi için tek tek ifadeler `fractions.Fraction` ile yeniden hesaplandı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her grup için: L ≤ d1 ise T = y1 × L; değilse T = y1 × d1 + Σ (yi + y(i+1))/2 × (d(i+1) − di)
(d(i+1) ≤ L olan çiftler) + kuyruk (dn ≤ L: yn × (L − dn); dn > L: yL = yk + (y(k+1) − yk)(L − dk)/(d(k+1) − dk),
kuyruk (yk + yL)/2 × (L − dk)). T bir kez `decimals` basamağına half_up yuvarlanır. Çıkış sütunları
group_columns..., total_yield, test_count, first_dim, last_dim.

Varsayımlar ve notlar:
- `decimals` için JSON `2.0` ile geçersiz vektör yazılmadı: vectors.json JCS ile yazıldığından `2.0`, `2` olur
  ve girdi geçerli hâle gelir. Sözleşmedeki `2.0` geçersizliği bu nedenle vektörle sınanmıyor.
- Sözleşmenin sessiz kaldığı noktalar için vektör yok: `lactation_length` baştaki sıfırlı (`0305`) yazımı;
  `dim_column` ya da `yield_column` adının sabit çıkış adlarından biri olması (yalnız kullanılmayan sütunlar
  sınandı); grup anahtarı hücrelerinin 32 tam basamak sınırı dışındaki etkisi yok.

## contract-example-1 (grouped)
Sözleşme Örnek 1. A/1: 30×10 = 300; (30+34)/2×30 = 960; (34+31.5)/2×35 = 1146.25; (31.5+12.2)/2×225 = 4916.25;
kuyruk 12.2×5 = 61 → 7383.5. B/2: 25×20 = 500; (25+9.5)/2×270 = 4657.5; yL = 9.5 − 2.4×15/40 = 8.6;
(9.5+8.6)/2×15 = 135.75 → 5293.25 → tam yarı → 5293.3. C/1: tek kayıt 20.5×305 = 6252.5; `045` → 45.

## contract-example-2 (single-lactation)
Sözleşme Örnek 2: 100 + 575 + (26+24)/2×30 = 750 → 1425; 120. gün etkisiz, test_count 4, last_dim 120.

## contract-example-3
Sözleşme Örnek 3: L 100 ≤ d1 150 → 12.25×100 = 1225 → `1225.0`; `150.0` → 150.

## no-rows
Örnek 1 tablosu satırsız → altı sütun, rows []. Satırsız ve L `0` → INVALID_INPUT.

## first-test-vs-length
L 30, decimals 2. P (30, 20), (60, 30): L = d1 → 20×30 = 600.00. Q (31, 18), (60, 30): L < d1 → 18×30 = 540.00.
R (29, 20), (59, 30): 20×29 = 580; yL = 20 + 10×1/30 = 20.333…; kuyruk (20 + 20.333…)/2×1 = 20.1666…;
T = 600.1666… → 600.17.

## last-test-vs-length
L 50, decimals 2. E (10, 20), (50, 30): 200 + 25×40 = 1200 → 1200.00 (kuyruk 0). B (10, 20), (49, 30):
200 + 25×39 = 1175 + 30×1 → 1205.00. A (10, 20), (51, 30): yL = 20 + 10×40/41 = 20 + 400/41;
kuyruk (40 + 400/41)/2×40 = 800 + 8000/41; T = 1000 + 8000/41 = 1195.1219… → 1195.12.
M (10, 20), (50, 30), (80, 10): L = 50 ara kontrol günü → 1200.00; 80 etkisiz; test_count 3, last_dim 80.

## half-up-tie
L 1, decimals 0, her grup tek kayıt DIM 1: 2.5 → 3; 2.49999999 → 2; 0.5 → 1 (half_even olsaydı 0); 0.49999999 → 0.

## dim-minimum
group_columns boş, L 4, decimals 0. (`001`=1, 10), (`3.0`=3, 14): 10×1 + (10+14)/2×2 + 14×1 = 10 + 24 + 14 = 48.
first_dim 1, last_dim 3.

## yield-minimum
L 30, decimals 2. Z (10, 0), (20, -0) → 0.00. Y (10, 10), (20, 0): 100 + 5×10 + 0 = 150.00.
Verim `-0.00000001` → INVALID_INPUT.

## decimals-eight
L 11, decimals 8. F tek kayıt (1, 0.00000001): 0.00000011. R (10, 1), (13, 2): 1×10 = 10; yL = 1 + 1/3;
kuyruk (1 + 4/3)/2×1 = 7/6; T = 67/6 = 11.16666666|67 → 11.16666667.

## long-interval
L `305.0` = 305, decimals 0. G1 (5, 40), (300, 10): 200 + 25×295 = 7375 + 10×5 = 50 → 7625.
G2 (200, 20), (300, 10): 4000 + 15×100 + 50 → 5550. G3 (10, 30), (20, 25): 300 + 27.5×10 = 275 + 25×285 = 7125 →
7700.

## key-exact-equality
Grup sütunu adı tek boşluk, L 10, decimals 0. `A`: (1, 1), (5, 3): 1 + 2×4 + 3×5 = 24, test_count 2.
`a` 2×10 = 20; `A ` 30; boş 40; tek boşluk 50. Sıra ilk görülme: A, a, `A `, boş, boşluk.

## key-tuple
group_columns [inek, lak], L 20, decimals 1. A/1 (10, 30), (20, 34): 300 + 32×10 = 620.0 (kuyruk 0).
A/2 (5, 20): 400.0. (`A B`, `C`) (1, 2): 40.0. (`A`, `B C`) (1, 3): 60.0.

## fixed-names-allowed
group_columns [Total_Yield], L 305, decimals 1. X (10, 30), (`100.00000000`, 20): 300 + 25×90 = 2250 + 20×205 = 4100
→ 6650.0; last_dim 100. Tablodaki `total_yield` ve `test_count` sütunları (abc, boş, ?) denetlenmez, taşınmaz.

## integer-digits-max
N = 10^32 − 1 (32 dokuz). Kayıtlar (1, 1.5), (2, 1), L N: 1.5 + 1.25 + (N − 2) = N + 0.75.
decimals 2 → N.75 (32 tam basamak, geçerli). decimals 0 → N + 1 = 10^32 → INVALID_INPUT.
Tek kayıt verim 4, L 24999999999999999999999999999999 → 99999999999999999999999999999996 (geçerli);
L 25000000000000000000000000000000 → 10^32 → INVALID_INPUT.

## Geçersiz girdiler
Taban: sütunlar inek, gun, kg; satırlar (A, 10, 30), (A, 40, 34), (B, 20, 25); group_columns [inek]; L 305;
decimals 1 (geçerli; A 10270, B 7625). Her vektör tek bir kusur taşır: DIM `0`, `10.5`, boş, `10.000000000`;
verim `-0.00000001`, `1e2`; A'nın 40'ı `10.0` (aynı DIM) ya da `9` (azalan); group_columns [] iken 10, 40, 20
(tek laktasyonda azalan); L `0`, `305.5`, JSON sayısı 305; decimals 9, -1; group_columns `inek` (metin), [gun],
[total_yield] (tabloda total_yield sütunu varken); dim_column = yield_column; tabloda olmayan verim sütunu;
fazladan alan.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SABIT = ["total_yield", "test_count", "first_dim", "last_dim"]


def L3(tablo, gruplar, uzunluk, ondalik, gun="gun", verim="kg"):
    return {"table": tablo, "dim_column": gun, "yield_column": verim, "group_columns": gruplar,
            "lactation_length": uzunluk, "decimals": ondalik}


def SONUC(gruplar, satirlar):
    return {"table": T(gruplar + SABIT, satirlar)}


K3 = ["k", "gun", "kg"]
N = "9" * 32
EX1_SUT = ["inek", "lak", "gun", "sut", "not"]
EX1 = [["A", "1", "10", "30", ""], ["B", "2", "20", "25", "x"], ["A", "1", "40", "34", ""],
       ["C", "1", "045", "20.5", ""], ["A", "1", "75", "31.5", ""], ["B", "2", "290", "9.5", ""],
       ["A", "1", "300", "12.2", ""], ["B", "2", "330", "7.1", "kuru"]]
TABAN_SUT = ["inek", "gun", "kg"]
TABAN = [["A", "10", "30"], ["A", "40", "34"], ["B", "20", "25"]]


def BOZ(satir, sutun, deger):
    satirlar = [list(s) for s in TABAN]
    satirlar[satir][sutun] = deger
    return L3(T(TABAN_SUT, satirlar), ["inek"], "305", 1)


def GECERSIZ(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


TEMEL = L3(T(TABAN_SUT, TABAN), ["inek"], "305", 1)
VEKTORLER = [
    {"id": "contract-example-1", "case": "typical", "oracle": "contract-example-1",
     "covers": ["decimal-forms", "grouped", "half-up-tie", "interleaved-groups", "records-after-length",
                "single-record"],
     "input": L3(T(EX1_SUT, EX1), ["inek", "lak"], "305", 1, verim="sut"),
     "expected": SONUC(["inek", "lak"], [["A", "1", "7383.5", "4", "10", "300"], ["B", "2", "5293.3", "3", "20", "330"],
                                         ["C", "1", "6252.5", "1", "45", "45"]])},
    {"id": "contract-example-2", "case": "typical", "oracle": "contract-example-2",
     "covers": ["decimals-range", "records-after-length", "single-lactation"],
     "input": L3(T(["gun", "kg"], [["5", "20"], ["30", "26"], ["90", "22"], ["120", "18"]]), [], "60", 0),
     "expected": SONUC([], [["1425", "4", "5", "120"]])},
    {"id": "contract-example-3", "case": "boundary", "oracle": "contract-example-3",
     "covers": ["decimal-forms", "first-test-vs-length", "single-lactation", "single-record"],
     "input": L3(T(["gun", "kg"], [["150.0", "12.25"]]), [], "100", 1),
     "expected": SONUC([], [["1225.0", "1", "150", "150"]])},
    {"id": "no-rows", "case": "boundary", "oracle": "no-rows", "covers": ["no-rows"],
     "input": L3(T(EX1_SUT, []), ["inek", "lak"], "305", 1, verim="sut"), "expected": SONUC(["inek", "lak"], [])},
    {"id": "first-test-vs-length", "case": "boundary", "oracle": "first-test-vs-length",
     "covers": ["first-test-vs-length", "grouped"],
     "input": L3(T(K3, [["P", "30", "20"], ["Q", "31", "18"], ["R", "29", "20"], ["P", "60", "30"],
                        ["Q", "60", "30"], ["R", "59", "30"]]), ["k"], "30", 2),
     "expected": SONUC(["k"], [["P", "600.00", "2", "30", "60"], ["Q", "540.00", "2", "31", "60"],
                               ["R", "600.17", "2", "29", "59"]])},
    {"id": "last-test-vs-length", "case": "boundary", "oracle": "last-test-vs-length",
     "covers": ["last-test-vs-length", "records-after-length"],
     "input": L3(T(K3, [["E", "10", "20"], ["B", "10", "20"], ["A", "10", "20"], ["M", "10", "20"],
                        ["E", "50", "30"], ["B", "49", "30"], ["A", "51", "30"], ["M", "50", "30"],
                        ["M", "80", "10"]]), ["k"], "50", 2),
     "expected": SONUC(["k"], [["E", "1200.00", "2", "10", "50"], ["B", "1205.00", "2", "10", "49"],
                               ["A", "1195.12", "2", "10", "51"], ["M", "1200.00", "3", "10", "80"]])},
    {"id": "half-up-tie", "case": "edge", "oracle": "half-up-tie",
     "covers": ["dim-minimum", "half-up-tie", "length-minimum", "single-record"],
     "input": L3(T(K3, [["H1", "1", "2.5"], ["H2", "1", "2.49999999"], ["H3", "1", "0.5"],
                        ["H4", "1", "0.49999999"]]), ["k"], "1", 0),
     "expected": SONUC(["k"], [["H1", "3", "1", "1", "1"], ["H2", "2", "1", "1", "1"], ["H3", "1", "1", "1", "1"],
                               ["H4", "0", "1", "1", "1"]])},
    {"id": "dim-minimum", "case": "boundary", "oracle": "dim-minimum",
     "covers": ["decimal-forms", "dim-minimum", "single-lactation"],
     "input": L3(T(["gun", "kg"], [["001", "10"], ["3.0", "14"]]), [], "4", 0),
     "expected": SONUC([], [["48", "2", "1", "3"]])},
    {"id": "yield-minimum", "case": "boundary", "oracle": "yield-minimum", "covers": ["yield-minimum"],
     "input": L3(T(K3, [["Z", "10", "0"], ["Y", "10", "10"], ["Z", "20", "-0"], ["Y", "20", "0"]]), ["k"], "30", 2),
     "expected": SONUC(["k"], [["Z", "0.00", "2", "10", "20"], ["Y", "150.00", "2", "10", "20"]])},
    {"id": "decimals-eight", "case": "boundary", "oracle": "decimals-eight",
     "covers": ["decimals-range", "fraction-digits-max"],
     "input": L3(T(K3, [["F", "1", "0.00000001"], ["R", "10", "1"], ["R", "13", "2"]]), ["k"], "11", 8),
     "expected": SONUC(["k"], [["F", "0.00000011", "1", "1", "1"], ["R", "11.16666667", "2", "10", "13"]])},
    {"id": "long-interval", "case": "edge", "oracle": "long-interval", "covers": ["decimal-forms", "long-interval"],
     "input": L3(T(K3, [["G1", "5", "40"], ["G2", "200", "20"], ["G3", "10", "30"], ["G3", "20", "25"],
                        ["G1", "300", "10"], ["G2", "300", "10"]]), ["k"], "305.0", 0),
     "expected": SONUC(["k"], [["G1", "7625", "2", "5", "300"], ["G2", "5550", "2", "200", "300"],
                               ["G3", "7700", "2", "10", "20"]])},
    {"id": "key-exact-equality", "case": "edge", "oracle": "key-exact-equality",
     "covers": ["key-exact-equality", "single-record"],
     "input": L3(T([" ", "gun", "kg"], [["A", "1", "1"], ["a", "1", "2"], ["A ", "1", "3"], ["", "1", "4"],
                                       [" ", "1", "5"], ["A", "5", "3"]]), [" "], "10", 0),
     "expected": SONUC([" "], [["A", "24", "2", "1", "5"], ["a", "20", "1", "1", "1"], ["A ", "30", "1", "1", "1"],
                               ["", "40", "1", "1", "1"], [" ", "50", "1", "1", "1"]])},
    {"id": "key-tuple", "case": "edge", "oracle": "key-tuple", "covers": ["grouped", "key-tuple"],
     "input": L3(T(["inek", "lak", "gun", "kg"], [["A", "1", "10", "30"], ["A", "2", "5", "20"],
                                                 ["A", "1", "20", "34"], ["A B", "C", "1", "2"],
                                                 ["A", "B C", "1", "3"]]), ["inek", "lak"], "20", 1),
     "expected": SONUC(["inek", "lak"], [["A", "1", "620.0", "2", "10", "20"], ["A", "2", "400.0", "1", "5", "5"],
                                         ["A B", "C", "40.0", "1", "1", "1"], ["A", "B C", "60.0", "1", "1", "1"]])},
    {"id": "fixed-names-allowed", "case": "edge", "oracle": "fixed-names-allowed",
     "covers": ["decimal-forms", "fixed-names-allowed", "fraction-digits-max"],
     "input": L3(T(["Total_Yield", "total_yield", "gun", "kg", "test_count"],
                   [["X", "abc", "10", "30", ""], ["X", "", "100.00000000", "20", "?"]]), ["Total_Yield"], "305", 1),
     "expected": {"table": T(["Total_Yield"] + SABIT, [["X", "6650.0", "2", "10", "100"]])}},
    {"id": "integer-digits-max", "case": "boundary", "oracle": "integer-digits-max",
     "covers": ["integer-digits-max", "single-lactation"],
     "input": L3(T(["gun", "kg"], [["1", "1.5"], ["2", "1"]]), [], N, 2),
     "expected": SONUC([], [[N + ".75", "2", "1", "2"]])},
    {"id": "integer-digits-max-single", "case": "boundary", "oracle": "integer-digits-max",
     "covers": ["integer-digits-max", "single-record"],
     "input": L3(T(["gun", "kg"], [["1", "4"]]), [], "2" + "4" + "9" * 30, 0),
     "expected": SONUC([], [["9" * 31 + "6", "1", "1", "1"]])},
    # geçersiz
    GECERSIZ("integer-digits-over-by-rounding", L3(T(["gun", "kg"], [["1", "1.5"], ["2", "1"]]), [], N, 0),
             ["integer-digits-max"]),
    GECERSIZ("integer-digits-over", L3(T(["gun", "kg"], [["1", "4"]]), [], "25" + "0" * 30, 0),
             ["integer-digits-max"]),
    GECERSIZ("no-rows-length-zero", L3(T(EX1_SUT, []), ["inek", "lak"], "0", 1, verim="sut"),
             ["length-minimum", "no-rows"]),
    GECERSIZ("dim-zero", BOZ(2, 1, "0"), ["dim-minimum"]),
    GECERSIZ("dim-fraction", BOZ(2, 1, "10.5")),
    GECERSIZ("dim-empty", BOZ(2, 1, "")),
    GECERSIZ("dim-fraction-digits-over", BOZ(2, 1, "20.000000000"), ["fraction-digits-max"]),
    GECERSIZ("yield-negative", BOZ(2, 2, "-0.00000001"), ["yield-minimum"]),
    GECERSIZ("yield-exponent", BOZ(2, 2, "1e2")),
    GECERSIZ("duplicate-dim-equal-forms", BOZ(1, 1, "10.0")),
    GECERSIZ("decreasing-dim", BOZ(1, 1, "9")),
    GECERSIZ("single-lactation-decreasing", {**TEMEL, "group_columns": []}),
    GECERSIZ("length-zero", {**TEMEL, "lactation_length": "0"}, ["length-minimum"]),
    GECERSIZ("length-fraction", {**TEMEL, "lactation_length": "305.5"}),
    GECERSIZ("length-number", {**TEMEL, "lactation_length": 305}),
    GECERSIZ("decimals-nine", {**TEMEL, "decimals": 9}, ["decimals-range"]),
    GECERSIZ("decimals-negative", {**TEMEL, "decimals": -1}, ["decimals-range"]),
    GECERSIZ("group-columns-string", {**TEMEL, "group_columns": "inek"}),
    GECERSIZ("group-columns-dim", {**TEMEL, "group_columns": ["gun"]}),
    GECERSIZ("group-columns-fixed-name",
             L3(T(["total_yield", "gun", "kg"], TABAN), ["total_yield"], "305", 1)),
    GECERSIZ("same-dim-yield", {**TEMEL, "yield_column": "gun"}),
    GECERSIZ("unknown-yield-column", {**TEMEL, "yield_column": "sut"}),
    GECERSIZ("extra-field", {**TEMEL, "method": "tim"}),
]
