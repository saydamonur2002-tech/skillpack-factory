AD = "email-syntax-check"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Check the syntax of one e-mail address against a fixed ASCII dot-atom and domain label rule with RFC 5321 "
            "length limits, and return whether it is valid and the first rule that fails.")
GOVDE = (
    "Bir e-posta adresinin yazımını denetler ve geçersizse ilk bozuk kuralı söyler. Kaynak: RFC 5322 §3.2.3 dot-atom "
    "ve RFC 1035 alan adı etiketlerinin ASCII alt kümesi, RFC 5321 §4.5.3.1 uzunluk sınırları (text-extract-emails "
    "ile aynı kural); özgün uygulama. Adresin var olup olmadığı denetlenmez.\n\n"
    "Girdi: `email` (metin, en çok 1000 karakter); zorunlu, başka alan yok.\n\n"
    "Denetim sırası (ilk tutmayan kural `reason` olur):\n"
    "1. `\"\"` → `empty`.\n"
    "2. `@` hiç yoksa `no_at`, birden çoksa `multiple_at`. Yerel kısım `@` öncesi, alan kısmı sonrasıdır.\n"
    "3. Adresin tamamı 254 karakteri aşıyorsa `too_long`.\n"
    "4. Yerel kısım boşsa `local_empty`; 64 karakteri aşıyorsa `local_too_long`; `A+(\\.A+)*` kalıbına "
    "(A = `` [A-Za-z0-9!#$%&'*+/=?^_`{|}~-] ``) tam uymuyorsa `local_invalid`.\n"
    "5. Alan kısmı boşsa `domain_empty`. Alan `.` ile etiketlere bölünür; bir etiket "
    "`[A-Za-z0-9]([A-Za-z0-9-]{0,61}[A-Za-z0-9])?` kalıbına tam uymuyorsa ya da etiket sayısı 2'den azsa "
    "`domain_invalid`.\n"
    "6. Son etiket `[A-Za-z]{2,63}` değilse `tld_invalid`.\n"
    "7. Hepsi tutuyorsa `ok`.\n\n"
    "Çıktı: `valid` (mantıksal) ve `reason` (kod); `valid` yalnız `ok` için doğrudur. Kurala uymayan tek bir alan "
    "bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Yerel ayar, saat, ortam ve rastgelelik kullanılmaz.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["email"],
    "description": "Denetlenecek adres; en çok 1000 karakter.",
    "properties": {"email": {"type": "string", "maxLength": 1000}},
}
NEDENLER = ["domain_empty", "domain_invalid", "empty", "local_empty", "local_invalid", "local_too_long",
            "multiple_at", "no_at", "ok", "tld_invalid", "too_long"]
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["valid", "reason"],
    "description": "Geçerlilik ve ilk tutmayan kural; `valid` yalnız `ok` için doğru.",
    "properties": {"valid": {"type": "boolean"}, "reason": {"enum": NEDENLER}},
}
BOLUMLER = ["at-errors", "domain-errors", "local-errors", "tld-errors", "valid-address"]
SINIRLAR = ["empty-string", "input-length-1000", "label-count", "label-length-63", "local-length-64", "tld-length",
            "total-length-254"]
UCLAR = ["atext-symbols", "case", "check-order", "dot-placement", "hyphen-placement", "non-ascii", "numeric-labels",
         "quoted-and-literal", "surrounding-whitespace"]
