from fabrika.sema import ONDALIK, SUTUN_ADI, TABLO, TABLO_SONUC

AD = "table-threshold-flag"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Compare a decimal column with an inclusive lower and/or upper limit and append low, ok or high as a "
            "new column of the shared table. Use it for critical limits, tolerances and target bands.")
GOVDE = (
    "Her satırda `column` sütunundaki değeri alt (`lower`) ve/veya üst (`upper`) eşikle karşılaştırır ve sonucu "
    "`output_column` adlı işaret sütunu olarak tablonun sonuna ekler. Diğer sütunlar ve satır sırası değişmez.\n\n"
    "- İşaret: değer < `lower` ise `low`; değer > `upper` ise `high`; aksi halde `ok`. Eşikler dahildir "
    "(değer = eşik → `ok`).\n"
    "- Karşılaştırma kesin sayısal değerle yapılır (`1.0` = `1`, `-0` = `0`); değerler ve eşikler ondalık metindir "
    "(`^-?[0-9]{1,32}(\\.[0-9]{1,8})?$`, nokta ayraç).\n"
    "- `lower` ve `upper`'dan en az biri verilir; ikisi de verilmişse `lower` ≤ `upper` olmalıdır. Eşikler satır "
    "olmasa da desene uymalıdır.\n\n"
    "Önkoşullar: `column` tabloda var; `output_column` tabloda yok; her satır başlık genişliğinde. Kurala uymayan "
    "tek bir hücre bütün girdiyi INVALID_INPUT yapar. Satırsız tablo: yalnız sütun adı eklenir.")
ESIK = {"type": "string", "pattern": ONDALIK}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "column", "output_column"],
    "anyOf": [{"required": ["lower"]}, {"required": ["upper"]}],
    "description": "Tablo, karşılaştırılan sütun, alt ve/veya üst eşik (dahil) ve işaret sütununun adı.",
    "properties": {"table": TABLO, "column": SUTUN_ADI, "lower": ESIK, "upper": ESIK, "output_column": SUTUN_ADI},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["both-bounds", "lower-only", "upper-only"]
SINIRLAR = ["fraction-digits-max", "inclusive-lower", "inclusive-upper", "integer-digits-max", "lower-equals-upper",
            "no-rows"]
UCLAR = ["cells-verbatim", "equal-decimal-forms", "negative-values", "numeric-not-text"]
KAPSAM = {
    "both-bounds": "Alt ve üst eşik: `low`, `ok`, `high` üçü de; diğer sütunlar denetlenmez.",
    "lower-only": "Yalnız alt eşik: eşiğin altı `low`, gerisi `ok` (`high` hiç yazılmaz).",
    "upper-only": "Yalnız üst eşik: eşiğin üstü `high`, gerisi `ok` (`low` hiç yazılmaz).",
    "inclusive-lower": "Değer = alt eşik `ok`; 0.00000001 altı `low`, 0.00000001 üstü `ok`.",
    "inclusive-upper": "Değer = üst eşik `ok`; 0.00000001 üstü `high`.",
    "lower-equals-upper": "`lower` = `upper` (`5` ve `5.0`) geçerli; `lower` 0.00000001 büyükse INVALID_INPUT, "
                          "satırsız tabloda da.",
    "integer-digits-max": "32 tam basamak kesin karşılaştırılır; 33 basamak hücrede ya da eşikte INVALID_INPUT.",
    "fraction-digits-max": "8 kesir basamağı kesin; 9 kesir basamağı hücrede ya da eşikte INVALID_INPUT.",
    "no-rows": "Satırsız tablo: yalnız işaret sütun adı eklenir; eşikler yine denetlenir.",
    "equal-decimal-forms": "`-0`, `0`, `0.0`, `000` eşit; `lower` `-0` ile `upper` `0` eşit sayılır; hücreler "
                           "olduğu gibi kalır.",
    "negative-values": "Eksi eşikler ve değerler sayısal sırayla: `-10.5` < `-10` < `-2` < `-1.5`.",
    "numeric-not-text": "`lower` `9`, `upper` `10` geçerlidir (metin sırasında `9` > `10` olurdu); `100` `high`, "
                        "`9.5` `ok`.",
    "cells-verbatim": "Karşılaştırılan hücre ve diğer hücreler değişmeden döner (`05.50`, `abc`, boş).",
}
ORNEK_GECERLI = "both-bounds"
ORNEK_GECERSIZ = "lower-above-upper"
OGRETI = ("Her değer kesin sayısal değeriyle eşiklerle karşılaştırılır; eşiğe eşit değer kabul edilir (`ok`). "
          "Yalnız alt eşik verilirse üst sınır yoktur, yalnız üst eşik verilirse alt sınır yoktur. Bozuk tek "
          "hücre ya da ters verilmiş eşikler bütün girdiyi geçersiz kılar.")
