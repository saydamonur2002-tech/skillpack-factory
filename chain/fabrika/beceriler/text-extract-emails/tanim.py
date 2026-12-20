from fabrika.sema import TABLO_SONUC

AD = "text-extract-emails"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Find e-mail addresses in a text with a fixed ASCII dot-atom pattern and RFC 5321 length limits, and "
            "return them as the shared table with their code point start positions.")
GOVDE = (
    "Metindeki e-posta adreslerini bulur ve ortak tablo olarak verir. Kaynak: RFC 5322 §3.2.3 dot-atom ve RFC 1035 "
    "alan adı etiketlerinin ASCII alt kümesi, RFC 5321 §4.5.3.1 uzunluk sınırları; özgün uygulama. Adresin varlığı "
    "ya da teslim edilebilirliği denetlenmez.\n\n"
    "Girdi: `text` (metin, boş olabilir); zorunlu, başka alan yok.\n\n"
    "Kalıp (Python `re`, harf duyarlı, soldan sağa, örtüşmesiz; `re.finditer`): A = "
    "`` [A-Za-z0-9!#$%&'*+/=?^_`{|}~-] `` olmak üzere "
    "`` (?<![A-Za-z0-9!#$%&'*+/=?^_`{|}~.-])A+(?:\\.A+)*@(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?\\.)+"
    "[A-Za-z]{2,63}(?![A-Za-z0-9-])(?!\\.[A-Za-z0-9]) ``.\n\n"
    "Eşleşmenin `@` öncesi 64 karakteri ya da tamamı 254 karakteri aşıyorsa o eşleşme yazılmaz (tarama ondan sonra "
    "sürer). ASCII dışı karakter adresin parçası olamaz. Adres olduğu gibi yazılır (küçük harfe çevrilmez). Cümle "
    "sonundaki nokta adrese girmez (`a@b.com.` → `a@b.com`).\n\n"
    "Çıktı: sütunlar `email`, `start`. `start`: bulgunun metindeki ilk karakterinin 0'dan sayılan Unicode kod "
    "noktası konumu, ondalık metin (`\"0\"`, `\"17\"`). Satırlar metindeki sırayla yazılır; aynı değer birden çok "
    "kez geçerse her biri ayrı satırdır. Bulgu yoksa tablo satırsızdır (hata değildir). Kurala uymayan tek bir alan "
    "bütün girdiyi INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["text"],
    "description": "Taranacak metin; boş olabilir.",
    "properties": {"text": {"type": "string"}},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["atext-symbols", "no-address", "plain-addresses"]
SINIRLAR = ["empty-text", "following-char", "label-length", "local-length-64", "preceding-char", "tld-length",
            "total-length-254"]
UCLAR = ["case-preserved", "consecutive-dots", "domain-hyphen", "double-at", "duplicates", "non-ascii",
         "separators", "trailing-dot"]
KAPSAM = {
    "plain-addresses": "Cümle içinde noktalı yerel kısım ve çok etiketli alan adı (sözleşme örneği dahil).",
    "atext-symbols": "Yerel kısımda `+`, `'` ve A kümesinin bütün simgeleri (`!#$%&'*+/=?^_`{|}~-`).",
    "no-address": "Alan adında nokta yok, `@` başta ya da sonda, tek harfli ya da sayısal üst alan: satırsız tablo.",
    "empty-text": "Boş metin ve yalnız boşluk olan metin: satırsız tablo.",
    "preceding-char": "Başta, `(` ve boşluk sonrasında başlar; `.` sonrasında başlayamaz.",
    "following-char": "Üst alandan sonra `-` ya da harf/rakam gelirse eşleşme yok; `_`, `@`, `/` gelirse adres "
                      "üst alanda biter.",
    "local-length-64": "`@` öncesi 64 karakter yazılır, 65 yazılmaz ve tarama sürer.",
    "total-length-254": "Toplam 254 karakter yazılır, 255 yazılmaz ve tarama sürer.",
    "tld-length": "Üst alan 2 ve 63 harf yazılır; 1 ve 64 harf eşleşmez.",
    "label-length": "63 karakterlik etiket eşleşir, 64 karakterlik etiket eşleşmez.",
    "trailing-dot": "Sondaki nokta ve `..` adrese girmez; noktadan sonra rakam gelirse eşleşme yok.",
    "consecutive-dots": "`a..b@`, `.d@`, `f.@` eşleşmez; `h.i.j@` eşleşir.",
    "non-ascii": "Emoji ve Türkçe harf kod noktası olarak sayılır; ASCII dışı harf adresi böler ya da bitirir.",
    "case-preserved": "Büyük harfler korunur.",
    "duplicates": "Aynı adres her geçişte ayrı satır.",
    "domain-hyphen": "Etiket `-` ile başlayamaz ya da bitemez; ortadaki `--` geçerli.",
    "double-at": "`x@y@ornek.com` içinde ilk deneme düşer, `y@ornek.com` 2'de bulunur.",
    "separators": "`,` ve `;` ile bitişik adresler ayrı satır.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "text-number"
OGRETI = ("Metin sözleşmedeki tek düzenli ifadeyle soldan sağa, örtüşmesiz taranır. Eşleşmenin `@` öncesi 64, tamamı "
          "254 karakteri aşarsa o eşleşme atılır, tarama sonrasından sürer. Adres değiştirilmeden, başlangıç kod "
          "noktası konumuyla yazılır.")
KAYNAK = ("Özgün kural (sözleşme): RFC 5322 §3.2.3 dot-atom (atext kümesi), RFC 1035 §2.3.1 etiket biçimi (en çok 63 "
          "karakter, harf/rakamla başlar ve biter), RFC 5321 §4.5.3.1.1 (yerel kısım 64) ve §4.5.3.1.3 (yol 256; "
          "sözleşme adres için 254 alır). Beklenen değerler beceri koşusundan önce elle, kalıp karakter karakter "
          "izlenerek ve konumlar kod noktası sayılarak yazıldı. Aritmetik denetim için sözleşme metninden ayrı, küçük "
          "bir karşı betikle karşılaştırıldı (beceri kodu değil).")

L64 = "l" * 64
D189 = "d" * 63 + "." + "e" * 63 + "." + "f" * 57 + ".com"
D190 = "d" * 63 + "." + "e" * 63 + "." + "f" * 58 + ".com"

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Konum 0'dan sayılan Unicode kod noktası konumudur. Gösterim: (adres, start). `␠` boşluk, `\n` LF.
Kalıp sözleşmedeki gibidir; A yerel kısım karakter kümesidir. Geriye bakış kümesi A ile `.`; `@` ve ASCII dışı
karakterler bu kümede değildir, bu yüzden onlardan sonra bir eşleşme başlayabilir.

Varsayımlar ve notlar: yok. (Kalıp sözleşmede harfiyen verildiği için aşağıdaki sonuçlar kalıbın doğrudan
izlenmesidir; ASCII dışı harften sonra başlayan eşleşme, üst alandan sonra `_` gelince biten eşleşme ve
`x@y@ornek.com` sonucu kalıbın sonucudur.)

## plain-addresses
Sözleşme örneği: `Yaz: ali.veli@ornek.com.tr, (destek@x.io). kotu@ornek ve a..b@c.com` →
`Yaz: ` 5 karakter → `ali.veli@ornek.com.tr` 5'te (21 karakter, 5–25; 26 `,`, 27 ␠, 28 `(`); `destek@x.io` 29'da;
`kotu@ornek` alan adında nokta yok; `a..b@c.com` ardışık nokta, `b` önünde `.` → [(ali.veli@ornek.com.tr, 5),
(destek@x.io, 29)].
`İletişim: mailto:info@firma.com veya Satis@Firma.Com.TR adresine yazın.` → `İletişim` 8 kod noktası, `:` 8, ␠ 9,
`mailto` 10–15, `:` 16 → `info@firma.com` 17'de (14 karakter, 17–30); ␠ 31, `veya` 32–35, ␠ 36 →
`Satis@Firma.Com.TR` 37'de; ardından ␠ → [(info@firma.com, 17), (Satis@Firma.Com.TR, 37)].

## atext-symbols
`a+etiket@ornek.io, o'brien@ornek.ie ve !#$%&'*+/=?^_`{|}~-@x.co` → `a+etiket@ornek.io` 0–16, `,` 17, ␠ 18,
`o'brien@ornek.ie` 19–34, ␠ 35, `ve` 36–37, ␠ 38, 19 simgeli yerel kısım 39'da →
[(a+etiket@ornek.io, 0), (o'brien@ornek.ie, 19), (!#$%&'*+/=?^_`{|}~-@x.co, 39)].

## no-address
`kotu@ornek, @ornek.com, ali@, ali@.com, ali@ornek.c ve 1@2.34` → `kotu@ornek` sonrası `,` (alan adında nokta
yok); `@ornek.com` yerel kısım boş, `ornek.com` sonrası `@` yok; `ali@` alan adı yok; `ali@.com` etiket `.` ile
başlayamaz, `c` önünde `.`; `ali@ornek.c` üst alan 1 harf; `1@2.34` üst alan harf değil → satır yok.

## empty-text
`` → satır yok. `␠\t\n` → satır yok.

## preceding-char
`(a@b.co) .c@d.co x.e@f.co` → `(` 0, `a@b.co` 1'de; ␠ 8, `.` 9, `c` 10 önünde `.` olduğu için başlayamaz, `.`
A'da olmadığı için 9'da da başlayamaz; ␠ 16 → `x.e@f.co` 17'de → [(a@b.co, 1), (x.e@f.co, 17)].

## following-char
`a@b.co_x a@b.co-x a@b.cox1 a@b.co@c.de a@b.co/x` (parçalar ␠ ile; başlangıçlar 0, 9, 18, 27, 39):
0: `co` sonrası `_` [A-Za-z0-9-] içinde değil ve `.` değil → `a@b.co`; `_` ve `x` önünde A karakteri var.
9: `co` sonrası `-`, `c` tek harf → yok. 18: `cox` sonrası `1`, `co` sonrası `x`, `c` tek harf → yok.
27: `co` sonrası `@` → `a@b.co`; `c.de` önünde `@` var ama ardında `@` yok. 39: `co` sonrası `/` → `a@b.co` →
[(a@b.co, 0), (a@b.co, 27), (a@b.co, 39)].

## local-length-64
`l`×64 + `@b.co` → yerel kısım 64 → [(l×64@b.co, 0)].
`a`×65 + `@b.co x@y.io` → ilk eşleşme yerel kısım 65 → yazılmaz; 65 + 5 = 70 ␠, `x@y.io` 71'de → [(x@y.io, 71)].

## total-length-254
Alan adı D189 = `d`×63 `.` `e`×63 `.` `f`×57 `.com` = 63+1+63+1+57+1+3 = 189. `l`×64 + `@` + D189 = 64+1+189 = 254
→ [(adres, 0)].
D190 (`f`×58) ile 255 → yazılmaz; 255 ␠, `k@l.mn` 256'da → [(k@l.mn, 256)].

## tld-length
`a@b.c ve d@e.fg` → `c` tek harf → yok; `d` 9'da → [(d@e.fg, 9)].
`a@b.` + `t`×63 → [(adres, 0)]. `a@b.` + `t`×64 → 63 harften sonra harf geliyor, kısaltılınca da harf geliyor → yok.

## label-length
`a@` + `x`×63 + `.com` → [(adres, 0)]. `a@` + `x`×64 + `.com` → ilk etiket en çok 63, ardından `.` yerine `x` →
yok.

## trailing-dot
`Yaz: a@b.com. Sonra c@d.com.tr. ve e@f.com.5 ile g@h.co..` → `a@b.com` 5'te (5–11, `.` 12, ␠ 13, `Sonra` 14–18,
␠ 19); `c@d.com.tr` 20'de (20–29, `.` 30, ␠ 31, `ve` 32–33, ␠ 34); `e@f.com.5` (35) `.` sonrası rakam → yok
(35–43, ␠ 44, `ile` 45–47, ␠ 48); `g@h.co` 49'da (`..`) → [(a@b.com, 5), (c@d.com.tr, 20), (g@h.co, 49)].

## consecutive-dots
`a..b@c.com .d@e.co f.@g.co h.i.j@k.co` → `a..b@c.com` 0–9 yok; `.d@e.co` 11–17 yok; `f.@g.co` 19–25 yok (yerel
kısım `.` ile bitemez); ␠ 26 → [(h.i.j@k.co, 27)].

## non-ascii
`😀␠ali@ornek.com␠ünal@ornek.com␠ali@örnek.com␠veli@ornek.comé` → 😀 0 (tek kod noktası), ␠ 1, `ali@ornek.com` 2'de
(2–14); ␠ 15, `ü` 16, `nal@ornek.com` 17'de (`ü` A'da ve geriye bakış kümesinde değil); ␠ 30, `ali@örnek.com` 31'de
başlar ama `ö` etiket olamaz → yok; `rnek.com` sonrası `@` yok; ␠ 44, `veli@ornek.com` 45'te (`é` [A-Za-z0-9-] içinde
değil) → [(ali@ornek.com, 2), (nal@ornek.com, 17), (veli@ornek.com, 45)].

## case-preserved
`ALI@ORNEK.COM ve Ali.Veli@Ornek.Com.Tr` → [(ALI@ORNEK.COM, 0), (Ali.Veli@Ornek.Com.Tr, 17)].

## duplicates
`x@y.io x@y.io\nx@y.io` → [(x@y.io, 0), (x@y.io, 7), (x@y.io, 14)].

## domain-hyphen
`a@-b.co c@d-.co e@f--g.co h@i.co-` → `a@-b.co` etiket `-` ile başlar, `b` önünde `-` (A) → yok; `c@d-.co` etiket
`-` ile bitemez → yok; `e@f--g.co` 16'da; `h@i.co-` üst alandan sonra `-` → yok → [(e@f--g.co, 16)].

## double-at
`x@y@ornek.com` → 0'da alan adı `y` ardından `.` yerine `@` → düşer; 2'de `y` önünde `@` (geriye bakış kümesinde değil)
→ [(y@ornek.com, 2)].

## separators
`a@b.co,c@d.co;e@f.co` → [(a@b.co, 0), (c@d.co, 7), (e@f.co, 14)].
'''


def R(*bulgular):
    return {"table": {"columns": ["email", "start"], "rows": [[adres, start] for adres, start in bulgular]}}


def basari(kimlik, case, covers, oracle, metin, sonuc):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle, "input": {"text": metin},
            "expected": sonuc}


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


VEKTORLER = [
    basari("ornek", "typical", ["consecutive-dots", "plain-addresses"], "plain-addresses",
           "Yaz: ali.veli@ornek.com.tr, (destek@x.io). kotu@ornek ve a..b@c.com",
           R(("ali.veli@ornek.com.tr", "5"), ("destek@x.io", "29"))),
    basari("mailto-and-subdomain", "typical", ["case-preserved", "non-ascii", "plain-addresses"], "plain-addresses",
           "İletişim: mailto:info@firma.com veya Satis@Firma.Com.TR adresine yazın.",
           R(("info@firma.com", "17"), ("Satis@Firma.Com.TR", "37"))),
    basari("atext-symbols", "typical", ["atext-symbols"], "atext-symbols",
           "a+etiket@ornek.io, o'brien@ornek.ie ve !#$%&'*+/=?^_`{|}~-@x.co",
           R(("a+etiket@ornek.io", "0"), ("o'brien@ornek.ie", "19"), ("!#$%&'*+/=?^_`{|}~-@x.co", "39"))),
    basari("no-address", "typical", ["no-address", "tld-length"], "no-address",
           "kotu@ornek, @ornek.com, ali@, ali@.com, ali@ornek.c ve 1@2.34", R()),
    # sınırlar
    basari("empty-text", "boundary", ["empty-text"], "empty-text", "", R()),
    basari("whitespace-only", "boundary", ["empty-text"], "empty-text", " \t\n", R()),
    basari("preceding-char", "boundary", ["consecutive-dots", "preceding-char"], "preceding-char",
           "(a@b.co) .c@d.co x.e@f.co", R(("a@b.co", "1"), ("x.e@f.co", "17"))),
    basari("following-char", "boundary", ["duplicates", "following-char"], "following-char",
           "a@b.co_x a@b.co-x a@b.cox1 a@b.co@c.de a@b.co/x", R(("a@b.co", "0"), ("a@b.co", "27"), ("a@b.co", "39"))),
    basari("local-64", "boundary", ["local-length-64"], "local-length-64", L64 + "@b.co", R((L64 + "@b.co", "0"))),
    basari("local-65", "boundary", ["local-length-64"], "local-length-64", "a" * 65 + "@b.co x@y.io",
           R(("x@y.io", "71"))),
    basari("total-254", "boundary", ["label-length", "local-length-64", "total-length-254"], "total-length-254",
           L64 + "@" + D189, R((L64 + "@" + D189, "0"))),
    basari("total-255", "boundary", ["total-length-254"], "total-length-254", L64 + "@" + D190 + " k@l.mn",
           R(("k@l.mn", "256"))),
    basari("tld-1-and-2", "boundary", ["tld-length"], "tld-length", "a@b.c ve d@e.fg", R(("d@e.fg", "9"))),
    basari("tld-63", "boundary", ["tld-length"], "tld-length", "a@b." + "t" * 63, R(("a@b." + "t" * 63, "0"))),
    basari("tld-64", "boundary", ["tld-length"], "tld-length", "a@b." + "t" * 64, R()),
    basari("label-63", "boundary", ["label-length"], "label-length", "a@" + "x" * 63 + ".com",
           R(("a@" + "x" * 63 + ".com", "0"))),
    basari("label-64", "boundary", ["label-length"], "label-length", "a@" + "x" * 64 + ".com", R()),
    # uçlar
    basari("trailing-dot", "edge", ["trailing-dot"], "trailing-dot",
           "Yaz: a@b.com. Sonra c@d.com.tr. ve e@f.com.5 ile g@h.co..",
           R(("a@b.com", "5"), ("c@d.com.tr", "20"), ("g@h.co", "49"))),
    basari("consecutive-dots", "edge", ["consecutive-dots"], "consecutive-dots",
           "a..b@c.com .d@e.co f.@g.co h.i.j@k.co", R(("h.i.j@k.co", "27"))),
    basari("non-ascii", "edge", ["non-ascii"], "non-ascii",
           "\U0001F600 ali@ornek.com ünal@ornek.com ali@örnek.com veli@ornek.comé",
           R(("ali@ornek.com", "2"), ("nal@ornek.com", "17"), ("veli@ornek.com", "45"))),
    basari("case-preserved", "edge", ["case-preserved"], "case-preserved", "ALI@ORNEK.COM ve Ali.Veli@Ornek.Com.Tr",
           R(("ALI@ORNEK.COM", "0"), ("Ali.Veli@Ornek.Com.Tr", "17"))),
    basari("duplicates", "edge", ["duplicates"], "duplicates", "x@y.io x@y.io\nx@y.io",
           R(("x@y.io", "0"), ("x@y.io", "7"), ("x@y.io", "14"))),
    basari("domain-hyphen", "edge", ["domain-hyphen"], "domain-hyphen", "a@-b.co c@d-.co e@f--g.co h@i.co-",
           R(("e@f--g.co", "16"))),
    basari("double-at", "edge", ["double-at"], "double-at", "x@y@ornek.com", R(("y@ornek.com", "2"))),
    basari("separators", "edge", ["separators"], "separators", "a@b.co,c@d.co;e@f.co",
           R(("a@b.co", "0"), ("c@d.co", "7"), ("e@f.co", "14"))),
    # sözleşmedeki geçersizler ve şema
    gecersiz("text-number", {"text": 5}),
    gecersiz("text-missing", {}),
    gecersiz("text-null", {"text": None}),
    gecersiz("text-bool", {"text": True}),
    gecersiz("text-array", {"text": ["a@b.co"]}),
    gecersiz("text-object", {"text": {"a": "b"}}),
    gecersiz("extra-field", {"text": "a@b.co", "lower": True}),
]
