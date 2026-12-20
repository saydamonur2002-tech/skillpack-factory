AD = "template-fill"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Fill {{name}} placeholders (ASCII names, optional U+0020 padding) in a template with given text values, "
            "scanning left to right without re-scanning inserted values; missing names error, become empty or stay.")
AD_DESENI = "^[A-Za-z_][A-Za-z0-9_]*$"
GOVDE = (
    "`{{ad}}` yer tutuculu şablonu verilen değerlerle doldurur (Mustache benzeri yalın değişken sözdizimi; bölüm, "
    "döngü, kaçırma yok).\n\n"
    "Girdi: `template` (metin), `values` (nesne; boş olabilir; her anahtar ad kuralına uyar, her değer metindir), "
    "`missing` (`error`, `empty` ya da `keep`); üçü de zorunlu, başka alan yok.\n\n"
    "Ad kuralı: `[A-Za-z_][A-Za-z0-9_]*` (ASCII, harf duyarlı). Yer tutucu: `{{`, sıfır ya da daha çok U+0020, ad, "
    "sıfır ya da daha çok U+0020, `}}`; başka boşluk karakteri izinli değildir.\n\n"
    "Tarama soldan sağa yapılır: her konumda bir yer tutucu başlıyorsa o yer tutucu işlenir ve tarama ondan sonra "
    "sürer; başlamıyorsa o karakter aynen yazılır (Python `re.sub(r\"\\{\\{ *([A-Za-z_][A-Za-z0-9_]*) *\\}\\}\", ...)`). "
    "Yer tutucu oluşturmayan `{{` ve `}}` aynen kalır. Eklenen değer yeniden taranmaz.\n\n"
    "Değeri olmayan ad: `error` → INVALID_INPUT; `empty` → boş metin; `keep` → yer tutucu özgün haliyle (boşluklar "
    "dahil) kalır. Sonuçtaki `missing` listesi değeri olmayan adlardır, yinelenmesiz, Unicode kod noktası sırasıyla. "
    "Kullanılmayan değerler sorun değildir.\n\n"
    "Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Yerel ayar, saat ve ortam "
    "kullanılmaz.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["template", "values", "missing"],
    "description": "Şablon, ad → metin değerleri (boş olabilir) ve eksik ad davranışı (error, empty, keep).",
    "properties": {
        "template": {"type": "string"},
        "values": {"type": "object", "propertyNames": {"type": "string", "pattern": AD_DESENI},
                   "additionalProperties": {"type": "string"}},
        "missing": {"enum": ["error", "empty", "keep"]},
    },
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["text", "missing"],
    "properties": {
        "text": {"type": "string"},
        "missing": {"type": "array", "uniqueItems": True, "items": {"type": "string", "pattern": AD_DESENI},
                    "description": "Değeri olmayan adlar, yinelenmesiz, kod noktası sırasıyla."},
    },
}
BOLUMLER = ["mode-empty", "mode-error", "mode-keep", "no-placeholders"]
SINIRLAR = ["empty-template", "empty-values", "name-length", "space-padding"]
UCLAR = ["adjacent-placeholders", "brace-runs", "case-sensitive-names", "keep-original-spacing", "missing-order",
         "no-rescan", "not-placeholder", "unicode-values", "unused-values", "value-specials"]
