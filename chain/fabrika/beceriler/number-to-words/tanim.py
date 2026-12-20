AD = "number-to-words"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Write an integer of up to 21 digits, given as a decimal string, in Turkish or English words: Turkish "
            "per TDK spelling (separate words, plain 'bin' for one thousand), English in short scale with hyphenated "
            "tens and no 'and'.")
GOVDE = (
    "Tam sayıyı Türkçe ya da İngilizce yazıyla yazar. Kaynak: Türk Dil Kurumu yazım kuralları (sayıların yazılışı, "
    "ayrı yazım; \"bir bin\" denmez) ve İngilizce kısa ölçek (short scale) sayı adları; özgün uygulama.\n\n"
    "Girdi: `number` (metin) ve `language` (`tr` ya da `en`); ikisi zorunlu, başka alan yok.\n\n"
    "- `number`: `0` ya da `-?[1-9][0-9]{0,20}` (en çok 21 basamak, yalnız ASCII rakam; `-0`, baştaki sıfır, "
    "`+`, boşluk, nokta, üs ve ayraç geçersiz). JSON sayısı geçersizdir; değer metin olarak verilir.\n"
    "- Türkçe: birler `bir iki üç dört beş altı yedi sekiz dokuz`, onlar `on yirmi otuz kırk elli altmış yetmiş "
    "seksen doksan`, `yüz`, ölçekler `bin milyon milyar trilyon katrilyon kentilyon` (10³…10¹⁸). Üçlük grup: yüzler "
    "(1 için yalnız `yüz`), onlar, birler. Binler grubu 1 ise yalnız `bin` yazılır (1200 → `bin iki yüz`); öteki "
    "ölçeklerde `bir` yazılır (`bir milyon`). Sözcükler tek U+0020 ile ayrılır; sıfır olan gruplar yazılmaz. "
    "0 → `sıfır`; eksi → `eksi ` öneki.\n"
    "- İngilizce: `one … nine`, `ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen`, "
    "`twenty thirty forty fifty sixty seventy eighty ninety`, onlar ve birler kısa çizgiyle (`forty-two`), "
    "`hundred`, ölçekler `thousand million billion trillion quadrillion quintillion`; `and` kullanılmaz; her grup "
    "`one hundred twenty-three` biçiminde. 0 → `zero`; eksi → `minus `.\n"
    "- Çıktı: `{\"words\": metin}`.\n\n"
    "Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Aynı girdi her işletim "
    "sisteminde bayt bayt aynı çıktıyı verir; yerel ayar, saat, ortam ve rastgelelik kullanılmaz.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["number", "language"],
    "description": "Ondalık tam sayı metni (en çok 21 basamak, isteğe bağlı eksi) ve yazı dili.",
    "properties": {
        "number": {"type": "string", "pattern": "^(?:0|-?[1-9][0-9]{0,20})$"},
        "language": {"enum": ["tr", "en"]},
    },
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["words"],
    "description": "Sayının yazıyla gösterimi; sözcükler tek U+0020 ile ayrılır.",
    "properties": {"words": {"type": "string", "minLength": 1}},
}
BOLUMLER = ["english", "negative", "turkish"]
SINIRLAR = ["digit-count", "scale-steps", "zero"]
UCLAR = ["en-hyphen-and-teens", "no-and", "non-canonical-number", "single-thousand", "unit-and-ten-names",
         "zero-groups"]
