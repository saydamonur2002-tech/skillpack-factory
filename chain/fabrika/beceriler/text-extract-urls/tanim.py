from fabrika.sema import TABLO_SONUC

AD = "text-extract-urls"
SURUM = "0.1.0"
GOMULU = ["tablo.py"]
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Find http and https addresses in a text with a fixed RFC 3986 character pattern, trim trailing "
            "punctuation and unbalanced closing brackets, drop empty authorities, and return them as the shared table "
            "with their code point start positions.")
GOVDE = (
    "Metindeki `http` ve `https` adreslerini bulur ve ortak tablo olarak verir. Kaynak: RFC 3986 karakter kümesi; "
    "özgün uygulama. Adres açılmaz, varlığı denetlenmez.\n\n"
    "Girdi: `text` (metin, boş olabilir); zorunlu, başka alan yok.\n\n"
    "Aday kalıbı (Python `re`, soldan sağa, örtüşmesiz): "
    "`(?<![A-Za-z0-9+.-])[Hh][Tt][Tt][Pp][Ss]?://[A-Za-z0-9._~:/?#\\[\\]@!$&'()*+,;=%-]+`. ASCII dışı karakter, "
    "boşluk karakterleri, `<`, `>`, `\"`, `{`, `}`, `|`, ters eğik çizgi, `^` ve ters tırnak (U+0060) adresi "
    "bitirir.\n\n"
    "Sondan kırpma (adaydan, tekrar tekrar): son karakter `.`, `,`, `;`, `:`, `!`, `?`, `'` ya da `*` ise silinir; "
    "`)` ise ve adaydaki `)` sayısı `(` sayısından çoksa silinir; `]` ise ve `]` sayısı `[` sayısından çoksa "
    "silinir; değilse kırpma biter. Kırpmadan sonra `://` ile ilk `/`, `?` ya da `#` (yoksa sonu) arasındaki kısım "
    "(yetki kısmı) boşsa aday yazılmaz.\n\n"
    "Adres olduğu gibi yazılır (şema büyük/küçük harfi korunur, yüzde kodları çözülmez). Çıktı: sütunlar `url`, "
    "`start`. `start`: bulgunun metindeki ilk karakterinin 0'dan sayılan Unicode kod noktası konumu, ondalık metin "
    "(`\"0\"`, `\"17\"`). Satırlar metindeki sırayla yazılır; aynı değer birden çok kez geçerse her biri ayrı "
    "satırdır. Bulgu yoksa tablo satırsızdır (hata değildir). Kurala uymayan tek bir alan bütün girdiyi "
    "INVALID_INPUT yapar.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["text"],
    "description": "Taranacak metin; boş olabilir.",
    "properties": {"text": {"type": "string"}},
}
SONUC_SEMASI = TABLO_SONUC
BOLUMLER = ["http-and-https", "ip-literal", "no-url", "userinfo-port-query"]
SINIRLAR = ["empty-authority", "empty-text", "preceding-char", "terminating-char"]
UCLAR = ["balanced-parens", "brackets", "comma-joined", "duplicates", "non-ascii", "percent-encoding",
         "repeated-trim", "trailing-kept", "trailing-punctuation", "unbalanced-parens", "uppercase-scheme"]
