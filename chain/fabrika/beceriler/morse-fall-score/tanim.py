from fabrika.sema import SUTUN_ADI, TABLO, TABLO_SONUC

AD = "morse-fall-score"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Sum the six Morse Fall Scale item scores per row and append the total and a low, moderate or high "
            "risk label from two thresholds given in the request. Use it for fall risk score tables.")
GOVDE = (
    "Her satırda Morse düşme ölçeğinin altı madde puanını toplar ve toplam puanı (`total_column`) ile istekte "
    "verilen iki eşiğe göre risk düzeyi etiketini (`level_column`) iki yeni sütun olarak tablonun en sonuna ekler. "
    "Kaynak: Morse, Morse ve Tylko (1989) Morse düşme ölçeğinin genel yapısı (altı madde, izinli puanlar, toplam "
    "0–125); atıf bellekten, doğrulanmadı. Form metni ve madde tanımları kopyalanmamıştır. Bu beceri bir toplama "
    "ve eşik sınıflamasıdır; tanı, bakım planı ya da klinik karar değildir, önlem önermez, eşik önermez.\n\n"
    "Girdi: `table`, `item_columns` (tam olarak `history_of_falling`, `secondary_diagnosis`, `ambulatory_aid`, "
    "`iv_access`, `gait`, `mental_status` anahtarları; her değer o maddenin tablo sütunu), `total_column`, "
    "`level_column`, `moderate_from`, `high_from`; altı alanın hepsi zorunludur, başka alan yoktur. Eşikler kip "
    "değildir.\n\n"
    "- Eşikler JSON tam sayısıdır ve 0 < `moderate_from` < `high_from` ≤ 125; 5'in katı olmaları gerekmez; satır "
    "olmasa da doğrulanır.\n"
    "- İzinli puanlar: `history_of_falling` 0, 25; `secondary_diagnosis` 0, 15; `ambulatory_aid` 0, 15, 30; "
    "`iv_access` 0, 20; `gait` 0, 10, 20; `mental_status` 0, 15. Madde hücresi tam olarak izinli puanın baştaki "
    "sıfırsız ondalık yazımıdır; başka her metin (`\"25.0\"`, `\"015\"`, `\"+15\"`, `\"-0\"`, `\" 15\"`, `\"\"`, "
    "tam genişlikli rakam) geçersizdir.\n"
    "- Toplam = altı puanın tam sayı toplamı (0–125), başında sıfır olmayan tam sayı metni. T < `moderate_from` → "
    "`low`; `moderate_from` ≤ T < `high_from` → `moderate`; T ≥ `high_from` → `high` (alt sınır dahil).\n"
    "- Altı madde sütunu tabloda vardır ve birbirinden farklıdır; `total_column` ve `level_column` tabloda yoktur "
    "ve birbirinden farklıdır. İstekteki sekiz ad boş olamaz ve yalnız boşluk karakterlerinden (`str.isspace()`) "
    "oluşamaz. Eşleşme birebir dizgi eşitliğidir: harf duyarlı, kırpma ve Unicode normalleştirmesi yok.\n"
    "- Adı geçmeyen sütunlar denetlenmez ve aynen taşınır; yinelenen satırlar bağımsız hesaplanır. Sütun sırası: "
    "girdi sütunları, `total_column`, `level_column`; satır sırası korunur. Satırsız tablo: iki sütun adı eklenir, "
    "`rows` boş; eşikler ve ad kuralları yine doğrulanır.\n\n"
    "Önkoşullar: ortak tablo kuralları (en az bir sütun, boş olmayan ve farklı sütun adları, her satır başlık "
    "genişliğinde, bütün hücreler JSON metni). İstekte yinelenen JSON anahtarı `INVALID_JSON`. Kurala uymayan tek "
    "bir hücre ya da alan bütün girdiyi INVALID_INPUT yapar ve kısmi sonuç yazılmaz.")