KAPSAM = {
    "valid-address": "Noktalı yerel kısım, çok etiketli alan adı, `+` etiketi: `ok` (sözleşme örneği dahil).",
    "at-errors": "`@` yok → `no_at`; iki `@` → `multiple_at`.",
    "local-errors": "Yerel kısım boş → `local_empty`; `a..b` → `local_invalid`.",
    "domain-errors": "Alan kısmı boş → `domain_empty`; tek etiket → `domain_invalid`.",
    "tld-errors": "Son etiket rakam içeriyor → `tld_invalid`.",
    "empty-string": "`\"\"` → `empty`; tek boşluk → `no_at`.",
    "total-length-254": "254 karakter `ok`, 255 `too_long`.",
    "local-length-64": "64 karakterlik yerel kısım `ok`, 65 `local_too_long`.",
    "label-length-63": "63 karakterlik etiket `ok`, 64 `domain_invalid`.",
    "tld-length": "Son etiket 2 ve 63 harf `ok`; 1 harf `tld_invalid`; 64 harf etiket kalıbında düşer: "
                  "`domain_invalid`.",
    "label-count": "Tek etiket (`localhost`) `domain_invalid`, iki etiket `ok`.",
    "input-length-1000": "1000 karakterlik girdi kabul edilir (`too_long` ya da `@` yoksa `no_at`); 1001 "
                         "INVALID_INPUT.",
    "check-order": "Sıra önceliği: `@` sayısı uzunluktan, toplam uzunluk yerel kısımdan, yerel uzunluk yerel "
                   "kalıptan, yerel kısım alandan, etiket kalıbı son etiket kuralından önce.",
    "atext-symbols": "A kümesinin bütün simgeleri yerel kısımda geçerli.",
    "dot-placement": "Yerel kısımda ve alanda baştaki, sondaki, ardışık nokta geçersiz; `a.b.c` geçerli.",
    "hyphen-placement": "Etiket `-` ile başlayamaz ya da bitemez; ortadaki `--` geçerli; son etikette `-` "
                        "`tld_invalid`.",
    "non-ascii": "Türkçe harf yerel kısımda `local_invalid`, alanda `domain_invalid`; tam genişlikli `＠` `@` "
                 "sayılmaz.",
    "surrounding-whitespace": "Baştaki boşluk, sondaki boşluk, sondaki LF ve sekme kalıbı bozar (tam uyma).",
    "case": "Büyük harfler geçerli.",
    "numeric-labels": "Rakamlı etiketler geçerli, son etiket rakam olamaz (`192.0.2.1` → `tld_invalid`).",
    "quoted-and-literal": "Tırnaklı yerel kısım, yorum ve IP sabiti bu alt kümede yok.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "email-number"
OGRETI = ("Kurallar sözleşmedeki sırayla denetlenir ve ilk tutmayan kural `reason` olur: boşluk, `@` sayısı, toplam "
          "uzunluk, yerel kısım (boş, 64 sınırı, dot-atom), alan kısmı (boş, etiket kalıbı ve en az iki etiket) ve son "
          "etiketin 2–63 harf olması. Kalıplar tam uyma ile uygulanır; sondaki satır sonu da kuralı bozar.")
KAYNAK = ("Özgün kural (sözleşme): RFC 5322 §3.2.3 dot-atom (atext kümesi), RFC 1035 §2.3.1 etiket biçimi, RFC 5321 "
          "§4.5.3.1.1 (yerel kısım 64); toplam 254 sözleşmeden. Örnek alan adları RFC 2606 ayrılmış adlarıdır "
          "(example.com, example.org, .test, .invalid, localhost); yalnız sözleşmenin kendi örneği ve son etiket "
          "uzunluk sınırları başka ad kullanır. Beklenen değerler beceri koşusundan önce elle, kurallar sırayla "
          "izlenerek yazıldı. Aritmetik denetim için sözleşme metninden ayrı, küçük bir karşı betikle karşılaştırıldı "
          "(beceri kodu değil).")

L64 = "l" * 64
D189 = "d" * 63 + "." + "e" * 63 + "." + "f" * 49 + ".example.com"
D190 = "d" * 63 + "." + "e" * 63 + "." + "f" * 50 + ".example.com"
SEMBOL = "!#$%&'*+/=?^_`{|}~-"

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı: kurallar sözleşmedeki sırayla (1 boş, 2 `@` sayısı, 3 toplam > 254, 4 yerel boş / > 64 / dot-atom,
5 alan boş / etiket kalıbı / etiket sayısı < 2, 6 son etiket `[A-Za-z]{2,63}`, 7 `ok`) izlendi; ilk tutmayan
`reason` olur, `valid` yalnız `ok` için doğru. Uzunluklar ASCII karakter sayısıdır. Gösterim: adres → reason.

Varsayımlar ve notlar: yok. Sınır vektörlerindeki adresler yalnız ASCII'dir; "karakter" sayısı kod noktası ile bayt
arasında ayrışmaz.

Uzun adlar: L64 = `l`×64. D189 = `d`×63 `.` `e`×63 `.` `f`×49 `.example.com` → 63+1+63+1+49+12 = 189 karakter,
etiketler 63, 63, 49, 7, 3 (hepsi ≤ 63), son etiket `com`. D190 aynı, `f`×50 → 190.

## valid-address
Sözleşme örneği `ali.veli@ornek.com.tr` → yerel `ali.veli` (A+ `.` A+), etiketler ornek, com, tr; son etiket `tr`
2 harf → `ok`. `user@example.com` → `ok`. `first.last@mail.example.org` → `ok`. `a+tag@example.com` → `ok`.

## at-errors
`user.example.com` → `@` yok → `no_at`. `a@b@example.com` → iki `@` → `multiple_at` (sözleşmedeki `a@b@c.com`
biçimi).

## local-errors
`@example.com` → yerel kısım boş → `local_empty`. `a..b@example.com` → `a`, ``, `b`: boş A+ → `local_invalid`
(sözleşmedeki `a..b@ornek.com` biçimi).

## domain-errors
`a@` → alan boş → `domain_empty`. `a@example` → tek etiket → `domain_invalid` (sözleşmedeki `a@ornek` biçimi).

## tld-errors
`a@example.c0m` → etiketler kalıba uyar, iki etiket; son etiket `c0m` rakam içerir → `tld_invalid` (sözleşmedeki
`a@ornek.c0m` biçimi).

## empty-string
`` → `empty`. `␠` → `@` yok → `no_at`.

## total-length-254
L64 `@` D189 → 64+1+189 = 254; yerel 64, etiketler ≤ 63, son `com` → `ok`. L64 `@` D190 → 255 > 254 → `too_long`.

## local-length-64
L64 `@example.com` (76 karakter) → `ok`. `l`×65 `@example.com` → `local_too_long`.

## label-length-63
`a@` `d`×63 `.example.com` → `ok`. `a@` `d`×64 `.example.com` → 64 karakterlik etiket kalıba uymaz → `domain_invalid`.

## tld-length
2 harf: sözleşme örneği (`tr`). `a@example.` `z`×63 → etiket 63, son etiket 63 harf → `ok`.
`a@example.` `z`×64 → etiket kalıbı 63'te biter → adım 5 `domain_invalid` (adım 6'ya gelinmez).
`a@example.c` → etiket `c` kalıba uyar; son etiket 1 harf → `tld_invalid`.

