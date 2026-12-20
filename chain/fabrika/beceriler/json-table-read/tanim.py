from fabrika.sema import SUTUN_ADI, TABLO_SONUC

AD = "json-table-read"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Read a JSON text holding an array of flat objects into the shared table shape, with the column order "
            "given explicitly and every scalar written as text exactly as spelled in the JSON.")
GOVDE = (
    "JSON metnindeki nesne dizisini ortak tablo biçimine çevirir (csv-table-read'in JSON karşılığı): `columns` "
    "girdideki sırayla tablonun sütunlarıdır, her dizi öğesi bir satırdır, satır sırası dizi sırasıdır.\n\n"
    "Girdi: `json_text` (metin) ve `columns` (1–256 öğeli, boş olmayan, birbirinden farklı adlar); ikisi de "
    "zorunlu, başka alan yok.\n\n"
    "`json_text` RFC 8259'a uygun tek bir JSON değeridir ve bir dizi olmalıdır; dizinin her öğesi bir nesnedir. "
    "Başta ve sonda JSON boşlukları (boşluk, sekme, LF, CR) serbesttir; bunun dışında artık karakter, ikinci bir "
    "değer, yinelenen nesne anahtarı, NaN/Infinity ya da bozuk JSON geçersizdir. Boş dizi `[]` geçerlidir ve "
    "satırsız tablo verir. Her nesne tam olarak `columns` anahtarlarını taşır (eksik ya da fazla anahtar "
    "geçersiz); nesnedeki anahtar sırası önemsizdir. Adlar harf duyarlı, kırpmasız birebir karşılaştırılır.\n\n"
    "Hücre değerleri metne çevrilir: JSON metni çözülmüş hâliyle olduğu gibi; `true` → `true`, `false` → "
    "`false`, `null` → boş metin; sayı JSON'daki yazımıyla aynen (`1.50` → `1.50`, `-0` → `-0`, `1e3` → `1e3`). "
    "İç içe dizi ya da nesne değeri geçersizdir. Kurala uymayan tek bir alan, öğe ya da değer bütün girdiyi "
    "INVALID_INPUT yapar; kısmi sonuç yoktur.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["json_text", "columns"],
    "description": "JSON metni (nesne dizisi) ve tablonun sütun adları (1–256, boş olmayan, yinelenmeyen).",
    "properties": {
        "json_text": {"type": "string"},
        "columns": {"type": "array", "minItems": 1, "maxItems": 256, "uniqueItems": True, "items": SUTUN_ADI},
    },
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["mixed-scalars", "text-only"]
SINIRLAR = ["column-count", "empty-array"]
UCLAR = ["escapes", "key-order", "names-exact", "non-ascii", "null-empty", "number-spelling", "whitespace"]
KAPSAM = {
    "mixed-scalars": "Metin, sayı, `true`, `false`, `null` karışık nesneler (sözleşme örneği dahil).",
    "text-only": "Yalnız JSON metni değerler; `\"true\"`, `\"null\"`, `\"01\"` metin olarak aynen kalır.",
    "column-count": "1 ve 256 sütun geçerli; 0 ve 257 sütun INVALID_INPUT.",
    "empty-array": "`[]` (boşluklu yazımı dahil) satırsız tablo verir; sütunlar `columns`.",
    "escapes": "`\\\"`, `\\\\`, `\\/`, `\\b`, `\\f`, `\\n`, `\\r`, `\\t`, `\\u00e7` ve vekil çifti çözülür.",
    "key-order": "Nesnedeki anahtar sırası sonucu değiştirmez; sütun sırası `columns` sırasıdır.",
    "names-exact": "Anahtar harf duyarlı ve kırpmasız; ` ` geçerli ad; `\\u0061d` anahtarı `ad` ile aynıdır.",
    "non-ascii": "ASCII dışı anahtar ve değerler (Türkçe, CJK, emoji) aynen kalır.",
    "null-empty": "`null` boş metne döner; `\"\"` de boş metindir.",
    "number-spelling": "Sayılar yazımıyla aynen: `1.50`, `-0`, `1e3`, `1E+3`, `-1.5e-10`, büyük tam sayı, `1e400`.",
    "whitespace": "Metnin başında, sonunda ve belirteçler arasında boşluk, sekme, LF, CR serbest; U+00A0 ve "
                  "U+FEFF JSON boşluğu değildir (INVALID_INPUT).",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "not-array"
OGRETI = ("JSON metni RFC 8259'a göre katı okunur: tek değer, dizi, her öğe düz nesne, yinelenen anahtar yok. "
          "Sütunlar tahmin edilmez, `columns` ile verilir ve her nesne tam bu anahtarları taşır. Değerler metne "
          "yazımı korunarak çevrilir; sayı yeniden biçimlenmez, `null` boş metin olur. Geçersiz metin düzeltilmez, "
          "reddedilir.")
KAYNAK = ("JSON sözdizimi: RFC 8259 (The JavaScript Object Notation (JSON) Data Interchange Format), §2 değerler ve "
          "boşluk, §4 nesneler, §6 sayılar, §7 metinler ve kaçışlar. Beklenen tablolar beceri koşusundan önce elle, "
          "metin RFC 8259 dilbilgisiyle belirteç belirteç okunarak yazıldı; karalamada ayrıca standart kütüphane "
          "`json` modülüyle (sayı yazımı için `parse_int`/`parse_float` metin kancası) karşı sınandı. Ortak "
          "`fabrika/tablo.py` gömülü.")

BEKLENEN_MD = r"""# Önceden belirlenmiş beklenen sonuçlar

Elle yazıldı: `json_text` RFC 8259 dilbilgisiyle okundu; her nesnenin değerleri `columns` sırasıyla metne
çevrildi (metin çözülmüş hâliyle, `true`/`false` aynı yazımla, `null` boş metin, sayı belirtecin kendi
karakterleri). Satır sırası dizi sırası.

Varsayımlar (sözleşmenin açıkça yazmadığı, RFC 8259'dan okunan): yinelenen anahtar kaçış çözüldükten sonra
karşılaştırılır (`"a"` ile `"\u0061"` aynı anahtar); başta U+FEFF ve U+00A0 JSON boşluğu değildir; `1e400` ve
32 basamağı aşan tam sayı RFC 8259 dilbilgisine uyduğu için geçerlidir ve yazımıyla aynen kalır.

## mixed-scalars
Sözleşme örneği: `[{"ad":"a","n":1.50},{"n":null,"ad":"b"}]`, columns [ad, n] → [[a, 1.50], [b, ""]].
`[{"urun":"vida","adet":12,"stok":true,"not":null},{"urun":"somun","adet":-3,"stok":false,"not":"acil"}]`,
columns [urun, adet, stok, not] → [[vida, 12, true, ""], [somun, -3, false, acil]].

## text-only
`[{"kod":"01","ad":"vida"},{"kod":"002","ad":"1.5"},{"kod":"true","ad":"null"}]` → [[01, vida], [002, 1.5],
[true, null]]: metin `"null"` boş metne dönmez, `"true"` metindir.

## column-count
Tek sütun `[{"v":"x"}]` → [[x]]. 256 sütun c001…c256; nesne anahtarları ters sırada, değer i (JSON sayısı) →
tek satır ["1", "2", …, "256"]. 257 sütun (json_text `[]`) ve boş `columns` → INVALID_INPUT.

## empty-array
`[]`, columns [a, b] → columns [a, b], rows []. ` [ ] ` + LF → aynı.

## escapes
Değer `"q\"x\\y\/z\b\f\n\r\t\u00e7\ud83d\ude00"` → q, ", x, \, y, /, z, U+0008, U+000C, LF, CR, TAB, ç, 😀
(U+1F600) dizisi.

## key-order
`[{"c":"3","a":"1","b":"2"},{"b":"5","c":"6","a":"4"}]`, columns [a, b, c] → [[1, 2, 3], [4, 5, 6]].

## names-exact
`[{"a":"1","A":"2"," ":"3"}]`, columns [` `, A, a] → [[3, 2, 1]].
`[{"\u0061d":"x","n\u0131":"y"}]`, columns [ad, nı] → [[x, y]]. columns [A] iken anahtar `a`; columns [a]
iken anahtar ` a` → INVALID_INPUT.

## non-ascii
`[{"şehir":"İstanbul","not":"日本語 ✓ 😀"}]`, columns [şehir, not] → [[İstanbul, 日本語 ✓ 😀]].

## null-empty
`[{"a":null,"b":""},{"a":"","b":null}]` → [["", ""], ["", ""]].

## number-spelling
n değerleri 1.50, -0, 1e3, 1E+3, -1.5e-10, 0, 0.0, -0.0e0 → aynı yazımla metin.
99999999999999999999999 (23 basamak), 1e400, -1e-400, 1.000000000000000000000001 → aynı yazımla
metin (ikili64'e çevrilmez).

## whitespace
CR LF TAB boşluk + `[ {"a" : 1 , "b":` TAB `"x"} ,` LF `{"b":"y","a":2} ]` + boşluk LF → [[1, x], [2, y]].
"""

TB = lambda sutunlar, satirlar: {"table": {"columns": sutunlar, "rows": satirlar}}  # noqa: E731
JR = lambda metin, sutunlar: {"json_text": metin, "columns": sutunlar}  # noqa: E731
GEN = ["c%03d" % i for i in range(1, 258)]
GENIS_METIN = "[{" + ",".join('"c%03d":%d' % (i, i) for i in range(256, 0, -1)) + "}]"


def gecersiz(kimlik, metin, sutunlar=("a",), covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme",
            "input": JR(metin, list(sutunlar))}


VEKTORLER = [
    {"id": "ornek", "case": "typical", "covers": ["key-order", "mixed-scalars", "null-empty", "number-spelling"],
     "oracle": "mixed-scalars",
     "input": JR('[{"ad":"a","n":1.50},{"n":null,"ad":"b"}]', ["ad", "n"]),
     "expected": TB(["ad", "n"], [["a", "1.50"], ["b", ""]])},
    {"id": "mixed-scalars", "case": "typical", "covers": ["mixed-scalars", "null-empty"], "oracle": "mixed-scalars",
     "input": JR('[{"urun":"vida","adet":12,"stok":true,"not":null},'
                 '{"urun":"somun","adet":-3,"stok":false,"not":"acil"}]', ["urun", "adet", "stok", "not"]),
     "expected": TB(["urun", "adet", "stok", "not"], [["vida", "12", "true", ""], ["somun", "-3", "false", "acil"]])},
    {"id": "text-only", "case": "typical", "covers": ["text-only"], "oracle": "text-only",
     "input": JR('[{"kod":"01","ad":"vida"},{"kod":"002","ad":"1.5"},{"kod":"true","ad":"null"}]', ["kod", "ad"]),
     "expected": TB(["kod", "ad"], [["01", "vida"], ["002", "1.5"], ["true", "null"]])},
    # sınırlar
    {"id": "column-count-one", "case": "boundary", "covers": ["column-count"], "oracle": "column-count",
     "input": JR('[{"v":"x"}]', ["v"]), "expected": TB(["v"], [["x"]])},
    {"id": "column-count-256", "case": "boundary", "covers": ["column-count", "key-order"], "oracle": "column-count",
     "input": JR(GENIS_METIN, GEN[:256]), "expected": TB(GEN[:256], [[str(i) for i in range(1, 257)]])},
    gecersiz("column-count-257", "[]", GEN, ["column-count"]),
    gecersiz("column-count-zero", "[]", [], ["column-count"]),
    {"id": "empty-array", "case": "boundary", "covers": ["empty-array"], "oracle": "empty-array",
     "input": JR("[]", ["a", "b"]), "expected": TB(["a", "b"], [])},
    {"id": "empty-array-spaced", "case": "boundary", "covers": ["empty-array", "whitespace"], "oracle": "empty-array",
     "input": JR(" [ ] \n", ["a", "b"]), "expected": TB(["a", "b"], [])},
    # uçlar
    {"id": "escapes", "case": "edge", "covers": ["escapes"], "oracle": "escapes",
     "input": JR(r'[{"s":"q\"x\\y\/z\b\f\n\r\t\u00e7\ud83d\ude00"}]', ["s"]),
     "expected": TB(["s"], [["q\"x\\y/z\b\f\n\r\t\u00e7\U0001F600"]])},
    {"id": "key-order", "case": "edge", "covers": ["key-order"], "oracle": "key-order",
     "input": JR('[{"c":"3","a":"1","b":"2"},{"b":"5","c":"6","a":"4"}]', ["a", "b", "c"]),
     "expected": TB(["a", "b", "c"], [["1", "2", "3"], ["4", "5", "6"]])},
    {"id": "names-exact", "case": "edge", "covers": ["names-exact"], "oracle": "names-exact",
     "input": JR('[{"a":"1","A":"2"," ":"3"}]', [" ", "A", "a"]),
     "expected": TB([" ", "A", "a"], [["3", "2", "1"]])},
    {"id": "names-escaped-key", "case": "edge", "covers": ["escapes", "names-exact"], "oracle": "names-exact",
     "input": JR(r'[{"\u0061d":"x","n\u0131":"y"}]', ["ad", "n\u0131"]),
     "expected": TB(["ad", "n\u0131"], [["x", "y"]])},
    gecersiz("name-case-mismatch", '[{"a":1}]', ["A"], ["names-exact"]),
    gecersiz("name-not-trimmed", '[{" a":1}]', ["a"], ["names-exact"]),
    {"id": "non-ascii", "case": "edge", "covers": ["non-ascii"], "oracle": "non-ascii",
     "input": JR('[{"şehir":"İstanbul","not":"日本語 ✓ \U0001F600"}]', ["şehir", "not"]),
     "expected": TB(["şehir", "not"], [["İstanbul", "日本語 ✓ \U0001F600"]])},
    {"id": "null-empty", "case": "edge", "covers": ["null-empty"], "oracle": "null-empty",
     "input": JR('[{"a":null,"b":""},{"a":"","b":null}]', ["a", "b"]),
     "expected": TB(["a", "b"], [["", ""], ["", ""]])},
    {"id": "number-spelling", "case": "edge", "covers": ["number-spelling"], "oracle": "number-spelling",
     "input": JR('[{"n":1.50},{"n":-0},{"n":1e3},{"n":1E+3},{"n":-1.5e-10},{"n":0},{"n":0.0},{"n":-0.0e0}]', ["n"]),
     "expected": TB(["n"], [["1.50"], ["-0"], ["1e3"], ["1E+3"], ["-1.5e-10"], ["0"], ["0.0"], ["-0.0e0"]])},
    {"id": "number-out-of-binary64", "case": "edge", "covers": ["number-spelling"], "oracle": "number-spelling",
     "input": JR('[{"n":99999999999999999999999},{"n":1e400},{"n":-1e-400},{"n":1.000000000000000000000001}]',
                 ["n"]),
     "expected": TB(["n"], [["99999999999999999999999"], ["1e400"], ["-1e-400"],
                            ["1.000000000000000000000001"]])},
    {"id": "whitespace", "case": "edge", "covers": ["whitespace"], "oracle": "whitespace",
     "input": JR('\r\n\t [ {"a" : 1 , "b":\t"x"} ,\n{"b":"y","a":2} ] \n', ["a", "b"]),
     "expected": TB(["a", "b"], [["1", "x"], ["2", "y"]])},
    gecersiz("leading-nbsp", "\u00a0[]", ["a"], ["whitespace"]),
    gecersiz("leading-bom", "\ufeff[]", ["a"], ["whitespace"]),
    # sözleşmedeki geçersizler
    gecersiz("not-array", '{"a":1}'),
    gecersiz("element-number", "[1]"),
    gecersiz("missing-key", '[{"a":1},{"b":2}]', ["a", "b"]),
    gecersiz("extra-key", '[{"a":1,"b":2}]', ["a"]),
    gecersiz("nested-array", '[{"x":[1]}]', ["x"]),
    gecersiz("trailing-comma", "[1,]"),
    gecersiz("nested-object", '[{"a":{}}]'),
    gecersiz("element-null", "[null]"),
    gecersiz("top-string", '"[]"'),
    gecersiz("duplicate-key", '[{"a":1,"a":2}]'),
    gecersiz("duplicate-key-escaped", r'[{"a":1,"\u0061":2}]'),
    gecersiz("nan", '[{"a":NaN}]'),
    gecersiz("infinity", '[{"a":-Infinity}]'),
    gecersiz("two-values", "[] []"),
    gecersiz("trailing-garbage", '[{"a":1}] x'),
    gecersiz("empty-text", ""),
    gecersiz("leading-zero", '[{"a":01}]'),
    gecersiz("raw-control-in-string", '[{"a":"x\ty"}]'),
    {"id": "columns-duplicate", "case": "invalid", "oracle": "sozlesme", "input": JR("[]", ["a", "a"])},
    {"id": "columns-empty-name", "case": "invalid", "oracle": "sozlesme", "input": JR("[]", [""])},
    {"id": "json-text-not-string", "case": "invalid", "oracle": "sozlesme",
     "input": {"json_text": [{"a": "1"}], "columns": ["a"]}},
    {"id": "missing-columns", "case": "invalid", "oracle": "sozlesme", "input": {"json_text": "[]"}},
    {"id": "extra-field", "case": "invalid", "oracle": "sozlesme",
     "input": {"json_text": "[]", "columns": ["a"], "strict": True}},
]