KAYNAK = ("Kritik limit mantığı: HACCP ilkesi 3 (Codex CXC 1-1969, kritik limitler) ve tolerans bandı; dahil "
          "eşik ve `low`/`ok`/`high` adları bu paketin sözleşmesidir. Beklenen işaretler beceri koşusundan önce "
          "elle, her değer eşiklerle basamak basamak karşılaştırılarak yazıldı. Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle karşılaştırıldı: işaret `low` ⇔ değer < lower; `high` ⇔ değer > upper; aksi `ok`. İşaret sütunu her vektörde
`durum`, tablonun son sütunu.

Varsayımlar (sözleşme açıkça söylemiyor):
- Sonuç `{"table": {...}}` biçimindedir.
- Desen yalnız `column` sütunundaki hücrelere ve eşiklere uygulanır; diğer sütunlar denetlenmez.
- Eşik JSON metnidir (`"4"`); JSON sayısı (`4`) ya da `null` şemaya uymaz. Eşiğin hiç verilmemesi ile `null`
  verilmesi aynı değildir.
- `lower` = `upper` geçerlidir (sözleşme `lower` ≤ `upper` diyor).

## both-bounds
Soğuk oda, lower 0, upper 4: K1 3.5 → ok; K2 4.1 → high; K3 -0.5 → low; K4 2 → ok.

## lower-only
Pişirme merkez sıcaklığı, lower 72: 75 → ok; 71.9 → low; 72 → ok; 100 → ok (üst sınır yok); -5 → low.

## upper-only
upper 4: 3 → ok; 5 → high; -20 → ok (alt sınır yok); 4 → ok.

## inclusive-lower
lower 2, upper 8: 1.99999999 → low; 2 → ok; 2.00000001 → ok; 2.0 → ok.

## inclusive-upper
lower 2, upper 8: 7.99999999 → ok; 8 → ok; 8.00000001 → high; 8.00 → ok.

## lower-equals-upper
lower 5, upper 5.0 (sayısal eşit, geçerli): 5 → ok; 4.99999999 → low; 5.00000001 → high; 05 → ok.
lower 5.00000001, upper 5 → lower > upper → INVALID_INPUT; satırsız tabloda da INVALID_INPUT.

## integer-digits-max
N = 99999999999999999999999999999999 (32 dokuz), M = 99999999999999999999999999999998.
lower -N, upper M: N → high (N > M); M → ok; -N → ok (= lower).
(64 bit kayan noktada N ve M ikisi de 1e32 olur ve N `ok` çıkardı.)
33 basamaklı hücre ya da eşik → INVALID_INPUT.

## fraction-digits-max
lower 0.00000001: 0 → low; 0.00000001 → ok; 0.00000002 → ok. 9 kesir basamaklı hücre (`0.000000001`) ya da eşik →
INVALID_INPUT.

## no-rows
columns [kod, v], rows [] → columns [kod, v, durum], rows []. Satırsızken eşik `abc`, bilinmeyen sütun → INVALID_INPUT.

## equal-decimal-forms
lower -0, upper 0: 0 → ok; -0 → ok; 0.0 → ok; -0.00000001 → low; 0.00000001 → high; 000 → ok.
Hücreler olduğu gibi döner.

## negative-values
lower -10, upper -2: -10.5 → low; -10 → ok; -2 → ok; -1.5 → high; -3 → ok; 0 → high.

## numeric-not-text
lower 9, upper 10: 9.5 → ok; 10 → ok; 9 → ok; 100 → high; 8 → low; 10.5 → high. (Metin karşılaştırmasıyla
`9` > `10` olur ve eşikler ters sayılırdı.) lower 10, upper 9 → INVALID_INPUT.

## cells-verbatim
lower 5, upper 6, sütun v: (A, 05.50, abc) → ok; (B, 6.00000000, "") → ok; (C, 4.9, 1,5) → low. Hücreler aynen.
"""

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731


def F(tablo, sutun="v", lower=None, upper=None, cikti="durum"):
    girdi = {"table": tablo, "column": sutun, "output_column": cikti}
    if lower is not None:
        girdi["lower"] = lower
    if upper is not None:
        girdi["upper"] = upper
    return girdi


SONUC = lambda sutunlar, satirlar: {"table": T(sutunlar, satirlar)}  # noqa: E731
KV = ["kod", "v"]
KVD = ["kod", "v", "durum"]
KV_ = lambda *degerler: [[chr(ord("a") + i), d] for i, d in enumerate(degerler)]  # noqa: E731
EK = lambda satirlar, isaretler: [s + [i] for s, i in zip(satirlar, isaretler)]  # noqa: E731
N = "9" * 32
M = "9" * 31 + "8"
SOGUK = [["K1", "Soğuk oda 1", "3.5"], ["K2", "Soğuk oda 2", "4.1"], ["K3", "Soğuk oda 1", "-0.5"],
         ["K4", "Soğuk oda 2", "2"]]
ALT = KV_("75", "71.9", "72", "100", "-5")
UST = KV_("3", "5", "-20", "4")
ALT_SINIR = KV_("1.99999999", "2", "2.00000001", "2.0")
UST_SINIR = KV_("7.99999999", "8", "8.00000001", "8.00")
ESIT = KV_("5", "4.99999999", "5.00000001", "05")
BUYUK = KV_(N, M, "-" + N)
KESIR = KV_("0", "0.00000001", "0.00000002")
SIFIR = KV_("0", "-0", "0.0", "-0.00000001", "0.00000001", "000")
EKSI = KV_("-10.5", "-10", "-2", "-1.5", "-3", "0")
METIN = KV_("9.5", "10", "9", "100", "8", "10.5")
AYNEN = [["A", "05.50", "abc"], ["B", "6.00000000", ""], ["C", "4.9", "1,5"]]
VEKTORLER = [
    {"id": "both-bounds", "case": "typical", "covers": ["both-bounds"], "oracle": "both-bounds",
     "input": F(T(["kayit", "nokta", "sicaklik"], SOGUK), "sicaklik", "0", "4"),
     "expected": SONUC(["kayit", "nokta", "sicaklik", "durum"], EK(SOGUK, ["ok", "high", "low", "ok"]))},
    {"id": "lower-only", "case": "typical", "covers": ["lower-only"], "oracle": "lower-only",
     "input": F(T(KV, ALT), lower="72"), "expected": SONUC(KVD, EK(ALT, ["ok", "low", "ok", "ok", "low"]))},
    {"id": "upper-only", "case": "typical", "covers": ["upper-only"], "oracle": "upper-only",
     "input": F(T(KV, UST), upper="4"), "expected": SONUC(KVD, EK(UST, ["ok", "high", "ok", "ok"]))},
    # sınırlar
    {"id": "inclusive-lower", "case": "boundary", "covers": ["both-bounds", "inclusive-lower"],
     "oracle": "inclusive-lower", "input": F(T(KV, ALT_SINIR), lower="2", upper="8"),
     "expected": SONUC(KVD, EK(ALT_SINIR, ["low", "ok", "ok", "ok"]))},
    {"id": "inclusive-upper", "case": "boundary", "covers": ["both-bounds", "inclusive-upper"],
     "oracle": "inclusive-upper", "input": F(T(KV, UST_SINIR), lower="2", upper="8"),
     "expected": SONUC(KVD, EK(UST_SINIR, ["ok", "ok", "high", "ok"]))},
    {"id": "lower-equals-upper", "case": "boundary", "covers": ["lower-equals-upper"], "oracle": "lower-equals-upper",
     "input": F(T(KV, ESIT), lower="5", upper="5.0"),
     "expected": SONUC(KVD, EK(ESIT, ["ok", "low", "high", "ok"]))},
    {"id": "lower-above-upper", "case": "invalid", "covers": ["lower-equals-upper"], "oracle": "sozlesme",
     "input": F(T(KV, KV_("5")), lower="5.00000001", upper="5")},
    {"id": "lower-above-upper-no-rows", "case": "invalid", "covers": ["lower-equals-upper", "no-rows"],
     "oracle": "sozlesme", "input": F(T(KV, []), lower="5.00000001", upper="5")},
    {"id": "integer-digits-max", "case": "boundary", "covers": ["integer-digits-max"], "oracle": "integer-digits-max",
     "input": F(T(KV, BUYUK), lower="-" + N, upper=M),
     "expected": SONUC(KVD, EK(BUYUK, ["high", "ok", "ok"]))},
    {"id": "integer-digits-over-cell", "case": "invalid", "covers": ["integer-digits-max"], "oracle": "sozlesme",
     "input": F(T(KV, KV_("5", "1" + "0" * 32)), upper="10")},
    {"id": "integer-digits-over-threshold", "case": "invalid", "covers": ["integer-digits-max"],
     "oracle": "sozlesme", "input": F(T(KV, KV_("5")), upper="1" + "0" * 32)},
    {"id": "fraction-digits-max", "case": "boundary", "covers": ["fraction-digits-max"],
     "oracle": "fraction-digits-max", "input": F(T(KV, KESIR), lower="0.00000001"),
     "expected": SONUC(KVD, EK(KESIR, ["low", "ok", "ok"]))},
    {"id": "fraction-digits-over-cell", "case": "invalid", "covers": ["fraction-digits-max"], "oracle": "sozlesme",
     "input": F(T(KV, KV_("1", "0.000000001")), lower="0")},
    {"id": "fraction-digits-over-threshold", "case": "invalid", "covers": ["fraction-digits-max"],
     "oracle": "sozlesme", "input": F(T(KV, KV_("1")), lower="0.000000001")},
    {"id": "no-rows", "case": "boundary", "covers": ["no-rows"], "oracle": "no-rows",
     "input": F(T(KV, []), lower="0", upper="4"), "expected": SONUC(KVD, [])},
    {"id": "no-rows-bad-threshold", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": F(T(KV, []), upper="abc")},
    {"id": "no-rows-unknown-column", "case": "invalid", "covers": ["no-rows"], "oracle": "sozlesme",
     "input": F(T(KV, []), "w", upper="4")},
    # uçlar
    {"id": "equal-decimal-forms", "case": "edge", "covers": ["equal-decimal-forms"], "oracle": "equal-decimal-forms",
     "input": F(T(KV, SIFIR), lower="-0", upper="0"),
     "expected": SONUC(KVD, EK(SIFIR, ["ok", "ok", "ok", "low", "high", "ok"]))},
    {"id": "negative-values", "case": "edge", "covers": ["negative-values"], "oracle": "negative-values",
     "input": F(T(KV, EKSI), lower="-10", upper="-2"),
     "expected": SONUC(KVD, EK(EKSI, ["low", "ok", "ok", "high", "ok", "high"]))},
    {"id": "numeric-not-text", "case": "edge", "covers": ["numeric-not-text"], "oracle": "numeric-not-text",
     "input": F(T(KV, METIN), lower="9", upper="10"),
     "expected": SONUC(KVD, EK(METIN, ["ok", "ok", "ok", "high", "low", "high"]))},
    {"id": "numeric-lower-above-upper", "case": "invalid", "covers": ["numeric-not-text"], "oracle": "sozlesme",
     "input": F(T(KV, KV_("9.5")), lower="10", upper="9")},
    {"id": "cells-verbatim", "case": "edge", "covers": ["cells-verbatim"], "oracle": "cells-verbatim",
     "input": F(T(["kod", "v", "not"], AYNEN), lower="5", upper="6"),
     "expected": SONUC(["kod", "v", "not", "durum"], EK(AYNEN, ["ok", "ok", "low"]))},
    # önkoşullar ve şema
    {"id": "cell-not-decimal", "case": "invalid", "oracle": "sozlesme",
     "input": F(T(KV, KV_("3", "abc")), lower="0", upper="4")},
    {"id": "cell-empty", "case": "invalid", "oracle": "sozlesme", "input": F(T(KV, KV_("3", "")), upper="4")},
    {"id": "cell-comma", "case": "invalid", "oracle": "sozlesme", "input": F(T(KV, KV_("3,5")), upper="4")},
    {"id": "threshold-plus", "case": "invalid", "oracle": "sozlesme", "input": F(T(KV, KV_("3")), lower="+1")},
    {"id": "threshold-leading-dot", "case": "invalid", "oracle": "sozlesme", "input": F(T(KV, KV_("3")), upper=".5")},
    {"id": "threshold-number", "case": "invalid", "oracle": "sozlesme", "input": F(T(KV, KV_("3")), upper=4)},
    {"id": "threshold-null", "case": "invalid", "oracle": "sozlesme",
     "input": {**F(T(KV, KV_("3")), upper="4"), "lower": None}},
    {"id": "no-threshold", "case": "invalid", "oracle": "sozlesme", "input": F(T(KV, KV_("3")))},
    {"id": "output-exists", "case": "invalid", "oracle": "sozlesme",
     "input": F(T(KV, KV_("3")), upper="4", cikti="kod")},
    {"id": "output-is-column", "case": "invalid", "oracle": "sozlesme",
     "input": F(T(KV, KV_("3")), upper="4", cikti="v")},
    {"id": "unknown-column", "case": "invalid", "oracle": "sozlesme", "input": F(T(KV, KV_("3")), "V", upper="4")},
    {"id": "row-width", "case": "invalid", "oracle": "sozlesme",
     "input": F(T(KV, [["a", "3"], ["b"]]), upper="4")},
    {"id": "missing", "case": "invalid", "oracle": "sozlesme", "input": {}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {**F(T(KV, KV_("3")), upper="4"), "inclusive": False}},
]
