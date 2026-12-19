"""KUDÜS: json-pretty-format 0.1.0 test tanımı.

Beklenenler beceri koşusundan önce, sözleşme ve RFC 8259 / RFC 8785 §3.2.2.2, §3.2.3 metninden elle yazıldı.
Karalamada `json` modülü kullanmayan ayrı, küçük bir ayrıştırıcı/yazıcıyla aritmetik denetlendi.
Geçersiz vektörlerin hepsi `sozlesme` oracle'ıdır. Kaçış dizileri `json_text` içinde metin olarak durur (ham
dizgiler), girdide eşsiz vekil kod noktası yoktur.
"""

AD = "json-pretty-format"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Validate a JSON text strictly per RFC 8259 (no duplicate keys, depth at most 100) and rewrite it with "
            "a chosen indent, keeping every number exactly as written, re-encoding strings with JCS escapes and "
            "optionally sorting keys in UTF-16 code unit order.")
GOVDE = (
    "JSON metnini denetler ve seçilen girintiyle yeniden yazar. Kaynak: RFC 8259 (JSON); dizgi kaçışları RFC 8785 "
    "(JCS) §3.2.2.2 kuralıyla.\n\n"
    "Girdi: `json_text` (metin), `indent` (0–8 tam sayı), `sort_keys` (mantıksal); hepsi zorunlu, başka alan yok.\n\n"
    "Ayrıştırma RFC 8259'a tam uyar: tek değer, çevresinde yalnız boşluk (U+0020, U+0009, U+000A, U+000D); `NaN`, "
    "`Infinity`, yorum, sondaki virgül, tek tırnak, yinelenen nesne anahtarı (kaçışlar çözüldükten sonra birebir "
    "aynı), eşi olmayan vekil `\\uD800` geçersizdir. İç içe derinlik en çok 100.\n\n"
    "Sayılar yazıldığı gibi korunur (`1.0`, `1E2`, `-0` değişmez). Dizgiler yeniden kodlanır: `\"` → `\\\"`, `\\` → "
    "`\\\\`, U+0008 `\\b`, U+0009 `\\t`, U+000A `\\n`, U+000C `\\f`, U+000D `\\r`, öteki U+0000–U+001F `\\u00xx` "
    "(küçük onaltılık); geri kalan karakterler (`/` ve ASCII dışı dahil) olduğu gibi.\n\n"
    "`sort_keys` doğruysa nesne anahtarları UTF-16 kod birimi sırasıyla (JCS sırası), yanlışsa metindeki sırayla. "
    "`indent` 0: hiç boşluk yok (`{\"a\":[1,2]}`). `indent` n > 0: boş olmayan dizi ve nesnede her öğe kendi "
    "satırında, derinlik × n boşlukla girintili; öğeler `,` ile ayrılır, satır sonu LF; anahtardan sonra `\": \"`; "
    "boş dizi `[]`, boş nesne `{}`. Çıktının sonunda satır sonu yoktur. Sonuç: `text`.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["json_text", "indent", "sort_keys"],
    "description": "Yeniden yazılacak JSON metni, girinti genişliği (0 sıkışık) ve anahtar sıralama seçimi.",
    "properties": {
        "json_text": {"type": "string"},
        "indent": {"type": "integer", "minimum": 0, "maximum": 8},
        "sort_keys": {"type": "boolean"},
    },
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["text"],
    "description": "Yeniden yazılmış JSON metni; sonda satır sonu yok.",
    "properties": {"text": {"type": "string"}},
}
BOLUMLER = ["array-root", "object-root", "scalar-root"]
SINIRLAR = ["depth-limit", "empty-containers", "indent-range"]
UCLAR = ["duplicate-keys", "jcs-utf16-order", "key-order-preserved", "nested-sort", "number-text",
         "outer-whitespace", "string-escapes", "unicode-passthrough"]