KAPSAM = {
    "turkish": "Türkçe yazım: üçlük gruplar, ölçek adları, ayrı yazım (sözleşme örneği 1001250 dahil).",
    "english": "İngilizce kısa ölçek: her grup `one hundred twenty-three` biçiminde.",
    "negative": "Eksi sayı: Türkçede `eksi `, İngilizcede `minus ` öneki (sözleşme örneği −1001250 dahil).",
    "zero": "0 → `sıfır` / `zero`; `-0` ve `00` INVALID_INPUT.",
    "digit-count": "1 ve 21 basamak (en büyük 999…999 ve eksisi, 10^20) geçerli; 22 basamak INVALID_INPUT.",
    "scale-steps": "10, 11, 100, 1000, 1001, 1100, 10^6, 10^9, 10^12, 10^15, 10^18: her ölçek adımı.",
    "single-thousand": "Binler grubu tam 1 iken yalnız `bin` (1000, 1200, 1001000); 101000 → `yüz bir bin`, "
                       "11000 → `on bir bin`; öteki ölçeklerde `bir` yazılır.",
    "zero-groups": "Sıfır olan gruplar yazılmaz: 1000000001, 10^18 + 1, 100100.",
    "unit-and-ten-names": "Türkçe birler ve onlar adlarının hepsi; yüzler grubunda 1 için yalnız `yüz`.",
    "en-hyphen-and-teens": "İngilizce onlar ve birler kısa çizgiyle (`twenty-one`, `ninety-nine`); tam onlarda "
                           "kısa çizgi yok (`twenty`, `ninety`); ten…nineteen adlarının hepsi.",
    "no-and": "İngilizcede `and` yok: 101 → `one hundred one`, 1100 → `one thousand one hundred`.",
    "non-canonical-number": "Baştaki sıfır, `-0`, `+`, boşluk, sondaki satır sonu, nokta, üs, ayraç, ASCII dışı "
                            "rakam ve JSON sayısı INVALID_INPUT.",
}
ORNEK_GECERLI = "ornek-tr"
ORNEK_GECERSIZ = "leading-zeros"
OGRETI = ("Sayı sağdan üçlük gruplara ayrılır; her sıfır olmayan grup yüzler, onlar, birler sırasıyla yazılır ve "
          "ardına ölçek adı gelir. Türkçede yüzler ya da binler değeri tam 1 ise `bir` yazılmaz (`yüz`, `bin`); "
          "milyon ve üstünde `bir` yazılır. İngilizcede onlar ile birler kısa çizgiyle birleşir, `and` yoktur.")
KAYNAK = ("Türk Dil Kurumu yazım kuralları (sayıların yazıyla yazılışı; bin önünde `bir` yazılmaz) ve İngilizce kısa "
          "ölçek adları (thousand 10^3 … quintillion 10^18). Beklenen değerler beceri koşusundan önce elle, sayı "
          "üçlük gruplara ayrılarak yazıldı; yalnız yazım denetimi için ayrı, küçük bir karşı betikle "
          "karşılaştırıldı (beceri kodu değil).")

DOKUZ21 = "999999999999999999999"
TR_DOKUZ21 = ("dokuz yüz doksan dokuz kentilyon dokuz yüz doksan dokuz katrilyon dokuz yüz doksan dokuz trilyon "
              "dokuz yüz doksan dokuz milyar dokuz yüz doksan dokuz milyon dokuz yüz doksan dokuz bin "
              "dokuz yüz doksan dokuz")
EN_DOKUZ21 = ("nine hundred ninety-nine quintillion nine hundred ninety-nine quadrillion nine hundred ninety-nine "
              "trillion nine hundred ninety-nine billion nine hundred ninety-nine million nine hundred ninety-nine "
              "thousand nine hundred ninety-nine")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: sayı sağdan üçlük gruplara ayrıldı (g0 birler, g1 binler, g2 milyon, g3 milyar, g4 trilyon,
g5 katrilyon, g6 kentilyon); her sıfır olmayan grup yüzler, onlar, birler sırasıyla yazıldı, ölçek adı eklendi.

Varsayımlar ve notlar (sözleşmeden doğrudan okunan):
- 21 basamakta en yüksek grup kentilyon grubudur (10^18 … 10^20 basamakları): 10^20 → `yüz kentilyon`.
- Binler grubu kuralı grubun değerine bakar: grup değeri 1 (001) ise `bin`; 101 ise `yüz bir bin`.
- Eksi işareti yalnız önek ekler; sayı kısmı artı sayıyla aynı yazılır.
- `1.0`, `2.0` gibi tam sayı değerli ondalıklar JCS (RFC 8785) yazımında tam sayı olduğundan vektöre konmadı;
  JSON sayısı olarak `5` sınandı.

## turkish
1001250 → g2 1, g1 1, g0 250 → `bir milyon` + `bin` + `iki yüz elli` (sözleşme örneği).
2026 → `iki bin yirmi altı`. 123456789 → `yüz yirmi üç milyon dört yüz elli altı bin yedi yüz seksen dokuz`.

## english
2026 → `two thousand twenty-six`. 123456789 → `one hundred twenty-three million four hundred fifty-six thousand
seven hundred eighty-nine`.

