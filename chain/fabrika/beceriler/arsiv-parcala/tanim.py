import base64

AD = "arsiv-parcala"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Split a Base64 file, usually an archive, into consecutive plain byte parts of a fixed size, the last "
            "part holding the remainder, and return each part as Base64.")
GOVDE = (
    "Bir dosyayı (çoğunlukla bir arşivi) verilen boyutta ardışık parçalara böler (çok parçalı arşivin bölme yarısı). "
    "Parçalar düz bayt bölümleridir; RAR ya da 7z cilt biçimi değildir.\n\n"
    "Girdi: `content_base64` ve `part_size`; iki alan zorunlu, başka alan yok. `part_size` JSON tam sayısı, 1–65536 "
    "(`true`, `\"10\"` geçersiz). Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; "
    "kanonik olmalı (çözülüp yeniden kodlanınca aynı metin). Değilse girdi geçersizdir. Boş metin `\"\"` 0 baytlık "
    "içeriktir. İçerik en az 1 bayt olmalıdır. Parça sayısı ⌈boyut / part_size⌉; 1000'i aşarsa girdi geçersizdir.\n\n"
    "Çıktı: `parts`: parçalar sırayla, her biri Base64; her biri tam `part_size` bayt, sonuncusu kalan "
    "(1..part_size) bayt.\n\n"
    "Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Belirlenimlilik: zaman, "
    "saat dilimi, kullanıcı, izin ya da sistem bilgisi çıktıya girmez; aynı girdi her işletim sisteminde bayt bayt "
    "aynı çıktıyı verir.")

B64 = "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$"
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["content_base64", "part_size"],
    "description": "Bölünecek içerik (Base64, en az 1 bayt) ve parça boyutu (1–65536 bayt).",
    "properties": {"content_base64": {"type": "string", "pattern": B64},
                   "part_size": {"type": "integer", "minimum": 1, "maximum": 65536}},
}
SONUC_SEMASI = {"type": "object", "additionalProperties": False, "required": ["parts"],
                "properties": {"parts": {"type": "array", "minItems": 1, "maxItems": 1000,
                                         "items": {"type": "string", "minLength": 4, "pattern": B64}}}}
BOLUMLER = ["even-split", "remainder-split", "single-part"]
SINIRLAR = ["content-size", "part-count", "part-size-range"]
UCLAR = ["binary-content", "last-part-one-byte", "part-size-equals-content"]
KAPSAM = {
    "remainder-split": "Boyut parça boyutunun katı değil: son parça kalanı taşır (sözleşme örneği `hello`, 2).",
    "even-split": "Boyut parça boyutunun katı: bütün parçalar eşit.",
    "single-part": "İçerik parça boyutundan küçük: tek parça, içeriğin kendisi.",
    "part-size-range": "`part_size` 1 ve 65536 geçerli; 0, -1, 65537 INVALID_INPUT.",
    "part-count": "Tam 1000 parça geçerli (1000 × 1, 999 × 2 + 1, 1000 × 49 bayt); 1001 parça INVALID_INPUT.",
    "content-size": "1 baytlık içerik geçerli (tek parça); boş içerik INVALID_INPUT.",
    "binary-content": "0x00–0xFF bütün bayt değerleri parçalara aynen geçer.",
    "last-part-one-byte": "Son parça tek bayt: 7 bayt, 3'erli → 3, 3, 1.",
    "part-size-equals-content": "`part_size` içerik boyutuna eşit: tek parça; bir eksik: iki parça (son 1 bayt).",
}
ORNEK_GECERLI = "ornek-hello"
ORNEK_GECERSIZ = "part-size-zero"
OGRETI = ("İçerik baştan sona `part_size` baytlık dilimlere ayrılır; son dilim kalan baytlardır ve boş olamaz. Her "
          "dilim ayrı Base64 metnidir; parçalar sırayla uç uca eklenince özgün içerik elde edilir. 1000'den çok parça "
          "gerektiren istek bütünüyle reddedilir.")
