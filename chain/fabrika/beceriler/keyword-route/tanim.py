AD = "keyword-route"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Route a text to the first route in list order with a matching keyword, matching keywords as contiguous "
            "casefolded Unicode letter and number word sequences, and return that route's first matching keyword.")
GOVDE = (
    "Metni anahtar sözcük kurallarına göre sıradaki ilk uyan yola yönlendirir. Kaynak: sıralı kural tabanlı "
    "yönlendirme; özgün uygulama.\n\n"
    "Girdi: `text` (metin), `routes` (dizi: `{\"route\": metin, \"keywords\": [metin, ...]}`), `default` (metin); "
    "hepsi zorunlu, başka alan yok. `routes` 1–100 öğe; `route` ve `default` 1–100 karakter; her yolun 1–200 "
    "anahtarı; anahtar 1–100 karakter ve en az bir sözcük içerir.\n\n"
    "Sözcükleme: metin, Unicode 15.0.0 genel kategorisi L (harf) ya da N (rakam/sayı) olan karakterlerin en uzun "
    "kesintisiz dizilerine bölünür; her sözcüğe Python 3.12 `str.casefold()` uygulanır (yerel ayara bağlı değil: "
    "`İ` → `i̇`, `I` → `i`). Metin ve her anahtar aynı kuralla sözcüklenir; anahtarın sözcük dizisi metnin sözcük "
    "dizisinde art arda geçiyorsa anahtar uyar.\n\n"
    "Yollar listedeki sırayla denenir; anahtarlarından biri uyan ilk yol seçilir; `matched_keyword` o yolun "
    "listesinde uyan ilk anahtardır (özgün yazımıyla). Hiçbiri uymazsa yol `default`, `matched_keyword` null.\n\n"
    "Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Yerel ayar, saat, ortam ve "
    "rastgelelik kullanılmaz.")
METIN_100 = {"type": "string", "minLength": 1, "maxLength": 100}
YOL = {"type": "object", "additionalProperties": False, "required": ["route", "keywords"],
       "properties": {"route": METIN_100,
                      "keywords": {"type": "array", "minItems": 1, "maxItems": 200, "items": METIN_100}}}
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["text", "routes", "default"],
    "description": "Metin, sıralı yollar (1–100; her biri 1–200 anahtar, anahtar en az bir sözcük) ve varsayılan yol.",
    "properties": {
        "text": {"type": "string"},
        "routes": {"type": "array", "minItems": 1, "maxItems": 100, "items": YOL},
        "default": METIN_100,
    },
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["route", "matched_keyword"],
    "description": "Seçilen yol ve uyan ilk anahtarın özgün yazımı; hiçbiri uymazsa default ve null.",
    "properties": {"route": METIN_100, "matched_keyword": {"oneOf": [METIN_100, {"type": "null"}]}},
}
BOLUMLER = ["first-route", "later-route", "no-match"]
SINIRLAR = ["default-length", "empty-text", "keyword-count", "keyword-length", "route-count", "route-length"]
UCLAR = ["casefold", "contiguous-words", "first-keyword-in-list", "original-spelling", "route-order",
         "same-route-name", "word-boundaries"]