## label-count
`a@localhost` → tek etiket → `domain_invalid`. `a@example.test` → iki etiket, son `test` → `ok`.

## input-length-1000
`a`×500 `@` `b`×499 → 1000 karakter, tek `@`, 1000 > 254 → `too_long`. `a`×1000 → `@` yok → `no_at` (adım 2
adım 3'ten önce). `a`×500 `@` `b`×500 (1001) → INVALID_INPUT.

## check-order
`@` → tek `@`, 1 karakter; yerel boş → `local_empty` (alan boşluğu sonra gelir).
`@@` → `multiple_at`. `a@b@` → `multiple_at`.
`@` `a`×254 → 255 karakter → `too_long` (yerel boşluktan önce).
`.` `l`×64 `@example.com` → yerel 65 karakter → `local_too_long` (yerel kalıptan önce).
`a..b@` → yerel kalıp → `local_invalid` (alan boşluğundan önce). `a␠b@example` → `local_invalid` (tek etiketten önce).
`a@example.cöm` → `cöm` etiket kalıbına uymaz → `domain_invalid` (son etiket kuralından önce).
`a@-x.c0m` → `domain_invalid` (son etiket kuralından önce).

## atext-symbols
`!#$%&'*+/=?^_`{|}~-@example.com` → yerel kısım tek A+ → `ok`. `a+tag@example.com` → `ok` (valid-address'te).

## dot-placement
`.a@example.com`, `a.@example.com` → `local_invalid`. `a.b.c@example.com` → `ok`.
`a@example..com`, `a@.example.com`, `a@example.com.` → boş etiket → `domain_invalid`.

## hyphen-placement
`a@-example.com`, `a@example-.com` → `domain_invalid`. `a@ex--ample.com` → `ok`. `a@xn--rnek-zoa.test` → `ok`.
`a@example.c-m` → `c-m` etiket kalıbına uyar, son etiket harf değil → `tld_invalid`.

## non-ascii
`çağrı@example.com` → `local_invalid`. `a@örnek.test` → `domain_invalid`. `a＠example.com` (U+FF20) → `@` yok →
`no_at`.

## surrounding-whitespace
`␠a@example.com` → yerel `␠a` → `local_invalid`. `a@example.com␠` → etiket `com␠` → `domain_invalid`.
`a@example.com\n` → etiket `com\n` tam uymaz → `domain_invalid`. `a\tb@example.com` → `local_invalid`.

## case
`Ali.VELI@Example.COM` → `ok`.

## numeric-labels
`a@123.example.com` → `ok`. `1@2.example` → `ok`. `a@192.0.2.1` → etiketler uyar, son etiket `1` → `tld_invalid`.

## quoted-and-literal
`"a b"@example.com` → `local_invalid`. `"a@b"@example.com` → iki `@` → `multiple_at`.
`a(yorum)@example.com` → `local_invalid`. `a@[192.0.2.1]` → `[192` etiket kalıbına uymaz → `domain_invalid`.
'''


def R(reason):
    return {"valid": reason == "ok", "reason": reason}


def basari(kimlik, case, covers, oracle, email, reason):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle, "input": {"email": email},
            "expected": R(reason)}


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


VEKTORLER = [
    basari("ornek", "typical", ["tld-length", "valid-address"], "valid-address", "ali.veli@ornek.com.tr", "ok"),
    basari("valid-plain", "typical", ["valid-address"], "valid-address", "user@example.com", "ok"),
    basari("valid-subdomain", "typical", ["valid-address"], "valid-address", "first.last@mail.example.org", "ok"),
    basari("valid-plus-tag", "typical", ["atext-symbols", "valid-address"], "valid-address", "a+tag@example.com",
           "ok"),
    basari("no-at", "typical", ["at-errors"], "at-errors", "user.example.com", "no_at"),
    basari("multiple-at", "typical", ["at-errors"], "at-errors", "a@b@example.com", "multiple_at"),
    basari("local-empty", "typical", ["local-errors"], "local-errors", "@example.com", "local_empty"),
    basari("local-double-dot", "typical", ["dot-placement", "local-errors"], "local-errors", "a..b@example.com",
           "local_invalid"),
    basari("domain-empty", "typical", ["domain-errors"], "domain-errors", "a@", "domain_empty"),
    basari("domain-single-label", "typical", ["domain-errors", "label-count"], "domain-errors", "a@example",
           "domain_invalid"),
    basari("tld-digit", "typical", ["tld-errors"], "tld-errors", "a@example.c0m", "tld_invalid"),
    # sınırlar
    basari("empty", "boundary", ["empty-string"], "empty-string", "", "empty"),
    basari("single-space", "boundary", ["empty-string"], "empty-string", " ", "no_at"),
    basari("total-254", "boundary", ["local-length-64", "total-length-254"], "total-length-254", L64 + "@" + D189,
           "ok"),
    basari("total-255", "boundary", ["total-length-254"], "total-length-254", L64 + "@" + D190, "too_long"),
    basari("local-64", "boundary", ["local-length-64"], "local-length-64", L64 + "@example.com", "ok"),
    basari("local-65", "boundary", ["local-length-64"], "local-length-64", "l" * 65 + "@example.com",
           "local_too_long"),
    basari("label-63", "boundary", ["label-length-63"], "label-length-63", "a@" + "d" * 63 + ".example.com", "ok"),
    basari("label-64", "boundary", ["label-length-63"], "label-length-63", "a@" + "d" * 64 + ".example.com",
           "domain_invalid"),
    basari("tld-63", "boundary", ["tld-length"], "tld-length", "a@example." + "z" * 63, "ok"),
    basari("tld-64", "boundary", ["check-order", "tld-length"], "tld-length", "a@example." + "z" * 64,
           "domain_invalid"),
    basari("tld-1", "boundary", ["tld-length"], "tld-length", "a@example.c", "tld_invalid"),
    basari("one-label", "boundary", ["label-count"], "label-count", "a@localhost", "domain_invalid"),
    basari("two-labels", "boundary", ["label-count"], "label-count", "a@example.test", "ok"),
    basari("input-1000-too-long", "boundary", ["input-length-1000"], "input-length-1000", "a" * 500 + "@" + "b" * 499,
           "too_long"),
    basari("input-1000-no-at", "boundary", ["check-order", "input-length-1000"], "input-length-1000", "a" * 1000,
           "no_at"),
    # uçlar
    basari("order-lone-at", "edge", ["check-order"], "check-order", "@", "local_empty"),
    basari("order-double-at-only", "edge", ["check-order"], "check-order", "@@", "multiple_at"),
    basari("order-multiple-before-domain", "edge", ["check-order"], "check-order", "a@b@", "multiple_at"),
    basari("order-too-long-before-local", "edge", ["check-order"], "check-order", "@" + "a" * 254, "too_long"),
    basari("order-local-length-before-pattern", "edge", ["check-order"], "check-order", "." + L64 + "@example.com",
           "local_too_long"),
    basari("order-local-before-domain-empty", "edge", ["check-order"], "check-order", "a..b@", "local_invalid"),
    basari("order-local-before-domain", "edge", ["check-order"], "check-order", "a b@example", "local_invalid"),
    basari("order-label-before-tld", "edge", ["check-order", "non-ascii"], "check-order", "a@example.c\u00f6m",
           "domain_invalid"),
    basari("order-hyphen-before-tld", "edge", ["check-order", "hyphen-placement"], "check-order", "a@-x.c0m",
           "domain_invalid"),
    basari("atext-symbols", "edge", ["atext-symbols"], "atext-symbols", SEMBOL + "@example.com", "ok"),
    basari("local-leading-dot", "edge", ["dot-placement"], "dot-placement", ".a@example.com", "local_invalid"),
    basari("local-trailing-dot", "edge", ["dot-placement"], "dot-placement", "a.@example.com", "local_invalid"),
    basari("local-dots", "edge", ["dot-placement"], "dot-placement", "a.b.c@example.com", "ok"),
    basari("domain-double-dot", "edge", ["dot-placement"], "dot-placement", "a@example..com", "domain_invalid"),
    basari("domain-leading-dot", "edge", ["dot-placement"], "dot-placement", "a@.example.com", "domain_invalid"),
    basari("domain-trailing-dot", "edge", ["dot-placement"], "dot-placement", "a@example.com.", "domain_invalid"),
    basari("label-leading-hyphen", "edge", ["hyphen-placement"], "hyphen-placement", "a@-example.com",
           "domain_invalid"),
    basari("label-trailing-hyphen", "edge", ["hyphen-placement"], "hyphen-placement", "a@example-.com",
           "domain_invalid"),
    basari("label-double-hyphen", "edge", ["hyphen-placement"], "hyphen-placement", "a@ex--ample.com", "ok"),
    basari("label-punycode-form", "edge", ["hyphen-placement"], "hyphen-placement", "a@xn--rnek-zoa.test", "ok"),
    basari("tld-hyphen", "edge", ["hyphen-placement"], "hyphen-placement", "a@example.c-m", "tld_invalid"),
    basari("non-ascii-local", "edge", ["non-ascii"], "non-ascii", "\u00e7a\u011fr\u0131@example.com",
           "local_invalid"),
    basari("non-ascii-domain", "edge", ["non-ascii"], "non-ascii", "a@\u00f6rnek.test", "domain_invalid"),
    basari("fullwidth-at", "edge", ["non-ascii"], "non-ascii", "a\uff20example.com", "no_at"),
    basari("leading-space", "edge", ["surrounding-whitespace"], "surrounding-whitespace", " a@example.com",
           "local_invalid"),
    basari("trailing-space", "edge", ["surrounding-whitespace"], "surrounding-whitespace", "a@example.com ",
           "domain_invalid"),
    basari("trailing-newline", "edge", ["surrounding-whitespace"], "surrounding-whitespace", "a@example.com\n",
           "domain_invalid"),
    basari("tab-in-local", "edge", ["surrounding-whitespace"], "surrounding-whitespace", "a\tb@example.com",
           "local_invalid"),
    basari("mixed-case", "edge", ["case"], "case", "Ali.VELI@Example.COM", "ok"),
    basari("numeric-label", "edge", ["numeric-labels"], "numeric-labels", "a@123.example.com", "ok"),
    basari("numeric-local-and-label", "edge", ["numeric-labels"], "numeric-labels", "1@2.example", "ok"),
    basari("ip-dotted", "edge", ["numeric-labels"], "numeric-labels", "a@192.0.2.1", "tld_invalid"),
    basari("quoted-local", "edge", ["quoted-and-literal"], "quoted-and-literal", '"a b"@example.com',
           "local_invalid"),
    basari("quoted-at", "edge", ["quoted-and-literal"], "quoted-and-literal", '"a@b"@example.com', "multiple_at"),
    basari("comment-local", "edge", ["quoted-and-literal"], "quoted-and-literal", "a(yorum)@example.com",
           "local_invalid"),
    basari("ip-literal", "edge", ["quoted-and-literal"], "quoted-and-literal", "a@[192.0.2.1]", "domain_invalid"),
    # sözleşmedeki geçersizler ve şema
    gecersiz("email-number", {"email": 5}),
    gecersiz("extra-field", {"email": "a@example.com", "strict": True}),
    gecersiz("email-1001", {"email": "a" * 500 + "@" + "b" * 500}, ["input-length-1000"]),
    gecersiz("email-missing", {}),
    gecersiz("email-null", {"email": None}),
    gecersiz("email-bool", {"email": True}),
    gecersiz("email-array", {"email": ["a@example.com"]}),
    gecersiz("email-object", {"email": {"local": "a", "domain": "example.com"}}),
]