KAPSAM = {
    "http-and-https": "Cümle içinde `http` ve `https` (sözleşme örneği dahil).",
    "userinfo-port-query": "Kullanıcı bilgisi, kapı, yol, sorgu ve parça içeren adres aynen.",
    "ip-literal": "Köşeli parantezli IPv6 ve IPv4 sunucu.",
    "no-url": "`ftp://`, `www.`, `http:/`, `http//`, `mailto:`, `httpss://`: satırsız tablo.",
    "empty-text": "Boş metin ve yalnız boşluk olan metin: satırsız tablo.",
    "preceding-char": "Başta ve `(`, `:`, `/`, `_` sonrasında başlar; harf, rakam, `+`, `.`, `-` sonrasında başlamaz.",
    "terminating-char": "`<`, `>`, `\"`, `{`, `}`, `|`, `\\`, `^`, ters tırnak, boşluk, sekme, LF, U+00A0 ve ASCII "
                        "dışı harf adresi bitirir.",
    "empty-authority": "`https:///`, `http://?`, `http://#` ve kırpmayla boşalan `http://.` yazılmaz; `http://x` ve "
                       "`http://:80/` yazılır.",
    "trailing-punctuation": "Sondaki `.`, `,`, `;`, `:`, `!`, `?`, `'`, `*` tek tek ve art arda silinir.",
    "trailing-kept": "Sondaki `#`, `=`, `-`, `&`, `%`, `~`, `_`, `+`, `$`, `@`, `/`, `(` silinmez.",
    "repeated-trim": "Noktalama ve fazla kapanış parantezleri karışık sırada art arda silinir.",
    "balanced-parens": "Dengeli `(…)` korunur; iç içe ve fazla `)` olan adayda yalnız fazlası silinir.",
    "unbalanced-parens": "Fazla `)` silinir; açık `(` silinmez.",
    "brackets": "Fazla `]` silinir; dengeli `[…]` korunur.",
    "uppercase-scheme": "Şemanın büyük/küçük harfi ve adresin harfleri korunur.",
    "percent-encoding": "Yüzde kodları (geçersiz olanlar dahil) çözülmez; sondaki `%` silinmez.",
    "non-ascii": "ASCII dışı harf adresi bitirir; `://` sonrası ilk karakter ASCII dışıysa aday yok; konum kod noktası.",
    "duplicates": "Aynı adres her geçişte ayrı satır.",
    "comma-joined": "Aradaki `,` ya da `;` kümede olduğu için bitişik iki adres tek aday olur.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "text-null"
OGRETI = ("Aday, sözleşmedeki kalıpla soldan sağa, örtüşmesiz bulunur. Sondaki noktalama ve sayıca fazla kapanış "
          "parantezi ya da köşeli parantezi tek tek silinir; yetki kısmı boş kalan aday atılır. Adres değiştirilmeden, "
          "başlangıç kod noktası konumuyla yazılır.")
KAYNAK = ("Özgün kural (sözleşme): RFC 3986 §2 (unreserved, reserved ve `%`), §3 (şema, `//` ve yetki kısmının yol, "
          "sorgu ya da parçayla bitişi). Beklenen değerler beceri koşusundan önce elle, aday karakter karakter "
          "izlenip kırpma adım adım uygulanarak ve konumlar kod noktası sayılarak yazıldı. Aritmetik denetim için "
          "sözleşme metninden ayrı, küçük bir karşı betikle karşılaştırıldı (beceri kodu değil).")

BITIREN = ["<", ">", "\"", "{", "}", "|", "\\", "^", "`", " ", "\t", "\n", "\u00a0", "ç"]
HARF = "abcdefghijklmn"
NOKTALAMA = [".", ",", ";", ":", "!", "?", "'", "*"]
KALAN = ["#", "=", "-", "&", "%", "~", "_", "+", "$", "@", "/", "("]

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Konum 0'dan sayılan Unicode kod noktası konumudur. Gösterim: (adres, start). `␠` boşluk.
Kırpma her adımda adayın o anki hâline bakar: son karakter noktalamaysa silinir; `)` (ya da `]`) ise adayda o anda
`)` sayısı `(` sayısından (`]`, `[`'den) çoksa silinir; değilse durur.

Varsayımlar ve notlar: "adaydaki `)` sayısı" kırpmanın o adımındaki aday olarak okundu (her silmeden sonra yeniden
sayılır). Bu okuma yalnız `http://x.io/(a))` ve `http://x.io/[a]]` adaylarında fark yaratır (balanced-parens,
brackets); öteki bütün sonuçlar iki okumada da aynıdır.

## http-and-https
Sözleşme örneği: `Bak: https://ornek.com/a_(b)?x=1. Ve (http://x.io/yol), ftp://y.z, https:///bos` →
`Bak: ` 5 → aday `https://ornek.com/a_(b)?x=1.` (28 karakter, 5–32) → `.` silinir; son `1` → (…, 5). ␠ 33, `Ve`
34–35, ␠ 36, `(` 37 → aday `http://x.io/yol),` → `,` silinir; `)` 1 > `(` 0 → silinir → (http://x.io/yol, 38).
`ftp` `h` ile başlamaz; `https:///bos` yetki kısmı boş → [(https://ornek.com/a_(b)?x=1, 5), (http://x.io/yol, 38)].

## userinfo-port-query
`Kayıt: https://kullanici:sifre@ornek.com:8443/yol/dosya.html?a=1&b=x+y#bolum-2 bitti` → `Kayıt: ` 7 kod noktası →
aday ␠'a kadar, son `2` → [(https://kullanici:sifre@ornek.com:8443/yol/dosya.html?a=1&b=x+y#bolum-2, 7)].

## ip-literal
`Yerel: http://[::1]:8080/durum ve https://192.168.0.1/` → `Yerel: ` 7 → `http://[::1]:8080/durum` (23 karakter,
7–29); ␠ 30, `ve` 31–32, ␠ 33 → `https://192.168.0.1/` 34'te, son `/` →
[(http://[::1]:8080/durum, 7), (https://192.168.0.1/, 34)].

## no-url
`ftp://y.z, www.ornek.com, http:/x, http//x, mailto:a@b.co, httpss://x.io` → `http:/x` tek `/`; `http//x` `:` yok;
`httpss` sonrası `://` yok (`[Ss]?` tek `s`) → satır yok.

## empty-text
`` → satır yok. `␠\t\n` → satır yok.

## preceding-char
`http://a.io (http://b.io) url:http://c.io /http://d.io xhttp://e.io 1http://f.io +http://g.io .http://h.io
-http://i.io _http://j.io` (tek satır, parçalar ␠ ile): `http://a.io` 0 (11 karakter); `(` 12 → aday
`http://b.io)` → `)` fazla → (http://b.io, 13); ␠ 25, `url:` 26–29 → (http://c.io, 30); ␠ 41, `/` 42 →
(http://d.io, 43); ␠ 54; `xhttp` (55), `1http` (68), `+http` (81), `.http` (94), `-http` (107): `h` önünde geriye
bakış kümesinden karakter → yok; ␠ 119, `_` 120 kümede değil → (http://j.io, 121).

## terminating-char
Metin: k = 0…13 için `http://a.io/` + HARF[k] + BITIREN[k]; her parça 14 karakter, aday 14k'da başlar. HARF =
`abcdefghijklmn`; BITIREN = `<`, `>`, `"`, `{`, `}`, `|`, `\`, `^`, ters tırnak, ␠, sekme, LF, U+00A0, `ç`.
Her aday bitirende durur, son karakter harf → [(http://a.io/a, 0), (…/b, 14), (…/c, 28), (…/d, 42), (…/e, 56),
(…/f, 70), (…/g, 84), (…/h, 98), (…/i, 112), (…/j, 126), (…/k, 140), (…/l, 154), (…/m, 168), (…/n, 182)].

## empty-authority
`https:///bos http://?q http://#f http://. http://x http://:80/` → `https:///bos` (0–11) `://` sonrası hemen `/`;
`http://?q` (13–21) hemen `?`; `http://#f` (23–31) hemen `#`; `http://.` (33–40) `.` silinir, `http://` kalır,
yetki boş; `http://x` 42'de (yetki `x`); `http://:80/` 51'de (yetki `:80`, boş değil) →
[(http://x, 42), (http://:80/, 51)].

## trailing-punctuation
Metin: N = 1…8 için `http://a.io/N` + NOKTALAMA[N−1] + ␠ (her parça 15 karakter), ardından `http://a.io/9.,;:!?'*`.
NOKTALAMA = `.`, `,`, `;`, `:`, `!`, `?`, `'`, `*`. Her adayın sonundaki işaret silinir; sonuncuda sekizi sondan
başa `*`, `'`, `?`, `!`, `:`, `;`, `,`, `.` sırasıyla silinir → [(http://a.io/1, 0), (…/2, 15), (…/3, 30),
(…/4, 45), (…/5, 60), (…/6, 75), (…/7, 90), (…/8, 105), (http://a.io/9, 120)].

## trailing-kept
Metin: k = 0…11 için `http://a.io/` + KALAN[k] + ␠ (her parça 14 karakter). KALAN = `#`, `=`, `-`, `&`, `%`, `~`,
`_`, `+`, `$`, `@`, `/`, `(`. Hiçbiri kırpılmaz → [(http://a.io/#, 0), (http://a.io/=, 14), …, (http://a.io/(, 154)],
k'ıncı satır 14k'da.

## repeated-trim
`http://x.io/a)]. http://x.io/a.),` → ilk aday `.` silinir, `]` 1 > 0 silinir, `)` 1 > 0 silinir → (http://x.io/a, 0);
␠ 16 → ikinci aday `,` silinir, `)` 1 > 0 silinir, `.` silinir → (http://x.io/a, 17).

## balanced-parens
`(bkz. http://x.io/(a)) [http://x.io/a_(b)] http://x.io/(a.) http://x.io/a(b)c)` → `(bkz. ` 0–5 → aday
`http://x.io/(a))` (6–21): `)` 2 > 1 silinir, sonra `)` 1 = 1 durur → (http://x.io/(a), 6); ␠ 22, `[` 23 → aday
`http://x.io/a_(b)]` (24–41): `]` 1 > 0 silinir, `)` 1 = 1 durur → (http://x.io/a_(b), 24); ␠ 42 →
`http://x.io/(a.)` (43–58) son `)` dengeli, durur → (http://x.io/(a.), 43); ␠ 59 → `http://x.io/a(b)c)`: `)` 2 > 1
silinir, son `c` → (http://x.io/a(b)c, 60).

## unbalanced-parens
`http://x.io/a)) http://x.io/a( (http://x.io/a.)` → `)` 2 > 0, sonra 1 > 0 → (http://x.io/a, 0); ␠ 15 →
`http://x.io/a(` son `(` kırpılmaz → (http://x.io/a(, 16); ␠ 30, `(` 31 → aday `http://x.io/a.)`: `)` 1 > 0
silinir, `.` silinir → (http://x.io/a, 32).

## brackets
`[http://x.io/a] http://x.io/[a] http://x.io/[a]] http://[::1]` → `[` 0 → aday `http://x.io/a]` `]` 1 > 0 silinir →
(http://x.io/a, 1); ␠ 15 → `http://x.io/[a]` dengeli → (…, 16); ␠ 31 → `http://x.io/[a]]` `]` 2 > 1 silinir, 1 = 1
durur → (http://x.io/[a], 32); ␠ 48 → `http://[::1]` `]` 1 = 1 → (http://[::1], 49).

## uppercase-scheme
`HTTP://ORNEK.COM/A hTtPs://x.io HttpS://Y.Z` → 18 + ␠ → 19; 12 + ␠ → 32 →
[(HTTP://ORNEK.COM/A, 0), (hTtPs://x.io, 19), (HttpS://Y.Z, 32)].

## percent-encoding
`https://x.io/a%20b?q=%C3%A7ay&r=100% http://x.io/%zz` → ilk aday 36 karakter (0–35), son `%` kırpılmaz; ␠ 36 →
[(https://x.io/a%20b?q=%C3%A7ay&r=100%, 0), (http://x.io/%zz, 37)].

## non-ascii
`😀␠http://x.io/çay␠http://örnek.com␠https://x.io/a` → 😀 0 (tek kod noktası), ␠ 1, aday 2'de `ç`'de (14) biter →
(http://x.io/, 2); `ay` 15–16, ␠ 17, `http://` 18–24, `ö` 25 kümede değil → `://` sonrası en az bir karakter yok →
aday yok; `rnek.com` 26–33, ␠ 34 → (https://x.io/a, 35).

## duplicates
`http://a.io http://a.io\nhttp://a.io` → [(http://a.io, 0), (http://a.io, 12), (http://a.io, 24)].

## comma-joined
`http://a.io,http://b.io http://c.io;http://d.io.` → `,` ve `h` kümede → tek aday (0–22) → (http://a.io,http://b.io, 0);
␠ 23 → aday `http://c.io;http://d.io.` sonda `.` silinir → (http://c.io;http://d.io, 24).
'''


def R(*bulgular):
    return {"table": {"columns": ["url", "start"], "rows": [[adres, start] for adres, start in bulgular]}}


def basari(kimlik, case, covers, oracle, metin, sonuc):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle, "input": {"text": metin},
            "expected": sonuc}


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


VEKTORLER = [
    basari("ornek", "typical", ["empty-authority", "http-and-https", "trailing-punctuation", "unbalanced-parens"],
           "http-and-https",
           "Bak: https://ornek.com/a_(b)?x=1. Ve (http://x.io/yol), ftp://y.z, https:///bos",
           R(("https://ornek.com/a_(b)?x=1", "5"), ("http://x.io/yol", "38"))),
    basari("userinfo-port-query", "typical", ["userinfo-port-query"], "userinfo-port-query",
           "Kayıt: https://kullanici:sifre@ornek.com:8443/yol/dosya.html?a=1&b=x+y#bolum-2 bitti",
           R(("https://kullanici:sifre@ornek.com:8443/yol/dosya.html?a=1&b=x+y#bolum-2", "7"))),
    basari("ip-literal", "typical", ["ip-literal"], "ip-literal",
           "Yerel: http://[::1]:8080/durum ve https://192.168.0.1/",
           R(("http://[::1]:8080/durum", "7"), ("https://192.168.0.1/", "34"))),
    basari("no-url", "typical", ["no-url"], "no-url",
           "ftp://y.z, www.ornek.com, http:/x, http//x, mailto:a@b.co, httpss://x.io", R()),
    # sınırlar
    basari("empty-text", "boundary", ["empty-text"], "empty-text", "", R()),
    basari("whitespace-only", "boundary", ["empty-text"], "empty-text", " \t\n", R()),
    basari("preceding-char", "boundary", ["preceding-char", "unbalanced-parens"], "preceding-char",
           "http://a.io (http://b.io) url:http://c.io /http://d.io xhttp://e.io 1http://f.io +http://g.io "
           ".http://h.io -http://i.io _http://j.io",
           R(("http://a.io", "0"), ("http://b.io", "13"), ("http://c.io", "30"), ("http://d.io", "43"),
             ("http://j.io", "121"))),
    basari("terminating-char", "boundary", ["non-ascii", "terminating-char"], "terminating-char",
           "".join("http://a.io/" + HARF[k] + BITIREN[k] for k in range(14)),
           R(*[("http://a.io/" + HARF[k], s) for k, s in enumerate(
               ["0", "14", "28", "42", "56", "70", "84", "98", "112", "126", "140", "154", "168", "182"])])),
    basari("empty-authority", "boundary", ["empty-authority", "trailing-punctuation"], "empty-authority",
           "https:///bos http://?q http://#f http://. http://x http://:80/",
           R(("http://x", "42"), ("http://:80/", "51"))),
    # uçlar
    basari("trailing-punctuation", "edge", ["repeated-trim", "trailing-punctuation"], "trailing-punctuation",
           "".join("http://a.io/" + str(n) + NOKTALAMA[n - 1] + " " for n in range(1, 9)) + "http://a.io/9.,;:!?'*",
           R(*[("http://a.io/" + str(n), s) for n, s in zip(range(1, 10),
               ["0", "15", "30", "45", "60", "75", "90", "105", "120"])])),
    basari("trailing-kept", "edge", ["trailing-kept"], "trailing-kept",
           "".join("http://a.io/" + c + " " for c in KALAN),
           R(*[("http://a.io/" + c, s) for c, s in zip(KALAN,
               ["0", "14", "28", "42", "56", "70", "84", "98", "112", "126", "140", "154"])])),
    basari("repeated-trim", "edge", ["brackets", "repeated-trim", "unbalanced-parens"], "repeated-trim",
           "http://x.io/a)]. http://x.io/a.),", R(("http://x.io/a", "0"), ("http://x.io/a", "17"))),
    basari("balanced-parens", "edge", ["balanced-parens", "brackets"], "balanced-parens",
           "(bkz. http://x.io/(a)) [http://x.io/a_(b)] http://x.io/(a.) http://x.io/a(b)c)",
           R(("http://x.io/(a)", "6"), ("http://x.io/a_(b)", "24"), ("http://x.io/(a.)", "43"),
             ("http://x.io/a(b)c", "60"))),
    basari("unbalanced-parens", "edge", ["repeated-trim", "unbalanced-parens"], "unbalanced-parens",
           "http://x.io/a)) http://x.io/a( (http://x.io/a.)",
           R(("http://x.io/a", "0"), ("http://x.io/a(", "16"), ("http://x.io/a", "32"))),
    basari("brackets", "edge", ["brackets", "ip-literal"], "brackets",
           "[http://x.io/a] http://x.io/[a] http://x.io/[a]] http://[::1]",
           R(("http://x.io/a", "1"), ("http://x.io/[a]", "16"), ("http://x.io/[a]", "32"), ("http://[::1]", "49"))),
    basari("uppercase-scheme", "edge", ["uppercase-scheme"], "uppercase-scheme",
           "HTTP://ORNEK.COM/A hTtPs://x.io HttpS://Y.Z",
           R(("HTTP://ORNEK.COM/A", "0"), ("hTtPs://x.io", "19"), ("HttpS://Y.Z", "32"))),
    basari("percent-encoding", "edge", ["percent-encoding"], "percent-encoding",
           "https://x.io/a%20b?q=%C3%A7ay&r=100% http://x.io/%zz",
           R(("https://x.io/a%20b?q=%C3%A7ay&r=100%", "0"), ("http://x.io/%zz", "37"))),
    basari("non-ascii", "edge", ["non-ascii"], "non-ascii",
           "\U0001F600 http://x.io/çay http://örnek.com https://x.io/a",
           R(("http://x.io/", "2"), ("https://x.io/a", "35"))),
    basari("duplicates", "edge", ["duplicates"], "duplicates", "http://a.io http://a.io\nhttp://a.io",
           R(("http://a.io", "0"), ("http://a.io", "12"), ("http://a.io", "24"))),
    basari("comma-joined", "edge", ["comma-joined"], "comma-joined", "http://a.io,http://b.io http://c.io;http://d.io.",
           R(("http://a.io,http://b.io", "0"), ("http://c.io;http://d.io", "24"))),
    # sözleşmedeki geçersizler ve şema
    gecersiz("text-null", {"text": None}),
    gecersiz("extra-field", {"text": "http://x.io", "schemes": ["http"]}),
    gecersiz("text-missing", {}),
    gecersiz("text-number", {"text": 5}),
    gecersiz("text-bool", {"text": False}),
    gecersiz("text-array", {"text": ["http://x.io"]}),
    gecersiz("text-object", {"text": {"url": "http://x.io"}}),
]
