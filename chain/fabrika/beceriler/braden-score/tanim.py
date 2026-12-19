from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "braden-score"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Sum the six Braden subscale scores in each row and append the total and its fixed risk level label "
            "as two new columns of the shared table. Use it for pressure injury risk screening sheets.")
_MADDELER = ["sensory_perception", "moisture", "activity", "mobility", "nutrition", "friction_shear"]
GOVDE = (
    "Her satırda Braden ölçeğinin altı alt ölçek puanını toplar; toplamı `total_column`, toplamın risk düzeyi "
    "etiketini `level_column` adıyla tablonun sonuna (bu sırayla) ekler. Diğer sütunlar ve satır sırası "
    "değişmez. Kaynak: Bergstrom, Braden ve arkadaşlarının 1987 Braden ölçeği yayınındaki genel yapı ve kesim "
    "noktalarının yaygın kullanımı (atıf bellekten, doğrulanmadı); ölçek metni kopyalanmamıştır.\n\n"
    "Girdi: `table`, `item_columns` (tam olarak `sensory_perception`, `moisture`, `activity`, `mobility`, "
    "`nutrition`, `friction_shear` anahtarları; değerleri tablo sütun adları), `total_column`, `level_column`; "
    "başka alan yoktur.\n\n"
    "- Madde hücresi tam olarak tek rakamlı izinli puan metnidir: `friction_shear` için `1`–`3`, diğer beşi için "
    "`1`–`4`. Ondalık, baştaki sıfır, işaret, boşluk, boş metin, tam genişlikli ya da başka yazı sistemindeki "
    "rakam geçersizdir.\n"
    "- Toplam tam sayıdır (6–23), başında sıfır olmayan tam sayı metni olarak yazılır.\n"
    "- Düzey: 6–9 `very_high`, 10–12 `high`, 13–14 `moderate`, 15–18 `mild`, 19–23 `none`. Kesim noktaları "
    "sabittir.\n"
    "- Adı geçmeyen sütunlar denetlenmez ve değişmeden geçer; her satır bağımsız hesaplanır.\n\n"
    "Önkoşullar: altı madde sütunu tabloda vardır ve birbirinden farklıdır; `total_column` ve `level_column` "
    "tabloda yoktur ve birbirinden farklıdır; istekteki sekiz ad boş değildir ve yalnız boşluk karakterinden "
    "(`str.isspace()`) oluşmaz. Eşleşme birebir dizgi eşitliğidir: harf duyarlı, kırpma ve Unicode "
    "normalleştirmesi yok. Her satır başlık genişliğinde, bütün hücreler metin. Kurala uymayan tek bir hücre ya da "
    "alan bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: iki sütun adı eklenir, ad kuralları yine doğrulanır.\n\n"
    "Kapsam: toplama ve kesim noktası sınıflamasıdır; tıbbi tanı, bakım planı ya da klinik karar değildir. "
    "Braden Q ve kuruma özgü kesim noktaları kapsam dışıdır.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "item_columns", "total_column", "level_column"],
    "description": "Tablo, altı Braden alt ölçeğinin sütun adları, toplam ve düzey için iki yeni sütun adı.",
    "properties": {
        "table": TABLO,
        "item_columns": {"type": "object", "additionalProperties": False, "required": _MADDELER,
                         "properties": {ad: SUTUN_ADI for ad in _MADDELER}},
        "total_column": SUTUN_ADI,
        "level_column": SUTUN_ADI,
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["column-order", "ward-rows"]
SINIRLAR = ["friction-shear-max", "item-score-range", "level-cutoffs", "no-rows", "total-range"]
UCLAR = ["case-sensitive-names", "independent-rows", "isspace-names", "unchecked-columns", "unicode-no-normalize",
         "untrimmed-names"]
KAPSAM = {
    "ward-rows": "Altı hastalık servis tablosu, beş düzeyin hepsi; `oda` ve `not` sütunları denetlenmez.",
    "column-order": "Madde sütunları tabloda karışık sırada, arada başka sütun; yeni adlar `toplam`, `duzey`.",
    "level-cutoffs": "Kesim sınırlarının iki yanı: 9/10, 12/13, 14/15, 18/19 ve 6–23 arasındaki her toplam.",
    "total-range": "En düşük toplam 6 (altı kez 1) `very_high`, en yüksek 23 (beş kez 4, sürtünme 3) `none`.",
    "item-score-range": "Madde puanı 1 ve 4 geçerli; `0` ve `5` INVALID_INPUT.",
    "friction-shear-max": "`friction_shear` için `3` geçerli, `4` INVALID_INPUT (aynı tabloda diğer maddelerde `4` "
                          "geçerli).",
    "no-rows": "Satırsız tablo: iki sütun adı eklenir; olmayan madde sütunu ya da tabloda var olan yeni ad yine "
               "INVALID_INPUT.",
    "unchecked-columns": "Adı geçmeyen sütunlardaki `9`, `x`, `3.0`, boş ve boşluk hücreleri denetlenmez, olduğu "
                         "gibi geçer; alt ölçek anahtarıyla aynı adlı (`moisture`) bağlanmamış sütun da.",
    "case-sensitive-names": "`Nem`/`nem`, `Duyu`/`duyu` ayrı sütunlar; `Puan` varken `puan` yeni ad; `Nem` yokken "
                            "`Nem` bağlamak INVALID_INPUT.",
    "untrimmed-names": "Adlar kırpılmaz: `\" duyu\"` ve `\"nem \"` sütunlarına bağlama geçerli, `\"toplam \"` yeni "
                       "ad; yalnız `nem` varken `\" nem\"` INVALID_INPUT.",
    "unicode-no-normalize": "NFC `sürtünme` ve NFD `sürtünme` ayrı sütunlar; NFC sütun varken NFD ada bağlama "
                            "INVALID_INPUT.",
    "isspace-names": "Sekme, U+3000 ya da tek boşluk ad INVALID_INPUT; U+200B (`isspace()` yanlış) yeni ad olarak "
                     "geçerli.",
    "independent-rows": "Aynı hasta kodu iki satırda ve aynı puanlı iki satır ayrı ayrı hesaplanır.",
}
ORNEK_GECERLI = "ward-rows"
ORNEK_GECERSIZ = "friction-shear-four"
OGRETI = ("Braden toplamı altı alt ölçek puanının tam sayı toplamıdır (6–23); düzey sabit kapalı aralıklarla "
          "bulunur: 9 ve altı `very_high`, 10–12 `high`, 13–14 `moderate`, 15–18 `mild`, 19 ve üstü `none`. "
          "Sürtünme/kayma en çok 3, diğer beş madde en çok 4 puandır; madde hücresi yalnız tek rakamlı izinli puan "
          "metnidir. Tek bir kural dışı hücre bütün girdiyi geçersiz kılar.")
KAYNAK = ("Ölçek yapısı (altı alt ölçek, puan aralıkları, toplam 6–23) ve kesim noktaları: Bergstrom N, Braden BJ "
          "ve ark., 1987, Braden ölçeği yayını; atıf bellekten, doğrulanmadı. Ölçek metni, alt ölçek tanımları ve "
          "kılavuz kopyalanmadı; yalnız sayısal olgular sözleşmedeki kendi tablomuzla. Beklenen sonuçlar beceri "
          "koşusundan önce elle toplandı; yalnız aritmetik denetimi için ayrı küçük bir toplama betiğiyle "
          "karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: her satırda altı madde puanı toplanır, toplam düzey tablosuna göre etiketlenir.
Madde sırası her satırda duyu, nem, aktivite, hareket, beslenme, sürtünme (D N A H B S) olarak yazıldı.
Düzey: 6–9 very_high, 10–12 high, 13–14 moderate, 15–18 mild, 19–23 none.

Varsayımlar ve notlar (sözleşmede yazılı olandan türetilen, ek kural değil):
- Sonuç ortak tablo sonucu biçimindedir: `{"table": {...}}`; toplam sütunu, sonra düzey sütunu en sona.
- `item_columns` anahtar sırasının önemsizliği vektörle sınanamaz: vectors.json JCS ile yazılır ve nesne
  anahtarlarını sıralar. Yinelenen anahtar (`INVALID_JSON`) da vectors.json nesnesiyle ifade edilemez; vektör yok.
- Tam sayı alanı yoktur; JSON 2.0 ile ilgili JCS notu bu beceriye uygulanmaz. Madde hücresindeki JSON sayısı `3`
  metin olmadığı için ortak tablo kuralıyla geçersizdir (JCS bunu metne çevirmez).
- Tabloda adı geçmeyen, yalnız boşluktan oluşan bir sütun adının kabul edilip edilmediği sözleşmede yalnız ortak
  tablo kuralıyla ("boş olmayan") belirlidir; bu nokta tek başına sınanmadı. `isspace-item-column` vektöründe böyle
  bir sütun bir maddeye bağlandığından girdi her iki yorumda da geçersizdir.

## ward-rows
Sütunlar hasta, oda, D N A H B S, not.
P-101: 3+3+2+2+3+2 = 15 → mild. P-102: 2+1+1+2+2+1 = 9 → very_high. P-103: 4+3+3+3+2+2 = 17 → mild.
P-104: 2+2+2+2+2+2 = 12 → high. P-105: 3+2+2+3+2+2 = 14 → moderate. P-106: 4+4+4+3+4+3 = 22 → none.
oda ve not hücreleri değişmeden geçer.

## column-order
Sütunlar beslenme, kayit, surtunme, duyu, hareket, nem, aktivite; yeni adlar toplam, duzey.
K1: B3 S2 D4 H3 N4 A3 → 3+2+4+3+4+3 = 19 → none. K2: B1 S1 D2 H1 N2 A1 → 8 → very_high.
K3: B2 S2 D3 H2 N2 A2 → 13 → moderate. K4: B3 S3 D3 H3 N3 A1 → 16 → mild.
K5: B2 S1 D2 H2 N3 A1 → 11 → high.

## level-cutoffs
L-09: 2+2+1+1+2+1 = 9 → very_high. L-10: 2+2+2+1+2+1 = 10 → high. L-12: 3+2+2+2+2+1 = 12 → high.
L-13: 3+3+2+2+2+1 = 13 → moderate. L-14: 3+3+2+2+2+2 = 14 → moderate. L-15: 3+3+3+2+2+2 = 15 → mild.
L-18: 3+3+4+3+3+2 = 18 → mild. L-19: 3+4+4+3+3+2 = 19 → none.

## all-totals
T-06'dan T-23'e her toplam bir kez (kapsar: level-cutoffs, total-range, item-score-range):
T-06 1 1 1 1 1 1 = 6 very_high; T-07 2 1 1 1 1 1 = 7 very_high; T-08 2 2 1 1 1 1 = 8 very_high;
T-09 2 2 2 1 1 1 = 9 very_high; T-10 2 2 2 2 1 1 = 10 high; T-11 2 2 2 2 2 1 = 11 high;
T-12 2 2 2 2 2 2 = 12 high; T-13 3 2 2 2 2 2 = 13 moderate; T-14 3 3 2 2 2 2 = 14 moderate;
T-15 3 3 3 2 2 2 = 15 mild; T-16 3 3 3 3 2 2 = 16 mild; T-17 3 3 3 3 3 2 = 17 mild;
T-18 3 3 3 3 3 3 = 18 mild; T-19 4 3 3 3 3 3 = 19 none; T-20 4 4 3 3 3 3 = 20 none;
T-21 4 4 4 3 3 3 = 21 none; T-22 4 4 4 4 3 3 = 22 none; T-23 4 4 4 4 4 3 = 23 none.

## friction-shear-max
F-1: 1 1 1 1 1 3 = 8 very_high. F-2: 2 2 2 2 2 3 = 13 moderate. F-3: 3 3 3 3 4 3 = 19 none.
F-4: 4 4 4 4 4 1 = 21 none (diğer maddelerde 4 geçerli).
Geçersiz: aynı tabloda F-2'nin sürtünmesi `4` → INVALID_INPUT.

## item-score-range
Geçerli uçlar (1 ve 4) all-totals içinde. `duyu` = `0` → INVALID_INPUT; `aktivite` = `5` → INVALID_INPUT.

## no-rows
columns kod, d, m, a, h, b, s; rows [] → columns + braden_toplam, braden_risk; rows [].
`nutrition` → `diyet` (tabloda yok) → INVALID_INPUT; `level_column` = `kod` (tabloda var) → INVALID_INPUT.

## unchecked-columns
Sütunlar hasta, moisture, D N A H B S, yorum; madde `moisture` → `nem` (moisture adlı sütun bağlı değil).
U1: 2 3 3 2 3 2 = 15 mild. U2: 1 2 1 1 2 1 = 8 very_high. U3: 3 3 2 3 3 3 = 17 mild.
moisture hücreleri `9`, ``, `x`; yorum hücreleri `3.0`, ``, ` ` değişmeden geçer.

## case-sensitive-names
Sütunlar hasta, Duyu, duyu, nem, Nem, aktivite, hareket, beslenme, surtunme, Puan.
Bağlama: sensory → duyu, moisture → Nem; yeni adlar puan (Puan varken), Risk.
C1: duyu 2, Nem 3, A2 H2 B3 S2 → 14 moderate. C2: duyu 4, Nem 4, A3 H3 B3 S3 → 20 none.
Duyu (`9`, ``), nem (`x`, `0`), Puan (`99`, ``) denetlenmez.
Geçersiz: tabloda yalnız `nem` varken moisture → `Nem`.

## untrimmed-names
Sütunlar hasta, " duyu", duyu, "nem ", A H B S; sensory → " duyu", moisture → "nem "; yeni adlar "toplam ", " risk".
T1: 3 2 2 3 2 2 = 14 moderate. T2: 1 1 1 2 1 1 = 7 very_high. `duyu` sütunu (`x`, ``) denetlenmez.
Geçersiz: tabloda yalnız `nem` varken moisture → " nem".

## unicode-no-normalize
Sütunlar hasta, D N A H B, sürtünme (NFC, U+00FC), sürtünme (NFD, u + U+0308); friction → NFC.
N1: 3 2 3 2 3 2 = 15 mild. N2: 2 2 2 2 2 1 = 11 high. NFD sütunu (`7`, ``) denetlenmez.
Geçersiz: tabloda yalnız NFC `sürtünme` varken friction → NFD.

## isspace-names
Yeni ad U+200B (sıfır genişlikli boşluk; `isspace()` yanlış) kabul: Z1: 2 2 2 2 2 2 = 12 high.
Geçersiz: total_column sekme; level_column U+3000; tabloda ` ` (tek boşluk) sütunu var ve sensory → ` `.

## independent-rows
D-1: 2 3 2 2 3 2 = 14 moderate. D-1: 3 3 3 3 3 2 = 17 mild. D-2: 2 3 2 2 3 2 = 14 moderate.

## Diğer geçersizler (sözleşme maddeleri)
Madde hücresi `3.0`, `03`, `+3` (yalnız son satırda), ` 3`, ``, tam genişlikli `３`, Arap-Hint `٣`, JSON sayısı 3;
iki madde aynı sütun; total_column tabloda var (`duyu`); total_column = level_column; `friction_shear` anahtarı
yok; fazladan `pain` anahtarı; üst düzeyde `mode`; level_column metin değil; başlık genişliğinde olmayan satır;
denetlenmeyen sütunda `null` hücre → hepsi INVALID_INPUT.
"""

S = ["hasta", "duyu", "nem", "aktivite", "hareket", "beslenme", "surtunme"]
IC = {"sensory_perception": "duyu", "moisture": "nem", "activity": "aktivite", "mobility": "hareket",
      "nutrition": "beslenme", "friction_shear": "surtunme"}
T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
B = lambda tablo, maddeler=IC, toplam="braden_toplam", duzey="braden_risk": {  # noqa: E731
    "table": tablo, "item_columns": maddeler, "total_column": toplam, "level_column": duzey}
M = lambda **degisen: {**IC, **degisen}  # noqa: E731
SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
EK = lambda satirlar, ekler: [s + list(e) for s, e in zip(satirlar, ekler)]  # noqa: E731
SY = S + ["braden_toplam", "braden_risk"]
NFC = "s\u00fcrt\u00fcnme"
NFD = "su\u0308rtu\u0308nme"
TEK = [["X-1", "3", "3", "2", "2", "3", "2"]]  # 15 mild; geçersiz vektörlerin temel satırı
HUCRE = lambda deger, sira=2: T(S, [TEK[0][:sira] + [deger] + TEK[0][sira + 1:]])  # noqa: E731

SERVIS_S = ["hasta", "oda", "duyu", "nem", "aktivite", "hareket", "beslenme", "surtunme", "not"]
SERVIS = [["P-101", "3A", "3", "3", "2", "2", "3", "2", ""],
          ["P-102", "3A", "2", "1", "1", "2", "2", "1", "yatak"],
          ["P-103", "3B", "4", "3", "3", "3", "2", "2", ""],
          ["P-104", "3B", "2", "2", "2", "2", "2", "2", "?"],
          ["P-105", "4C", "3", "2", "2", "3", "2", "2", ""],
          ["P-106", "4C", "4", "4", "4", "3", "4", "3", "taburcu"]]
SIRA_S = ["beslenme", "kayit", "surtunme", "duyu", "hareket", "nem", "aktivite"]
SIRA = [["3", "K1", "2", "4", "3", "4", "3"], ["1", "K2", "1", "2", "1", "2", "1"], ["2", "K3", "2", "3", "2", "2", "2"],
        ["3", "K4", "3", "3", "3", "3", "1"], ["2", "K5", "1", "2", "2", "3", "1"]]
KESIM = [["L-09", "2", "2", "1", "1", "2", "1"], ["L-10", "2", "2", "2", "1", "2", "1"],
         ["L-12", "3", "2", "2", "2", "2", "1"], ["L-13", "3", "3", "2", "2", "2", "1"],
         ["L-14", "3", "3", "2", "2", "2", "2"], ["L-15", "3", "3", "3", "2", "2", "2"],
         ["L-18", "3", "3", "4", "3", "3", "2"], ["L-19", "3", "4", "4", "3", "3", "2"]]
HEPSI = [["T-06", "1", "1", "1", "1", "1", "1"], ["T-07", "2", "1", "1", "1", "1", "1"],
         ["T-08", "2", "2", "1", "1", "1", "1"], ["T-09", "2", "2", "2", "1", "1", "1"],
         ["T-10", "2", "2", "2", "2", "1", "1"], ["T-11", "2", "2", "2", "2", "2", "1"],
         ["T-12", "2", "2", "2", "2", "2", "2"], ["T-13", "3", "2", "2", "2", "2", "2"],
         ["T-14", "3", "3", "2", "2", "2", "2"], ["T-15", "3", "3", "3", "2", "2", "2"],
         ["T-16", "3", "3", "3", "3", "2", "2"], ["T-17", "3", "3", "3", "3", "3", "2"],
         ["T-18", "3", "3", "3", "3", "3", "3"], ["T-19", "4", "3", "3", "3", "3", "3"],
         ["T-20", "4", "4", "3", "3", "3", "3"], ["T-21", "4", "4", "4", "3", "3", "3"],
         ["T-22", "4", "4", "4", "4", "3", "3"], ["T-23", "4", "4", "4", "4", "4", "3"]]
HEPSI_SONUC = [["6", "very_high"], ["7", "very_high"], ["8", "very_high"], ["9", "very_high"], ["10", "high"],
               ["11", "high"], ["12", "high"], ["13", "moderate"], ["14", "moderate"], ["15", "mild"],
               ["16", "mild"], ["17", "mild"], ["18", "mild"], ["19", "none"], ["20", "none"], ["21", "none"],
               ["22", "none"], ["23", "none"]]
SURT = [["F-1", "1", "1", "1", "1", "1", "3"], ["F-2", "2", "2", "2", "2", "2", "3"],
        ["F-3", "3", "3", "3", "3", "4", "3"], ["F-4", "4", "4", "4", "4", "4", "1"]]
BOS_S = ["kod", "d", "m", "a", "h", "b", "s"]
BOS_M = {"sensory_perception": "d", "moisture": "m", "activity": "a", "mobility": "h", "nutrition": "b",
         "friction_shear": "s"}
DENETSIZ_S = ["hasta", "moisture", "duyu", "nem", "aktivite", "hareket", "beslenme", "surtunme", "yorum"]
DENETSIZ = [["U1", "9", "2", "3", "3", "2", "3", "2", "3.0"], ["U2", "", "1", "2", "1", "1", "2", "1", ""],
            ["U3", "x", "3", "3", "2", "3", "3", "3", " "]]
HARF_S = ["hasta", "Duyu", "duyu", "nem", "Nem", "aktivite", "hareket", "beslenme", "surtunme", "Puan"]
HARF = [["C1", "9", "2", "x", "3", "2", "2", "3", "2", "99"], ["C2", "", "4", "0", "4", "3", "3", "3", "3", ""]]
KIRP_S = ["hasta", " duyu", "duyu", "nem ", "aktivite", "hareket", "beslenme", "surtunme"]
KIRP = [["T1", "3", "x", "2", "2", "3", "2", "2"], ["T2", "1", "", "1", "1", "2", "1", "1"]]
UNI_S = ["hasta", "duyu", "nem", "aktivite", "hareket", "beslenme", NFC, NFD]
UNI = [["N1", "3", "2", "3", "2", "3", "2", "7"], ["N2", "2", "2", "2", "2", "2", "1", ""]]
AYNI = [["D-1", "2", "3", "2", "2", "3", "2"], ["D-1", "3", "3", "3", "3", "3", "2"],
        ["D-2", "2", "3", "2", "2", "3", "2"]]
VEKTORLER = [
    {"id": "ward-rows", "case": "typical", "covers": ["ward-rows"], "oracle": "ward-rows",
     "input": B(T(SERVIS_S, SERVIS)),
     "expected": SONUC(SERVIS_S + ["braden_toplam", "braden_risk"],
                       EK(SERVIS, [("15", "mild"), ("9", "very_high"), ("17", "mild"), ("12", "high"),
                                   ("14", "moderate"), ("22", "none")]))},
    {"id": "column-order", "case": "typical", "covers": ["column-order"], "oracle": "column-order",
     "input": B(T(SIRA_S, SIRA), toplam="toplam", duzey="duzey"),
     "expected": SONUC(SIRA_S + ["toplam", "duzey"],
                       EK(SIRA, [("19", "none"), ("8", "very_high"), ("13", "moderate"), ("16", "mild"),
                                 ("11", "high")]))},
    # sınırlar
    {"id": "level-cutoffs", "case": "boundary", "covers": ["level-cutoffs"], "oracle": "level-cutoffs",
     "input": B(T(S, KESIM)),
     "expected": SONUC(SY, EK(KESIM, [("9", "very_high"), ("10", "high"), ("12", "high"), ("13", "moderate"),
                                      ("14", "moderate"), ("15", "mild"), ("18", "mild"), ("19", "none")]))},
    {"id": "all-totals", "case": "boundary", "covers": ["item-score-range", "level-cutoffs", "total-range"],
     "oracle": "all-totals", "input": B(T(S, HEPSI)), "expected": SONUC(SY, EK(HEPSI, HEPSI_SONUC))},
    {"id": "item-zero", "case": "invalid", "covers": ["item-score-range"], "oracle": "sozlesme",
     "input": B(HUCRE("0", 1))},
    {"id": "item-five", "case": "invalid", "covers": ["item-score-range"], "oracle": "sozlesme",
     "input": B(HUCRE("5", 3))},
    {"id": "friction-shear-max", "case": "boundary", "covers": ["friction-shear-max"], "oracle": "friction-shear-max",
     "input": B(T(S, SURT)),
     "expected": SONUC(SY, EK(SURT, [("8", "very_high"), ("13", "moderate"), ("19", "none"), ("21", "none")]))},
    {"id": "friction-shear-four", "case": "invalid", "covers": ["friction-shear-max"], "oracle": "sozlesme",
     "input": B(T(S, [SURT[0], SURT[1][:6] + ["4"], SURT[2], SURT[3]]))},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": B(T(BOS_S, []), BOS_M), "expected": SONUC(BOS_S + ["braden_toplam", "braden_risk"], [])},
    {"id": "no-rows-missing-item", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(BOS_S, []), {**BOS_M, "nutrition": "diyet"})},
    {"id": "no-rows-level-exists", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": B(T(BOS_S, []), BOS_M, duzey="kod")},
    # uçlar
    {"id": "unchecked-columns", "case": "edge", "covers": ["unchecked-columns"], "oracle": "unchecked-columns",
     "input": B(T(DENETSIZ_S, DENETSIZ)),
     "expected": SONUC(DENETSIZ_S + ["braden_toplam", "braden_risk"],
                       EK(DENETSIZ, [("15", "mild"), ("8", "very_high"), ("17", "mild")]))},
    {"id": "case-sensitive-names", "case": "edge", "covers": ["case-sensitive-names"],
     "oracle": "case-sensitive-names", "input": B(T(HARF_S, HARF), M(moisture="Nem"), "puan", "Risk"),
     "expected": SONUC(HARF_S + ["puan", "Risk"], EK(HARF, [("14", "moderate"), ("20", "none")]))},
    {"id": "case-item-missing", "case": "invalid", "covers": ["case-sensitive-names"], "oracle": "sozlesme",
     "input": B(T(S, TEK), M(moisture="Nem"))},
    {"id": "untrimmed-names", "case": "edge", "covers": ["untrimmed-names"], "oracle": "untrimmed-names",
     "input": B(T(KIRP_S, KIRP), M(sensory_perception=" duyu", moisture="nem "), "toplam ", " risk"),
     "expected": SONUC(KIRP_S + ["toplam ", " risk"], EK(KIRP, [("14", "moderate"), ("7", "very_high")]))},
    {"id": "untrimmed-item-missing", "case": "invalid", "covers": ["untrimmed-names"], "oracle": "sozlesme",
     "input": B(T(S, TEK), M(moisture=" nem"))},
    {"id": "unicode-no-normalize", "case": "edge", "covers": ["unicode-no-normalize"],
     "oracle": "unicode-no-normalize", "input": B(T(UNI_S, UNI), M(friction_shear=NFC)),
     "expected": SONUC(UNI_S + ["braden_toplam", "braden_risk"], EK(UNI, [("15", "mild"), ("11", "high")]))},
    {"id": "unicode-nfd-item-missing", "case": "invalid", "covers": ["unicode-no-normalize"], "oracle": "sozlesme",
     "input": B(T(S[:6] + [NFC], TEK), M(friction_shear=NFD))},
    {"id": "zero-width-name", "case": "edge", "covers": ["isspace-names"], "oracle": "isspace-names",
     "input": B(T(S, [["Z1", "2", "2", "2", "2", "2", "2"]]), toplam="\u200b", duzey="risk"),
     "expected": SONUC(S + ["\u200b", "risk"], [["Z1", "2", "2", "2", "2", "2", "2", "12", "high"]])},
    {"id": "isspace-total-tab", "case": "invalid", "covers": ["isspace-names"], "oracle": "sozlesme",
     "input": B(T(S, TEK), toplam="\t")},
    {"id": "isspace-level-ideographic", "case": "invalid", "covers": ["isspace-names"], "oracle": "sozlesme",
     "input": B(T(S, TEK), duzey="\u3000")},
    {"id": "isspace-item-column", "case": "invalid", "covers": ["isspace-names"], "oracle": "sozlesme",
     "input": B(T(["hasta", " ", "nem", "aktivite", "hareket", "beslenme", "surtunme"], TEK),
                M(sensory_perception=" "))},
    {"id": "independent-rows", "case": "edge", "covers": ["independent-rows"], "oracle": "independent-rows",
     "input": B(T(S, AYNI)), "expected": SONUC(SY, EK(AYNI, [("14", "moderate"), ("17", "mild"), ("14", "moderate")]))},
    # madde hücresi biçimi
    {"id": "cell-decimal", "case": "invalid", "oracle": "sozlesme", "input": B(HUCRE("3.0"))},
    {"id": "cell-leading-zero", "case": "invalid", "oracle": "sozlesme", "input": B(HUCRE("03"))},
    {"id": "cell-plus-sign-last-row", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(S, [["X-1", "3", "3", "2", "2", "3", "2"], ["X-2", "2", "2", "2", "2", "2", "2"],
                      ["X-3", "2", "2", "2", "2", "2", "+2"]]))},
    {"id": "cell-leading-space", "case": "invalid", "oracle": "sozlesme", "input": B(HUCRE(" 3"))},
    {"id": "cell-empty", "case": "invalid", "oracle": "sozlesme", "input": B(HUCRE("", 5))},
    {"id": "cell-fullwidth-digit", "case": "invalid", "oracle": "sozlesme", "input": B(HUCRE("\uff13"))},
    {"id": "cell-arabic-indic-digit", "case": "invalid", "oracle": "sozlesme", "input": B(HUCRE("\u0663", 4))},
    {"id": "cell-json-number", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(S, [["X-1", "3", 3, "2", "2", "3", "2"]]))},
    # ad kuralları, şema, ortak tablo
    {"id": "same-column-two-items", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(S, TEK), M(activity="nem"))},
    {"id": "total-exists", "case": "invalid", "oracle": "sozlesme", "input": B(T(S, TEK), toplam="duyu")},
    {"id": "total-equals-level", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(S, TEK), toplam="braden", duzey="braden")},
    {"id": "item-key-missing", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(S, TEK), {k: v for k, v in IC.items() if k != "friction_shear"})},
    {"id": "item-key-extra", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(S + ["agri"], [TEK[0] + ["2"]]), M(pain="agri"))},
    {"id": "extra-top-field", "case": "invalid", "oracle": "sozlesme", "input": {**B(T(S, TEK)), "mode": "adult"}},
    {"id": "level-not-string", "case": "invalid", "oracle": "sozlesme", "input": B(T(S, TEK), duzey=7)},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(S, [TEK[0], ["X-2", "2", "2", "2", "2", "2"]]))},
    {"id": "null-cell-unchecked", "case": "invalid", "oracle": "sozlesme",
     "input": B(T(S + ["not"], [TEK[0] + [None]]))},
]