KAYNAK = (
    "Görev kaynağı: Linear belgesi \"Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları "
    "(19 Ara 2026)\", işlev 41 (\"Çok parçalı arşiv (böl / birleştir)\", özgün kod). Parçalar düz bayt bölümleridir; "
    "PKWARE APPNOTE.TXT §8 (split/spanned ZIP) ya da RAR/7z cilt biçimi kullanılmaz. Base64 RFC 4648 §4.\n\n"
    "Bağımsız kıyas: beklenen parçalar, içerik baytlarının elle belirlenen sınırlardan (0, k, 2k, …) dilimlenip "
    "her dilimin `base64` modülüyle ayrı kodlanmasıdır; parça sayıları ve son parça boyutları BEKLENEN_MD'de elle "
    "hesaplandı.")


def b64(veri):
    return base64.b64encode(veri).decode("ascii")


def gir(veri, boyut):
    return {"content_base64": b64(veri), "part_size": boyut}


def parcalar(veri, boyut):
    return {"parts": [b64(veri[i:i + boyut]) for i in range(0, len(veri), boyut)]}


def ok(kimlik, case, covers, oracle, veri, boyut, sayi):
    beklenen = parcalar(veri, boyut)
    assert len(beklenen["parts"]) == sayi, kimlik   # elle hesaplanan parça sayısı
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle, "input": gir(veri, boyut),
            "expected": beklenen}


def bad(kimlik, covers, giris):
    return {"id": kimlik, "case": "invalid", "covers": covers, "oracle": "sozlesme", "input": giris}