KAPSAM = {
    "first-route": "Listedeki ilk yolun anahtarı uyar (sonraki yolun anahtarı da uysa).",
    "later-route": "İlk yol uymaz, sonraki yol uyar; `Şifre` `şifremi` ile uymaz (sözleşme örneği).",
    "no-match": "Hiçbir anahtar uymaz: `default` ve `matched_keyword` null.",
    "default-length": "100 karakterlik default geçerli ve aynen döner; boş ve 101 karakter INVALID_INPUT.",
    "empty-text": "Boş metin ve yalnız noktalama içeren metin: sözcük yok, default.",
    "keyword-count": "1 ve 200 anahtarlı yol geçerli (200. anahtar uyar); boş liste ve 201 anahtar INVALID_INPUT.",
    "keyword-length": "100 karakterlik anahtar geçerli; boş ve 101 karakter INVALID_INPUT.",
    "route-count": "1 ve 100 yol geçerli (100. yol uyar); boş dizi ve 101 yol INVALID_INPUT.",
    "route-length": "100 karakterlik yol adı geçerli; boş ve 101 karakter INVALID_INPUT.",
    "casefold": "`IZMIR` `izmir` ile uyar, `İzmir` (→ `i̇zmir`) uymaz; `İzmir` anahtarı `İzmir'e` metninde uyar; "
                "`STRASSE` `Straße` ile uyar.",
    "contiguous-words": "Çok sözcüklü anahtar art arda olmalı: `kargo ile takip` içinde `kargo takip` uymaz; "
                        "aradaki noktalama engel değil.",
    "first-keyword-in-list": "Uyan anahtarlardan listede önce gelen döner, metinde önce geçen değil.",
    "original-spelling": "`matched_keyword` anahtarın özgün yazımıdır (`Kargo-Takip!`).",
    "route-order": "Metinde daha önce geçen anahtarı olan sonraki yol değil, listede önce gelen uyan yol seçilir.",
    "same-route-name": "Aynı ad iki yolda olabilir; ad default ile aynı olabilir.",
    "word-boundaries": "`_` sözcük böler (`kod_no` içinde `kod` uyar); `şifre` `şifremi` içinde uymaz.",
}
ORNEK_GECERLI = "ornek"
ORNEK_GECERSIZ = "routes-empty"
OGRETI = ("Metin ve anahtarlar harf ya da rakam dizilerine bölünür, her parça casefold ile küçültülür. Yollar "
          "sırayla denenir; bir yolun anahtarlarından birinin sözcükleri metinde art arda geçiyorsa o yol seçilir ve "
          "o yolun listesinde uyan ilk anahtar özgün yazımıyla döner. Hiçbir yol uymazsa default döner.")
KAYNAK = ("Özgün kural (sözleşme): sıralı kural tabanlı yönlendirme. Harf/rakam kümesi Unicode 15.0.0 genel "
          "kategorisi L* ve N*; küçültme Python 3.12 `str.casefold()`. Beklenen değerler beceri koşusundan önce elle, "
          "yol yol denenerek yazıldı; karalamada sözleşme metninden ayrı küçük bir karşı betikle karşılaştırıldı "
          "(beceri kodu değil).")

BEKLENEN_MD = r'''# Önceden belirlenmiş beklenen sonuçlar

Elle hesaplandı. Gösterim: metnin sözcük dizisi [..], sonra yollar sırayla denenir.

Varsayımlar (sözleşmenin söylediğinin dışına çıkılmadı):
- Yol adlarının benzersizliği istenmez; aynı ad iki yolda ya da default ile aynı olabilir.
- Karakter uzunlukları kod noktasıyla sayılır; sınır vektörleri yalnız ASCII kullanır.

## later-route
Sözleşme örneği: [şifremi, unuttum, giriş, yapamıyorum]; fatura [fatura, ödeme] uymaz; hesap: `giriş yapamıyorum`
art arda → hesap, `giriş yapamıyorum`.

## first-route
`Ödeme yaptım ama şifre hatalı` → [ödeme, yaptım, ama, şifre, hatalı]; fatura: `fatura` yok, `ödeme` var →
fatura, `ödeme` (hesap da uyardı, denenmez).

## no-match
`Merhaba, nasılsınız?` → [merhaba, nasılsınız]; fatura, hesap uymaz → genel, null.

## route-order
`şifre unuttum, fatura gelmedi`: ilk yol fatura [fatura] uyar → fatura, `fatura` (şifre metinde önce).

## first-keyword-in-list
`kargo geldi, iade istiyorum`: yol destek [iade, kargo]; ikisi de uyar, listede ilk `iade` → destek, `iade`.

## original-spelling
`kargo takip numarası`: anahtar `Kargo-Takip!` → [kargo, takip] art arda → takip, `Kargo-Takip!`.

## casefold
`izmir hava` → [izmir, hava]; a [İzmir → i̇zmir] uymaz; b [IZMIR → izmir] uyar → b, `IZMIR`.
`İzmir'e gidiyorum` → [i̇zmir, e, gidiyorum]; a uyar → a, `İzmir`.
`Straße gesperrt` → [strasse, gesperrt]; yol [STRASSE → strasse] → yol, `STRASSE`.

## contiguous-words
`kargo ile takip` → [kargo, ile, takip]; x [kargo takip] uymaz; y [takip] uyar → y, `takip`.
`kargo, takip!` → [kargo, takip]; x uyar → x, `kargo takip`.

## same-route-name
`y` → [y]; ilk `a` [x] uymaz, ikinci `a` [y] uyar → a, `y`. Default `a`, metin `z` → a, null.

## word-boundaries
`şifremi kod_no ile` → [şifremi, kod, no, ile]; a [şifre] uymaz; b [kod] uyar → b, `kod`.

## empty-text
`` → sözcük yok → default `genel`, null. `... !!! ---` → aynı.

## route-count
Tek yol: `a` → [a]; r [a] → r, `a`. 100 yol r00…r99, r<nn> anahtarı k<nn>; `k99` → r99, `k99`.

## route-length
Yol adı 100 `r`, anahtar `a`; `a` → 100 `r`, `a`.

## keyword-count
Yol t, 200 anahtar k000…k199; `k199` → yalnız k199 uyar → t, `k199`.

## keyword-length
Anahtar 100 `a`; metin aynı sözcük → x, 100 `a`.

## default-length
Default 100 `d`; `merhaba` uymaz → 100 `d`, null.
'''

