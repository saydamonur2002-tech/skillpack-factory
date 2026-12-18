from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "percentile-rank"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Append the exact midpoint percentile rank PR = 100 x (B + E/2) / N of a score column, over the whole "
            "table or within groups, rounded half-up, as a new column of the shared table.")
GOVDE = (
    "Her satırda `score_column` değerinin, bütün tablo ya da (verilmişse) `group_column` hücresi aynı olan satırlar "
    "içindeki orta nokta yüzdelik sırasını hesaplar ve `output_column` adıyla tablonun sonuna ekler. Diğer sütunlar, "
    "hücreler ve satır sırası değişmez. Kaynak: eğitimde ölçme ve değerlendirmede yaygın orta nokta yüzdelik sıra "
    "tanımı (atıf bellekten yapılmıştır, doğrulanmadı). Resmi not, sıralama sonucu ya da karar değildir.\n\n"
    "Hesap: G satırın grubu (grup yoksa bütün satırlar), N = G'nin satır sayısı, B = G'de puanı sayısal değerce "
    "satırın puanından kesin küçük satır sayısı, E = G'de puanı sayısal değerce eşit satır sayısı (satırın kendisi "
    "dahil). PR = 100 × (2B + E) / (2N), kesin kesir olarak; kayan nokta yoktur. Sonuç `decimals` (0–8) kesir "
    "basamağına `half_up` ile (tam yarıda sıfırdan uzağa) yuvarlanır ve tam o kadar kesir basamağıyla yazılır "
    "(`decimals` 0 ise nokta yok). Eşit puanlar aynı PR'yi alır; tek satırlı grupta PR 50'dir.\n\n"
    "Girdi: `table`, `score_column`, `output_column`, `decimals` zorunlu; `group_column` isteğe bağlı (`null` "
    "geçersiz); başka alan yok. Puan hücresi ondalık metindir (`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç, "
    "baştaki sıfırlar geçerli, `-0` sıfırdır, işaret serbest). Grup hücresi herhangi bir metindir; boş metin de "
    "kendi grubudur. Ad ve grup eşleşmesi birebir dizgi eşitliğidir (harf duyarlı, kırpma ve Unicode "
    "normalleştirmesi yok).\n\n"
    "Önkoşullar: `score_column` tabloda var; `group_column` verilmişse tabloda var ve `score_column`'dan farklı; "
    "`output_column` tabloda yok; istekteki adlar boş ya da yalnız boşluk (Python `str.isspace()`) olamaz; her satır "
    "başlık genişliğinde ve bütün hücreler metin. Kurala uymayan tek bir hücre ya da alan bütün girdiyi "
    "INVALID_INPUT yapar. Satırsız tablo: yalnız sütun adı eklenir; adlar ve `decimals` yine doğrulanır.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "score_column", "output_column", "decimals"],
    "description": "Tablo, puan sütunu, yeni sütun adı, kesir basamağı ve isteğe bağlı grup sütunu.",
    "properties": {
        "table": TABLO, "score_column": SUTUN_ADI, "output_column": SUTUN_ADI, "group_column": SUTUN_ADI,
        "decimals": {"type": "integer", "minimum": 0, "maximum": 8},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["grouped", "whole-table"]
SINIRLAR = ["decimals-range", "extreme-rounding", "no-rows", "score-digits-max", "single-row-group"]
UCLAR = ["case-sensitive-group", "duplicate-rows", "empty-group-value", "equal-decimal-forms", "half-up-tie",
         "negative-scores", "row-order", "unchecked-columns", "whitespace-names"]
KAPSAM = {
    "whole-table": "Grup yok: altı öğrencinin puanı bütün tabloda sıralanır, eşit puanlar aynı PR'yi alır.",
    "grouped": "`group_column` ile şube içi sıra: iki şube araya karışık; her satır yalnız kendi şubesiyle "
               "karşılaştırılır.",
    "decimals-range": "`decimals` 0 (noktasız yazım, 12.5 → 13) ve 8 (1/7 katları) geçerli; 9 ve -1 "
                      "INVALID_INPUT.",
    "single-row-group": "Tek satırlı grup PR 50; hemen yanı iki satırlı grup 25 ve 75, eşit iki puan 50 ve 50.",
    "extreme-rounding": "Yuvarlanmış PR 0 ve 100 olabilir: N = 101'de en düşük 0.495… → 0, en yüksek 99.504… → "
                        "100; N = 100'de tam yarılar 0.5 → 1, 99.5 → 100; N = 99'da 0.505… → 1, 99.494… → 99.",
    "score-digits-max": "32 tam ve 8 kesir basamaklı puanlar kesin karşılaştırılır; 33 tam ya da 9 kesir basamağı "
                        "INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız sonuç sütun adı eklenir; satırsızken `decimals` 9 ve yalnız boşluktan oluşan "
               "`output_column` INVALID_INPUT.",
    "equal-decimal-forms": "`72`, `72.0`, `072`, `0072.000` eşit; `-0`, `0`, `0.0`, `-0.00` eşit; hücreler "
                           "olduğu gibi kalır.",
    "negative-scores": "Eksi puanlar geçerli ve sayısal değerce sıralanır (`-100` < `-12.5` < `-9` < `-5`), metin "
                       "sırasıyla değil.",
    "half-up-tie": "Tam yarılar sıfırdan uzağa: 6.25 → 6.3, 31.25 → 31.3, 56.25 → 56.3, 81.25 → 81.3.",
    "case-sensitive-group": "`9A`, `9a` ve `9A ` ayrı gruplar; NFC `ö` ile NFD `o` + birleşen iki nokta da ayrı "
                            "gruplar.",
    "empty-group-value": "Boş metin `\"\"` geçerli grup değeridir ve kendi grubunu kurar; `\" \"` ondan ayrıdır.",
    "row-order": "Satır sırası sonucu değiştirmez: tipik tablonun ters sırası aynı satır başına PR'yi verir.",
    "unchecked-columns": "Adı geçmeyen sütundaki boş, boşluklu ve sayı olmayan hücreler denetlenmez ve "
                         "değişmeden geçer.",
    "duplicate-rows": "Aynı iki satır ayrı gözlem sayılır ve N'ye girer.",
    "whitespace-names": "Tabloda `\" \"` adlı sütun bulunabilir ve değişmeden geçer; `\" pr \"` gibi yalnız "
                        "boşluk olmayan ad geçerli; istekte yalnız boşluktan oluşan ad INVALID_INPUT.",
}
ORNEK_GECERLI = "grouped"
ORNEK_GECERSIZ = "score-cell-plus"
OGRETI = ("Orta nokta yüzdelik sıra, satırın altındaki satırların tamamını ve eşit puanlıların yarısını sayar: "
          "PR = 100 × (2B + E) / (2N). Kesin kesirle hesaplanır, yalnız sonda bir kez `half_up` ile yuvarlanır. "
          "Eşit puanlar aynı sırayı alır, tek satırlı grup 50 alır; tek bir geçersiz puan bütün girdiyi geçersiz "
          "kılar.")
KAYNAK = ("Tanım: eğitimde ölçme ve değerlendirmede yaygın orta nokta yüzdelik sıra, PR = 100 × (B + E / 2) / N "
          "(sözleşmedeki atıf bellekten, doğrulanmadı). Beklenen değerler beceri koşusundan önce elle sayılan B, E, N "
          "ile hesaplandı; ayrıca yalnız aritmetik denetimi için `fractions.Fraction` ile kesin kesir ve yarım "
          "karşılaştırması yapıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Her satır için grubu G içinde B (sayısal değerce kesin küçük puan sayısı), E (eşit puan sayısı,
satırın kendisi dahil) ve N (G'nin satır sayısı) sayıldı; PR = 100 × (2B + E) / (2N) kesin kesir olarak bulundu ve
`decimals` basamağına `half_up` ile yuvarlandı (tam yarıda sıfırdan uzağa). Sonuç her zaman tam `decimals` kesir
basamağıyla yazılır. Çıktı sütunları: girdi sütunları, sonra `output_column`; satırlar girdi sırasıyla.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor ya da vektörle sınanamıyor):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`.
- `decimals` için `2.0` sözleşmeye göre geçersizdir, ama vectors.json JCS ile yazıldığından `2.0` `2` olur ve girdi
  geçerli hâle gelir; bu nedenle vektörü yazılmadı.
- İstekte yinelenen anahtar `INVALID_JSON`'dır; vektörler JSON nesnesi olduğundan bu durum vektörle ifade
  edilemez.
- Puan hücresinde sondaki satır sonu (`"72\\n"`) için vektör yazılmadı: desen `$` ile biter (Python `re` `$`'ı
  sondaki satır sonundan önce de eşler) ve sözleşme "boşluk içeren hücre" derken sekme ya da satır sonunu sayıp
  saymadığını açıkça söylemez.
- `\\u00a0` (bölünmez boşluk) Python `str.isspace()` ile doğrudur; sözleşme bu ölçütü açıkça verdiği için yalnız bu
  karakterden oluşan ad yalnız boşluk sayılır.
- Arapça-Hint rakamları (`٧٢`) desendeki `[0-9]` aralığına girmez; geçersizdir.

## whole-table
Sütunlar ogrenci, puan, not; grup yok; decimals 2. N = 6 → PR = 100 × (2B + E) / 12 = (25 / 3) × (2B + E).
Sıralı puanlar: 50, 64.5, 64.5, 78, 83, 91. not sütunundaki `A`, boş, `x`, `B`, `-`, `" "` denetlenmez.
- 50: B = 0, E = 1 → 25 / 3 = 8.333… → `8.33`.
- 64.5 (iki satır): B = 1, E = 2 → 4 × 25 / 3 = 100 / 3 = 33.333… → `33.33`.
- 78: B = 3, E = 1 → 7 × 25 / 3 = 175 / 3 = 58.333… → `58.33`.
- 83: B = 4, E = 1 → 9 × 25 / 3 = 75 → `75.00`.
- 91: B = 5, E = 1 → 11 × 25 / 3 = 275 / 3 = 91.666… → `91.67`.
Girdi sırası 78, 64.5, 91, 64.5, 50, 83 → 58.33, 33.33, 91.67, 33.33, 8.33, 75.00.

## grouped
Sütunlar kod, sube, puan; group_column sube; decimals 1.
- 7A (N = 4; 60, 75, 75, 90): PR = 12.5 × (2B + E). 60: B = 0, E = 1 → 12.5 → `12.5`; 75: B = 1, E = 2 → 50 →
  `50.0`; 90: B = 3, E = 1 → 87.5 → `87.5`.
- 7B (N = 3; 58, 70, 82): PR = (50 / 3) × (2B + E). 58 → 16.666… → `16.7`; 70: B = 1 → 50 → `50.0`;
  82: B = 2 → 250 / 3 = 83.333… → `83.3`.
Grup gözetilmeseydi (N = 7) 75 → 100 × 8 / 14 = 57.1 ve 82 → 100 × 11 / 14 = 78.6 olurdu; grup içi sonuçlar
50.0 ve 83.3'tür.

## decimals-range
decimals 0: puanlar 30, 10, 40, 20 (N = 4) → PR 62.5, 12.5, 87.5, 37.5 → half_up → `63`, `13`, `88`, `38`
(half_even olsaydı 62, 12, 88, 38). Nokta yazılmaz.
decimals 8: puanlar 4, 1, 7, 2, 6, 3, 5 (N = 7, hepsi farklı, B = puan − 1, E = 1) → PR = 50 × (2B + 1) / 7:
- 1: 50 / 7 = 7.14285714|2857… → `7.14285714`.
- 2: 150 / 7 = 21.42857142|857… → `21.42857143`.
- 3: 250 / 7 = 35.71428571|428… → `35.71428571`.
- 4: 350 / 7 = 50 → `50.00000000`.
- 5: 450 / 7 = 64.28571428|571… → `64.28571429`.
- 6: 550 / 7 = 78.57142857|142… → `78.57142857`.
- 7: 650 / 7 = 92.85714285|714… → `92.85714286`.
decimals 9 ve -1 şema aralığı dışında → INVALID_INPUT; satırsız tabloda decimals 9 da INVALID_INPUT.

## single-row-group
Sütunlar sinif, puan; group_column sinif; decimals 2.
- a (N = 1; 70): B = 0, E = 1 → 100 × 1 / 2 = 50 → `50.00`.
- b (N = 2; 40, 90): 40 → 100 × 1 / 4 = 25 → `25.00`; 90 → 100 × 3 / 4 = 75 → `75.00`.
- c (N = 2; `55`, `55.0` eşit): B = 0, E = 2 → 100 × 2 / 4 = 50 → `50.00` ikisi de.

## extreme-rounding
Tek sütun puan; grup yok; decimals 0.
- N = 101: bir `0`, 99 tane `50`, bir `100`. 0: B = 0, E = 1 → 100 / 202 = 0.4950… → `0`. 50: B = 1, E = 99 →
  100 × 101 / 202 = 50 → `50`. 100: B = 100, E = 1 → 100 × 201 / 202 = 99.5049… → `100`.
- N = 100: bir `0`, 98 tane `50`, bir `100`. 0: 100 / 200 = 0.5 tam yarı → `1`. 50: B = 1, E = 98 →
  100 × 100 / 200 = 50 → `50`. 100: 100 × 199 / 200 = 99.5 tam yarı → `100`.
- N = 99: bir `0`, 97 tane `50`, bir `100`. 0: 100 / 198 = 0.5050… → `1`. 50: B = 1, E = 97 →
  100 × 99 / 198 = 50 → `50`. 100: 100 × 197 / 198 = 99.4949… → `99`.

## score-digits-max
P = 99999999999999999999999999999999 (32 dokuz). Sütunlar kod, puan; decimals 2; N = 6 →
PR = (25 / 3) × (2B + 1), hepsi farklı. Sayısal sıra: −P, −0.00000001, 0, 0.00000001, P, P.99999999.
B = 0 → `8.33`; 1 → 75 / 3 = `25.00`; 2 → 125 / 3 = 41.666… → `41.67`; 3 → 175 / 3 = 58.333… → `58.33`;
4 → 225 / 3 = `75.00`; 5 → 275 / 3 = 91.666… → `91.67`.
Girdi sırası P, −0.00000001, P.99999999, 0, −P, 0.00000001 → 75.00, 25.00, 91.67, 41.67, 8.33, 58.33.
P ile P.99999999 kayan noktada ayırt edilemezdi; kesin karşılaştırmada farklıdır.
33 dokuz (33 tam basamak) ve `0.000000001` (9 kesir basamağı) desene uymaz → INVALID_INPUT.

## no-rows
columns [kod, sinif, puan], rows [], group_column sinif, decimals 8 → columns [kod, sinif, puan, yuzdelik],
rows []. Satırsızken decimals 9 ve output_column `\\u00a0` (yalnız boşluk) → INVALID_INPUT.

## equal-decimal-forms
Sütunlar kod, puan; decimals 1; N = 8. Sıfırlar (`-0`, `0`, `0.0`, `-0.00`) dört satır: B = 0, E = 4 →
100 × 4 / 16 = 25 → `25.0`. 72'ler (`72`, `72.0`, `072`, `0072.000`) dört satır: B = 4, E = 4 → 100 × 12 / 16 = 75
→ `75.0`. Hücreler olduğu gibi kalır.

## negative-scores
Sütunlar kod, puan; decimals 2; N = 6 → PR = (25 / 3) × (2B + E). Sayısal sıra: −100, −12.5, −9, −5, −5.0, 3.
- −100: B = 0, E = 1 → `8.33`. −12.5: B = 1, E = 1 → 75 / 3 = `25.00`. −9: B = 2, E = 1 → 125 / 3 → `41.67`.
- −5 ve −5.0: B = 3, E = 2 → 8 × 25 / 3 = 200 / 3 = 66.666… → `66.67`. 3: B = 5, E = 1 → 275 / 3 → `91.67`.
Metin sırasıyla `-9` `-5`'ten büyük görünürdü; sayısal değerce küçüktür.

## half-up-tie
Sütun puan; decimals 1; puanlar 11–18 (N = 8, hepsi farklı) → PR = 6.25 × (2B + 1), B = puan − 11.
11 → 6.25 → `6.3`; 12 → 18.75 → `18.8`; 13 → 31.25 → `31.3`; 14 → 43.75 → `43.8`; 15 → 56.25 → `56.3`;
16 → 68.75 → `68.8`; 17 → 81.25 → `81.3`; 18 → 93.75 → `93.8` (half_even olsaydı 6.2, 31.2, 56.2, 81.2).
Girdi sırası 15, 11, 18, 13, 12, 17, 14, 16.

## case-sensitive-group
Sütunlar sinif, puan; group_column sinif; decimals 0.
- `9A` (N = 2; 40, 60): 40 → 25 → `25`; 60 → 75 → `75`.
- `9a` (N = 1; 50) → `50`.
- `9A ` (N = 3; 70, 80, 90): 70 → 100 / 6 = 16.666… → `17`; 80 → 50 → `50`; 90 → 500 / 6 = 83.333… → `83`.
- `ö` (U+00F6, N = 1; 10) → `50`; `o` + U+0308 (N = 1; 20) → `50`.
Hepsi tek grup olsaydı sonuçlar farklı olurdu.

## empty-group-value
Sütunlar grup, puan; group_column grup; decimals 0.
- `""` (N = 2; 10, 20): 10 → 25 → `25`; 20 → 75 → `75`.
- `" "` (N = 1; 30) → `50`. `x` (N = 1; 5) → `50`.

## row-order
whole-table vektörünün satırları ters sırada: aynı satırlar aynı PR'yi alır; çıktı satırları girdi (ters) sırasıyla:
83 → 75.00, 50 → 8.33, 64.5 → 33.33, 91 → 91.67, 64.5 → 33.33, 78 → 58.33.

## duplicate-rows
Sütunlar kod, puan; decimals 2; `O-1, 80` iki kez, `O-2, 70` bir kez → N = 3.
70: B = 0, E = 1 → 100 / 6 = 16.666… → `16.67`. 80: B = 1, E = 2 → 400 / 6 = 66.666… → `66.67` (iki satır).

## whitespace-names
Sütunlar kod, `" "`, puan; output_column `" pr "`; decimals 0. `" "` sütunundaki `" "` ve boş hücre denetlenmez.
N = 2: 20 → 75 → `75`; 10 → 25 → `25`.
score_column `" "` (tabloda var, hücreleri geçerli ondalık) → yalnız boşluktan oluşan ad → INVALID_INPUT.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731


def R(tablo, puan, cikis, ondalik, grup=None):
    istek = {"table": tablo, "score_column": puan, "output_column": cikis, "decimals": ondalik}
    if grup is not None:
        istek["group_column"] = grup
    return istek


SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, sonuclar: [s + [r] for s, r in zip(satirlar, sonuclar)]  # noqa: E731
TEK = lambda puanlar: [[p] for p in puanlar]  # noqa: E731
P = "9" * 32

OGRENCI = [["S-01", "78", "A"], ["S-02", "64.5", ""], ["S-03", "91", "x"], ["S-04", "64.5", "B"],
           ["S-05", "50", "-"], ["S-06", "83", " "]]
OGRENCI_PR = ["58.33", "33.33", "91.67", "33.33", "8.33", "75.00"]
OGR_SUT = ["ogrenci", "puan", "not"]
SUBE = [["K-01", "7A", "75"], ["K-02", "7B", "82"], ["K-03", "7A", "60"], ["K-04", "7B", "58"],
        ["K-05", "7A", "90"], ["K-06", "7B", "70"], ["K-07", "7A", "75"]]
SUBE_SUT = ["kod", "sube", "puan"]
SEKIZ = ["4", "1", "7", "2", "6", "3", "5"]
SINIF = [["a", "70"], ["b", "40"], ["c", "55"], ["b", "90"], ["c", "55.0"]]
UC = lambda n_orta: TEK(["0"] + ["50"] * n_orta + ["100"])  # noqa: E731
UC_SONUC = lambda n_orta, alt, ust: [["0", alt]] + [["50", "50"]] * n_orta + [["100", ust]]  # noqa: E731
BASAMAK = [["A", P], ["B", "-0.00000001"], ["C", P + ".99999999"], ["D", "0"], ["E", "-" + P], ["F", "0.00000001"]]
ESIT = [["A", "72"], ["B", "-0"], ["C", "72.0"], ["D", "0"], ["E", "072"], ["F", "0.0"], ["G", "0072.000"],
        ["H", "-0.00"]]
EKSI = [["A", "-5"], ["B", "-100"], ["C", "3"], ["D", "-9"], ["E", "-12.5"], ["F", "-5.0"]]
YARI = ["15", "11", "18", "13", "12", "17", "14", "16"]
HARF = [["9A", "40"], ["9a", "50"], ["9A ", "70"], ["9A", "60"], ["9A ", "90"], ["9A ", "80"], ["\u00f6", "10"],
        ["o\u0308", "20"]]
BOS_GRUP = [["", "10"], [" ", "30"], ["x", "5"], ["", "20"]]
TERS = OGRENCI[::-1]
CIFT = [["O-1", "80"], ["O-2", "70"], ["O-1", "80"]]
BOSLUK_SUT = ["kod", " ", "puan"]
BOSLUK = [["A", " ", "20"], ["B", "", "10"]]
KP = ["kod", "puan"]
KISA = lambda bozuk: T(KP, [["A", "72"], ["B", "60"], ["C", bozuk]])  # noqa: E731

VEKTORLER = [
    {"id": "whole-table", "case": "typical", "covers": ["unchecked-columns", "whole-table"], "oracle": "whole-table",
     "input": R(T(OGR_SUT, OGRENCI), "puan", "yuzdelik", 2),
     "expected": SONUC(OGR_SUT + ["yuzdelik"], EK(OGRENCI, OGRENCI_PR))},
    {"id": "grouped", "case": "typical", "covers": ["grouped"], "oracle": "grouped",
     "input": R(T(SUBE_SUT, SUBE), "puan", "pr", 1, "sube"),
     "expected": SONUC(SUBE_SUT + ["pr"], EK(SUBE, ["50.0", "83.3", "12.5", "16.7", "87.5", "50.0", "50.0"]))},
    # sınırlar
    {"id": "decimals-zero", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": R(T(["puan"], TEK(["30", "10", "40", "20"])), "puan", "pr", 0),
     "expected": SONUC(["puan", "pr"], EK(TEK(["30", "10", "40", "20"]), ["63", "13", "88", "38"]))},
    {"id": "decimals-eight", "case": "boundary", "covers": ["decimals-range"], "oracle": "decimals-range",
     "input": R(T(["puan"], TEK(SEKIZ)), "puan", "pr", 8),
     "expected": SONUC(["puan", "pr"], EK(TEK(SEKIZ), [
         "50.00000000", "7.14285714", "92.85714286", "21.42857143", "78.57142857", "35.71428571",
         "64.28571429"]))},
    {"id": "decimals-nine", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": R(T(KP, [["A", "72"]]), "puan", "pr", 9)},
    {"id": "decimals-negative", "case": "invalid", "covers": ["decimals-range"], "oracle": "sozlesme",
     "input": R(T(KP, [["A", "72"]]), "puan", "pr", -1)},
    {"id": "single-row-group", "case": "boundary", "covers": ["single-row-group"], "oracle": "single-row-group",
     "input": R(T(["sinif", "puan"], SINIF), "puan", "pr", 2, "sinif"),
     "expected": SONUC(["sinif", "puan", "pr"], EK(SINIF, ["50.00", "25.00", "50.00", "75.00", "50.00"]))},
    {"id": "extreme-n101", "case": "boundary", "covers": ["extreme-rounding"], "oracle": "extreme-rounding",
     "input": R(T(["puan"], UC(99)), "puan", "pr", 0),
     "expected": SONUC(["puan", "pr"], UC_SONUC(99, "0", "100"))},
    {"id": "extreme-n100-ties", "case": "boundary", "covers": ["extreme-rounding", "half-up-tie"],
     "oracle": "extreme-rounding", "input": R(T(["puan"], UC(98)), "puan", "pr", 0),
     "expected": SONUC(["puan", "pr"], UC_SONUC(98, "1", "100"))},
    {"id": "extreme-n99", "case": "boundary", "covers": ["extreme-rounding"], "oracle": "extreme-rounding",
     "input": R(T(["puan"], UC(97)), "puan", "pr", 0),
     "expected": SONUC(["puan", "pr"], UC_SONUC(97, "1", "99"))},
    {"id": "score-digits-max", "case": "boundary", "covers": ["negative-scores", "score-digits-max"],
     "oracle": "score-digits-max", "input": R(T(KP, BASAMAK), "puan", "pr", 2),
     "expected": SONUC(KP + ["pr"], EK(BASAMAK, ["75.00", "25.00", "91.67", "41.67", "8.33", "58.33"]))},
    {"id": "score-integer-digits-over", "case": "invalid", "covers": ["score-digits-max"], "oracle": "sozlesme",
     "input": R(KISA("9" * 33), "puan", "pr", 2)},
    {"id": "score-fraction-digits-over", "case": "invalid", "covers": ["score-digits-max"], "oracle": "sozlesme",
     "input": R(KISA("0.000000001"), "puan", "pr", 8)},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": R(T(["kod", "sinif", "puan"], []), "puan", "yuzdelik", 8, "sinif"),
     "expected": SONUC(["kod", "sinif", "puan", "yuzdelik"], [])},
    {"id": "no-rows-decimals-nine", "case": "invalid", "covers": ["decimals-range", "no-rows"], "oracle": "sozlesme",
     "input": R(T(["kod", "sinif", "puan"], []), "puan", "pr", 9, "sinif")},
    {"id": "no-rows-output-whitespace", "case": "invalid", "covers": ["no-rows", "whitespace-names"],
     "oracle": "sozlesme", "input": R(T(["kod", "sinif", "puan"], []), "puan", "\u00a0", 0)},
    # uçlar
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": R(T(KP, ESIT), "puan", "pr", 1),
     "expected": SONUC(KP + ["pr"], EK(ESIT, ["75.0", "25.0", "75.0", "25.0", "75.0", "25.0", "75.0", "25.0"]))},
    {"id": "negative-scores", "case": "edge", "covers": ["negative-scores"], "oracle": "negative-scores",
     "input": R(T(KP, EKSI), "puan", "pr", 2),
     "expected": SONUC(KP + ["pr"], EK(EKSI, ["66.67", "8.33", "91.67", "41.67", "25.00", "66.67"]))},
    {"id": "half-up-tie", "case": "edge", "covers": ["half-up-tie"], "oracle": "half-up-tie",
     "input": R(T(["puan"], TEK(YARI)), "puan", "pr", 1),
     "expected": SONUC(["puan", "pr"], EK(TEK(YARI), ["56.3", "6.3", "93.8", "31.3", "18.8", "81.3", "43.8",
                                                    "68.8"]))},
    {"id": "case-sensitive-group", "case": "edge", "covers": ["case-sensitive-group"],
     "oracle": "case-sensitive-group", "input": R(T(["sinif", "puan"], HARF), "puan", "pr", 0, "sinif"),
     "expected": SONUC(["sinif", "puan", "pr"], EK(HARF, ["25", "50", "17", "75", "83", "50", "50", "50"]))},
    {"id": "empty-group-value", "case": "edge", "covers": ["empty-group-value"], "oracle": "empty-group-value",
     "input": R(T(["grup", "puan"], BOS_GRUP), "puan", "pr", 0, "grup"),
     "expected": SONUC(["grup", "puan", "pr"], EK(BOS_GRUP, ["25", "50", "50", "75"]))},
    {"id": "row-order", "case": "edge", "covers": ["row-order", "unchecked-columns"], "oracle": "row-order",
     "input": R(T(OGR_SUT, TERS), "puan", "yuzdelik", 2),
     "expected": SONUC(OGR_SUT + ["yuzdelik"], EK(TERS, OGRENCI_PR[::-1]))},
    {"id": "duplicate-rows", "case": "edge", "covers": ["duplicate-rows"], "oracle": "duplicate-rows",
     "input": R(T(KP, CIFT), "puan", "pr", 2),
     "expected": SONUC(KP + ["pr"], EK(CIFT, ["66.67", "16.67", "66.67"]))},
    {"id": "whitespace-names", "case": "edge", "covers": ["whitespace-names"], "oracle": "whitespace-names",
     "input": R(T(BOSLUK_SUT, BOSLUK), "puan", " pr ", 0),
     "expected": SONUC(BOSLUK_SUT + [" pr "], EK(BOSLUK, ["75", "25"]))},
    {"id": "score-column-whitespace", "case": "invalid", "covers": ["whitespace-names"], "oracle": "sozlesme",
     "input": R(T(BOSLUK_SUT, [["A", "5", "20"], ["B", "6", "10"]]), " ", "pr", 0)},
    # önkoşullar ve şema
    {"id": "missing-output-column", "case": "invalid", "oracle": "sozlesme",
     "input": {"table": T(KP, [["A", "72"]]), "score_column": "puan", "decimals": 1}},
    {"id": "extra-field-method", "case": "invalid", "oracle": "sozlesme",
     "input": {**R(T(KP, [["A", "72"]]), "puan", "pr", 1), "method": "interpolate"}},
    {"id": "group-null", "case": "invalid", "oracle": "sozlesme",
     "input": {**R(T(SUBE_SUT, SUBE), "puan", "pr", 1), "group_column": None}},
    {"id": "group-equals-score", "case": "invalid", "oracle": "sozlesme",
     "input": R(T(SUBE_SUT, SUBE), "puan", "pr", 1, "puan")},
    {"id": "group-unknown", "case": "invalid", "oracle": "sozlesme",
     "input": R(T(SUBE_SUT, SUBE), "puan", "pr", 1, "Sube")},
    {"id": "score-column-case", "case": "invalid", "oracle": "sozlesme",
     "input": R(T(SUBE_SUT, SUBE), "Puan", "pr", 1)},
    {"id": "score-column-trailing-space", "case": "invalid", "oracle": "sozlesme",
     "input": R(T(SUBE_SUT, SUBE), "puan ", "pr", 1)},
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme",
     "input": R(T(SUBE_SUT, SUBE), "puan", "kod", 1)},
    {"id": "score-cell-empty-in-group", "case": "invalid", "covers": ["grouped"], "oracle": "sozlesme",
     "input": R(T(SUBE_SUT, SUBE + [["K-08", "7C", ""]]), "puan", "pr", 1, "sube")},
    {"id": "score-cell-plus", "case": "invalid", "oracle": "sozlesme", "input": R(KISA("+72"), "puan", "pr", 1)},
    {"id": "score-cell-leading-space", "case": "invalid", "oracle": "sozlesme",
     "input": R(KISA(" 72"), "puan", "pr", 1)},
    {"id": "score-cell-exponent", "case": "invalid", "oracle": "sozlesme", "input": R(KISA("1e3"), "puan", "pr", 1)},
    {"id": "score-cell-trailing-dot", "case": "invalid", "oracle": "sozlesme", "input": R(KISA("5."), "puan", "pr", 1)},
    {"id": "score-cell-leading-dot", "case": "invalid", "oracle": "sozlesme", "input": R(KISA(".5"), "puan", "pr", 1)},
    {"id": "score-cell-arabic-digits", "case": "invalid", "oracle": "sozlesme",
     "input": R(KISA("\u0667\u0662"), "puan", "pr", 1)},
]
