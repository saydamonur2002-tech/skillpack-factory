from fabrika.sema import TABLO

AD = "data-to-text"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Turn each row of the shared table into text with a {{column}} template (U+0020 padding trimmed, "
            "left-to-right, no re-scan of inserted cells) and join the row texts with a separator.")
GOVDE = (
    "Ortak tablonun her satırını bir şablonla metne çevirir ve satır metinlerini birleştirir (şablonlu veri-metin "
    "üretimi, Reiter ve Dale 2000); metni dil modeliyle yazmaz.\n\n"
    "Girdi: `table` (ortak tablo, en çok 1000 satır), `template` (1–5000 karakter), `separator` (0–100 karakter); "
    "hepsi zorunlu, başka alan yok.\n\n"
    "Yer tutucu: `{{`, sonra `}` içermeyen bir dizi, sonra `}}`; iç dizinin baştaki ve sondaki U+0020'leri atılınca "
    "kalan metin bir sütun adıdır (harf duyarlı, birebir). Tabloda olmayan ad ya da boş ad INVALID_INPUT verir. "
    "Tarama soldan sağa ve örtüşmesizdir; `}}` bulunmayan `{{` aynen kalır; eklenen hücre yeniden taranmaz.\n\n"
    "Her satır için şablondaki her yer tutucu o satırın hücresiyle değiştirilir; satır metinleri `separator` ile "
    "birleştirilir. Satırsız tablo boş metin verir. Çıktı: `text` (metin).\n\n"
    "Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Yerel ayar, saat, ortam ve "
    "rastgelelik kullanılmaz.")
TABLO_1000 = {**TABLO, "properties": {**TABLO["properties"],
                                      "rows": {**TABLO["properties"]["rows"], "maxItems": 1000}}}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["table", "template", "separator"],
    "description": "Ortak tablo (en çok 1000 satır), {{sütun}} yer tutuculu şablon ve satır ayırıcı.",
    "properties": {
        "table": TABLO_1000,
        "template": {"type": "string", "minLength": 1, "maxLength": 5000},
        "separator": {"type": "string", "maxLength": 100},
    },
}
SONUC_SEMASI = {"type": "object", "additionalProperties": False, "required": ["text"],
                "properties": {"text": {"type": "string", "description": "Satır metinleri ayırıcıyla birleşik."}}}
BOLUMLER = ["multi-row", "single-row", "static-template"]
SINIRLAR = ["empty-separator", "no-rows", "row-count", "separator-length", "template-length"]
UCLAR = ["adjacent-placeholders", "cell-verbatim", "inner-brace", "name-exact", "no-rescan", "space-padding",
         "unclosed-braces"]