KAPSAM = {
    "mode-error": "`missing` `error`: bütün adların değeri var (sözleşme örneği dahil); bir ad eksikse INVALID_INPUT.",
    "mode-empty": "`missing` `empty`: eksik ad boş metin olur, `missing` listesinde yer alır.",
    "mode-keep": "`missing` `keep`: eksik ad yer tutucusu aynen kalır, `missing` listesinde yer alır.",
    "no-placeholders": "Yer tutucusuz şablon aynen döner, `missing` boş.",
    "empty-template": "Boş şablon: boş metin, `missing` boş (değerler verilmiş olsa da).",
    "empty-values": "`values` boş nesne: yer tutucusuz şablon geçerli; `empty`/`keep` ile bütün adlar eksik.",
    "name-length": "En kısa adlar (`_`, `a`, `Z`) ve 200 karakterlik ad; ad uzunluğuna sınır yok.",
    "space-padding": "Ad çevresinde sıfır, bir ya da çok U+0020 (iki yanda ayrı ayrı).",
    "brace-runs": "`{{{a}}}` → `{X}`, `{{{{a}}}}` → `{{X}}`, fazla `}}` ve sondaki `{{` aynen.",
    "not-placeholder": "TAB, U+00A0, rakamla başlayan ad, `-`, iç boşluk, boş ad, tek kaşlı, kapanmamış ve ASCII "
                       "dışı adlı diziler yer tutucu değildir, aynen kalır ve eksik sayılmaz.",
    "no-rescan": "Eklenen değerdeki `{{b}}` yeniden taranmaz, eksik ad üretmez.",
    "case-sensitive-names": "`ad`, `Ad`, `AD` ayrı adlardır.",
    "missing-order": "`missing` yinelenmesiz ve kod noktası sırasıyla: `B` < `_x` < `a` < `a1` < `b`.",
    "keep-original-spacing": "`keep` ile yer tutucu boşluklarıyla birlikte özgün haliyle kalır.",
    "value-specials": "`\\1`, `\\g<0>`, `$1`, `$&` içeren değerler ve boş metin değer olduğu gibi eklenir.",
    "unicode-values": "Değerdeki LF, TAB, tırnak, CJK, İ aynen; şablondaki emoji ve ASCII dışı adlı dizi aynen.",
    "adjacent-placeholders": "Bitişik yer tutucular ve aynı adın tekrarı.",
    "unused-values": "Şablonda geçmeyen `values` anahtarları sorun değildir, sonuca etkisi yoktur.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "values-key-digit-first"
OGRETI = ("Şablon soldan sağa taranır: `{{`, isteğe bağlı boşluklar, ASCII ad, isteğe bağlı boşluklar ve `}}` bir "
          "yer tutucudur ve adın değeriyle değiştirilir; eklenen değer yeniden taranmaz. Yer tutucu oluşturmayan "
          "kaşlar aynen kalır. Değeri olmayan ad `error` ile girdiyi geçersiz kılar, `empty` ile silinir, `keep` ile "
          "olduğu gibi kalır; bu adlar sıralı ve yinelenmesiz `missing` listesinde verilir.")
KAYNAK = ("Sözdizimi Mustache şablon dilinin yalın değişken etiketinden (`{{name}}`) esinlenir; kurallar "
          "sözleşmenin metnidir (Python `re.sub` deseni ve soldan sağa tek tarama). Beklenen değerler beceri "
          "koşusundan önce elle, şablon karakter karakter taranarak yazıldı; ayrıca test tasarımcısının kendi küçük "
          "karşı-sınama betiğiyle (beceri kodu değil) karşılaştırıldı.")

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: şablon soldan sağa tarandı; her konumda `{{` + U+0020* + ad + U+0020* + `}}` aranır, bulunursa
değeri yazılır ve tarama yer tutucudan sonra sürer, bulunmazsa karakter aynen yazılır. Eksik adlar kod noktası
sırasıyla, yinelenmesiz toplandı. Aşağıda `·` U+0020, `\t` TAB, `\n` LF'dir.

Varsayımlar ve notlar (sözleşme açıkça söylemiyor):
- `error` kipinde hiçbir ad eksik değilse `missing` boş listedir (sözleşme örneği de böyle).
- Yer tutucu oluşturmayan diziler (ör. `{{x-y}}`, `{{şehir}}`) `keep` ya da `empty` kipinde de eksik sayılmaz.

## mode-error
Sözleşme örneği `Merhaba·{{·ad·}},·{{tutar}}·TL.·{{ad}}!·{{x-y}}·{{{ad}}}`, ad=Ayşe, tutar=1.250: `{{·ad·}}` → Ayşe,
`{{tutar}}` → 1.250, `{{ad}}` → Ayşe, `{{x-y}}` ad kuralına uymaz → aynen, `{{{ad}}}`: ilk `{` yer tutucu başlatmaz
(`{{` sonrası `{` ad değil), ikinci `{`'den `{{ad}}` → `{Ayşe}` → `Merhaba·Ayşe,·1.250·TL.·Ayşe!·{{x-y}}·{Ayşe}`, [].
`{{a}}+{{b}}={{c}}`, a=1, b=2, c=3, d=x → `1+2=3`, [] (d kullanılmaz).
`{{b}}-{{·a·}}-{{b}}`, {}, `error` → a, b eksik → INVALID_INPUT. `{{a}}·{{b}}`, a=1 → b eksik → INVALID_INPUT.
`{{Ad}}`, ad=x → Ad eksik → INVALID_INPUT.

## mode-empty
`Sayın·{{unvan}}·{{ad}}·{{soyad}},`, ad=Ali, soyad=Kaya → unvan boş → `Sayın··Ali·Kaya,`, [unvan].

## mode-keep
Sözleşme örneği `{{b}}-{{·a·}}-{{b}}`, {} → üç yer tutucu aynen → `{{b}}-{{·a·}}-{{b}}`, [a, b].
`Fatura·{{no}}:·{{·tutar··}}·{{para}}`, no=F-17 → `Fatura·F-17:·{{·tutar··}}·{{para}}`, [para, tutar].

## no-placeholders
`Düz·metin·{·}·{x}·}}·{{`, x=y, `error` → yer tutucu yok → aynen, []. `Düz`, {}, `keep` → `Düz`, [].

## empty-template
`` , {}, `error` → ``, []. ``, a=b, `keep` → ``, [].

## empty-values
`{{x}}`, {}, `empty` → ``, [x]. `metin`, {}, `error` → `metin`, [].

## name-length
`{{_}}{{a}}{{Z}}{{_9}}`, _=u, a=b, Z=z, _9=n → `ubzn`, []. `<{{` + 200 × `a` + `}}>`, aynı ad = ok → `<ok>`, [].

## space-padding
`{{a}}·{{·a}}·{{a·}}·{{·····a·····}}`, a=X → `X·X·X·X`, []. `{{···b·}}|{{b}}`, {}, `keep` → aynen, [b].

## brace-runs
`{{{a}}}·{{{{a}}}}·{{a}}}}·}}{{a}}{{`, a=X: `{{{a}}}` → `{X}`; `{{{{a}}}}` → 1. ve 2. konum başlatmaz, 3. konumdan
`{{a}}` → `{{X}}`; `{{a}}}}` → `X}}`; `}}{{a}}{{` → `}}X{{` → `{X}·{{X}}·X}}·}}X{{`, [].

## not-placeholder
`{{\ta}}·{{a\t}}·{{\u00a0a}}·{{1a}}·{{a-b}}·{{a·b}}·{{·}}·{{}}·{{a}·{a}}·{·{a}}·{{ç}}·{{a`, a=X, `error`:
TAB ve U+00A0 izinli boşluk değil; `1a` rakamla başlar; `-` ve iç boşluk addan sonra `}}` gelmesini bozar; boş ad;
`{{a}` tek kapanış; `{a}}` ve `{·{a}}` çift açılış değil; `ç` ASCII değil; `{{a` kapanmaz → hiçbir yer tutucu yok →
şablon aynen, [].

## no-rescan
`{{a}}|{{b}}|{{c}}`, a=`{{b}}`, b=`{{a}}`, c=`{{zz}}` → `{{b}}|{{a}}|{{zz}}`, [] (zz şablonda değil, eksik değil).

## case-sensitive-names
`{{ad}}·{{Ad}}·{{AD}}`, Ad=x, `keep` → `{{ad}}·x·{{AD}}`, [AD, ad] (A U+0041 < a U+0061).

## missing-order
`{{b}}{{B}}{{_x}}{{a1}}{{a}}{{b}}{{B}}`, {}, `empty` → ``; eksikler b, B, _x, a1, a (tekrarlar atılır) → kod noktası:
B (0x42) < _x (0x5F) < a (0x61) < a1 < b → [B, _x, a, a1, b].

## keep-original-spacing
`{{·a·}}` (sözleşme), `{{·tutar··}}`, `{{···b·}}` boşluklarıyla aynen kaldı (`mode-keep`, `space-padding`).

## value-specials
`{{a}}/{{b}}/{{c}}/{{d}}`, a=`\1`, b=`\g<0>`, c=`$1·$&`, d=`` → `\1/\g<0>/$1·$&/`, [] (d değeri boş metin, eksik
değil).

## unicode-values
`{{ad}}·😀·{{şehir}}`, ad=`日本\n\t"x"·İ`, `keep` → `日本\n\t"x"·İ·😀·{{şehir}}`, [] (`{{şehir}}` yer tutucu değil).

## adjacent-placeholders
`{{a}}{{b}}{{a}}`, a=1, b=2 → `121`, [].

## unused-values
`mode-error` ikinci vektörü (d=x kullanılmaz) ve `no-placeholders` (x=y kullanılmaz): sonuç değişmez.
'''

F = lambda template, values, missing="error": {"template": template, "values": values, "missing": missing}  # noqa
R = lambda text, missing=(): {"text": text, "missing": list(missing)}  # noqa: E731
ORNEK = "Merhaba {{ ad }}, {{tutar}} TL. {{ad}}! {{x-y}} {{{ad}}}"
ORNEK_DEGER = {"ad": "Ayşe", "tutar": "1.250"}
ORNEK2 = "{{b}}-{{ a }}-{{b}}"
DEGIL = "{{\ta}} {{a\t}} {{\u00a0a}} {{1a}} {{a-b}} {{a b}} {{ }} {{}} {{a} {a}} { {a}} {{ç}} {{a"
UZUN_AD = "a" * 200
GECERLI = F("{{a}}", {"a": "1"})


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


VEKTORLER = [
    {"id": "ornek", "case": "typical", "covers": ["brace-runs", "mode-error", "not-placeholder", "space-padding"],
     "oracle": "mode-error", "input": F(ORNEK, ORNEK_DEGER),
     "expected": R("Merhaba Ayşe, 1.250 TL. Ayşe! {{x-y}} {Ayşe}")},
    {"id": "ornek-keep", "case": "typical", "covers": ["empty-values", "keep-original-spacing", "missing-order",
                                                       "mode-keep"],
     "oracle": "mode-keep", "input": F(ORNEK2, {}, "keep"), "expected": R(ORNEK2, ["a", "b"])},
    gecersiz("ornek-error-missing", F(ORNEK2, {}, "error"), ["mode-error"]),
    {"id": "mode-error-all-present", "case": "typical", "covers": ["mode-error", "unused-values"],
     "oracle": "mode-error", "input": F("{{a}}+{{b}}={{c}}", {"a": "1", "b": "2", "c": "3", "d": "x"}),
     "expected": R("1+2=3")},
    gecersiz("error-missing-later", F("{{a}} {{b}}", {"a": "1"}), ["mode-error"]),
    {"id": "mode-empty", "case": "typical", "covers": ["mode-empty"], "oracle": "mode-empty",
     "input": F("Sayın {{unvan}} {{ad}} {{soyad}},", {"ad": "Ali", "soyad": "Kaya"}, "empty"),
     "expected": R("Sayın  Ali Kaya,", ["unvan"])},
    {"id": "mode-keep", "case": "typical", "covers": ["keep-original-spacing", "missing-order", "mode-keep"],
     "oracle": "mode-keep", "input": F("Fatura {{no}}: {{ tutar  }} {{para}}", {"no": "F-17"}, "keep"),
     "expected": R("Fatura F-17: {{ tutar  }} {{para}}", ["para", "tutar"])},
    {"id": "no-placeholders", "case": "typical", "covers": ["no-placeholders", "unused-values"],
     "oracle": "no-placeholders", "input": F("Düz metin { } {x} }} {{", {"x": "y"}),
     "expected": R("Düz metin { } {x} }} {{")},
    {"id": "no-placeholders-keep", "case": "typical", "covers": ["empty-values", "no-placeholders"],
     "oracle": "no-placeholders", "input": F("Düz", {}, "keep"), "expected": R("Düz")},
    # sınırlar
    {"id": "empty-template", "case": "boundary", "covers": ["empty-template"], "oracle": "empty-template",
     "input": F("", {}), "expected": R("")},
    {"id": "empty-template-values", "case": "boundary", "covers": ["empty-template", "unused-values"],
     "oracle": "empty-template", "input": F("", {"a": "b"}, "keep"), "expected": R("")},
    {"id": "empty-values-empty-mode", "case": "boundary", "covers": ["empty-values", "mode-empty"],
     "oracle": "empty-values", "input": F("{{x}}", {}, "empty"), "expected": R("", ["x"])},
    {"id": "empty-values-error-mode", "case": "boundary", "covers": ["empty-values", "no-placeholders"],
     "oracle": "empty-values", "input": F("metin", {}), "expected": R("metin")},
    {"id": "name-short", "case": "boundary", "covers": ["adjacent-placeholders", "name-length"],
     "oracle": "name-length", "input": F("{{_}}{{a}}{{Z}}{{_9}}", {"_": "u", "a": "b", "Z": "z", "_9": "n"}),
     "expected": R("ubzn")},
    {"id": "name-long", "case": "boundary", "covers": ["name-length"], "oracle": "name-length",
     "input": F("<{{" + UZUN_AD + "}}>", {UZUN_AD: "ok"}), "expected": R("<ok>")},
    {"id": "space-padding", "case": "boundary", "covers": ["space-padding"], "oracle": "space-padding",
     "input": F("{{a}} {{ a}} {{a }} {{     a     }}", {"a": "X"}), "expected": R("X X X X")},
    {"id": "space-padding-keep", "case": "boundary", "covers": ["keep-original-spacing", "missing-order",
                                                                "space-padding"],
     "oracle": "space-padding", "input": F("{{   b }}|{{b}}", {}, "keep"), "expected": R("{{   b }}|{{b}}", ["b"])},
    # uçlar
    {"id": "brace-runs", "case": "edge", "covers": ["brace-runs"], "oracle": "brace-runs",
     "input": F("{{{a}}} {{{{a}}}} {{a}}}} }}{{a}}{{", {"a": "X"}), "expected": R("{X} {{X}} X}} }}X{{")},
    {"id": "not-placeholder", "case": "edge", "covers": ["not-placeholder"], "oracle": "not-placeholder",
     "input": F(DEGIL, {"a": "X"}), "expected": R(DEGIL)},
    {"id": "no-rescan", "case": "edge", "covers": ["no-rescan"], "oracle": "no-rescan",
     "input": F("{{a}}|{{b}}|{{c}}", {"a": "{{b}}", "b": "{{a}}", "c": "{{zz}}"}),
     "expected": R("{{b}}|{{a}}|{{zz}}")},
    {"id": "case-sensitive-names", "case": "edge", "covers": ["case-sensitive-names", "missing-order"],
     "oracle": "case-sensitive-names", "input": F("{{ad}} {{Ad}} {{AD}}", {"Ad": "x"}, "keep"),
     "expected": R("{{ad}} x {{AD}}", ["AD", "ad"])},
    gecersiz("case-sensitive-error", F("{{Ad}}", {"ad": "x"}), ["case-sensitive-names"]),
    {"id": "missing-order", "case": "edge", "covers": ["missing-order"], "oracle": "missing-order",
     "input": F("{{b}}{{B}}{{_x}}{{a1}}{{a}}{{b}}{{B}}", {}, "empty"), "expected": R("", ["B", "_x", "a", "a1", "b"])},
    {"id": "value-specials", "case": "edge", "covers": ["value-specials"], "oracle": "value-specials",
     "input": F("{{a}}/{{b}}/{{c}}/{{d}}", {"a": "\\1", "b": "\\g<0>", "c": "$1 $&", "d": ""}, "empty"),
     "expected": R("\\1/\\g<0>/$1 $&/")},
    {"id": "unicode-values", "case": "edge", "covers": ["unicode-values"], "oracle": "unicode-values",
     "input": F("{{ad}} 😀 {{şehir}}", {"ad": "日本\n\t\"x\" İ"}, "keep"),
     "expected": R("日本\n\t\"x\" İ 😀 {{şehir}}")},
    {"id": "adjacent-placeholders", "case": "edge", "covers": ["adjacent-placeholders"],
     "oracle": "adjacent-placeholders", "input": F("{{a}}{{b}}{{a}}", {"a": "1", "b": "2"}), "expected": R("121")},
    # sözleşmedeki geçersizler
    gecersiz("values-key-digit-first", F("{{a}}", {"a": "1", "1a": "2"})),
    gecersiz("values-key-hyphen", F("{{a}}", {"a": "1", "a-b": "2"})),
    gecersiz("values-value-number", F("{{a}}", {"a": 5})),
    gecersiz("missing-skip", F("{{a}}", {"a": "1"}, "skip")),
    # şema ve alan kuralları
    gecersiz("values-key-empty", F("x", {"": "1"})),
    gecersiz("values-key-non-ascii", F("x", {"ç": "1"})),
    gecersiz("values-key-space", F("x", {"a b": "1"})),
    gecersiz("values-key-trailing-lf", F("x", {"a\n": "1"})),
    gecersiz("values-value-null", F("{{a}}", {"a": None})),
    gecersiz("values-value-array", F("{{a}}", {"a": ["x"]})),
    gecersiz("values-value-object", F("{{a}}", {"a": {"b": "c"}})),
    gecersiz("values-array", F("{{a}}", ["a"])),
    gecersiz("values-null", F("{{a}}", None)),
    gecersiz("values-string", F("{{a}}", "a=1")),
    gecersiz("template-null", F(None, {})),
    gecersiz("template-number", F(5, {})),
    gecersiz("missing-null", F("x", {}, None)),
    gecersiz("missing-case", F("x", {}, "Error")),
    gecersiz("missing-template", {"values": {}, "missing": "error"}),
    gecersiz("missing-values", {"template": "x", "missing": "error"}),
    gecersiz("missing-missing", {"template": "x", "values": {}}),
    gecersiz("extra-field", {**GECERLI, "escape": False}),
]
