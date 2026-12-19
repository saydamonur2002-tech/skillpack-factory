from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "water-quality-index"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compute the weighted arithmetic water quality index per sample row from request-given standards, ideal "
            "values and weights, exactly, and append it with an optional class column to the shared table.")
GOVDE = (
    "Her satırda (numune) istekte tanımlanan parametre ölçümlerinden ağırlıklı aritmetik su kalitesi indeksini "
    "(WQI) hesaplar ve `output_column` adıyla, `classes` verilmişse ardından `classes.column` sınıf sütunuyla "
    "tablonun sonuna ekler. Girdi sütunları ve hücreleri, satır sayısı ve sırası değişmez. Kaynak: Horton (1965) ve "
    "Brown, McClelland, Deininger ve Tozer (1972); yalnız formül kullanılır, standart değer, ağırlık ve sınıf "
    "ölçeği gömülmez.\n\n"
    "Girdi: `table`, `parameters` (en az 1 öğe; her biri tam olarak `column`, `standard`, `ideal`, `weight`), "
    "`output_column`, `decimals` (0–8 JSON tam sayısı) zorunlu; `classes` (`column`, `upper_bounds`, `labels`) "
    "isteğe bağlı; başka alan yok.\n\n"
    "- Parametre: `column` tabloda vardır ve parametreler arasında tekrarlanmaz; S_i = `standard` > 0; V_i0 = "
    "`ideal` herhangi bir ondalık; w_i = `weight` > 0; S_i ile V_i0 sayısal değerce eşitse geçersiz. Satır olmasa "
    "da doğrulanır.\n"
    "- q_i = 100 · |V_i − V_i0| / |S_i − V_i0| (mutlak değer; q_i ≥ 0). WQI = Σ w_i·q_i / Σ w_i, kesin kesirle; "
    "ara değer yuvarlanmaz. WQI bir kez `decimals` basamağına `half_up` (tam yarıda sıfırdan uzağa) yuvarlanır, "
    "tam `decimals` kesir basamağıyla yazılır (`decimals` 0 ise nokta yok); `-0` yazılmaz; üst sınır yoktur. "
    "Yazılacak değer 32 tam basamağa sığmazsa girdi geçersizdir.\n"
    "- Sınıflar: `upper_bounds` en az 1, sayısal değerce kesin artan (eksi sınır olabilir); `labels` tam "
    "`upper_bounds` + 1 öğe, boş olmayan ve birbirinden farklı (birebir dizgi). x ≤ u1 → `labels[0]`; "
    "u_i < x ≤ u_(i+1) → `labels[i]`; x > uk → `labels[k]`. x, yazılan yuvarlanmış WQI'dir.\n\n"
    "Önkoşullar: parametre hücreleri ve `standard`, `ideal`, `weight`, `upper_bounds` öğeleri JSON metni ve ondalık "
    "metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç, kırpma yok; `-0` sıfırdır); ölçümün işareti "
    "serbesttir; boş ya da sayı olmayan ölçüm bütün girdiyi geçersiz yapar. `output_column` ve `classes.column` "
    "tabloda yoktur ve birbirinden farklıdır. Sütun adları birebir dizgi eşitliğiyle eşlenir. Her satır başlık "
    "genişliğindedir; adı geçmeyen sütunlar denetlenmez. Satırsız tablo: yalnız yeni sütun adları eklenir, bütün "
    "istek kuralları yine denetlenir.")