## negative
−1001250 en → `minus one million one thousand two hundred fifty` (sözleşme örneği). −1 → `eksi bir`,
`minus one`. −1000 tr → `eksi bin`. −999999999999999999999 tr → `eksi ` + en büyük 21 basamağın yazısı.

## zero
0 → `sıfır`; 0 → `zero`. `-0`, `00` → INVALID_INPUT.

## digit-count
1 basamak: 1 → `bir`, `one`. 21 basamak: 999999999999999999999 → g6…g0 hepsi 999 → her grup `dokuz yüz doksan
dokuz` / `nine hundred ninety-nine` ve sırasıyla kentilyon, katrilyon, trilyon, milyar, milyon, bin (ölçeksiz
son grup). 10^20 = 100000000000000000000 (21 basamak) → g6 = 100 → `yüz kentilyon`, `one hundred quintillion`.
22 basamak (10^21 ve eksisi) → INVALID_INPUT.

## scale-steps
10 → `on`, `ten`. 11 → `on bir`, `eleven`. 100 → `yüz` (sözleşme), `one hundred`. 1000 → `bin` (sözleşme),
`one thousand`. 1001 → `bin bir`, `one thousand one`. 1100 → `bin yüz`, `one thousand one hundred`.
10^6 → `bir milyon`, `one million`. 10^9 → `bir milyar`, `one billion`. 10^12 → `bir trilyon`, `one trillion`.
10^15 → `bir katrilyon`, `one quadrillion`. 10^18 → `bir kentilyon`, `one quintillion`.
1002003004005006 → g5 1, g4 2, g3 3, g2 4, g1 5, g0 6 → `bir katrilyon iki trilyon üç milyar dört milyon beş
bin altı`, `one quadrillion two trillion three billion four million five thousand six`.

## single-thousand
1200 → g1 1 → `bin iki yüz` (`bir bin iki yüz` değil). 1001000 → `bir milyon bin`, `one million one thousand`.
2000 → `iki bin`. 11000 → g1 11 → `on bir bin`. 101000 → g1 101 → `yüz bir bin`, `one hundred one thousand`.

## zero-groups
1000000001 → g3 1, g2 = g1 = 0, g0 1 → `bir milyar bir`, `one billion one`. 1000000000000000001 (10^18 + 1) →
`bir kentilyon bir`, `one quintillion one`. 100100 → g1 100, g0 100 → `yüz bin yüz`, `one hundred thousand one
hundred`.

## unit-and-ten-names
987654321 → `dokuz yüz seksen yedi milyon altı yüz elli dört bin üç yüz yirmi bir`.
34567890 → `otuz dört milyon beş yüz altmış yedi bin sekiz yüz doksan`. 47071 → `kırk yedi bin yetmiş bir`.
101 → `yüz bir`. 200 → `iki yüz`. 110 → `yüz on`.

## en-hyphen-and-teens
21 → `twenty-one`. 99 → `ninety-nine`. 20 → `twenty`. 90090 → `ninety thousand ninety`.
34567890 → `thirty-four million five hundred sixty-seven thousand eight hundred ninety`. 47071 → `forty-seven
thousand seventy-one`. 12013014 → `twelve million thirteen thousand fourteen`. 15016017 → `fifteen million
sixteen thousand seventeen`. 18019 → `eighteen thousand nineteen`. 12013014 tr → `on iki milyon on üç bin on
dört`.