KAPSAM = {
    "object-root": "Kök nesne, sözleşme örneği: sıralı girintili ve sıkışık sırasız yazım; `\\u0041` A olur, `/` "
                   "kaçışsız.",
    "array-root": "Kök dizi; true, false, null, boş kaplar girinti 4 ile.",
    "scalar-root": "Kök dizgi, sayı ve null: girinti uygulanmaz, çevre boşluğu atılır.",
    "indent-range": "`indent` 0 (sıkışık, iç boşluklar atılır) ve 8; 9 ve -1 geçersiz.",
    "depth-limit": "100 iç içe dizi ya da nesne geçerli (girinti 0 ve 1); 101 geçersiz.",
    "empty-containers": "Boş dizi ve nesne girintide de `[]`, `{}`; boş kap içeren kaplar.",
    "number-text": "Sayı metni korunur: `1.0`, `1E2`, `-0`, `-0.0`, `0.10`, `1e-7`, `-1.5E+3`, `0e0`, 23 basamaklı "
                   "tam sayı, `1E400`.",
    "string-escapes": "Kısa kaçışlar `\\b \\f \\n \\r \\t \\\" \\\\`; öteki denetim karakterleri küçük "
                      "onaltılık `\\u00xx`; U+007F ve `/` olduğu gibi; anahtarlarda da.",
    "unicode-passthrough": "ASCII dışı karakter, vekil çifti kaçışı, U+2028, U+2029, U+00A0 olduğu gibi yazılır.",
    "jcs-utf16-order": "UTF-16 kod birimi sırası: U+1F600 (D83D) U+E000'dan önce; büyük harf küçükten, `10` `9`'dan "
                       "önce, boş anahtar ilk, önek önce.",
    "nested-sort": "`sort_keys` iç içe bütün nesnelere, dizi içindeki nesneler dahil, uygulanır.",
    "key-order-preserved": "`sort_keys` yanlışken anahtarlar metindeki sırada kalır.",
    "duplicate-keys": "Yalnız kaçış çözüldükten sonra birebir aynı anahtar yinelenmedir: büyük/küçük harf, NFC/NFD "
                      "ayrı; ayrı nesnelerde aynı anahtar serbest; kaçışla ya da iç nesnede yineleme geçersiz.",
    "outer-whitespace": "Değerin çevresinde ve belirteçler arasında yalnız SP, HT, LF, CR; U+00A0, U+FEFF, FF, VT "
                        "geçersiz.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "trailing-comma"
OGRETI = ("Metin RFC 8259'a göre katı ayrıştırılır; sayıların kendi metni saklanır, dizgiler çözülüp JCS kuralıyla "
          "yeniden kaçışlanır. Yazımda girinti 0 hiç boşluk koymaz; n > 0 her öğeyi derinlik × n boşlukla kendi "
          "satırına yazar ve anahtardan sonra `\": \"` koyar. Sıralama UTF-16 kod birimine göredir, kod noktasına "
          "göre değil.")
KAYNAK = ("Özgün kural (sözleşme): RFC 8259 dilbilgisi, RFC 8785 §3.2.2.2 dizgi kaçışı ve §3.2.3 anahtar sırası. "
          "Beklenen değerler beceri koşusundan önce elle yazıldı; UTF-16 sırası kod birimleri elle yazılarak "
          "(U+1F600 = D83D DE00) bulundu. Aritmetik denetim için `json` modülünü kullanmayan ayrı, küçük bir "
          "ayrıştırıcı ve yazıcıyla karşılaştırıldı (beceri kodu değil). Derinlik: kök kap 1 sayılır, 100 iç içe kap "
          "geçerli, 101 geçersiz (sözleşmedeki `en çok 100` okunuşu).")


def _derin(n):
    return "\n".join([" " * k + "[" for k in range(n - 1)] + [" " * (n - 1) + "[]"]
                     + [" " * k + "]" for k in range(n - 2, -1, -1)])


DIZI_100 = "[" * 100 + "]" * 100
NESNE_100 = '{"a":' * 99 + "{}" + "}" * 99

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle yazıldı. Gösterimde çıktı metni JSON dizgisi olarak verilir (`\n` LF). Girinti n > 0'da derinlik d'deki öğe
d × n boşlukla başlar; kapanış ayracı kabının derinliğinde.

## object-root
Sözleşme örneği: ` {"b": [1.0, {}], "a": "x\u0041/"} `, indent 2, sort → anahtarlar a, b; `\u0041` A →
`{\n  "a": "xA/",\n  "b": [\n    1.0,\n    {}\n  ]\n}`. Aynı girdi indent 0, sırasız → `{"b":[1.0,{}],"a":"xA/"}`.

## array-root
`[1, "two", true, false, null, [ ], { }]`, indent 4 →
`[\n    1,\n    "two",\n    true,\n    false,\n    null,\n    [],\n    {}\n]`.

## scalar-root
` "hi" `, indent 2 → `"hi"`. `  42` + LF, indent 2, sort → `42`. `null`, indent 0 → `null`.

## indent-range
`[ 1 , [ 2 ] , { "k" : "v" } ]`, indent 0 → `[1,[2],{"k":"v"}]`.
`{"a":[1]}`, indent 8 → `{\n        "a": [\n                1\n        ]\n}` (8 ve 16 boşluk).

## depth-limit
100 `[` ve 100 `]` (en içteki boş dizi 100. kap), indent 0 → aynı metin. Aynısı indent 1: k = 0…98 için k boşluk + `[`,
sonra 99 boşluk + `[]`, sonra k = 98…0 için k boşluk + `]` (199 satır).
`{"a":` × 99 + `{}` + `}` × 99 (100 nesne), indent 0, sort → aynı metin.

## empty-containers
`{}` indent 2 → `{}`. `[]` indent 3 → `[]`. `[[],{},[[]]]` indent 2 → `[\n  [],\n  {},\n  [\n    []\n  ]\n]`.

## number-text
`[1.0, 1E2, -0, 1e-7, 0.10, 12345678901234567890123, -1.5E+3, 0e0, 1E400, -0.0]`, indent 0 →
`[1.0,1E2,-0,1e-7,0.10,12345678901234567890123,-1.5E+3,0e0,1E400,-0.0]`. `-0` kök, indent 2 → `-0`.

## string-escapes
`"\u0000\u001F\u007f\b\f\n\r\t\/\"\\\u0022\u005C\u0008\u000B\u002F"` indent 0 → çözülmüş: NUL, U+001F, U+007F, BS, FF,
LF, CR, HT, `/`, `"`, `\`, `"`, `\`, BS, VT, `/` → `"\u0000\u001f` + U+007F (ham) + `\b\f\n\r\t/\"\\\"\\\b\u000b/"`.
`{"\u0041\t":"\u00e9"}` indent 0 → `{"A\t":"é"}`.

## unicode-passthrough
`["ş😀\u00e9\ud83d\ude00\u2028\u00A0", "` + ham U+2029 + `"]`, indent 0 → `["ş😀é😀` + U+2028 U+00A0 + `","` + U+2029
+ `"]` (hepsi ham karakter).

## jcs-utf16-order
`{"\uE000":1,"😀":2,"é":3,"b":4,"ab":5,"B":6,"a":7,"9":8,"10":9,"":10}`, indent 0, sort. Kod birimleri: "" (boş),
"10" (0031 0030), "9" (0039), "B" (0042), "a" (0061), "ab" (0061 0062), "b" (0062), "é" (00E9), "😀" (D83D DE00),
U+E000 (E000) → `{"":10,"10":9,"9":8,"B":6,"a":7,"ab":5,"b":4,"é":3,"😀":2,"` + U+E000 + `":1}`.
Kod noktası sırasıyla U+E000 U+1F600'den önce gelirdi.

## nested-sort
`{"z":{"y":1,"x":[{"b":2,"a":1}]},"a":0}`, indent 1, sort →
`{\n "a": 0,\n "z": {\n  "x": [\n   {\n    "a": 1,\n    "b": 2\n   }\n  ],\n  "y": 1\n }\n}`.

## key-order-preserved
`{"z":1,"a":2,"m":{"y":3,"b":4}}`, indent 0, sırasız → aynı metin.

## duplicate-keys
`{"a":1,"A":2,"é":3,"e\u0301":4,"x":{"a":5},"y":[{"a":6},{"a":7}]}`, indent 0, sort: hiçbiri yineleme değil
(`é` U+00E9, `e\u0301` iki kod noktası). Sıra: A (0041), a (0061), e+U+0301 (0065 0301), x, y, é (00E9) →
`{"A":2,"a":1,"e` + U+0301 + `":4,"x":{"a":5},"y":[{"a":6},{"a":7}],"é":3}`.

## outer-whitespace
` \t\r\n[ 1 ,\n\t2 ]\r\n ` (SP HT CR LF … CR LF SP), indent 0 → `[1,2]`.
'''


def basari(kimlik, case, covers, oracle, metin, indent, sort, sonuc):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle,
            "input": {"json_text": metin, "indent": indent, "sort_keys": sort}, "expected": {"text": sonuc}}


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


def G(metin="[1]", indent=0, sort=False):
    return {"json_text": metin, "indent": indent, "sort_keys": sort}


ORNEK = ' {"b": [1.0, {}], "a": "x\\u0041/"} '

VEKTORLER = [
    basari("ornek", "typical", ["nested-sort", "object-root", "string-escapes"], "object-root", ORNEK, 2, True,
           '{\n  "a": "xA/",\n  "b": [\n    1.0,\n    {}\n  ]\n}'),
    basari("ornek-compact", "typical", ["indent-range", "key-order-preserved", "object-root"], "object-root", ORNEK,
           0, False, '{"b":[1.0,{}],"a":"xA/"}'),
    basari("array-root", "typical", ["array-root", "empty-containers"], "array-root",
           '[1, "two", true, false, null, [ ], { }]', 4, False,
           '[\n    1,\n    "two",\n    true,\n    false,\n    null,\n    [],\n    {}\n]'),
    basari("scalar-string", "typical", ["scalar-root"], "scalar-root", ' "hi" ', 2, False, '"hi"'),
    basari("scalar-number", "typical", ["outer-whitespace", "scalar-root"], "scalar-root", "  42\n", 2, True, "42"),
    basari("scalar-null", "typical", ["scalar-root"], "scalar-root", "null", 0, False, "null"),
    # sınırlar
    basari("indent-0-spaces", "boundary", ["indent-range"], "indent-range", '[ 1 , [ 2 ] , { "k" : "v" } ]', 0, False,
           '[1,[2],{"k":"v"}]'),
    basari("indent-8", "boundary", ["indent-range"], "indent-range", '{"a":[1]}', 8, False,
           '{\n        "a": [\n                1\n        ]\n}'),
    basari("depth-100-compact", "boundary", ["depth-limit"], "depth-limit", DIZI_100, 0, False, DIZI_100),
    basari("depth-100-indent-1", "boundary", ["depth-limit", "empty-containers"], "depth-limit", DIZI_100, 1, False,
           _derin(100)),
    basari("depth-100-objects", "boundary", ["depth-limit", "empty-containers"], "depth-limit", NESNE_100, 0, True,
           NESNE_100),
    basari("empty-object", "boundary", ["empty-containers", "object-root"], "empty-containers", "{}", 2, False, "{}"),
    basari("empty-array", "boundary", ["array-root", "empty-containers"], "empty-containers", "[]", 3, True, "[]"),
    basari("empty-nested", "boundary", ["empty-containers"], "empty-containers", "[[],{},[[]]]", 2, False,
           "[\n  [],\n  {},\n  [\n    []\n  ]\n]"),
    # uçlar
    basari("number-text", "edge", ["number-text"], "number-text",
           "[1.0, 1E2, -0, 1e-7, 0.10, 12345678901234567890123, -1.5E+3, 0e0, 1E400, -0.0]", 0, False,
           "[1.0,1E2,-0,1e-7,0.10,12345678901234567890123,-1.5E+3,0e0,1E400,-0.0]"),
    basari("number-negative-zero-root", "edge", ["number-text", "scalar-root"], "number-text", "-0", 2, False, "-0"),
    basari("string-escapes", "edge", ["string-escapes"], "string-escapes",
           r'"\u0000\u001F\u007f\b\f\n\r\t\/\"\\\u0022\u005C\u0008\u000B\u002F"', 0, False,
           r'"\u0000\u001f' + "\x7f" + r'\b\f\n\r\t/\"\\\"\\\b\u000b/"'),
    basari("key-escapes", "edge", ["string-escapes"], "string-escapes", r'{"\u0041\t":"\u00e9"}', 0, False,
           '{"A\\t":"\u00e9"}'),
    basari("unicode-passthrough", "edge", ["unicode-passthrough"], "unicode-passthrough",
           '["ş\U0001F600' + r'\u00e9\ud83d\ude00\u2028\u00A0' + '", "\u2029"]', 0, False,
           '["ş\U0001F600\u00e9\U0001F600\u2028\u00a0","\u2029"]'),
    basari("jcs-utf16-order", "edge", ["jcs-utf16-order"], "jcs-utf16-order",
           r'{"\uE000":1,' + '"\U0001F600":2,"é":3,"b":4,"ab":5,"B":6,"a":7,"9":8,"10":9,"":10}', 0, True,
           '{"":10,"10":9,"9":8,"B":6,"a":7,"ab":5,"b":4,"é":3,"\U0001F600":2,"\ue000":1}'),
    basari("nested-sort", "edge", ["nested-sort"], "nested-sort", '{"z":{"y":1,"x":[{"b":2,"a":1}]},"a":0}', 1, True,
           '{\n "a": 0,\n "z": {\n  "x": [\n   {\n    "a": 1,\n    "b": 2\n   }\n  ],\n  "y": 1\n }\n}'),
    basari("key-order-preserved", "edge", ["key-order-preserved"], "key-order-preserved",
           '{"z":1,"a":2,"m":{"y":3,"b":4}}', 0, False, '{"z":1,"a":2,"m":{"y":3,"b":4}}'),
    basari("near-duplicate-keys", "edge", ["duplicate-keys", "jcs-utf16-order"], "duplicate-keys",
           r'{"a":1,"A":2,"é":3,"e\u0301":4,"x":{"a":5},"y":[{"a":6},{"a":7}]}', 0, True,
           '{"A":2,"a":1,"e\u0301":4,"x":{"a":5},"y":[{"a":6},{"a":7}],"é":3}'),
    basari("outer-whitespace", "edge", ["outer-whitespace"], "outer-whitespace", " \t\r\n[ 1 ,\n\t2 ]\r\n ", 0, False,
           "[1,2]"),
    # sözleşmedeki geçersizler
    gecersiz("trailing-comma", G('{"a":1,}')),
    gecersiz("duplicate-key", G('{"a":1,"a":2}'), ["duplicate-keys"]),
    gecersiz("nan", G("NaN")),
    gecersiz("indent-9", G(indent=9), ["indent-range"]),
    # RFC 8259 dışı metinler
    gecersiz("infinity", G("Infinity")),
    gecersiz("negative-infinity", G("-Infinity")),
    gecersiz("array-trailing-comma", G("[1,]")),
    gecersiz("leading-zero", G("[01]"), ["number-text"]),
    gecersiz("fraction-no-digits", G("[1.]"), ["number-text"]),
    gecersiz("fraction-no-int", G("[.5]"), ["number-text"]),
    gecersiz("plus-sign", G("[+1]"), ["number-text"]),
    gecersiz("exponent-no-digits", G("[1e]"), ["number-text"]),
    gecersiz("minus-alone", G("[-]"), ["number-text"]),
    gecersiz("hex-number", G("[0x10]"), ["number-text"]),
    gecersiz("single-quotes", G("{'a':1}")),
    gecersiz("unquoted-key", G("{a:1}")),
    gecersiz("block-comment", G("/*c*/1")),
    gecersiz("line-comment", G("1 // c")),
    gecersiz("empty-text", G("")),
    gecersiz("whitespace-only", G(" ")),
    gecersiz("two-values", G("1 2")),
    gecersiz("trailing-garbage", G("[1] x")),
    gecersiz("raw-tab-in-string", G('"a\tb"'), ["string-escapes"]),
    gecersiz("raw-lf-in-string", G('"a\nb"'), ["string-escapes"]),
    gecersiz("bad-escape", G(r'"\x41"'), ["string-escapes"]),
    gecersiz("short-unicode-escape", G(r'"\u12"'), ["string-escapes"]),
    gecersiz("capital-true", G("True")),
    gecersiz("truncated-literal", G("nul")),
    gecersiz("unclosed-array", G("[")),
    gecersiz("missing-colon", G('{"a" 1}')),
    gecersiz("missing-comma", G("[1 2]")),
    gecersiz("duplicate-after-escape", G(r'{"a":1,"\u0061":2}'), ["duplicate-keys"]),
    gecersiz("duplicate-nested", G('{"x":{"k":1,"k":2}}'), ["duplicate-keys"]),
    gecersiz("duplicate-surrogate-pair", G('{"\U0001F600":1,' + r'"\ud83d\ude00":2}'), ["duplicate-keys"]),
    gecersiz("lone-high-surrogate", G(r'"\uD800"'), ["unicode-passthrough"]),
    gecersiz("lone-low-surrogate", G(r'"\uDC00"'), ["unicode-passthrough"]),
    gecersiz("reversed-surrogates", G(r'"\uDE00\uD83D"'), ["unicode-passthrough"]),
    gecersiz("high-surrogate-then-char", G(r'"\uD83Dx"'), ["unicode-passthrough"]),
    gecersiz("nbsp-around", G("\u00a0[1]"), ["outer-whitespace"]),
    gecersiz("bom-in-text", G("\ufeff[1]"), ["outer-whitespace"]),
    gecersiz("form-feed-around", G("\x0c[1]"), ["outer-whitespace"]),
    gecersiz("vertical-tab-around", G("\x0b1"), ["outer-whitespace"]),
    gecersiz("depth-101-arrays", G("[" * 101 + "]" * 101), ["depth-limit"]),
    gecersiz("depth-101-objects", G('{"a":' * 100 + "{}" + "}" * 100), ["depth-limit"]),
    # şema
    gecersiz("indent-negative", G(indent=-1), ["indent-range"]),
    gecersiz("indent-fraction", G(indent=2.5)),
    gecersiz("indent-string", G(indent="2")),
    gecersiz("indent-bool", G(indent=True)),
    gecersiz("sort-keys-string", G(sort="true")),
    gecersiz("sort-keys-number", G(sort=1)),
    gecersiz("sort-keys-null", G(sort=None)),
    gecersiz("json-text-number", G(5)),
    gecersiz("json-text-null", G(None)),
    gecersiz("missing-json-text", {"indent": 0, "sort_keys": False}),
    gecersiz("missing-indent", {"json_text": "[1]", "sort_keys": False}),
    gecersiz("missing-sort-keys", {"json_text": "[1]", "indent": 0}),
    gecersiz("extra-field", {**G(), "ensure_ascii": True}),
]