BIN = (b"abcdefghij" * 100)                       # 1000 bayt
IKI = (b"klmnopqrst" * 200)[:1999]                # 1999 bayt
BUYUK = (b"Beceri parcasi deneme. " * 2200)[:49000]  # 49.000 bayt → Base64 65.336 karakter

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Hesap: n baytlık içerik ve k parça boyutu için parça sayısı ⌈n / k⌉; parça i (0'dan) [i·k, min((i+1)·k, n))
baytlarıdır; her parça ayrı Base64 (RFC 4648 §4, dolgulu). Sayılar elle hesaplandı.

Varsayımlar: yok. Girdi sınırı (65.536 bayt JCS) içeriği yaklaşık 49.100 baytla sınırlar; bu yüzden 65.536
baytlık tek parça vektörü içerikten küçük olur (65.536 sınırı içerik boyutu değil `part_size` değeri olarak
sınanır).

## remainder-split
`hello` (5 bayt), k 2 → ⌈5/2⌉ = 3 parça: `he`, `ll`, `o` → `aGU=`, `bGw=`, `bw==` (sözleşme örneği).

## even-split
`abcdef` (6), k 3 → 2 parça `abc`, `def` → `YWJj`, `ZGVm`. 12 bayt, k 4 → 3 eşit parça.

## single-part
`hello`, k 10 → 1 parça `aGVsbG8=`.

## part-size-range
`abc`, k 1 → `YQ==`, `Yg==`, `Yw==`. `0123456789` (10 bayt), k 65536 → tek parça. k 0, -1, 65537 → INVALID_INPUT.

## part-count
1000 bayt (`abcdefghij` × 100), k 1 → 1000 tek baytlık parça. 1999 bayt, k 2 → 999 × 2 + 1 = 1000 parça.
49.000 bayt, k 49 → 1000 × 49 bayt. 1001 bayt k 1, 2001 bayt k 2, 49.001 bayt k 49 → 1001 parça →
INVALID_INPUT.

## content-size
1 bayt `z`, k 1 → `eg==`; aynı bayt k 65536 → `eg==`. Boş içerik → INVALID_INPUT.

## binary-content
0x00..0xFF (256 bayt), k 100 → 3 parça: 100, 100, 56 bayt.

## last-part-one-byte
`abcdefg` (7), k 3 → `abc`, `def`, `g` → `YWJj`, `ZGVm`, `Zw==`.

## part-size-equals-content
`abcd` (4), k 4 → 1 parça `YWJjZA==`; k 3 → `abc`, `d` → `YWJj`, `ZA==`.

## Geçersizler
`part_size` `true`, `"10"`, 1.5, null; alan eksik; fazla alan; boş içerik; `aGVsbG9=` (kanonik değil), `aGVsbG8`
(dolgusuz), boşluklu Base64; içerik sayı → INVALID_INPUT.
"""

VEKTORLER = [
    ok("ornek-hello", "typical", ["remainder-split"], "remainder-split", b"hello", 2, 3),
    ok("even-split", "typical", ["even-split"], "even-split", b"abcdef", 3, 2),
    ok("even-split-three", "typical", ["even-split"], "even-split", b"abcdefghijkl", 4, 3),
    ok("single-part", "typical", ["single-part"], "single-part", b"hello", 10, 1),
    # sınırlar
    ok("part-size-one", "boundary", ["part-size-range"], "part-size-range", b"abc", 1, 3),
    ok("part-size-max", "boundary", ["part-size-range", "single-part"], "part-size-range", b"0123456789", 65536, 1),
    bad("part-size-zero", ["part-size-range"], gir(b"hello", 0)),
    bad("part-size-negative", ["part-size-range"], gir(b"hello", -1)),
    bad("part-size-over", ["part-size-range"], gir(b"hello", 65537)),
    ok("part-count-max", "boundary", ["part-count"], "part-count", BIN, 1, 1000),
    ok("part-count-max-remainder", "boundary", ["part-count"], "part-count", IKI, 2, 1000),
    ok("part-count-max-large", "boundary", ["part-count"], "part-count", BUYUK, 49, 1000),
    bad("part-count-over", ["part-count"], gir(BIN + b"a", 1)),
    bad("part-count-over-remainder", ["part-count"], gir(IKI + b"uv", 2)),
    bad("part-count-over-large", ["part-count"], gir(BUYUK + b"x", 49)),
    ok("content-size-one", "boundary", ["content-size"], "content-size", b"z", 1, 1),
    ok("content-size-one-max-part", "boundary", ["content-size", "part-size-range"], "content-size", b"z", 65536, 1),
    bad("content-empty", ["content-size"], {"content_base64": "", "part_size": 2}),
    # uçlar
    ok("binary-content", "edge", ["binary-content"], "binary-content", bytes(range(256)), 100, 3),
    ok("last-part-one-byte", "edge", ["last-part-one-byte"], "last-part-one-byte", b"abcdefg", 3, 3),
    ok("part-size-equals-content", "edge", ["part-size-equals-content"], "part-size-equals-content", b"abcd", 4, 1),
    ok("part-size-one-less", "edge", ["last-part-one-byte", "part-size-equals-content"], "part-size-equals-content",
       b"abcd", 3, 2),
    # geçersizler
    bad("part-size-boolean", [], {"content_base64": "aGVsbG8=", "part_size": True}),
    bad("part-size-string", [], {"content_base64": "aGVsbG8=", "part_size": "10"}),
    bad("part-size-fraction", [], {"content_base64": "aGVsbG8=", "part_size": 1.5}),
    bad("part-size-null", [], {"content_base64": "aGVsbG8=", "part_size": None}),
    bad("missing-part-size", [], {"content_base64": "aGVsbG8="}),
    bad("missing-content", [], {"part_size": 2}),
    bad("extra-field", [], {"content_base64": "aGVsbG8=", "part_size": 2, "format": "rar"}),
    bad("base64-noncanonical", [], {"content_base64": "aGVsbG9=", "part_size": 2}),
    bad("base64-unpadded", [], {"content_base64": "aGVsbG8", "part_size": 2}),
    bad("base64-space", [], {"content_base64": "aGVs bG8=", "part_size": 2}),
    bad("content-not-string", [], {"content_base64": 5, "part_size": 2}),
]