SAYI = {"type": "string", "pattern": ONDALIK}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "parameters", "output_column", "decimals"],
    "description": "Tablo, parametre tanımları (sütun, standart, ideal, ağırlık), WQI sütun adı, kesir basamağı ve "
                   "isteğe bağlı sınıf ölçeği.",
    "properties": {
        "table": TABLO,
        "parameters": {"type": "array", "minItems": 1, "items": {
            "type": "object", "additionalProperties": False, "required": ["column", "standard", "ideal", "weight"],
            "properties": {"column": SUTUN_ADI, "standard": SAYI, "ideal": SAYI, "weight": SAYI}}},
        "output_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
        "classes": {"type": "object", "additionalProperties": False, "required": ["column", "upper_bounds", "labels"],
                    "properties": {"column": SUTUN_ADI,
                                   "upper_bounds": {"type": "array", "minItems": 1, "items": SAYI},
                                   "labels": {"type": "array", "minItems": 2, "uniqueItems": True,
                                              "items": {"type": "string", "minLength": 1}}}},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["with-classes", "without-classes"]
SINIRLAR = ["decimals-range", "fraction-digits-max", "integer-digits-max", "labels-count", "no-rows",
            "parameters-min", "standard-ideal-distinct", "standard-positive", "upper-bounds-increasing",
            "upper-bounds-min", "upper-bound-inclusive", "weight-positive"]
UCLAR = ["absolute-deviation", "classify-rounded-value", "duplicate-sample-ids", "equal-decimal-forms",
         "half-up-tie", "negative-bounds", "negative-measurements", "negative-zero", "not-a-tie",
         "standard-below-ideal"]
KAPSAM = {
    "with-classes": "pH, bulanıklık, nitrat; ağırlık 2, 1, 1; beş sınıflı ölçek; 100'ü aşan WQI.",
    "without-classes": "Standardı idealin altında çözünmüş oksijen ve BOİ; sınıf sütunu yazılmaz.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9, -1 ve `\"2\"` INVALID_INPUT.",
    "parameters-min": "Tek parametre geçerli; boş `parameters` INVALID_INPUT.",
    "standard-ideal-distinct": "S − V0 = 0.00000001 geçerli (q 100 kat büyür); `3` ve `3.0` eşit → INVALID_INPUT "
                               "(satırsız tabloda da).",
    "standard-positive": "`standard` 0.00000001 geçerli; `0` INVALID_INPUT (ideal 1 iken).",
    "weight-positive": "`weight` 0.00000001 geçerli; `0` INVALID_INPUT.",
    "upper-bound-inclusive": "Üst sınır dahil, alt sınır hariç: 25 → ilk etiket, 25.01 → ikinci; 50 → ikinci, "
                             "50.01 → üçüncü.",
    "upper-bounds-increasing": "50 ve 50.00000001 geçerli; 50 ve 50.0 eşit → INVALID_INPUT.",
    "upper-bounds-min": "Tek sınır ve iki etiket geçerli; boş `upper_bounds` INVALID_INPUT.",
    "labels-count": "Etiket sayısı sınır sayısı + 1; bir eksik INVALID_INPUT.",
    "integer-digits-max": "32 dokuzluk WQI ve 32 dokuz.4 geçerli; 32 dokuz.5, `decimals` 0 ile 10^32 olur → "
                          "INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı `ideal` ve ölçüm kesin hesaplanır; 9 kesir basamaklı ölçüm "
                           "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: WQI ve sınıf sütun adları eklenir; S = V0 olan parametre yine INVALID_INPUT.",
    "absolute-deviation": "İdealin altındaki ölçüm eksi değil artı alt indeks verir; işaretli formülde iki "
                          "parametre birbirini götürürdü.",
    "standard-below-ideal": "Standart idealin altında (çözünmüş oksijen 5, ideal 14.6): 3.2 ölçüm 118.75 alt indeks, "
                            "idealin üstündeki 15.2 de sapma sayılır (6.25).",
    "classify-rounded-value": "Sınıf yazılan değerle seçilir: sınır 25.5 iken 25.5 → `26` ikinci etiket, 50.4 → "
                              "`50` ikinci etiket.",
    "half-up-tie": "WQI tam yarıda sıfırdan uzağa: 0.5 → 1, 119.0625 → 119.063, 9.6875 → 9.688.",
    "not-a-tie": "Ağırlıklı ortalama 100/9 ve 200/9 en yakına; 0.00499999 → 0.00, 0.00500001 → 0.01.",
    "negative-measurements": "Eksi ölçüm ve eksi ideal geçerli; mutlak sapma alınır.",
    "negative-bounds": "Eksi sınırlar kabul edilir; 0 WQI `-1 < 0 ≤ 0` aralığına düşer. Yalnız boşluktan oluşan ve "
                       "harfi farklı etiketler ile yalnız boşluk WQI sütun adı geçerli.",
    "negative-zero": "`-0` ideal ve ölçümler sıfırdır; sıfır WQI `0.00` yazılır.",
    "equal-decimal-forms": "`08.5`, `007`, `1.0`, `0100`, `008.50` sayısal değeriyle kullanılır; hücreler aynen kalır.",
    "duplicate-sample-ids": "Aynı numune kimliğini taşıyan satırlar birleştirilmez, ayrı hesaplanır.",
}
ORNEK_GECERLI = "with-classes"
ORNEK_GECERSIZ = "standard-equals-ideal"
OGRETI = ("Her parametrenin alt indeksi, ölçümün ideal değerden mutlak sapmasının standart ile ideal arasındaki "
          "mutlak farka oranının yüz katıdır. İndeks, alt indekslerin istekte verilen ağırlıklarla ağırlıklı "
          "ortalamasıdır; kesin kesirle hesaplanır ve yalnız sonda bir kez yuvarlanır. Sınıf, yazılan yuvarlanmış "
          "değere göre üst sınır dahil seçilir.")
KAYNAK = ("Formül: Horton (1965), \"An index number system for rating water quality\", J. Water Pollution Control "
          "Federation 37(3); Brown, McClelland, Deininger ve Tozer (1972), \"A water quality index — crashing the "
          "psychological barrier\". Vektörlerdeki standart, ideal, ağırlık ve sınıf sınırı değerleri yalnız elle "
          "hesap için uydurulmuştur, hiçbir yönetmelikten alınmamıştır. Beklenen sonuçlar beceri koşusundan önce "
          "elle hesaplandı; yalnız aritmetik denetimi için ayrı bir `fractions.Fraction` hesabıyla karşılaştırıldı "
          "(beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle, kesin kesirle hesaplandı. q_i = 100 · |V_i − V_i0| / |S_i − V_i0|; WQI = Σ w_i·q_i / Σ w_i; WQI bir kez `half_up` ile
yuvarlanır; sınıf yazılan değerle, üst sınır dahil seçilir. Değerler yalnız hesap için uydurulmuştur.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da şemaya yansımıyor):
- `decimals` için JSON `2.0` ile geçersiz vektör yazılmadı: vectors.json JCS ile yazılır ve `2.0` orada `2` olur, girdi
  geçerli hâle gelir. Sözleşmedeki `2.0` kuralı bu yüzden vektörle sınanmadı.
- `classes.column` `Class` ile tablodaki `class` sütunu çakışmaz ve `A` ile `a` etiketleri farklıdır: sözleşmenin
  birebir dizgi eşitliği kuralından çıkarıldı.
- Hangi kuralın önce denetlendiği sonucu değiştirmez; hepsi aynı hata zarfıdır.

## with-classes
Parametreler: ph (S 8.5, V0 7, w 2), bulaniklik (S 5, V0 0, w 1), nitrat (S 50, V0 0, w 1); Σw = 4; decimals 2.
Sınırlar 25, 50, 75, 100; etiketler mukemmel, iyi, orta, kotu, icilemez.
n1: ph 7.3 → 100·0.3/1.5 = 20; bul 1 → 20; nit 10 → 20; (40 + 20 + 20)/4 = 20 → 20.00 → mukemmel.
n2: ph 6.7 → 100·0.3/1.5 = 20 (mutlak); bul 2.5 → 50; nit 30 → 60; (40 + 50 + 60)/4 = 37.5 → 37.50 → iyi.
n3: ph 8.5 → 100; bul 5 → 100; nit 50 → 100; 100 → 100.00 → kotu (100 ≤ 100).
n4: ph 9.25 → 100·2.25/1.5 = 150; bul 7 → 140; nit 25 → 50; (300 + 140 + 50)/4 = 122.5 → 122.50 → icilemez.
n5: ph 7, bul 0, nit 0 → 0 → 0.00 → mukemmel.

## without-classes
do (S 5, V0 14.6, w 3), bod (S 5, V0 0, w 1); |S − V0| = 9.6 ve 5; Σw = 4; decimals 3; sınıf yok.
9.8, 2: q_do = 100·4.8/9.6 = 50; q_bod = 40; (150 + 40)/4 = 47.5 → 47.500.
14.6, 0.5: 0 ve 10; 10/4 = 2.5 → 2.500.
3.2, 6: 100·11.4/9.6 = 118.75; 120; (356.25 + 120)/4 = 119.0625 → tam yarı → 119.063.
15.2, 1: 100·0.6/9.6 = 6.25 (idealin üstü de sapma); 20; (18.75 + 20)/4 = 9.6875 → tam yarı → 9.688.

## decimals-range
Tek parametre x (S 3, V0 0, w 1): q = 100x/3.
decimals 0: 1 → 33.33… → 33; 2 → 66.66… → 67; 0.015 → 0.5 → 1 (tam yarı); 0 → 0.
decimals 8, sınıf sınırı [50], etiketler dusuk, yuksek: 1 → 33.33333333|33 → 33.33333333 dusuk;
2 → 66.66666666|67 → 66.66666667 yuksek; 0.015 → 0.50000000 dusuk; 0 → 0.00000000 dusuk.
decimals 9, -1, `"2"` → INVALID_INPUT.

## standard-ideal-distinct
x (S 3, V0 2.99999999, w 1), decimals 0; |S − V0| = 0.00000001.
3 → 100·0.00000001/0.00000001 = 100; 2.99999999 → 0; 3.00000001 → 200; 2.99999998 → 100.
S `3`, V0 `3.0` → INVALID_INPUT. Satırsız tabloda S `7`, V0 `7` → INVALID_INPUT.

## standard-positive
x (S 0.00000001, V0 0, w 1), decimals 0: 0.00000001 → 100; 0 → 0; -0.00000001 → 100 (mutlak).
S `0`, V0 `1` → INVALID_INPUT (S = V0 değil, yalnız S > 0 kuralı).

## weight-positive
a (S 100, V0 0, w 0.00000001), b (S 100, V0 0, w 1), decimals 8; Σw = 1.00000001.
a 100, b 0 → 0.00000001·100 / 1.00000001 = 0.00000099999999… → 0.00000100.
a 0, b 100 → 100/1.00000001 = 99.999999000000009… → 99.99999900.
`weight` `0` → INVALID_INPUT.

## upper-bound-inclusive
x (S 100, V0 0, w 1): q = x. decimals 2, sınırlar 25, 50; etiketler L, M, H.
0 → 0.00 L; 25 → 25.00 L; 25.01 → M; 50 → 50.00 M; 50.01 → H.
Aynı vektörde yarı denemeleri: 0.00499999 → 0.00 L; 0.00500001 → 0.01 L; 0.005 → tam yarı → 0.01 L; 0.125 → 0.13 L.
Etiket sayısı 2 (sınır + 1 değil) → INVALID_INPUT.

## upper-bounds-increasing
q = x, decimals 8, sınırlar 50, 50.00000001; etiketler a, b, c.
50 → 50.00000000 a; 50.00000001 → b; 50.00000002 → c.
Sınırlar 50 ve 50.0 → INVALID_INPUT.

## upper-bounds-min
Tek sınır `decimals-range` bölümünde (decimals 8). Boş `upper_bounds` → INVALID_INPUT.

## integer-digits-max
N = 32 dokuz; q = x (S 100, V0 0), decimals 0: N → N; N.4 → N. N.5 → half_up → 10^32 (33 basamak) → INVALID_INPUT.

## fraction-digits-max
8 kesir basamaklı değerler `standard-ideal-distinct` bölümünde. Ölçüm `1.000000001` (9 kesir) → INVALID_INPUT.

## no-rows
columns [id, x], rows [], sınıflı → columns [id, x, wqi, class], rows [].

## absolute-deviation
ph (S 8.5, V0 7, w 1), tds (S 500, V0 0, w 1), decimals 2.
6.4, 200: q_ph = 100·0.6/1.5 = 40; q_tds = 40; (40 + 40)/2 = 40 → 40.00. İşaretli formül −40 + 40 = 0 verirdi.
7.15, 60: q_ph = 10; q_tds = 12; 22/2 = 11 → 11.00.

## classify-rounded-value
q = x, decimals 0, sınırlar 25.5, 50; etiketler L, M, H.
25.4 → 25 → L. 25.5 → tam yarı → 26 → M (kesin 25.5 olsaydı L). 50.4 → 50 → M (kesin 50.4 olsaydı H). 50.5 → 51 → H.

## not-a-tie
x (S 3, V0 0, w 1), y (S 3, V0 0, w 2), decimals 2: (1, 0) → 100/3 / 3 = 100/9 = 11.11…→ 11.11;
(0, 1) → 200/3 / 3 = 200/9 = 22.22… → 22.22.
Yarıya yakın tek parametre değerleri (0.00499999, 0.00500001, 0.005, 0.125) `upper-bound-inclusive` bölümünde.

## negative-measurements
sicaklik (S 25, V0 15, w 1), redoks (S 4, V0 -4, w 1), decimals 2.
-5, -8: q1 = 100·20/10 = 200; q2 = 100·4/8 = 50; 250/2 = 125 → 125.00.
15, -4: 0 ve 0 → 0.00.

## negative-bounds
q = x, decimals 2, sınırlar -1, 0, 10; etiketler " ", "  ", "A", "a"; WQI sütunu " ", sınıf sütunu `Class`; tabloda
`class` sütunu da var (aynen kalır).
0 → 0.00 → -1 < 0 ≤ 0 → "  "; 10 → 10.00 → "A"; 10.01 → "a". Hiçbir WQI ≤ -1 olamaz.

## equal-decimal-forms
ph (S `08.5`, V0 `007`, w `1.0`), kir (S `0100`, V0 `-0`, w `01`), decimals 2; Σw = 2.
`07.0`, `008.50` → 0 ve 8.5 → 4.25. `-0`, `-0.0` → q_ph = 100·7/1.5 = 466.66…, 0 → 233.33… → 233.33.
`7`, `-0` → 0 → 0.00 (`-0.00` değil).

## duplicate-sample-ids
x (S 3, V0 0, w 1), decimals 1: (S1, 1.5) → 50.0; (S1, 3) → 100.0. Aynı kimlik iki satır kalır.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
P = lambda sutun, s, i, w: {"column": sutun, "standard": s, "ideal": i, "weight": w}  # noqa: E731
K = lambda sutun, sinirlar, etiketler: {"column": sutun, "upper_bounds": sinirlar, "labels": etiketler}  # noqa: E731


def W(sutunlar, satirlar, parametreler, ondalik=2, cikis="wqi", sinif=None):
    g = {"table": T(sutunlar, satirlar), "parameters": parametreler, "output_column": cikis, "decimals": ondalik}
    if sinif is not None:
        g["classes"] = sinif
    return g


def SONUC(sutunlar, satirlar, ekler):
    return {"table": T(sutunlar, [r + e for r, e in zip(satirlar, ekler)])}


N = "9" * 32
X = ["id", "x"]
XW = ["id", "x", "wqi"]
XWC = ["id", "x", "wqi", "class"]
PX = lambda s="100", i="0", w="1": [P("x", s, i, w)]  # noqa: E731
LMH = lambda sinirlar: K("class", sinirlar, ["L", "M", "H"])  # noqa: E731
SAT = lambda *degerler: [[f"r{k + 1}", v] for k, v in enumerate(degerler)]  # noqa: E731
TEK = SAT("1")

TIP_S = ["numune", "tarih", "ph", "bulaniklik", "nitrat"]
TIP = [["n1", "2026-11-02", "7.3", "1", "10"], ["n2", "2026-11-02", "6.7", "2.5", "30"],
       ["n3", "2026-11-09", "8.5", "5", "50"], ["n4", "2026-11-09", "9.25", "7", "25"],
       ["n5", "2026-11-16", "7", "0", "0"]]
TIP_P = [P("ph", "8.5", "7", "2"), P("bulaniklik", "5", "0", "1"), P("nitrat", "50", "0", "1")]
TIP_K = K("sinif", ["25", "50", "75", "100"], ["mukemmel", "iyi", "orta", "kotu", "icilemez"])
DO_S = ["nokta", "do", "bod"]
DO = [["N1", "9.8", "2"], ["N2", "14.6", "0.5"], ["N3", "3.2", "6"], ["N4", "15.2", "1"]]
DO_P = [P("do", "5", "14.6", "3"), P("bod", "5", "0", "1")]
D = SAT("1", "2", "0.015", "0")
NEAR = SAT("3", "2.99999999", "3.00000001", "2.99999998")
TINY = SAT("0.00000001", "0", "-0.00000001")
WP_S = ["id", "a", "b"]
WP = [["r1", "100", "0"], ["r2", "0", "100"]]
INC = SAT("0", "25", "25.01", "50", "50.01", "0.00499999", "0.00500001", "0.005", "0.125")
INC2 = SAT("50", "50.00000001", "50.00000002")
BIG = SAT(N, N + ".4")
AB_S = ["id", "ph", "tds"]
AB = [["r1", "6.4", "200"], ["r2", "7.15", "60"]]
CR = SAT("25.4", "25.5", "50.4", "50.5")
NT_S = ["id", "x", "y"]
NT = [["r1", "1", "0"], ["r2", "0", "1"]]
NM_S = ["id", "sicaklik", "redoks"]
NM = [["r1", "-5", "-8"], ["r2", "15", "-4"]]
NB_S = ["id", "x", "class"]
NB = [["r1", "0", "eski"], ["r2", "10", ""], ["r3", "10.01", "B"]]
EF_S = ["id", "ph", "kir"]
EF = [["r1", "07.0", "008.50"], ["r2", "-0", "-0.0"], ["r3", "7", "-0"]]
EF_P = [P("ph", "08.5", "007", "1.0"), P("kir", "0100", "-0", "01")]
DS = [["S1", "1.5"], ["S1", "3"]]

VEKTORLER = [
    {"id": "with-classes", "case": "typical", "covers": ["absolute-deviation", "upper-bound-inclusive", "with-classes"],
     "oracle": "with-classes", "input": W(TIP_S, TIP, TIP_P, 2, "wqi", TIP_K),
     "expected": SONUC(TIP_S + ["wqi", "sinif"], TIP,
                       [["20.00", "mukemmel"], ["37.50", "iyi"], ["100.00", "kotu"], ["122.50", "icilemez"],
                        ["0.00", "mukemmel"]])},
    {"id": "without-classes", "case": "typical", "covers": ["half-up-tie", "standard-below-ideal", "without-classes"],
     "oracle": "without-classes", "input": W(DO_S, DO, DO_P, 3),
     "expected": SONUC(DO_S + ["wqi"], DO, [["47.500"], ["2.500"], ["119.063"], ["9.688"]])},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie", "parameters-min"],
     "oracle": "decimals-range", "input": W(X, D, PX("3"), 0),
     "expected": SONUC(XW, D, [["33"], ["67"], ["1"], ["0"]])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range", "upper-bounds-min"],
     "oracle": "decimals-range", "input": W(X, D, PX("3"), 8, "wqi", K("class", ["50"], ["dusuk", "yuksek"])),
     "expected": SONUC(XWC, D, [["33.33333333", "dusuk"], ["66.66666667", "yuksek"], ["0.50000000", "dusuk"],
                                ["0.00000000", "dusuk"]])},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": W(X, TEK, PX("3"), 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": W(X, TEK, PX("3"), -1)},
    {"id": "decimals-string", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": W(X, TEK, PX("3"), "2")},
    {"id": "parameters-empty", "case": "invalid", "covers": ["parameters-min"], "oracle": "sozlesme",
     "input": W(X, TEK, [], 2)},
    {"id": "standard-ideal-near", "case": "boundary", "covers": ["fraction-digits-max", "standard-ideal-distinct"],
     "oracle": "standard-ideal-distinct", "input": W(X, NEAR, PX("3", "2.99999999"), 0),
     "expected": SONUC(XW, NEAR, [["100"], ["0"], ["200"], ["100"]])},
    {"id": "standard-equals-ideal", "case": "invalid", "covers": ["standard-ideal-distinct"], "oracle": "sozlesme",
     "input": W(X, SAT("1.5"), PX("3", "3.0"), 0)},
    {"id": "standard-positive-min", "case": "boundary", "covers": ["negative-measurements", "standard-positive"],
     "oracle": "standard-positive", "input": W(X, TINY, PX("0.00000001"), 0),
     "expected": SONUC(XW, TINY, [["100"], ["0"], ["100"]])},
    {"id": "standard-zero", "case": "invalid", "covers": ["standard-positive"], "oracle": "sozlesme",
     "input": W(X, TEK, PX("0", "1"), 2)},
    {"id": "weight-positive-min", "case": "boundary", "covers": ["weight-positive"], "oracle": "weight-positive",
     "input": W(WP_S, WP, [P("a", "100", "0", "0.00000001"), P("b", "100", "0", "1")], 8),
     "expected": SONUC(WP_S + ["wqi"], WP, [["0.00000100"], ["99.99999900"]])},
    {"id": "weight-zero", "case": "invalid", "covers": ["weight-positive"], "oracle": "sozlesme",
     "input": W(X, TEK, PX("3", "0", "0"), 2)},
    {"id": "upper-bound-inclusive", "case": "boundary", "covers": ["half-up-tie", "labels-count", "not-a-tie", "upper-bound-inclusive"],
     "oracle": "upper-bound-inclusive", "input": W(X, INC, PX(), 2, "wqi", LMH(["25", "50"])),
     "expected": SONUC(XWC, INC, [["0.00", "L"], ["25.00", "L"], ["25.01", "M"], ["50.00", "M"], ["50.01", "H"],
                                 ["0.00", "L"], ["0.01", "L"], ["0.01", "L"], ["0.13", "L"]])},
    {"id": "labels-short", "case": "invalid", "covers": ["labels-count"], "oracle": "sozlesme",
     "input": W(X, TEK, PX(), 2, "wqi", K("class", ["25", "50"], ["L", "M"]))},
    {"id": "upper-bounds-increasing-min", "case": "boundary", "covers": ["upper-bounds-increasing"],
     "oracle": "upper-bounds-increasing",
     "input": W(X, INC2, PX(), 8, "wqi", K("class", ["50", "50.00000001"], ["a", "b", "c"])),
     "expected": SONUC(XWC, INC2, [["50.00000000", "a"], ["50.00000001", "b"], ["50.00000002", "c"]])},
    {"id": "upper-bounds-equal", "case": "invalid", "covers": ["upper-bounds-increasing"], "oracle": "sozlesme",
     "input": W(X, TEK, PX(), 2, "wqi", LMH(["50", "50.0"]))},
    {"id": "upper-bounds-empty", "case": "invalid", "covers": ["upper-bounds-min"], "oracle": "sozlesme",
     "input": W(X, TEK, PX(), 2, "wqi", K("class", [], ["L"]))},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": W(X, BIG, PX(), 0), "expected": SONUC(XW, BIG, [[N], [N]])},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": W(X, SAT(N + ".5"), PX(), 0)},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": W(X, SAT("1.000000001"), PX("3"), 2)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": W(X, [], PX("3"), 2, "wqi", LMH(["25", "50"])), "expected": {"table": T(XWC, [])}},
    {"id": "no-rows-standard-equals-ideal", "case": "invalid", "covers": ["no-rows", "standard-ideal-distinct"],
     "oracle": "sozlesme", "input": W(X, [], PX("7", "7"), 2)},
    # uçlar
    {"id": "absolute-deviation", "case": "edge", "covers": ["absolute-deviation"], "oracle": "absolute-deviation",
     "input": W(AB_S, AB, [P("ph", "8.5", "7", "1"), P("tds", "500", "0", "1")], 2),
     "expected": SONUC(AB_S + ["wqi"], AB, [["40.00"], ["11.00"]])},
    {"id": "classify-rounded-value", "case": "edge", "covers": ["classify-rounded-value", "half-up-tie"],
     "oracle": "classify-rounded-value", "input": W(X, CR, PX(), 0, "wqi", LMH(["25.5", "50"])),
     "expected": SONUC(XWC, CR, [["25", "L"], ["26", "M"], ["50", "M"], ["51", "H"]])},
    {"id": "not-a-tie-weighted", "case": "edge", "covers": ["not-a-tie"], "oracle": "not-a-tie",
     "input": W(NT_S, NT, [P("x", "3", "0", "1"), P("y", "3", "0", "2")], 2),
     "expected": SONUC(NT_S + ["wqi"], NT, [["11.11"], ["22.22"]])},
    {"id": "negative-measurements", "case": "edge", "covers": ["negative-measurements"],
     "oracle": "negative-measurements",
     "input": W(NM_S, NM, [P("sicaklik", "25", "15", "1"), P("redoks", "4", "-4", "1")], 2),
     "expected": SONUC(NM_S + ["wqi"], NM, [["125.00"], ["0.00"]])},
    {"id": "negative-bounds", "case": "edge", "covers": ["negative-bounds"], "oracle": "negative-bounds",
     "input": W(NB_S, NB, PX(), 2, " ", K("Class", ["-1", "0", "10"], [" ", "  ", "A", "a"])),
     "expected": SONUC(NB_S + [" ", "Class"], NB, [["0.00", "  "], ["10.00", "A"], ["10.01", "a"]])},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms", "negative-zero"],
     "oracle": "equal-decimal-forms", "input": W(EF_S, EF, EF_P, 2),
     "expected": SONUC(EF_S + ["wqi"], EF, [["4.25"], ["233.33"], ["0.00"]])},
    {"id": "duplicate-sample-ids", "case": "edge", "covers": ["duplicate-sample-ids"],
     "oracle": "duplicate-sample-ids", "input": W(X, DS, PX("3"), 1),
     "expected": SONUC(XW, DS, [["50.0"], ["100.0"]])},
    # önkoşullar ve şema
    {"id": "duplicate-parameter-column", "case": "invalid", "oracle": "sozlesme",
     "input": W(X, TEK, [P("x", "3", "0", "1"), P("x", "5", "0", "1")], 2)},
    {"id": "unknown-parameter-column", "case": "invalid", "oracle": "sozlesme",
     "input": W(X, TEK, [P("X", "3", "0", "1")], 2)},
    {"id": "class-equals-output", "case": "invalid", "oracle": "sozlesme",
     "input": W(X, TEK, PX(), 2, "wqi", K("wqi", ["50"], ["L", "H"]))},
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme",
     "input": W(X, TEK, PX(), 2, "x")},
    {"id": "empty-cell", "case": "invalid", "oracle": "sozlesme",
     "input": W(X, SAT("1", ""), PX("3"), 2)},
    {"id": "below-detection-cell", "case": "invalid", "oracle": "sozlesme",
     "input": W(X, SAT("<0.5"), PX("3"), 2)},
    {"id": "standard-json-number", "case": "invalid", "oracle": "sozlesme",
     "input": W(X, TEK, [{"column": "x", "standard": 8.5, "ideal": "7", "weight": "1"}], 2)},
    {"id": "parameter-extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": W(X, TEK, [{**P("x", "3", "0", "1"), "unit": "mg/L"}], 2)},
    {"id": "duplicate-labels", "case": "invalid", "oracle": "sozlesme",
     "input": W(X, TEK, PX(), 2, "wqi", K("class", ["50"], ["L", "L"]))},
]