## no-and
101 → `one hundred one`. 1100 → `one thousand one hundred`. 115 → `one hundred fifteen`.
"""


def basari(kimlik, case, covers, oracle, sayi, dil, sozcukler):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle,
            "input": {"number": sayi, "language": dil}, "expected": {"words": sozcukler}}


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


VEKTORLER = [
    # bölümler
    basari("ornek-tr", "typical", ["single-thousand", "turkish"], "turkish", "1001250", "tr",
           "bir milyon bin iki yüz elli"),
    basari("ornek-en-negative", "typical", ["english", "negative"], "negative", "-1001250", "en",
           "minus one million one thousand two hundred fifty"),
    basari("tr-2026", "typical", ["turkish"], "turkish", "2026", "tr", "iki bin yirmi altı"),
    basari("tr-123456789", "typical", ["turkish", "unit-and-ten-names"], "turkish", "123456789", "tr",
           "yüz yirmi üç milyon dört yüz elli altı bin yedi yüz seksen dokuz"),
    basari("en-2026", "typical", ["en-hyphen-and-teens", "english"], "english", "2026", "en",
           "two thousand twenty-six"),
    basari("en-123456789", "typical", ["en-hyphen-and-teens", "english", "no-and"], "english", "123456789", "en",
           "one hundred twenty-three million four hundred fifty-six thousand seven hundred eighty-nine"),
    basari("tr-minus-one", "typical", ["negative", "turkish"], "negative", "-1", "tr", "eksi bir"),
    basari("en-minus-one", "typical", ["english", "negative"], "negative", "-1", "en", "minus one"),
    basari("tr-minus-thousand", "typical", ["negative", "single-thousand", "turkish"], "negative", "-1000", "tr",
           "eksi bin"),
    # sınırlar
    basari("zero-tr", "boundary", ["non-canonical-number", "turkish", "zero"], "zero", "0", "tr", "sıfır"),
    basari("zero-en", "boundary", ["english", "zero"], "zero", "0", "en", "zero"),
    basari("one-digit-tr", "boundary", ["digit-count"], "digit-count", "1", "tr", "bir"),
    basari("one-digit-en", "boundary", ["digit-count"], "digit-count", "1", "en", "one"),
    basari("max-21-tr", "boundary", ["digit-count"], "digit-count", DOKUZ21, "tr", TR_DOKUZ21),
    basari("max-21-en", "boundary", ["digit-count", "en-hyphen-and-teens"], "digit-count", DOKUZ21, "en",
           EN_DOKUZ21),
    basari("min-21-negative-tr", "boundary", ["digit-count", "negative"], "negative", "-" + DOKUZ21, "tr",
           "eksi " + TR_DOKUZ21),
    basari("ten-pow-20-tr", "boundary", ["digit-count", "zero-groups"], "digit-count", "1" + "0" * 20, "tr",
           "yüz kentilyon"),
    basari("ten-pow-20-en", "boundary", ["digit-count", "zero-groups"], "digit-count", "1" + "0" * 20, "en",
           "one hundred quintillion"),
    basari("ten-tr", "boundary", ["scale-steps"], "scale-steps", "10", "tr", "on"),
    basari("ten-en", "boundary", ["scale-steps"], "scale-steps", "10", "en", "ten"),
    basari("eleven-tr", "boundary", ["scale-steps"], "scale-steps", "11", "tr", "on bir"),
    basari("eleven-en", "boundary", ["scale-steps"], "scale-steps", "11", "en", "eleven"),
    basari("hundred-tr", "boundary", ["scale-steps", "unit-and-ten-names"], "scale-steps", "100", "tr", "yüz"),
    basari("hundred-en", "boundary", ["scale-steps"], "scale-steps", "100", "en", "one hundred"),
    basari("thousand-tr", "boundary", ["scale-steps", "single-thousand"], "scale-steps", "1000", "tr", "bin"),
    basari("thousand-en", "boundary", ["scale-steps"], "scale-steps", "1000", "en", "one thousand"),
    basari("thousand-one-tr", "boundary", ["scale-steps", "single-thousand"], "scale-steps", "1001", "tr",
           "bin bir"),
    basari("thousand-one-en", "boundary", ["scale-steps"], "scale-steps", "1001", "en", "one thousand one"),
    basari("eleven-hundred-tr", "boundary", ["scale-steps", "single-thousand"], "scale-steps", "1100", "tr",
           "bin yüz"),
    basari("eleven-hundred-en", "boundary", ["no-and", "scale-steps"], "scale-steps", "1100", "en",
           "one thousand one hundred"),
    basari("million-tr", "boundary", ["scale-steps"], "scale-steps", "1000000", "tr", "bir milyon"),
    basari("million-en", "boundary", ["scale-steps"], "scale-steps", "1000000", "en", "one million"),
    basari("billion-tr", "boundary", ["scale-steps"], "scale-steps", "1000000000", "tr", "bir milyar"),
    basari("billion-en", "boundary", ["scale-steps"], "scale-steps", "1000000000", "en", "one billion"),
    basari("trillion-tr", "boundary", ["scale-steps"], "scale-steps", "1" + "0" * 12, "tr", "bir trilyon"),
    basari("trillion-en", "boundary", ["scale-steps"], "scale-steps", "1" + "0" * 12, "en", "one trillion"),
    basari("quadrillion-tr", "boundary", ["scale-steps"], "scale-steps", "1" + "0" * 15, "tr", "bir katrilyon"),
    basari("quadrillion-en", "boundary", ["scale-steps"], "scale-steps", "1" + "0" * 15, "en", "one quadrillion"),
    basari("quintillion-tr", "boundary", ["scale-steps"], "scale-steps", "1" + "0" * 18, "tr", "bir kentilyon"),
    basari("quintillion-en", "boundary", ["scale-steps"], "scale-steps", "1" + "0" * 18, "en", "one quintillion"),
    basari("all-scales-tr", "boundary", ["scale-steps"], "scale-steps", "1002003004005006", "tr",
           "bir katrilyon iki trilyon üç milyar dört milyon beş bin altı"),
    basari("all-scales-en", "boundary", ["scale-steps"], "scale-steps", "1002003004005006", "en",
           "one quadrillion two trillion three billion four million five thousand six"),
    # uçlar
    basari("bin-iki-yuz", "edge", ["single-thousand"], "single-thousand", "1200", "tr", "bin iki yüz"),
    basari("million-thousand-tr", "edge", ["single-thousand", "zero-groups"], "single-thousand", "1001000", "tr",
           "bir milyon bin"),
    basari("million-thousand-en", "edge", ["single-thousand", "zero-groups"], "single-thousand", "1001000", "en",
           "one million one thousand"),
    basari("iki-bin", "edge", ["single-thousand"], "single-thousand", "2000", "tr", "iki bin"),
    basari("on-bir-bin", "edge", ["single-thousand"], "single-thousand", "11000", "tr", "on bir bin"),
    basari("yuz-bir-bin-tr", "edge", ["single-thousand"], "single-thousand", "101000", "tr", "yüz bir bin"),
    basari("yuz-bir-bin-en", "edge", ["no-and", "single-thousand"], "single-thousand", "101000", "en",
           "one hundred one thousand"),
    basari("billion-one-tr", "edge", ["zero-groups"], "zero-groups", "1000000001", "tr", "bir milyar bir"),
    basari("billion-one-en", "edge", ["zero-groups"], "zero-groups", "1000000001", "en", "one billion one"),
    basari("quintillion-one-tr", "edge", ["zero-groups"], "zero-groups", "1" + "0" * 17 + "1", "tr",
           "bir kentilyon bir"),
    basari("quintillion-one-en", "edge", ["zero-groups"], "zero-groups", "1" + "0" * 17 + "1", "en",
           "one quintillion one"),
    basari("hundred-thousand-hundred-tr", "edge", ["zero-groups"], "zero-groups", "100100", "tr", "yüz bin yüz"),
    basari("hundred-thousand-hundred-en", "edge", ["no-and", "zero-groups"], "zero-groups", "100100", "en",
           "one hundred thousand one hundred"),
    basari("names-987654321", "edge", ["unit-and-ten-names"], "unit-and-ten-names", "987654321", "tr",
           "dokuz yüz seksen yedi milyon altı yüz elli dört bin üç yüz yirmi bir"),
    basari("names-34567890-tr", "edge", ["unit-and-ten-names"], "unit-and-ten-names", "34567890", "tr",
           "otuz dört milyon beş yüz altmış yedi bin sekiz yüz doksan"),
    basari("names-47071-tr", "edge", ["unit-and-ten-names"], "unit-and-ten-names", "47071", "tr",
           "kırk yedi bin yetmiş bir"),
    basari("yuz-bir", "edge", ["unit-and-ten-names"], "unit-and-ten-names", "101", "tr", "yüz bir"),
    basari("iki-yuz", "edge", ["unit-and-ten-names"], "unit-and-ten-names", "200", "tr", "iki yüz"),
    basari("yuz-on", "edge", ["unit-and-ten-names"], "unit-and-ten-names", "110", "tr", "yüz on"),
    basari("twenty-one", "edge", ["en-hyphen-and-teens"], "en-hyphen-and-teens", "21", "en", "twenty-one"),
    basari("ninety-nine", "edge", ["en-hyphen-and-teens"], "en-hyphen-and-teens", "99", "en", "ninety-nine"),
    basari("twenty", "edge", ["en-hyphen-and-teens"], "en-hyphen-and-teens", "20", "en", "twenty"),
    basari("ninety-thousand-ninety", "edge", ["en-hyphen-and-teens"], "en-hyphen-and-teens", "90090", "en",
           "ninety thousand ninety"),
    basari("names-34567890-en", "edge", ["en-hyphen-and-teens"], "en-hyphen-and-teens", "34567890", "en",
           "thirty-four million five hundred sixty-seven thousand eight hundred ninety"),
    basari("names-47071-en", "edge", ["en-hyphen-and-teens"], "en-hyphen-and-teens", "47071", "en",
           "forty-seven thousand seventy-one"),
    basari("teens-12013014-en", "edge", ["en-hyphen-and-teens"], "en-hyphen-and-teens", "12013014", "en",
           "twelve million thirteen thousand fourteen"),
    basari("teens-15016017-en", "edge", ["en-hyphen-and-teens"], "en-hyphen-and-teens", "15016017", "en",
           "fifteen million sixteen thousand seventeen"),
    basari("teens-18019-en", "edge", ["en-hyphen-and-teens"], "en-hyphen-and-teens", "18019", "en",
           "eighteen thousand nineteen"),
    basari("teens-12013014-tr", "edge", ["unit-and-ten-names"], "en-hyphen-and-teens", "12013014", "tr",
           "on iki milyon on üç bin on dört"),
    basari("hundred-one-en", "edge", ["no-and"], "no-and", "101", "en", "one hundred one"),
    basari("hundred-fifteen-en", "edge", ["en-hyphen-and-teens", "no-and"], "no-and", "115", "en",
           "one hundred fifteen"),
    # sözleşmedeki geçersizler
    gecersiz("leading-zeros", {"number": "007", "language": "tr"}, ["non-canonical-number"]),
    gecersiz("minus-zero", {"number": "-0", "language": "en"}, ["non-canonical-number", "zero"]),
    gecersiz("decimal-point", {"number": "1.5", "language": "tr"}, ["non-canonical-number"]),
    gecersiz("digits-22", {"number": "1" + "0" * 21, "language": "en"}, ["digit-count"]),
    gecersiz("digits-22-negative", {"number": "-1" + "0" * 21, "language": "tr"}, ["digit-count"]),
    gecersiz("language-de", {"number": "5", "language": "de"}),
    # biçim ve şema
    gecersiz("double-zero", {"number": "00", "language": "tr"}, ["non-canonical-number", "zero"]),
    gecersiz("negative-leading-zero", {"number": "-01", "language": "tr"}, ["non-canonical-number"]),
    gecersiz("empty-number", {"number": "", "language": "tr"}, ["non-canonical-number"]),
    gecersiz("minus-only", {"number": "-", "language": "en"}, ["non-canonical-number"]),
    gecersiz("plus-sign", {"number": "+5", "language": "tr"}, ["non-canonical-number"]),
    gecersiz("leading-space", {"number": " 5", "language": "tr"}, ["non-canonical-number"]),
    gecersiz("trailing-newline", {"number": "5\n", "language": "en"}, ["non-canonical-number"]),
    gecersiz("exponent", {"number": "1e3", "language": "en"}, ["non-canonical-number"]),
    gecersiz("group-separator", {"number": "1,000", "language": "en"}, ["non-canonical-number"]),
    gecersiz("underscore", {"number": "1_000", "language": "tr"}, ["non-canonical-number"]),
    gecersiz("arabic-indic-digits", {"number": "\u0661\u0662\u0663", "language": "tr"}, ["non-canonical-number"]),
    gecersiz("fullwidth-digits", {"number": "\uff11\uff12", "language": "en"}, ["non-canonical-number"]),
    gecersiz("json-number", {"number": 5, "language": "tr"}, ["non-canonical-number"]),
    gecersiz("number-null", {"number": None, "language": "tr"}),
    gecersiz("number-missing", {"language": "tr"}),
    gecersiz("language-missing", {"number": "5"}),
    gecersiz("language-upper", {"number": "5", "language": "TR"}),
    gecersiz("language-null", {"number": "5", "language": None}),
    gecersiz("extra-field", {"number": "5", "language": "tr", "style": "long"}),
]