KR = lambda metin, yollar, varsayilan: {"text": metin, "routes": yollar, "default": varsayilan}  # noqa: E731
Y = lambda ad, *anahtarlar: {"route": ad, "keywords": list(anahtarlar)}  # noqa: E731
S = lambda yol, anahtar: {"route": yol, "matched_keyword": anahtar}  # noqa: E731
FH = [Y("fatura", "fatura", "ödeme"), Y("hesap", "giriş yapamıyorum", "Şifre")]
R100 = [Y(f"r{i:02d}", f"k{i:02d}") for i in range(100)]
K200 = [f"k{i:03d}" for i in range(200)]


def basari(kimlik, case, covers, oracle, girdi, beklenen):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle, "input": girdi, "expected": beklenen}


def gecersiz(kimlik, girdi, covers=()):
    return {"id": kimlik, "case": "invalid", "covers": list(covers), "oracle": "sozlesme", "input": girdi}


VEKTORLER = [
    basari("ornek", "typical", ["later-route", "word-boundaries"], "later-route",
           KR("Şifremi unuttum, giriş yapamıyorum", FH, "genel"), S("hesap", "giriş yapamıyorum")),
    basari("first-route", "typical", ["first-route"], "first-route",
           KR("Ödeme yaptım ama şifre hatalı", [Y("fatura", "fatura", "ödeme"), Y("hesap", "şifre")], "genel"),
           S("fatura", "ödeme")),
    basari("no-match", "typical", ["no-match"], "no-match", KR("Merhaba, nasılsınız?", FH, "genel"),
           S("genel", None)),
    # sınırlar
    basari("empty-text", "boundary", ["empty-text"], "empty-text", KR("", FH, "genel"), S("genel", None)),
    basari("punctuation-only-text", "boundary", ["empty-text"], "empty-text", KR("... !!! ---", FH, "genel"),
           S("genel", None)),
    basari("one-route", "boundary", ["route-count"], "route-count", KR("a", [Y("r", "a")], "d"), S("r", "a")),
    basari("routes-100", "boundary", ["route-count"], "route-count", KR("k99", R100, "d"), S("r99", "k99")),
    gecersiz("routes-101", KR("k00", R100 + [Y("r100", "k100")], "d"), ["route-count"]),
    basari("route-name-100", "boundary", ["route-length"], "route-length", KR("a", [Y("r" * 100, "a")], "d"),
           S("r" * 100, "a")),
    gecersiz("route-name-101", KR("a", [Y("r" * 101, "a")], "d"), ["route-length"]),
    gecersiz("route-name-empty", KR("a", [Y("", "a")], "d"), ["route-length"]),
    basari("keywords-200", "boundary", ["keyword-count"], "keyword-count", KR("k199", [Y("t", *K200)], "d"),
           S("t", "k199")),
    gecersiz("keywords-201", KR("k000", [Y("t", *K200, "k200")], "d"), ["keyword-count"]),
    gecersiz("keywords-empty", KR("a", [Y("t")], "d"), ["keyword-count"]),
    basari("keyword-100", "boundary", ["keyword-length"], "keyword-length",
           KR("a" * 100, [Y("x", "a" * 100)], "d"), S("x", "a" * 100)),
    gecersiz("keyword-101", KR("a" * 101, [Y("x", "a" * 101)], "d"), ["keyword-length"]),
    gecersiz("keyword-empty", KR("a", [Y("x", "")], "d"), ["keyword-length"]),
    basari("default-100", "boundary", ["default-length"], "default-length",
           KR("merhaba", [Y("x", "selam")], "d" * 100), S("d" * 100, None)),
    gecersiz("default-101", KR("merhaba", [Y("x", "selam")], "d" * 101), ["default-length"]),
    gecersiz("default-empty", KR("merhaba", [Y("x", "selam")], ""), ["default-length"]),
    # uçlar
    basari("route-order", "edge", ["route-order"], "route-order",
           KR("şifre unuttum, fatura gelmedi", [Y("fatura", "fatura"), Y("hesap", "şifre")], "genel"),
           S("fatura", "fatura")),
    basari("first-keyword-in-list", "edge", ["first-keyword-in-list"], "first-keyword-in-list",
           KR("kargo geldi, iade istiyorum", [Y("destek", "iade", "kargo")], "genel"), S("destek", "iade")),
    basari("original-spelling", "edge", ["original-spelling"], "original-spelling",
           KR("kargo takip numarası", [Y("takip", "Kargo-Takip!")], "genel"), S("takip", "Kargo-Takip!")),
    basari("casefold-dotless", "edge", ["casefold"], "casefold",
           KR("izmir hava", [Y("a", "İzmir"), Y("b", "IZMIR")], "g"), S("b", "IZMIR")),
    basari("casefold-dotted", "edge", ["casefold"], "casefold",
           KR("İzmir'e gidiyorum", [Y("a", "İzmir"), Y("b", "IZMIR")], "g"), S("a", "İzmir")),
    basari("casefold-sharp-s", "edge", ["casefold"], "casefold",
           KR("Straße gesperrt", [Y("yol", "STRASSE")], "g"), S("yol", "STRASSE")),
    basari("not-contiguous", "edge", ["contiguous-words"], "contiguous-words",
           KR("kargo ile takip", [Y("x", "kargo takip"), Y("y", "takip")], "g"), S("y", "takip")),
    basari("contiguous-across-punctuation", "edge", ["contiguous-words"], "contiguous-words",
           KR("kargo, takip!", [Y("x", "kargo takip"), Y("y", "takip")], "g"), S("x", "kargo takip")),
    basari("same-route-name", "edge", ["same-route-name"], "same-route-name",
           KR("y", [Y("a", "x"), Y("a", "y")], "g"), S("a", "y")),
    basari("default-equals-route", "edge", ["same-route-name"], "same-route-name",
           KR("z", [Y("a", "x")], "a"), S("a", None)),
    basari("word-boundaries", "edge", ["word-boundaries"], "word-boundaries",
           KR("şifremi kod_no ile", [Y("a", "şifre"), Y("b", "kod")], "g"), S("b", "kod")),
    # sözleşmedeki geçersizler
    gecersiz("routes-empty", KR("a", [], "d"), ["route-count"]),
    gecersiz("keyword-no-word", KR("a", [Y("x", "!!")], "d")),
    gecersiz("keywords-missing", KR("a", [{"route": "x"}], "d")),
    # şema ve alan kuralları
    gecersiz("keyword-underscore-only", KR("a", [Y("x", "a", "_")], "d")),
    gecersiz("keyword-no-word-later-route", KR("a", [Y("x", "a"), Y("y", " - ")], "d")),
    gecersiz("keyword-not-string", KR("a", [Y("x", 1)], "d")),
    gecersiz("route-missing", KR("a", [{"keywords": ["a"]}], "d")),
    gecersiz("route-extra-field", KR("a", [{"route": "x", "keywords": ["a"], "weight": 1}], "d")),
    gecersiz("route-not-object", KR("a", ["x"], "d")),
    gecersiz("routes-not-array", KR("a", {"route": "x", "keywords": ["a"]}, "d")),
    gecersiz("text-number", KR(5, [Y("x", "a")], "d")),
    gecersiz("default-null", KR("a", [Y("x", "a")], None)),
    gecersiz("missing-text", {"routes": [Y("x", "a")], "default": "d"}),
    gecersiz("missing-default", {"text": "a", "routes": [Y("x", "a")]}),
    gecersiz("extra-field", {**KR("a", [Y("x", "a")], "d"), "mode": "first"}),
]