KAPSAM = {
    "multi-row": "Birden çok satır, yer tutucu her satırın hücresiyle dolar, ayırıcı satırlar arasında (sözleşme "
                 "örneği dahil); aynı yer tutucu iki kez.",
    "single-row": "Tek satır: ayırıcı görünmez.",
    "static-template": "Yer tutucusuz şablon her satır için aynen yinelenir.",
    "no-rows": "Satırsız tablo boş metin verir.",
    "empty-separator": "Boş ayırıcı: satır metinleri bitişik.",
    "separator-length": "100 karakterlik ayırıcı geçerli, 101 INVALID_INPUT.",
    "template-length": "1 ve 5000 karakterlik şablon geçerli; boş ve 5001 karakter INVALID_INPUT.",
    "row-count": "1000 satır geçerli, 1001 satır INVALID_INPUT.",
    "space-padding": "İç dizinin baştaki ve sondaki U+0020'leri atılır, içteki boşluk korunur; ` x` sütunu `{{ x}}` "
                     "ile değil `x` sütunu ile eşleşir; sekme ya da U+00A0 atılmaz; atınca boş kalan ad (`{{}}`, "
                     "`{{ }}`, `{{  }}`) INVALID_INPUT.",
    "unclosed-braces": "Yer tutucu oluşturmayan `{{a`, `{{a} }}`, `{a}`, `}}` ve sondaki `{{` aynen kalır.",
    "no-rescan": "Hücredeki `{{b}}` ve ayırıcıdaki `{{a}}` taranmaz, aynen yazılır.",
    "inner-brace": "İç dizi `{` içerebilir: `{{{a}}}` adı `{a`, `{{ {{a}}` adı `{{a`; o sütun yoksa INVALID_INPUT.",
    "name-exact": "Ad harf duyarlı ve birebir: `a` ile `A` ayrı sütun; `Şehir` ile `şehir` eşleşmez; tabloda "
                  "olmayan ad (`{{nem}}`) INVALID_INPUT.",
    "adjacent-placeholders": "Bitişik yer tutucular (`{{a}}{{A}}`) ayrı ayrı dolar.",
    "cell-verbatim": "Hücreler kaçırılmadan aynen: satır sonu, boş hücre, emoji, `&`, `<b>`; ayırıcı CRLF.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "unknown-placeholder"
OGRETI = ("Şablon soldan sağa taranır: `{{` ile başlayıp ilk `}` karakterinde `}}` ile kapanan parça yer "
          "tutucudur; içindeki ad (baştaki ve sondaki U+0020 atılarak) bir sütun olmalıdır. Kapanmayan `{{` aynen "
          "kalır. Her satır ayrı doldurulur; eklenen hücre yeniden taranmaz; satırlar ayırıcıyla birleşir.")
KAYNAK = ("Kaynak: şablonlu veri-metin üretimi (E. Reiter ve R. Dale, Building Natural Language Generation Systems, "
          "Cambridge University Press 2000, şablon yöntemi); özgün uygulama. Beklenen metinler beceri koşusundan önce "
          "elle, şablon karakter karakter taranarak yazıldı; karalamada sözleşme metninden ayrı yazılmış küçük bir "
          "doldurucuyla karşı sınandı (beceri kodu değil). Ortak `fabrika/tablo.py` gömülü.")

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle yazıldı. Şablon soldan taranır; her `{{` konumunda ilk `}` aranır, hemen ardından `}` geliyorsa
`{{…}}` yer tutucudur, gelmiyorsa o `{{` aynen kalır. Aşağıda `\n` LF, `\r` CR.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor; vektöre konmadı):
- Satırsız tabloda şablondaki bilinmeyen ya da boş adın INVALID_INPUT olup olmadığı yazılı değil ("Satırsız tablo
  boş metin verir" ile "Tabloda olmayan ad geçersizdir" birlikte); satırsız vektörde yalnız geçerli adlar kullanıldı.
- İç dizide U+0020 dışında boşluk (sekme, U+00A0) atılmaz; sözleşme yalnız U+0020 der. Bu, ad tabloda yoksa
  INVALID_INPUT olarak sınandı.

## multi-row
Sözleşme örneği: `{{ şehir }}` → ad `şehir`, `{{sıcaklık}}` → `sıcaklık`. Satır 1 `Ankara: 4 °C`, satır 2
`İzmir: 15 °C`; ayırıcı LF → `Ankara: 4 °C\nİzmir: 15 °C`.
[a], satırlar x, y; şablon `{{a}}-{{a}}`, ayırıcı `;` → `x-x;y-y`.

## single-row
[ad, yaş], [Ali, 30]; `{{ad}} ({{yaş}})`, ayırıcı ` | ` → `Ali (30)`.

## static-template
[x], üç satır; şablon `—`, ayırıcı `,` → `—,—,—`.

## no-rows
[a, b], satır yok; `{{a}} {{b}}`, ayırıcı LF → ``.

## empty-separator
[k], a, b, c; `{{k}}`, ayırıcı `` → `abc`.

## separator-length
[k], 1, 2; `{{k}}`, ayırıcı 100 × `-` → `1` + 100 × `-` + `2`.

## template-length
[k], iki satır Z, Z; şablon `x` (1 karakter), ayırıcı `` → `xx`.
[k], Z; şablon `{{k}}` + 4995 × `.` (5000 karakter) → `Z` + 4995 × `.`.

## row-count
[n], 1000 satır `0` … `999`; `{{n}}`, ayırıcı `,` → `0,1,2,…,999`.

## space-padding
[ad soyad, x], [Ada Lovelace, 1]; `[{{ ad soyad }}][{{x   }}][{{   x}}][{{x}}]` → adlar `ad soyad`, `x`, `x`, `x`
→ `[Ada Lovelace][1][1][1]`.
[` x`, x], [L, R]; `{{ x}}` → ad `x` → `R`.

## unclosed-braces
[a], [v]; şablon `{{a}} {{a {{a} }} {a} }} {{`. Konum 0: `{{a}}` → v. Konum 6: `{{`, ilk `}` sonrası boşluk →
yer tutucu değil; konum 10 `{{a}` aynı; `{a}`, `}}` ve sondaki `{{` yer tutucu değil → `v {{a {{a} }} {a} }} {{`.

## no-rescan
[a, b], satırlar [`{{b}}`, B], [x, y]; şablon `<{{a}}>`, ayırıcı `{{a}}` → `<{{b}}>{{a}}<x>`.

## inner-brace
[a, `{a`], [A, B]; şablon `{{{a}}}|{{a}}}` → konum 0: iç dizi `{a` → B, sonra `}`; `|`; `{{a}}` → A, sonra `}`
→ `B}|A}`.
[a, `{{a`], [A, B]; şablon `x{{ {{a}}y` → konum 1: iç dizi ` {{a` → ad `{{a` → B → `xBy`.

## name-exact
[a, A], [low, UP]; `{{a}}{{A}}` → `lowUP`.

## adjacent-placeholders
Aynı vektör: iki yer tutucu arada karakter olmadan ayrı ayrı dolar.

## cell-verbatim
[a], satırlar `satır1\nsatır2`, ``, `😀 & <b>`; şablon `«{{a}}»`, ayırıcı `\r\n` →
`«satır1\nsatır2»\r\n«»\r\n«😀 & <b>»`.
'''

T = lambda sutunlar, satirlar: {"columns": sutunlar, "rows": satirlar}  # noqa: E731
D = lambda tablo, sablon, ayirici: {"table": tablo, "template": sablon, "separator": ayirici}  # noqa: E731
X = lambda metin: {"text": metin}  # noqa: E731
TEK = T(["a"], [["1"]])


def basari(kimlik, case, covers, oracle, girdi, metin):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle, "input": girdi, "expected": X(metin)}


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


ORNEK_TABLO = T(["şehir", "sıcaklık"], [["Ankara", "4"], ["İzmir", "15"]])

VEKTORLER = [
    basari("ornek", "typical", ["multi-row", "space-padding"], "multi-row",
           D(ORNEK_TABLO, "{{ şehir }}: {{sıcaklık}} °C", "\n"), "Ankara: 4 °C\nİzmir: 15 °C"),
    basari("repeated-placeholder", "typical", ["multi-row"], "multi-row",
           D(T(["a"], [["x"], ["y"]]), "{{a}}-{{a}}", ";"), "x-x;y-y"),
    basari("single-row", "typical", ["single-row"], "single-row",
           D(T(["ad", "yaş"], [["Ali", "30"]]), "{{ad}} ({{yaş}})", " | "), "Ali (30)"),
    basari("static-template", "typical", ["static-template"], "static-template",
           D(T(["x"], [["1"], ["2"], ["3"]]), "—", ","), "—,—,—"),
    # sınırlar
    basari("no-rows", "boundary", ["no-rows"], "no-rows", D(T(["a", "b"], []), "{{a}} {{b}}", "\n"), ""),
    basari("empty-separator", "boundary", ["empty-separator"], "empty-separator",
           D(T(["k"], [["a"], ["b"], ["c"]]), "{{k}}", ""), "abc"),
    basari("separator-100", "boundary", ["separator-length"], "separator-length",
           D(T(["k"], [["1"], ["2"]]), "{{k}}", "-" * 100), "1" + "-" * 100 + "2"),
    gecersiz("separator-101", D(T(["k"], [["1"], ["2"]]), "{{k}}", "-" * 101), ["separator-length"]),
    basari("template-1", "boundary", ["empty-separator", "static-template", "template-length"], "template-length",
           D(T(["k"], [["Z"], ["Z"]]), "x", ""), "xx"),
    basari("template-5000", "boundary", ["template-length"], "template-length",
           D(T(["k"], [["Z"]]), "{{k}}" + "." * 4995, "\n"), "Z" + "." * 4995),
    gecersiz("template-empty", D(TEK, "", ""), ["template-length"]),
    gecersiz("template-5001", D(TEK, "{{a}}" + "." * 4996, ""), ["template-length"]),
    basari("rows-1000", "boundary", ["row-count"], "row-count",
           D(T(["n"], [[str(i)] for i in range(1000)]), "{{n}}", ","), ",".join(str(i) for i in range(1000))),
    gecersiz("rows-1001", D(T(["n"], [["x"]] * 1001), "{{n}}", ""), ["row-count"]),
    # uçlar
    basari("space-padding", "edge", ["space-padding"], "space-padding",
           D(T(["ad soyad", "x"], [["Ada Lovelace", "1"]]), "[{{ ad soyad }}][{{x   }}][{{   x}}][{{x}}]", ""),
           "[Ada Lovelace][1][1][1]"),
    basari("leading-space-column", "edge", ["space-padding"], "space-padding",
           D(T([" x", "x"], [["L", "R"]]), "{{ x}}", ""), "R"),
    gecersiz("padding-tab", D(T(["x"], [["1"]]), "{{\tx}}", ""), ["space-padding"]),
    gecersiz("padding-nbsp", D(T(["x"], [["1"]]), "{{\u00a0x}}", ""), ["space-padding"]),
    gecersiz("inner-space-kept", D(T(["ad soyad"], [["1"]]), "{{ad  soyad}}", ""), ["space-padding"]),
    basari("unclosed-braces", "edge", ["unclosed-braces"], "unclosed-braces",
           D(T(["a"], [["v"]]), "{{a}} {{a {{a} }} {a} }} {{", ""), "v {{a {{a} }} {a} }} {{"),
    basari("no-rescan", "edge", ["no-rescan"], "no-rescan",
           D(T(["a", "b"], [["{{b}}", "B"], ["x", "y"]]), "<{{a}}>", "{{a}}"), "<{{b}}>{{a}}<x>"),
    basari("inner-brace", "edge", ["inner-brace"], "inner-brace",
           D(T(["a", "{a"], [["A", "B"]]), "{{{a}}}|{{a}}}", ""), "B}|A}"),
    basari("inner-double-brace", "edge", ["inner-brace"], "inner-brace",
           D(T(["a", "{{a"], [["A", "B"]]), "x{{ {{a}}y", ""), "xBy"),
    gecersiz("inner-brace-unknown", D(TEK, "{{{a}}}", ""), ["inner-brace"]),
    gecersiz("inner-double-brace-unknown", D(TEK, "{{ {{a}}", ""), ["inner-brace"]),
    basari("case-exact", "edge", ["adjacent-placeholders", "name-exact"], "name-exact",
           D(T(["a", "A"], [["low", "UP"]]), "{{a}}{{A}}", ""), "lowUP"),
    gecersiz("case-mismatch", D(T(["şehir"], [["Ankara"]]), "{{Şehir}}", ""), ["name-exact"]),
    basari("cell-verbatim", "edge", ["cell-verbatim"], "cell-verbatim",
           D(T(["a"], [["satır1\nsatır2"], [""], ["\U0001F600 & <b>"]]), "«{{a}}»", "\r\n"),
           "«satır1\nsatır2»\r\n«»\r\n«\U0001F600 & <b>»"),
    # sözleşmedeki geçersizler
    gecersiz("unknown-placeholder", D(ORNEK_TABLO, "{{nem}}", "\n"), ["name-exact"]),
    gecersiz("empty-name-spaces", D(ORNEK_TABLO, "{{  }}", "\n"), ["space-padding"]),
    gecersiz("row-short", D(T(["a", "b"], [["1", "2"], ["3"]]), "{{a}}", ""), []),
    # yer tutucu adları
    gecersiz("empty-name", D(TEK, "{{}}", ""), ["space-padding"]),
    gecersiz("empty-name-one-space", D(TEK, "x{{ }}", ""), ["space-padding"]),
    gecersiz("unknown-after-valid", D(TEK, "{{a}} {{b}}", ""), ["name-exact"]),
    # tablo ve şema
    gecersiz("row-long", D(T(["a"], [["1", "2"]]), "{{a}}", "")),
    gecersiz("cell-number", D(T(["a"], [[1]]), "{{a}}", "")),
    gecersiz("cell-null", D(T(["a"], [[None]]), "{{a}}", "")),
    gecersiz("duplicate-columns", D(T(["a", "a"], [["1", "2"]]), "{{a}}", "")),
    gecersiz("empty-column-name", D(T([""], [["1"]]), "x", "")),
    gecersiz("no-columns", D(T([], []), "x", "")),
    gecersiz("rows-not-array", D({"columns": ["a"], "rows": "x"}, "x", "")),
    gecersiz("table-extra-field", D({"columns": ["a"], "rows": [], "name": "t"}, "x", "")),
    gecersiz("table-missing-rows", D({"columns": ["a"]}, "x", "")),
    gecersiz("template-number", D(TEK, 5, "")),
    gecersiz("separator-null", D(TEK, "x", None)),
    gecersiz("missing-separator", {"table": TEK, "template": "x"}),
    gecersiz("missing-template", {"table": TEK, "separator": ""}),
    gecersiz("missing-table", {"template": "x", "separator": ""}),
    gecersiz("extra-field", {**D(TEK, "x", ""), "lang": "tr"}),
]
