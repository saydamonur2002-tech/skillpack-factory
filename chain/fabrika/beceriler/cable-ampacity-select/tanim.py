from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "cable-ampacity-select"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Select per row the smallest conductor size whose corrected ampacity Iz = It x k is at least the design "
            "current Ib, from a caller-supplied ampacity table, and append the size and Iz to the shared table.")
GOVDE = (
    "Her satırda tasarım akımı Ib ve isteğe bağlı düzeltme katsayılarından, istekte verilen akım taşıma tablosunda "
    "düzeltilmiş taşıma akımı Iz = It × k ≥ Ib olan en küçük kesiti seçer; seçilen kesiti ve Iz değerini iki yeni "
    "sütun olarak en sona ekler. Diğer sütunlar ve satır sırası değişmez. Kaynak: kamuya açık genel kablo "
    "boyutlandırma tanımı (Iz = It × k1 × k2 × …, Ib ≤ Iz). Beceriye gömülü kesit/akım tablosu yoktur; tablo her "
    "çağrıda kullanıcıdan gelir.\n\n"
    "Doğruluk sınırı: sonuç yalnız verilen tablo ve katsayılar kadar doğrudur. Döşeme yöntemi, ortam sıcaklığı, "
    "gruplama, koruma cihazı koordinasyonu, gerilim düşümü, kısa devre ısıl dayanımı denetlenmez. Birim dönüşümü "
    "yoktur: akımlar A, kesit mm².\n\n"
    "Girdi: `table`, `current_column`, isteğe bağlı `factor_columns` (en az 1 öğeli dizi), `ampacity_table` "
    "(`{\"size\": ondalık metin, \"ampacity\": ondalık metin}` öğeleri, en az 1), `size_output_column`, "
    "`ampacity_output_column`, `decimals` (0–8 JSON tam sayısı); başka alan yoktur.\n\n"
    "- `current_column` ve `factor_columns` öğeleri tabloda vardır ve hepsi birbirinden farklıdır; iki çıkış adı "
    "tabloda yoktur ve birbirinden farklıdır. Parametreler ve `ampacity_table` satır olmasa da doğrulanır.\n"
    "- `ampacity_table`: `size` ve `ampacity` JSON metni, ondalık deseni, > 0; `size` ve `ampacity` dizideki sırayla "
    "sayısal değerce kesin artan (`2.5` ile `2.50` aynı kesittir). Beceri sıralama yapmaz.\n"
    "- Ondalık metin deseni `^-?[0-9]{1,32}(\\.[0-9]{1,8})?$` (nokta ayraç; `-0` sıfırdır). Ib ≥ 0; her katsayı "
    "> 0 (yüzde değil çarpan; 1'den büyük olabilir).\n"
    "- Hesap: k = katsayıların kesin çarpımı (alan yoksa 1); tablo sırayla taranır, kesin Iz = It × k ≥ Ib olan ilk "
    "öğe seçilir (eşitlik yeterli; yuvarlanmış değerle karşılaştırılmaz). Öğe yoksa iki çıkış hücresi `\"\"`.\n"
    "- Yazım: kesit yuvarlamasız, sondaki kesir sıfırları ve boş kalan nokta atılarak (`2.50` → `2.5`, `16.0` → "
    "`16`); Iz `decimals` kesir basamağına `half_up` (tam yarıda sıfırdan uzağa) bir kez yuvarlanır ve tam "
    "`decimals` basamakla yazılır. Yazılacak Iz'nin yuvarlanmış tam kısmı 32 basamağı aşarsa girdi geçersizdir.\n"
    "- Satırsız tablo: yalnız iki sütun adı eklenir. Adı geçmeyen sütunlar denetlenmez, aynen taşınır.\n\n"
    "Önkoşullar: sütun adları birebir eşleşir (harf duyarlı, kırpma yok; `\" \"` geçerli ad); her satır başlık "
    "genişliğinde. Kurala uymayan tek bir hücre bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "current_column", "ampacity_table", "size_output_column", "ampacity_output_column",
                 "decimals"],
    "description": "Tablo, tasarım akımı sütunu, isteğe bağlı katsayı sütunları, kesit/akım tablosu, iki yeni sütun "
                   "adı ve Iz kesir basamağı.",
    "properties": {
        "table": TABLO, "current_column": SUTUN_ADI,
        "factor_columns": {"type": "array", "minItems": 1, "uniqueItems": True, "items": SUTUN_ADI},
        "ampacity_table": {"type": "array", "minItems": 1, "items": {
            "type": "object", "additionalProperties": False, "required": ["size", "ampacity"],
            "properties": {"size": {"type": "string", "pattern": ONDALIK},
                           "ampacity": {"type": "string", "pattern": ONDALIK}}}},
        "size_output_column": SUTUN_ADI, "ampacity_output_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["no-factor-columns", "several-factor-columns", "single-factor-column"]
SINIRLAR = ["current-equals-capacity", "current-range", "decimals-range", "factor-range", "fraction-digits-max",
            "integer-digits-max", "no-fit", "no-rows", "table-length", "table-order", "table-value-range"]
UCLAR = ["compare-unrounded", "duplicate-rows", "equal-decimal-forms", "exact-factor-product", "factor-above-one",
         "half-up-tie", "name-matching", "not-a-tie", "numeric-size-order", "size-shortest-form", "unnamed-cells"]
KAPSAM = {
    "several-factor-columns": "İki katsayı sütunu, decimals 1: eşitlik, tam yarı, yetmeyen kesit, Ib = 0 "
                              "(sözleşme Örnek 1).",
    "no-factor-columns": "`factor_columns` alanı yok (k = 1), decimals 0, tek öğeli tablo (sözleşme Örnek 2).",
    "single-factor-column": "Tek katsayı sütunu, decimals 2; 1'den büyük katsayı 1.15 ve eşitlikle seçim.",
    "decimals-range": "`decimals` 0 (noktasız) ve 8 geçerli; 9 ve -1 INVALID_INPUT.",
    "current-range": "Ib `0`, `-0`, `0.00000001` geçerli ve ilk kesiti seçer; `-0.00000001` INVALID_INPUT.",
    "current-equals-capacity": "Iz = Ib seçilir (16 → 1.5); 0.00000001 fazlası bir üst kesite geçer.",
    "no-fit": "En büyük kesitte Iz = Ib seçilir; Ib 0.00000001 fazlaysa iki hücre `\"\"` (hata değil).",
    "factor-range": "Katsayı `0.00000001` geçerli; `0` INVALID_INPUT.",
    "table-value-range": "`size` ve `ampacity` `0.00000001` geçerli; `size` `0` INVALID_INPUT.",
    "table-order": "0.00000001 artışlı kesit ve akım geçerli; `2.5`/`2.50`, eşit akım ve sırasız tablo "
                   "(satırsızken de) INVALID_INPUT.",
    "table-length": "Tek öğeli tablo geçerli; `[]` INVALID_INPUT.",
    "integer-digits-max": "Yazılan Iz 32 tam basamak geçerli; seçilmeyen öğenin 33 basamaklı Iz'si sınıra girmez; "
                          "çarpımla ya da yuvarlamayla 33 basamak INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamaklı Ib, katsayı ve tablo değerleri; 9 kesir basamaklı katsayı "
                           "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız iki çıkış adı; sırasız `ampacity_table` satırsızken de INVALID_INPUT.",
    "half-up-tie": "Iz tam yarıda sıfırdan uzağa: 0.125 → 0.13, 2.345 → 2.35, 0.005 → 0.01.",
    "not-a-tie": "Yarıya çok yakın Iz: 0.12499999 → 0.12, 0.12500001 → 0.13.",
    "compare-unrounded": "Kesin Iz 19.25 `19.3` yazılırdı ama Ib 19.3'ten küçüktür; bir üst kesit seçilir.",
    "size-shortest-form": "Kesit `0.50` → `0.5`, `1.50` → `1.5`, `2.500` → `2.5`, `4.0` → `4`, `10.00000000` → `10`.",
    "numeric-size-order": "Kesitler sayısal değerce artan (`6`, `10`, `16`, `120`); metin sırası aranmaz.",
    "exact-factor-product": "k = 0.3 × 3 = 0.9 kesin; 52 × 0.9 = 46.8 = Ib eşitliği seçilir.",
    "factor-above-one": "Katsayı 1.15 (düşük ortam sıcaklığı) geçerli ve Iz'yi büyütür.",
    "name-matching": "`Ib` ve `ib` farklı sütunlar; `\" \"` katsayı sütunu; çıkış `IB` tablodaki `Ib`'den farklı.",
    "unnamed-cells": "Adı geçmeyen sütunlardaki `abc`, boş, `-1`, `x`, `-` hücreleri denetlenmez, aynen taşınır.",
    "duplicate-rows": "Aynı değerli iki satır ayrı ve aynı biçimde hesaplanır.",
    "equal-decimal-forms": "`020.00`, `01.0`, `19.250`, `0.8750` sayısal değeriyle hesaplanır; hücreler olduğu gibi "
                           "kalır.",
}
ORNEK_GECERLI = "several-factor-columns"
ORNEK_GECERSIZ = "table-unsorted-no-rows"
OGRETI = ("Düzeltilmiş taşıma akımı tablodaki akımın katsayıların kesin çarpımıyla çarpımıdır: Iz = It × k. Tablo "
          "verilen sırayla taranır ve Iz ≥ Ib olan ilk, yani en küçük kesit seçilir; karşılaştırma yuvarlanmamış "
          "değerle yapılır. Hiçbir kesit yetmezse iki hücre boş kalır. Yalnız yazılan Iz bir kez `decimals` "
          "basamağına yarımda yukarı yuvarlanır.")
KAYNAK = ("Tanım: kamuya açık genel kablo boyutlandırma ölçütü (Iz = It × k1 × k2 × …, Ib ≤ Iz); IEC 60364 ve NEC "
          "yalnız bilgi notudur, tabloları kullanılmadı. Vektörlerdeki taşıma tabloları hesap gösterimi için "
          "uydurulmuştur. Beklenen sonuçlar beceri koşusundan önce sözleşmedeki adımlarla elle hesaplandı; yalnız "
          "aritmetik denetimi için ayrı küçük bir `fractions` hesabıyla karşılaştırıldı (beceri kodu değil). Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. k = katsayıların kesin çarpımı; tablo sırayla taranır; kesin Iz = It × k ≥ Ib olan ilk öğe
seçilir. Kesit en kısa biçimde (sondaki kesir sıfırları atılır), Iz `decimals` basamağına `half_up` yazılır.
Hiçbir öğe yetmezse iki hücre `""`.

Sık kullanılan tablo AT (yalnız hesap gösterimi, uydurma): 1.5/16, 2.50/22, 4/30, 6/38, 10/52, 16/70.

Varsayımlar ve sözleşmenin sessiz kaldığı noktalar (vektör yazılmadı):
- Sonuç `{"table": {...}}` biçimindedir; iki yeni sütun en sona, önce kesit sonra Iz.
- Kesitte baştaki sıfır (`010`, `06.00`): "en kısa biçim" yalnız sondaki sıfırlar ve nokta için örneklenmiş;
  baştaki sıfırın atılıp atılmayacağı açık değil. Vektörlerde baştaki sıfırlı kesit kullanılmadı.
- `ampacity_table` içinde `size` için `-0` gibi eşit yazımlı ikinci sıfır değerleri ayrıca sınanmadı (zaten
  > 0 kuralıyla geçersiz).
- 32 basamak sınırı yalnız seçilen ve yazılan Iz'ye uygulanır; boş yazılan satırda bütün Iz < Ib < 10^32
  olduğundan bu satırlar sınırı hiç aşamaz, ayrı vektör yazılmadı.
- `decimals` için JSON `2.0` geçersiz vektörü yazılmadı: vectors.json JCS ile yazılınca `2.0`, `2` olur ve girdi
  geçerli hâle gelir. Bu kural yalnız not olarak kalır.

## several-factor-columns
Sözleşme Örnek 1, decimals 1.
D1: k = 1; 16 < 20; 22 ≥ 20 → `2.50` → `2.5`; `22.0`.
D2: k = 0.875; 16 × 0.875 = 14 < 19.25; 22 × 0.875 = 19.25 = Ib → `2.5`; 19.25 tam yarı → `19.3`.
D3: k = 0.91 × 0.8 = 0.728; 11.648, 16.016, 21.84, 27.664, 37.856 < 45; 70 × 0.728 = 50.96 → `16`; `51.0`.
D4: k = 1; 70 < 80 → `""`, `""`. D5: Ib = 0, k = 0.5; 8 ≥ 0 → `1.5`; `8.0`. `not` sütunu denetlenmez.

## no-factor-columns
Sözleşme Örnek 2, decimals 0, tablo 35/100, k = 1. H1 100 ≥ 100 → `35`, `100`. H2 100.5 > 100 → `""`, `""`.
H3 99.99 → `35`, `100`.

## single-factor-column
AT, tek katsayı sütunu, decimals 2.
C1 Ib 25, k 0.94: 15.04, 20.68 < 25; 30 × 0.94 = 28.2 → `4`, `28.20`.
C2 Ib 33.5, k 0.87: 13.92, 19.14, 26.1; 38 × 0.87 = 33.06 < 33.5; 52 × 0.87 = 45.24 → `10`, `45.24`.
C3 Ib 60, k 1.15: 18.4, 25.3, 34.5, 43.7; 52 × 1.15 = 59.8 < 60; 70 × 1.15 = 80.5 → `16`, `80.50`.
C4 Ib 59.8, k 1.15: 59.8 = Ib → `10`, `59.80`.

## decimals-range
decimals 0, AT, tek katsayı: 20/0.875: 14, 19.25 < 20; 26.25 → `4`, `26`. 10/0.9: 14.4 → `1.5`, `14`.
30/0.95: 15.2, 20.9, 28.5 < 30; 36.1 → `6`, `36`. 40/0.75: 12, 16.5, 22.5, 28.5, 39 < 40; 52.5 → `16`; 52.5 tam
yarı → `53`. Nokta yazılmaz.
decimals 8, AT, iki katsayı: k = 0.33333333 × 0.7 = 0.233333331; 16 × k = 3.733333296 ≥ 3.7 → `1.5`;
3.73333329|6 → `3.73333330`. k = 0.33333333: Ib 7.3: 5.33333328 < 7.3; 22 × k = 7.33333326 → `2.5`, `7.33333326`.
Ib 5: 5.33333328 → `1.5`, `5.33333328`.
decimals 9 ve -1 → INVALID_INPUT.

## current-range
AT, katsayı yok, decimals 1. Ib `0`, `-0`, `0.00000001`: 16 ≥ Ib → `1.5`, `16.0`. Ib `16`: eşit → `1.5`, `16.0`.
Ib `16.00000001` > 16; 22 → `2.5`, `22.0`. Ib `-0.00000001` → INVALID_INPUT.

## no-fit
AT, tek katsayı, decimals 1. 70/1: 70 = Ib → `16`, `70.0`. 70.00000001/1 → `""`, `""`. 35/0.5: 70 × 0.5 = 35 → `16`,
`35.0`. 35.00000001/0.5 → `""`, `""`.

## factor-range
AT, katsayı 0.00000001, decimals 8. Ib 0: 16 × 10^-8 = 0.00000016 → `1.5`, `0.00000016`. Ib 0.00000052: 0.00000016,
0.00000022, 0.0000003, 0.00000038 < Ib; 0.00000052 = Ib → `10`, `0.00000052`. Ib 0.00000071: en büyük 0.0000007 <
Ib → `""`, `""`. Katsayı `0` → INVALID_INPUT.

## table-value-range
Tablo 0.00000001/0.00000001, 1/10, 1.00000001/10.00000001 (kesin artan), katsayı yok, decimals 8.
Ib 0.00000001 → `0.00000001`, `0.00000001`. Ib 10 → `1`, `10.00000000`. Ib 10.00000001 → `1.00000001`,
`10.00000001`. Ib 10.00000002 → `""`, `""`.
`size` `0` → INVALID_INPUT. Tekrarlı kesit `2.5`/`2.50`, eşit komşu akım 22/22 → INVALID_INPUT.

## integer-digits-max
N = 32 dokuz. Tablo 1/10, 2/N.5; tek katsayı; decimals 1.
Ib 1, k 1: 10 ≥ 1 → `1`, `10.0`. Ib N, k 1: 10 < N; N.5 ≥ N → `2`, `N.5` (32 tam basamak, geçerli).
Ib 5, k 10: 100 ≥ 5 → `1`, `100.0`; ikinci öğenin Iz'si 10N + 5 (33 basamak) seçilmediğinden sınıra girmez.
Aynı tablo, decimals 0, Ib N, k 1: N.5 → half_up → 10^32 (33 basamak) → INVALID_INPUT.
Aynı tablo, decimals 1, Ib N, k 1.1: 1.1 × N.5 = 109999999999999999999999999999999.55 (33 basamak) → INVALID_INPUT.

## fraction-digits-max
Tablo 0.00000001/0.00000001, tek katsayı, decimals 8.
Ib 0.00000001, k 1 → eşit → `0.00000001`, `0.00000001`. Ib 0.00000001, k 0.99999999: Iz = 0.0000000099999999 < Ib →
`""`, `""`. Ib 0, k 0.5: Iz = 0.000000005 tam yarı → `0.00000001`. Ib 0, k 0.49999999: Iz = 0.0000000049999999 →
`0.00000000` (Iz > 0 ama yuvarlanınca sıfır). Katsayı `0.800000001` (9 kesir basamağı) → INVALID_INPUT.

## no-rows
Örnek 1, `rows` [] → yedi sütun, rows []. Satırsızken sırasız tablo (`2.50` önce, `1.5` sonra) → INVALID_INPUT.

## half-up-tie
Tablo 1/1 (Iz = k), Ib 0, decimals 2. 0.125 → `0.13`; 2.345 → `2.35`; 0.005 → `0.01`; 0.12499999 → `0.12`;
0.12500001 → `0.13`. Kesit her satırda `1`.

## compare-unrounded
AT, k 0.875, decimals 1. Ib 19.3: 22 × 0.875 = 19.25 < 19.3 (yazılsaydı `19.3` olurdu) → 30 × 0.875 = 26.25 →
`4`, `26.3`. Ib 19.25 → `2.5`, `19.3`. Ib 19.26 → `4`, `26.3`.

## size-shortest-form
Tablo 0.50/5, 1.50/9, 2.500/13, 4.0/20, 10.00000000/40; katsayı yok; decimals 0. Ib 5, 9, 13, 20, 40 her biri eşitlikle
sırasıyla `0.5`/`5`, `1.5`/`9`, `2.5`/`13`, `4`/`20`, `10`/`40`.

## numeric-size-order
Tablo 6/38, 10/52, 16/70, 120/250; katsayılar 0.3 ve 3 (k = 0.9 kesin); decimals 1. Iz: 34.2, 46.8, 63, 225.
Ib 46.8 → `10`, `46.8`. Ib 46.80000001 → `16`, `63.0`. Ib 100 → `120`, `225.0`. Ib 34.2 → `6`, `34.2`.

## name-matching
Sütunlar `Ib`, `ib`, `" "`, `not`; akım `ib`, katsayı `" "`; çıkış `IB` ve `Iz`; AT; decimals 2.
ib 20, k 1 → `2.5`, `22.00`. ib 45, k 0.728 → `16`, `50.96`. ib 0, k 2 → `1.5`, `32.00`. `Ib` ve `not` sütunlarındaki
`abc`, boş, `-1`, `x`, `-` denetlenmez.

## equal-decimal-forms
AT, tek katsayı, decimals 1. `020.00`/`01.0` = 20/1 → `2.5`, `22.0` (iki aynı satır, ikisi de aynı). 20/1 → `2.5`,
`22.0`. `19.250`/`0.8750` → 19.25 = Iz → `2.5`, `19.3`.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + list(r) for s, r in zip(satirlar, sonuclar)]  # noqa: E731
O = lambda size, ampacity: {"size": size, "ampacity": ampacity}  # noqa: E731
N = "9" * 32
AT = [O("1.5", "16"), O("2.50", "22"), O("4", "30"), O("6", "38"), O("10", "52"), O("16", "70")]


def CA(satirlar, tablo=None, ondalik=1, sutunlar=None, akim="Ib", katsayi=("k",), kesit="kesit", iz="Iz"):
    girdi = {"table": T(list(sutunlar or ["devre", "Ib", "k"]), satirlar), "current_column": akim}
    if katsayi is not None:
        girdi["factor_columns"] = list(katsayi)
    girdi.update({"ampacity_table": AT if tablo is None else tablo, "size_output_column": kesit,
                  "ampacity_output_column": iz, "decimals": ondalik})
    return girdi


def CS(satirlar, sonuclar, sutunlar=None, kesit="kesit", iz="Iz"):
    return SONUC(list(sutunlar or ["devre", "Ib", "k"]) + [kesit, iz], EK(satirlar, sonuclar))


S1 = ["devre", "Ib", "k_sic", "k_grup", "not"]
R1 = [["D1", "20", "1", "1", ""], ["D2", "19.25", "0.875", "1", "x"], ["D3", "45", "0.91", "0.8", ""],
      ["D4", "80", "1", "1", ""], ["D5", "0", "0.5", "1", ""]]


def ORN1(**degis):
    girdi = {"table": T(S1, [list(r) for r in R1]), "current_column": "Ib", "factor_columns": ["k_sic", "k_grup"],
             "ampacity_table": AT, "size_output_column": "kesit_mm2", "ampacity_output_column": "Iz_A",
             "decimals": 1}
    girdi.update(degis)
    return girdi


def ORN1_HUCRE(satir, sutun, deger):
    girdi = ORN1()
    girdi["table"]["rows"][satir][S1.index(sutun)] = deger
    return girdi


def ORN1_SIZ(alan):
    girdi = ORN1()
    del girdi[alan]
    return girdi


R2 = [["H1", "100"], ["H2", "100.5"], ["H3", "99.99"]]
TEK = [["C1", "25", "0.94"], ["C2", "33.5", "0.87"], ["C3", "60", "1.15"], ["C4", "59.8", "1.15"]]
D0 = [["A", "20", "0.875"], ["B", "10", "0.9"], ["C", "30", "0.95"], ["D", "40", "0.75"]]
D8 = [["A", "3.7", "0.33333333", "0.7"], ["B", "7.3", "0.33333333", "1"], ["C", "5", "0.33333333", "1"]]
IB0 = [["A", "0"], ["B", "-0"], ["C", "0.00000001"], ["D", "16"], ["E", "16.00000001"]]
YOK = [["A", "70", "1"], ["B", "70.00000001", "1"], ["C", "35", "0.5"], ["D", "35.00000001", "0.5"]]
KUCUK_K = [["A", "0", "0.00000001"], ["B", "0.00000052", "0.00000001"], ["C", "0.00000071", "0.00000001"]]
KUCUK_T = [O("0.00000001", "0.00000001"), O("1", "10"), O("1.00000001", "10.00000001")]
KUCUK_TR = [["A", "0.00000001"], ["B", "10"], ["C", "10.00000001"], ["D", "10.00000002"]]
BUYUK_T = [O("1", "10"), O("2", N + ".5")]
BUYUK = [["A", "1", "1"], ["B", N, "1"], ["C", "5", "10"]]
KESIR_T = [O("0.00000001", "0.00000001")]
KESIR = [["A", "0.00000001", "1"], ["B", "0.00000001", "0.99999999"], ["C", "0", "0.5"], ["D", "0", "0.49999999"]]
YARI = [["A", "0", "0.125"], ["B", "0", "2.345"], ["C", "0", "0.005"], ["D", "0", "0.12499999"],
        ["E", "0", "0.12500001"]]
KARS = [["A", "19.3", "0.875"], ["B", "19.25", "0.875"], ["C", "19.26", "0.875"]]
KISA_T = [O("0.50", "5"), O("1.50", "9"), O("2.500", "13"), O("4.0", "20"), O("10.00000000", "40")]
KISA = [["A", "5"], ["B", "9"], ["C", "13"], ["D", "20"], ["E", "40"]]
SAYI_T = [O("6", "38"), O("10", "52"), O("16", "70"), O("120", "250")]
SAYI = [["A", "46.8", "0.3", "3"], ["B", "46.80000001", "0.3", "3"], ["C", "100", "0.3", "3"],
        ["D", "34.2", "0.3", "3"]]
AD_SUT = ["Ib", "ib", " ", "not"]
AD_SAT = [["abc", "20", "1", ""], ["", "45", "0.728", "x"], ["-1", "0", "2", "-"]]
BICIM = [["A", "020.00", "01.0"], ["A", "020.00", "01.0"], ["B", "20", "1"], ["C", "19.250", "0.8750"]]
IKI_K = ("k1", "k2")
SUT_IKI = ["devre", "Ib", "k1", "k2"]
SUT_YOK = ["devre", "Ib"]

VEKTORLER = [
    # bölümler
    {"id": "several-factor-columns", "case": "typical", "covers": ["several-factor-columns"],
     "oracle": "several-factor-columns", "input": ORN1(),
     "expected": SONUC(S1 + ["kesit_mm2", "Iz_A"],
                       EK(R1, [("2.5", "22.0"), ("2.5", "19.3"), ("16", "51.0"), ("", ""), ("1.5", "8.0")]))},
    {"id": "no-factor-columns", "case": "typical", "covers": ["no-factor-columns", "table-length"],
     "oracle": "no-factor-columns",
     "input": {"table": T(["hat", "akim"], R2), "current_column": "akim", "ampacity_table": [O("35", "100")],
               "size_output_column": "S", "ampacity_output_column": "Iz", "decimals": 0},
     "expected": SONUC(["hat", "akim", "S", "Iz"], EK(R2, [("35", "100"), ("", ""), ("35", "100")]))},
    {"id": "single-factor-column", "case": "typical",
     "covers": ["current-equals-capacity", "factor-above-one", "single-factor-column"],
     "oracle": "single-factor-column", "input": CA(TEK, ondalik=2),
     "expected": CS(TEK, [("4", "28.20"), ("10", "45.24"), ("16", "80.50"), ("10", "59.80")])},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range", "half-up-tie"],
     "oracle": "decimals-range", "input": CA(D0, ondalik=0),
     "expected": CS(D0, [("4", "26"), ("1.5", "14"), ("6", "36"), ("16", "53")])},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": CA(D8, ondalik=8, sutunlar=SUT_IKI, katsayi=IKI_K),
     "expected": CS(D8, [("1.5", "3.73333330"), ("2.5", "7.33333326"), ("1.5", "5.33333328")], sutunlar=SUT_IKI)},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": ORN1(decimals=9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": ORN1(decimals=-1)},
    {"id": "current-zero-and-equal", "case": "boundary", "covers": ["current-equals-capacity", "current-range"],
     "oracle": "current-range", "input": CA(IB0, sutunlar=SUT_YOK, katsayi=None),
     "expected": CS(IB0, [("1.5", "16.0")] * 4 + [("2.5", "22.0")], sutunlar=SUT_YOK)},
    {"id": "current-negative", "case": "invalid", "covers": ["current-range"], "oracle": "sozlesme",
     "input": ORN1_HUCRE(0, "Ib", "-0.00000001")},
    {"id": "no-fit", "case": "boundary", "covers": ["current-equals-capacity", "no-fit"], "oracle": "no-fit",
     "input": CA(YOK), "expected": CS(YOK, [("16", "70.0"), ("", ""), ("16", "35.0"), ("", "")])},
    {"id": "factor-tiny", "case": "boundary", "covers": ["factor-range"], "oracle": "factor-range",
     "input": CA(KUCUK_K, ondalik=8),
     "expected": CS(KUCUK_K, [("1.5", "0.00000016"), ("10", "0.00000052"), ("", "")])},
    {"id": "factor-zero", "case": "invalid", "covers": ["factor-range"], "oracle": "sozlesme",
     "input": ORN1_HUCRE(2, "k_grup", "0")},
    {"id": "table-values-tiny", "case": "boundary", "covers": ["table-order", "table-value-range"],
     "oracle": "table-value-range", "input": CA(KUCUK_TR, KUCUK_T, 8, SUT_YOK, katsayi=None),
     "expected": CS(KUCUK_TR, [("0.00000001", "0.00000001"), ("1", "10.00000000"), ("1.00000001", "10.00000001"),
                               ("", "")], sutunlar=SUT_YOK)},
    {"id": "table-size-zero", "case": "invalid", "covers": ["table-value-range"], "oracle": "sozlesme",
     "input": ORN1(ampacity_table=[O("0", "16")] + AT[1:])},
    {"id": "table-empty", "case": "invalid", "covers": ["table-length"], "oracle": "sozlesme",
     "input": ORN1(ampacity_table=[])},
    {"id": "table-duplicate-size", "case": "invalid", "covers": ["table-order"], "oracle": "sozlesme",
     "input": ORN1(ampacity_table=[AT[0], O("2.5", "22"), O("2.50", "24")] + AT[2:])},
    {"id": "table-equal-ampacity", "case": "invalid", "covers": ["table-order"], "oracle": "sozlesme",
     "input": ORN1(ampacity_table=AT[:2] + [O("4", "22")] + AT[3:])},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"],
     "oracle": "integer-digits-max", "input": CA(BUYUK, BUYUK_T),
     "expected": CS(BUYUK, [("1", "10.0"), ("2", N + ".5"), ("1", "100.0")])},
    {"id": "integer-digits-over-by-rounding", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": CA([["B", N, "1"]], BUYUK_T, 0)},
    {"id": "integer-digits-over-by-factor", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": CA([["B", N, "1.1"]], BUYUK_T, 1)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": CA(KESIR, KESIR_T, 8),
     "expected": CS(KESIR, [("0.00000001", "0.00000001"), ("", ""), ("0.00000001", "0.00000001"),
                            ("0.00000001", "0.00000000")])},
    {"id": "fraction-digits-over", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": ORN1_HUCRE(2, "k_grup", "0.800000001")},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": ORN1(table=T(S1, [])), "expected": SONUC(S1 + ["kesit_mm2", "Iz_A"], [])},
    {"id": "table-unsorted-no-rows", "case": "invalid", "covers": ["no-rows", "table-order"], "oracle": "sozlesme",
     "input": ORN1(table=T(S1, []), ampacity_table=[AT[1], AT[0]] + AT[2:])},
    # uçlar
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie", "not-a-tie"], "oracle": "half-up-tie",
     "input": CA(YARI, [O("1", "1")], 2),
     "expected": CS(YARI, [("1", "0.13"), ("1", "2.35"), ("1", "0.01"), ("1", "0.12"), ("1", "0.13")])},
    {"id": "compare-unrounded", "case": "edge", "covers": ["compare-unrounded"], "oracle": "compare-unrounded",
     "input": CA(KARS), "expected": CS(KARS, [("4", "26.3"), ("2.5", "19.3"), ("4", "26.3")])},
    {"id": "size-shortest-form", "case": "edge", "covers": ["size-shortest-form"], "oracle": "size-shortest-form",
     "input": CA(KISA, KISA_T, 0, SUT_YOK, katsayi=None),
     "expected": CS(KISA, [("0.5", "5"), ("1.5", "9"), ("2.5", "13"), ("4", "20"), ("10", "40")], sutunlar=SUT_YOK)},
    {"id": "numeric-size-order", "case": "edge", "covers": ["exact-factor-product", "numeric-size-order"],
     "oracle": "numeric-size-order", "input": CA(SAYI, SAYI_T, 1, SUT_IKI, katsayi=IKI_K),
     "expected": CS(SAYI, [("10", "46.8"), ("16", "63.0"), ("120", "225.0"), ("6", "34.2")], sutunlar=SUT_IKI)},
    {"id": "name-matching", "case": "edge", "covers": ["name-matching", "unnamed-cells"], "oracle": "name-matching",
     "input": CA(AD_SAT, None, 2, AD_SUT, "ib", (" ",), "IB", "Iz"),
     "expected": CS(AD_SAT, [("2.5", "22.00"), ("16", "50.96"), ("1.5", "32.00")], AD_SUT, "IB", "Iz")},
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["duplicate-rows", "equal-decimal-forms"],
     "oracle": "equal-decimal-forms", "input": CA(BICIM),
     "expected": CS(BICIM, [("2.5", "22.0"), ("2.5", "22.0"), ("2.5", "22.0"), ("2.5", "19.3")])},
    # önkoşullar ve şema
    {"id": "factor-columns-empty", "case": "invalid", "oracle": "sozlesme", "input": ORN1(factor_columns=[])},
    {"id": "factor-columns-duplicate", "case": "invalid", "oracle": "sozlesme",
     "input": ORN1(factor_columns=["k_sic", "k_sic"])},
    {"id": "factor-is-current", "case": "invalid", "oracle": "sozlesme", "input": ORN1(factor_columns=["Ib"])},
    {"id": "factor-unknown-case", "case": "invalid", "oracle": "sozlesme", "input": ORN1(factor_columns=["K_sic"])},
    {"id": "size-output-exists", "case": "invalid", "oracle": "sozlesme", "input": ORN1(size_output_column="not")},
    {"id": "outputs-same-name", "case": "invalid", "oracle": "sozlesme",
     "input": ORN1(ampacity_output_column="kesit_mm2")},
    {"id": "table-json-number", "case": "invalid", "oracle": "sozlesme",
     "input": ORN1(ampacity_table=[{"size": "1.5", "ampacity": 16}] + AT[1:])},
    {"id": "table-extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": ORN1(ampacity_table=[{"size": "1.5", "ampacity": "16", "cu": "1"}] + AT[1:])},
    {"id": "current-empty-cell", "case": "invalid", "oracle": "sozlesme", "input": ORN1_HUCRE(0, "Ib", "")},
    {"id": "decimals-missing", "case": "invalid", "oracle": "sozlesme", "input": ORN1_SIZ("decimals")},
]