MADDELER = ["history_of_falling", "secondary_diagnosis", "ambulatory_aid", "iv_access", "gait", "mental_status"]
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False,
    "required": ["table", "item_columns", "total_column", "level_column", "moderate_from", "high_from"],
    "description": "Tablo, altı madde sütununun adları, iki yeni sütun adı ve iki tam sayı eşik.",
    "properties": {
        "table": TABLO,
        "item_columns": {"type": "object", "additionalProperties": False, "required": MADDELER,
                         "properties": {m: SUTUN_ADI for m in MADDELER}},
        "total_column": SUTUN_ADI, "level_column": SUTUN_ADI,
        "moderate_from": {"type": "integer", "minimum": 1, "maximum": 124},
        "high_from": {"type": "integer", "minimum": 2, "maximum": 125},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["all-levels", "custom-thresholds", "reordered-items"]
SINIRLAR = ["high-from-edge", "item-values", "moderate-from-edge", "no-rows", "threshold-range", "total-range"]
UCLAR = ["cell-format", "distinct-names", "duplicate-rows", "empty-band", "exact-names", "unchecked-columns",
         "whitespace-names"]
KAPSAM = {
    "all-levels": "Sözleşme Örnek 1: eşikler 25 ve 45; toplam 0, 20, 25, 40, 45, 125 ve üç düzey.",
    "reordered-items": "Sözleşme Örnek 2: madde sütunları tabloda farklı sırada, `item_columns` anahtarları farklı "
                       "sırada; `not` sütunu denetlenmez.",
    "custom-thresholds": "5'in katı olmayan eşikler 26 ve 51: 25 `low`, 30 ve 50 `moderate`, 55 `high`.",
    "moderate-from-edge": "T = `moderate_from` `moderate`, hemen altındaki ulaşılabilir toplam `low` (25 ve 45 "
                          "eşiklerinde 20/25; 30 ve 31 eşiklerinde 25/30).",
    "high-from-edge": "T = `high_from` `high`, hemen altı `moderate` (40/45; 30 ve 31 eşiklerinde 30/35).",
    "threshold-range": "`moderate_from` 1 ve `high_from` 125 geçerli; ardışık eşikler (30, 31) ve (124, 125) "
                       "geçerli; `moderate_from` 0, `high_from` 126, eşit eşikler, `high_from` 9·10^14, metin "
                       "`\"25\"` INVALID_INPUT.",
    "total-range": "En küçük toplam 0 ve en büyük toplam 125; 125 ancak `high_from` ≤ 125 olduğundan her zaman "
                   "`high`.",
    "item-values": "Her maddenin bütün izinli puanları geçerli; her madde için başka bir maddenin izinli puanı "
                   "(`history_of_falling` 15, `secondary_diagnosis` 10, `ambulatory_aid` 20, `iv_access` 15, "
                   "`gait` 15, `mental_status` 25) ve `history_of_falling` 26 INVALID_INPUT.",
    "no-rows": "Sözleşme Örnek 3: satırsız tabloda iki sütun adı eklenir; geçersiz eşik ve tabloda olmayan madde "
               "sütunu satırsız tabloda da INVALID_INPUT.",
    "cell-format": "`015`, `-0`, `+15`, ` 15`, boş metin, `15.0`, tam genişlikli `１５` madde hücresinde "
                   "INVALID_INPUT.",
    "exact-names": "`iv ` ile `iv`, `Puan` ile `puan` ayrı adlar; ` risk` geçerli yeni sütun adı; `Yuruyus` ve "
                   "NFD yazımlı `yürüyüş` tabloda bulunmaz → INVALID_INPUT.",
    "whitespace-names": "Yalnız boşluktan oluşan istek adları (madde adı ` `, tabloda sütun olarak "
                        "bulunsa da; `level_column` ideografik boşluk U+3000) INVALID_INPUT.",
    "distinct-names": "İki maddenin aynı sütunu göstermesi, `level_column` tabloda bulunması, `total_column` = "
                      "`level_column` INVALID_INPUT.",
    "unchecked-columns": "Adı geçmeyen sütunlarda boş, `abc`, `-` hücreler ve yalnız boşluktan oluşan sütun adı "
                         "denetlenmez, aynen taşınır.",
    "duplicate-rows": "Aynı hasta kodu iki satırda: birleştirilmez, her satır ayrı hesaplanır.",
    "empty-band": "Eşikler 21 ve 24: arada ulaşılabilir toplam yok; 20 `low`, 25 `high`.",
}
ORNEK_GECERLI = "contract-example-1"
ORNEK_GECERSIZ = "thresholds-equal"
OGRETI = ("Altı maddenin her biri yalnız kendi izinli puanlarından birini alır; toplam bu altı puanın tam sayı "
          "toplamıdır ve 0 ile 125 arasındadır. Düzey iki eşikle belirlenir: alt sınır dahil, üst sınır hariç; "
          "eşikler kurumun kararıdır ve istekte verilir. Tek bir izinsiz madde hücresi ya da kural dışı ad bütün "
          "girdiyi reddeder.")
KAYNAK = ("Ölçeğin genel yapısı: Morse, Morse ve Tylko (1989) Morse düşme ölçeği yayını (atıf bellekten, "
          "doğrulanmadı); izinli puanlar sözleşmedeki kendi tablomuzdur, form metni kopyalanmadı. Beklenen toplamlar "
          "ve düzeyler beceri koşusundan önce elle toplanarak bulundu; yalnız aritmetik denetimi için ayrı küçük bir "
          "tam sayı ve `fractions.Fraction` hesabıyla karşılaştırıldı (beceri kodu değil). Ortak `fabrika/tablo.py` "
          "gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Madde sırası her satırda: düşme öyküsü (D), ikincil tanı (İ), destek (S), damar yolu (V),
yürüyüş (Y), bilinç (B). Toplam T = D + İ + S + V + Y + B (tam sayı). Düzey: T < m → low, m ≤ T < h → moderate,
T ≥ h → high (m = `moderate_from`, h = `high_from`).

Ulaşılabilir toplamlar (izinli puanların bütün birleşimleri): 0, 10, 15, 20, …, 115 (5'er) ve 125; 5 ve 120
ulaşılamaz (en küçük sıfırdan büyük puan 10; 125 − 5 için 5 puanlık madde yok).

Varsayımlar ve notlar (sözleşmenin vektörle sınanamayan ya da sessiz noktaları):
- Yinelenen JSON anahtarı `INVALID_JSON` verir; vektörler JSON nesnesi olarak yazıldığından yinelenen anahtar
  vektörle ifade edilemez, sınanmadı.
- `moderate_from` için `25.0` (kayan noktalı tam sayı) sözleşmeye göre geçersizdir; ancak vectors.json JCS ile
  yazıldığından `25.0` değeri `25` olur ve girdi geçerli hâle gelir. Bu yüzden vektör yazılmadı.
- Yalnız boşluk kuralı istekteki sekiz ada uygulanır; tablodaki adı geçmeyen bir sütunun adı ` ` olabilir (ortak
  tablo kuralı yalnız boş olmamayı ve farklılığı ister).
- Hata durumlarında hangi kuralın önce denetlendiği çıktıyı değiştirmez (hepsi aynı INVALID_INPUT zarfı); her
  geçersiz vektör tek bir kural ihlali taşır.

## contract-example-1
m 25, h 45. H-031: 0 → low. H-032: 25 → = m → moderate. H-033: 15 + 15 + 10 = 40 → moderate.
H-034: 25 + 15 + 30 + 20 + 20 + 15 = 125 → high. H-035: 15 + 20 + 10 = 45 → = h → high. H-036: 20 → low.
Sözleşme Örnek 1 çıktısıyla aynı.

## contract-example-2
m 25, h 45; sütun sırası kod, bilinc, yuruyus, not, iv, destek, ikincil, dusme.
H-041: B 0, Y 20, V 0, S 15, İ 15, D 25 → 75 → high. H-042: Y 10, S 30 → 40 → moderate.
H-043: İ 15 → 15 → low. `not` hücreleri (``, `?`, ``) denetlenmez. Sözleşme Örnek 2 çıktısıyla aynı.

## custom-thresholds
m 26, h 51. H-051: D 25 → 25 < 26 → low. H-052: İ 15 + S 15 → 30 → moderate. H-053: D 25 + Y 10 + B 15 → 50 →
50 < 51 → moderate. H-054: D 25 + S 30 → 55 → high. H-055: 0 → low.

## tight-thresholds
m 30, h 31 (ardışık). H-061: S 15 + Y 10 → 25 → low. H-062: İ 15 + S 15 → 30 → = m → moderate.
H-063: İ 15 + V 20 → 35 → ≥ 31 → high.

## thresholds-extremes
m 1, h 125. H-071: 0 → 0 < 1 → low. H-072: Y 10 → moderate. H-073: 25 + 15 + 30 + 20 + 20 + 0 = 110 → moderate.
H-074: 125 → = h → high.

## thresholds-top
m 124, h 125. H-081: 110 → low. H-082: 125 → high. H-083: 0 → low. 124 ulaşılamadığından moderate yok.

## item-values
m 60, h 101. R1: 0+0+0+0+0+0 = 0 → low. R2: 25+15+15+20+10+15 = 100 → moderate (< 101).
R3: 0+0+30+0+20+0 = 50 → low. R4: 25+0+30+20+20+15 = 110 → high. Her maddenin bütün izinli puanları geçti:
D {0, 25}, İ {0, 15}, S {0, 15, 30}, V {0, 20}, Y {0, 10, 20}, B {0, 15}.
Geçersiz (tek satırlık geçerli H-001 satırında, toplamı 40, yalnız bir hücre değişir): D `15`, İ `10`, S `20`, V `15`, Y `15`, B `25`, D `26`.

## no-rows
Sözleşme Örnek 3: columns + morse_toplam, morse_risk; rows []. Satırsız tabloda h 20 (< m 25) ve tabloda olmayan
madde sütunu `Yuruyus` → INVALID_INPUT.

## exact-names
Tabloda hem `iv` hem `iv ` sütunu; `iv_access` → `iv ` (sondaki boşlukla). `iv` sütunu denetlenmez (`x`, ``).
Tabloda `puan` var; `total_column` `Puan` (farklı ad) geçerli; `level_column` ` risk`.
m 25, h 45. H-091: D 0, İ 15, S 0, V(`iv `) 20, Y 10, B 0 → 45 → high. H-092: D 25 → 25 → moderate.
Geçersiz: `gait` → `Yuruyus` (tabloda `yuruyus`); tabloda NFC `yürüyüş`, istekte NFD yazımı → bulunmaz.

## unchecked-and-duplicates
Tabloda adı geçmeyen `not` ve ` ` sütunları. m 25, h 45. İki H-101 satırı ayrı: S 15 + Y 10 → 25 → moderate
(ikisi de). H-102: 25 + 15 + 0 + 20 + 20 + 15 = 95 → high.

## empty-band
m 21, h 24. H-111: V 20 → 20 < 21 → low. H-112: D 25 → 25 ≥ 24 → high. H-113: 0 → low.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
C = ["hasta", "dusme", "ikincil", "destek", "iv", "yuruyus", "bilinc"]
IC = {"history_of_falling": "dusme", "secondary_diagnosis": "ikincil", "ambulatory_aid": "destek",
      "iv_access": "iv", "gait": "yuruyus", "mental_status": "bilinc"}


def MF(tablo, m=25, h=45, ic=None, top="morse_toplam", duz="morse_risk"):
    return {"table": tablo, "item_columns": dict(IC if ic is None else ic), "total_column": top,
            "level_column": duz, "moderate_from": m, "high_from": h}


def SONUC(sutunlar, satirlar, ekler, top="morse_toplam", duz="morse_risk"):
    return {"table": T(sutunlar + [top, duz], [s + list(e) for s, e in zip(satirlar, ekler)])}


def ICX(**degisen):
    return {**IC, **degisen}


TEK = [["H-001", "0", "15", "15", "0", "10", "0"]]


def HUCRE(sutun, deger):
    satir = list(TEK[0])
    satir[C.index(sutun)] = deger
    return MF(T(C, [satir]))


ORNEK1 = [["H-031", "0", "0", "0", "0", "0", "0"], ["H-032", "25", "0", "0", "0", "0", "0"],
          ["H-033", "0", "15", "15", "0", "10", "0"], ["H-034", "25", "15", "30", "20", "20", "15"],
          ["H-035", "0", "15", "0", "20", "10", "0"], ["H-036", "0", "0", "0", "20", "0", "0"]]
C2 = ["kod", "bilinc", "yuruyus", "not", "iv", "destek", "ikincil", "dusme"]
IC2 = {"mental_status": "bilinc", "gait": "yuruyus", "iv_access": "iv", "ambulatory_aid": "destek",
       "secondary_diagnosis": "ikincil", "history_of_falling": "dusme"}
ORNEK2 = [["H-041", "0", "20", "", "0", "15", "15", "25"], ["H-042", "0", "10", "?", "0", "30", "0", "0"],
          ["H-043", "0", "0", "", "0", "0", "15", "0"]]
OZEL = [["H-051", "25", "0", "0", "0", "0", "0"], ["H-052", "0", "15", "15", "0", "0", "0"],
        ["H-053", "25", "0", "0", "0", "10", "15"], ["H-054", "25", "0", "30", "0", "0", "0"],
        ["H-055", "0", "0", "0", "0", "0", "0"]]
DAR = [["H-061", "0", "0", "15", "0", "10", "0"], ["H-062", "0", "15", "15", "0", "0", "0"],
       ["H-063", "0", "15", "0", "20", "0", "0"]]
UC = [["H-071", "0", "0", "0", "0", "0", "0"], ["H-072", "0", "0", "0", "0", "10", "0"],
      ["H-073", "25", "15", "30", "20", "20", "0"], ["H-074", "25", "15", "30", "20", "20", "15"]]
UST = [["H-081", "25", "15", "30", "20", "20", "0"], ["H-082", "25", "15", "30", "20", "20", "15"],
       ["H-083", "0", "0", "0", "0", "0", "0"]]
PUANLAR = [["R1", "0", "0", "0", "0", "0", "0"], ["R2", "25", "15", "15", "20", "10", "15"],
           ["R3", "0", "0", "30", "0", "20", "0"], ["R4", "25", "0", "30", "20", "20", "15"]]
C9 = ["hasta", "dusme", "ikincil", "destek", "iv", "iv ", "yuruyus", "bilinc", "puan"]
AD9 = [["H-091", "0", "15", "0", "x", "20", "10", "0", "?"], ["H-092", "25", "0", "0", "", "0", "0", "0", ""]]
C10 = ["hasta", "not", " ", "dusme", "ikincil", "destek", "iv", "yuruyus", "bilinc"]
TEKRAR = [["H-101", "", " ", "0", "0", "15", "0", "10", "0"], ["H-101", "abc", "", "0", "0", "15", "0", "10", "0"],
          ["H-102", "-", "0", "25", "15", "0", "20", "20", "15"]]
BOSBANT = [["H-111", "0", "0", "0", "20", "0", "0"], ["H-112", "25", "0", "0", "0", "0", "0"],
           ["H-113", "0", "0", "0", "0", "0", "0"]]
NFC = "y\u00fcr\u00fcy\u00fc\u015f"
NFD = "yu\u0308ru\u0308yu\u0308s\u0327"
C_NFC = ["hasta", "dusme", "ikincil", "destek", "iv", NFC, "bilinc"]
C_BOSLUK = ["hasta", "dusme", "ikincil", "destek", "iv", "yuruyus", " "]

VEKTORLER = [
    # bölümler
    {"id": "contract-example-1", "case": "typical", "oracle": "contract-example-1",
     "covers": ["all-levels", "high-from-edge", "moderate-from-edge", "total-range"],
     "input": MF(T(C, ORNEK1)),
     "expected": SONUC(C, ORNEK1, [("0", "low"), ("25", "moderate"), ("40", "moderate"), ("125", "high"),
                                   ("45", "high"), ("20", "low")])},
    {"id": "contract-example-2", "case": "typical", "oracle": "contract-example-2",
     "covers": ["reordered-items", "unchecked-columns"],
     "input": MF(T(C2, ORNEK2), ic=IC2, top="puan", duz="risk"),
     "expected": SONUC(C2, ORNEK2, [("75", "high"), ("40", "moderate"), ("15", "low")], "puan", "risk")},
    {"id": "custom-thresholds", "case": "typical", "oracle": "custom-thresholds",
     "covers": ["custom-thresholds", "high-from-edge", "moderate-from-edge"],
     "input": MF(T(C, OZEL), 26, 51),
     "expected": SONUC(C, OZEL, [("25", "low"), ("30", "moderate"), ("50", "moderate"), ("55", "high"),
                                 ("0", "low")])},
    # sınırlar
    {"id": "tight-thresholds", "case": "boundary", "oracle": "tight-thresholds",
     "covers": ["high-from-edge", "moderate-from-edge", "threshold-range"],
     "input": MF(T(C, DAR), 30, 31),
     "expected": SONUC(C, DAR, [("25", "low"), ("30", "moderate"), ("35", "high")])},
    {"id": "thresholds-extremes", "case": "boundary", "oracle": "thresholds-extremes",
     "covers": ["threshold-range", "total-range"],
     "input": MF(T(C, UC), 1, 125),
     "expected": SONUC(C, UC, [("0", "low"), ("10", "moderate"), ("110", "moderate"), ("125", "high")])},
    {"id": "thresholds-top", "case": "boundary", "oracle": "thresholds-top",
     "covers": ["threshold-range", "total-range"],
     "input": MF(T(C, UST), 124, 125),
     "expected": SONUC(C, UST, [("110", "low"), ("125", "high"), ("0", "low")])},
    {"id": "moderate-from-zero", "case": "invalid", "oracle": "sozlesme", "covers": ["threshold-range"],
     "input": MF(T(C, TEK), 0, 45)},
    {"id": "high-from-over", "case": "invalid", "oracle": "sozlesme", "covers": ["threshold-range"],
     "input": MF(T(C, TEK), 25, 126)},
    {"id": "thresholds-equal", "case": "invalid", "oracle": "sozlesme", "covers": ["threshold-range"],
     "input": MF(T(C, ORNEK1), 25, 25)},
    {"id": "threshold-huge", "case": "invalid", "oracle": "sozlesme", "covers": ["threshold-range"],
     "input": MF(T(C, TEK), 25, 9 * 10 ** 14)},
    {"id": "threshold-text", "case": "invalid", "oracle": "sozlesme", "covers": ["threshold-range"],
     "input": MF(T(C, TEK), "25", 45)},
    {"id": "item-values", "case": "boundary", "oracle": "item-values", "covers": ["item-values"],
     "input": MF(T(C, PUANLAR), 60, 101),
     "expected": SONUC(C, PUANLAR, [("0", "low"), ("100", "moderate"), ("50", "low"), ("110", "high")])},
    {"id": "history-15", "case": "invalid", "oracle": "sozlesme", "covers": ["item-values"],
     "input": HUCRE("dusme", "15")},
    {"id": "history-26", "case": "invalid", "oracle": "sozlesme", "covers": ["item-values"],
     "input": HUCRE("dusme", "26")},
    {"id": "secondary-10", "case": "invalid", "oracle": "sozlesme", "covers": ["item-values"],
     "input": HUCRE("ikincil", "10")},
    {"id": "ambulatory-20", "case": "invalid", "oracle": "sozlesme", "covers": ["item-values"],
     "input": HUCRE("destek", "20")},
    {"id": "iv-15", "case": "invalid", "oracle": "sozlesme", "covers": ["item-values"],
     "input": HUCRE("iv", "15")},
    {"id": "gait-15", "case": "invalid", "oracle": "sozlesme", "covers": ["item-values"],
     "input": HUCRE("yuruyus", "15")},
    {"id": "mental-25", "case": "invalid", "oracle": "sozlesme", "covers": ["item-values"],
     "input": HUCRE("bilinc", "25")},
    {"id": "no-rows", "case": "boundary", "oracle": "no-rows", "covers": ["no-rows"],
     "input": MF(T(C, [])), "expected": SONUC(C, [], [])},
    {"id": "no-rows-bad-threshold", "case": "invalid", "oracle": "sozlesme", "covers": ["no-rows", "threshold-range"],
     "input": MF(T(C, []), 25, 20)},
    {"id": "no-rows-missing-item", "case": "invalid", "oracle": "sozlesme", "covers": ["exact-names", "no-rows"],
     "input": MF(T(C, []), ic=ICX(gait="Yuruyus"))},
    # uçlar
    {"id": "cell-leading-zero", "case": "invalid", "oracle": "sozlesme", "covers": ["cell-format"],
     "input": HUCRE("destek", "015")},
    {"id": "cell-negative-zero", "case": "invalid", "oracle": "sozlesme", "covers": ["cell-format"],
     "input": HUCRE("dusme", "-0")},
    {"id": "cell-plus", "case": "invalid", "oracle": "sozlesme", "covers": ["cell-format"],
     "input": HUCRE("ikincil", "+15")},
    {"id": "cell-space", "case": "invalid", "oracle": "sozlesme", "covers": ["cell-format"],
     "input": HUCRE("destek", " 15")},
    {"id": "cell-empty", "case": "invalid", "oracle": "sozlesme", "covers": ["cell-format"],
     "input": HUCRE("bilinc", "")},
    {"id": "cell-decimal", "case": "invalid", "oracle": "sozlesme", "covers": ["cell-format"],
     "input": HUCRE("destek", "15.0")},
    {"id": "cell-fullwidth", "case": "invalid", "oracle": "sozlesme", "covers": ["cell-format"],
     "input": HUCRE("destek", "\uff11\uff15")},
    {"id": "exact-names", "case": "edge", "oracle": "exact-names", "covers": ["exact-names", "unchecked-columns"],
     "input": MF(T(C9, AD9), ic=ICX(iv_access="iv "), top="Puan", duz=" risk"),
     "expected": SONUC(C9, AD9, [("45", "high"), ("25", "moderate")], "Puan", " risk")},
    {"id": "name-nfd", "case": "invalid", "oracle": "sozlesme", "covers": ["exact-names"],
     "input": MF(T(C_NFC, TEK), ic=ICX(gait=NFD))},
    {"id": "item-name-whitespace", "case": "invalid", "oracle": "sozlesme", "covers": ["whitespace-names"],
     "input": MF(T(C_BOSLUK, TEK), ic=ICX(mental_status=" "))},
    {"id": "level-name-ideographic-space", "case": "invalid", "oracle": "sozlesme", "covers": ["whitespace-names"],
     "input": MF(T(C, TEK), duz="\u3000")},
    {"id": "same-column", "case": "invalid", "oracle": "sozlesme", "covers": ["distinct-names"],
     "input": MF(T(C, TEK), ic=ICX(mental_status="iv"))},
    {"id": "level-exists", "case": "invalid", "oracle": "sozlesme", "covers": ["distinct-names"],
     "input": MF(T(C, TEK), duz="hasta")},
    {"id": "total-equals-level", "case": "invalid", "oracle": "sozlesme", "covers": ["distinct-names"],
     "input": MF(T(C, TEK), top="morse", duz="morse")},
    {"id": "unchecked-and-duplicates", "case": "edge", "oracle": "unchecked-and-duplicates",
     "covers": ["duplicate-rows", "unchecked-columns"],
     "input": MF(T(C10, TEKRAR)),
     "expected": SONUC(C10, TEKRAR, [("25", "moderate"), ("25", "moderate"), ("95", "high")])},
    {"id": "empty-band", "case": "edge", "oracle": "empty-band", "covers": ["empty-band"],
     "input": MF(T(C, BOSBANT), 21, 24),
     "expected": SONUC(C, BOSBANT, [("20", "low"), ("25", "high"), ("0", "low")])},
    # şema
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**MF(T(C, TEK)), "mode": "morse"}},
    {"id": "item-columns-extra-key", "case": "invalid", "oracle": "sozlesme",
     "input": MF(T(C, TEK), ic=ICX(hasta="hasta"))},
]
