import base64
import struct
import zlib

AD = "zip-arsivi-olustur"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Build an uncompressed (stored) ZIP archive from the given files with fixed headers and return it as "
            "Base64, byte-identical on every operating system.")
GOVDE = (
    "Verilen dosyalardan sıkıştırmasız (stored) bir ZIP arşivi kurar ve arşivi `archive_base64` alanında Base64 "
    "olarak verir.\n\n"
    "Girdi: `files` (1–1000 öğe); her öğede `name` (üye adı) ve `content_base64` (içerik) zorunlu, başka alan yok.\n\n"
    "Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı (çözülüp yeniden "
    "kodlanınca aynı metin). Değilse girdi geçersizdir. Boş metin `\"\"` 0 baytlık içeriktir.\n\n"
    "Üye adı (yol) kuralı: UTF-8 ile 1–255 bayt; `/` ile ayrılmış bileşenler; her bileşen boş değil, `.` ya da `..` "
    "değil; ad `/` ile başlamaz ve bitmez; ters eğik çizgi `\\`, NUL ve denetim karakterleri (U+0000–U+001F, "
    "U+007F) yok. Aynı ad (bayt bayt) iki kez geçemez. Bu kural yol dışına çıkmayı (zip-slip) engeller.\n\n"
    "Arşiv baytları (bütün sayılar küçük endian): üyeler `files` sırasıyla. Yerel başlık: imza `50 4B 03 04`, sürüm "
    "20, bayrak 0x0800 (UTF-8 ad), yöntem 0, saat 0x0000, tarih 0x0021 (1980-01-01), CRC-32 (IEEE 802.3), "
    "sıkıştırılmış boyut = boyut, boyut, ad uzunluğu, ek alan uzunluğu 0, ad, içerik. Ardından aynı sırayla merkez "
    "dizin: imza `50 4B 01 02`, yapan sürüm 0x0314, gereken sürüm 20, bayrak 0x0800, yöntem 0, saat 0, tarih 0x0021, "
    "CRC-32, iki boyut, ad uzunluğu, ek alan 0, yorum uzunluğu 0, disk 0, iç öznitelik 0, dış öznitelik 0x81A40000, "
    "yerel başlığın ofseti, ad. Son: EOCD imza `50 4B 05 06`, disk 0, merkez dizin diski 0, bu diskteki kayıt sayısı, "
    "toplam kayıt sayısı, merkez dizin boyutu, merkez dizin ofseti, yorum uzunluğu 0. Dizin kaydı, ek alan, veri "
    "tanımlayıcısı, şifreleme ve sıkıştırma yazılmaz.\n\n"
    "Kurala uymayan tek bir alan ya da üye bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Belirlenimlilik: "
    "zaman, saat dilimi, kullanıcı, izin ya da sistem bilgisi çıktıya girmez; aynı girdi her işletim sisteminde bayt "
    "bayt aynı çıktıyı verir.")

B64 = "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$"
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["files"],
    "description": "Arşive yazılacak dosyalar (1–1000), her biri ad ve Base64 içerik.",
    "properties": {
        "files": {"type": "array", "minItems": 1, "maxItems": 1000, "items": {
            "type": "object", "additionalProperties": False, "required": ["name", "content_base64"],
            "properties": {"name": {"type": "string", "minLength": 1, "maxLength": 255},
                           "content_base64": {"type": "string", "pattern": B64}}}},
    },
}
SONUC_SEMASI = {"type": "object", "additionalProperties": False, "required": ["archive_base64"],
                "properties": {"archive_base64": {"type": "string", "pattern": B64}}}
BOLUMLER = ["multi-file", "single-file"]
SINIRLAR = ["file-count", "name-length"]
UCLAR = ["binary-content", "control-range", "dot-components", "empty-content", "file-order", "names-bytewise",
         "nested-path", "utf8-name"]
KAPSAM = {
    "single-file": "Tek dosya; sözleşme örneği (`a.txt`, `hi`, 110 bayt).",
    "multi-file": "Birden çok dosya; ofsetler ve merkez dizin sırası `files` sırasıdır.",
    "file-count": "1 ve 1000 dosya geçerli; 0 ve 1001 dosya INVALID_INPUT.",
    "name-length": "UTF-8 ile 1 ve 255 baytlık ad geçerli (ASCII ve iki baytlık `ç` ile); 256 bayt INVALID_INPUT.",
    "empty-content": "Boş Base64 metni 0 baytlık üye verir (CRC 0, boyut 0).",
    "binary-content": "0x00–0xFF bütün bayt değerleri olduğu gibi saklanır.",
    "nested-path": "`/` ile ayrılmış çok bileşenli ad tek üye adıdır; dizin kaydı yazılmaz.",
    "utf8-name": "Türkçe ve dört baytlık karakterli adlar UTF-8 baytlarıyla yazılır; ad uzunluğu bayt sayısıdır.",
    "dot-components": "`.a`, `...`, `a..b` bileşenleri geçerli; yalnız `.` ve `..` bileşeni INVALID_INPUT.",
    "file-order": "Üyeler sıralanmaz; `files` sırası korunur.",
    "names-bytewise": "Yineleme bayt bayt denetlenir: birleşik ve ayrışık `é` farklı adlardır; aynı bayt dizisi "
                      "INVALID_INPUT.",
    "control-range": "Yasak denetim kümesi U+0000–U+001F ve U+007F'tir; U+0080 ve U+00A0 geçerli, U+001F ve U+007F "
                     "INVALID_INPUT.",
}
ORNEK_GECERLI = "ornek-a-txt"
ORNEK_GECERSIZ = "name-dotdot"
OGRETI = ("Arşiv üç bölümden kurulur: her dosya için 30 baytlık yerel başlık + ad + içerik; aynı sırayla her dosya "
          "için 46 baytlık merkez dizin kaydı + ad; sonda 22 baytlık dizin sonu kaydı. Saat, tarih, sistem ve "
          "öznitelik alanları sabittir; bu yüzden aynı dosyalar her yerde aynı baytları verir. Ad kuralı zip-slip'i "
          "baştan engeller; tek bozuk ad ya da Base64 bütün isteği reddeder.")
KAYNAK = (
    "Görev kaynağı: Linear belgesi \"Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları "
    "(19 Ara 2026)\", işlev 35 (WinRAR / 7-Zip \"ZIP oluştur\"; açık karşılık CPython zipfile, PSF-2.0). Biçim "
    "referansı: PKWARE APPNOTE.TXT (.ZIP File Format Specification) §4.3 (yerel başlık, merkez dizin, dizin sonu "
    "kaydı) ve §4.4 (alanlar); Base64 için RFC 4648 §4.\n\n"
    "Bağımsız kıyas: beklenen arşiv baytları bu tanımdaki ayrı yazıcıyla (`struct` ve `zlib.crc32`, `zipfile` "
    "değil) sözleşmedeki alan alan tarife göre kurulur; sözleşmenin elle hesaplı örneği (110 bayt, CRC "
    "0xD8932AAC) ile karşılaştırıldı.")


# ---- bağımsız yazıcı (sözleşmedeki alan tarifi; zipfile kullanılmaz) --------------------------------------------
def b64(veri):
    return base64.b64encode(veri).decode("ascii")


def crc32(veri):
    return zlib.crc32(veri) & 0xFFFFFFFF


def arsiv(dosyalar):
    """dosyalar: [(ad metni, içerik baytları)] → sözleşmedeki stored ZIP baytları."""
    yerel, merkez = b"", b""
    for ad, veri in dosyalar:
        adb = ad.encode("utf-8")
        crc, ofset = crc32(veri), len(yerel)
        yerel += struct.pack("<4sHHHHHLLLHH", b"PK\x03\x04", 20, 0x0800, 0, 0x0000, 0x0021, crc, len(veri),
                             len(veri), len(adb), 0) + adb + veri
        merkez += struct.pack("<4sHHHHHHLLLHHHHHLL", b"PK\x01\x02", 0x0314, 20, 0x0800, 0, 0x0000, 0x0021, crc,
                              len(veri), len(veri), len(adb), 0, 0, 0, 0, 0x81A40000, ofset) + adb
    son = struct.pack("<4sHHHHLLH", b"PK\x05\x06", 0, 0, len(dosyalar), len(dosyalar), len(merkez), len(yerel), 0)
    return yerel + merkez + son


def girdi(dosyalar):
    return {"files": [{"name": ad, "content_base64": b64(veri)} for ad, veri in dosyalar]}


def sonuc(dosyalar):
    return {"archive_base64": b64(arsiv(dosyalar))}


def ok(kimlik, case, covers, oracle, dosyalar):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle, "input": girdi(dosyalar),
            "expected": sonuc(dosyalar)}


def bad(kimlik, covers, giris):
    return {"id": kimlik, "case": "invalid", "covers": covers, "oracle": "sozlesme", "input": giris}


def tek(ad, b64metin="aGk="):
    return {"files": [{"name": ad, "content_base64": b64metin}]}


BIN_DOSYA = 1000
COK = [(f"f{i:03d}", b"") for i in range(BIN_DOSYA)]
AD255 = "a" * 251 + ".txt"
AD255_C = "ç" * 127 + "a"          # 254 + 1 = 255 bayt, 128 karakter
AD256_C = "ç" * 128                # 256 bayt, 128 karakter (şemanın maxLength'ini geçer)
AD255_YOL = "/".join(["abcdefghijklmno"] * 16)  # 16 × 15 + 15 eğik çizgi = 255 bayt
TUM_BAYTLAR = bytes(range(256))
E_BIRLESIK = "caf\u00e9.txt"       # é = C3 A9
E_AYRISIK = "cafe\u0301.txt"       # e + U+0301 = 65 CC 81

BEKLENEN_MD = f"""# Önceden belirlenmiş beklenen sonuçlar

Hesap: her üye için yerel başlık 30 + n bayt (n = UTF-8 ad uzunluğu) + içerik; merkez dizin kaydı 46 + n bayt;
EOCD 22 bayt. Üye i'nin yerel ofseti önceki üyelerin (30 + n + boyut) toplamı; merkez dizin ofseti bütün yerel
bölümlerin toplamı; merkez dizin boyutu Σ(46 + n). Sabitler: sürüm 20 (`14 00`), bayrak `00 08`, yöntem `00 00`,
saat `00 00`, tarih `21 00`, yapan sürüm `14 03`, dış öznitelik `00 00 A4 81`. CRC-32 IEEE 802.3 (zlib.crc32).
Baytlar bu tanımdaki ayrı `struct` yazıcısıyla kurulur (SOURCE.md); `zipfile` kullanılmaz.

Varsayımlar: yok; her vektör sözleşmede açık yazılı bir kurala dayanır. Girdi sınırı (65.536 bayt JCS) yalnız
içerik boyutunu sınırlar; sözleşmede ayrıca içerik sınırı yoktur.

## single-file
`a.txt`, içerik `hi` (CRC 0xD8932AAC). Yerel 30 + 5 + 2 = 37 bayt (ofset 0); merkez dizin 46 + 5 = 51 bayt
(ofset 37); EOCD: kayıt 1/1, boyut 51, ofset 88, yorum 0. Toplam 110 bayt (sözleşme örneği).

## multi-file
`a.txt` (`hi`, 2 bayt), `b/c.txt` (`hello\\n`, 6 bayt), `bos.dat` (0 bayt). Yerel bölümler 37, 43, 37 bayt →
ofsetler 0, 37, 80; merkez dizin ofseti 117; merkez kayıtlar 51 + 53 + 53 = 157 bayt; EOCD kayıt 3/3, boyut
157, ofset 117. Toplam 117 + 157 + 22 = 296 bayt.

## file-count
1 dosya: single-file. 1000 dosya `f000`–`f999`, her biri 0 bayt: yerel 1000 × 34 = 34.000 bayt, merkez dizin
1000 × 50 = 50.000 bayt (ofset 34.000), EOCD kayıt 1000/1000; toplam 84.022 bayt. 0 ve 1001 dosya →
INVALID_INPUT.

## name-length
`{AD255[:3]}…` (251 × `a` + `.txt`, 255 bayt), içerik `x`: yerel 30 + 255 + 1 = 286, merkez 46 + 255 = 301,
toplam 609 bayt. 127 × `ç` + `a` (128 karakter, 254 + 1 = 255 bayt), içerik boş: yerel 285, merkez 301, toplam
608 bayt. 16 bileşenli 255 baytlık yol da geçerli (toplam 30 + 255 + 46 + 255 + 22 = 608). 128 × `ç` = 256 bayt
(128 karakter) → INVALID_INPUT; 256 ASCII bayt da INVALID_INPUT.

## empty-content
`bos.txt`, içerik `""`: CRC 0x00000000, boyutlar 0; yerel 37, merkez 53, toplam 112 bayt.

## binary-content
`veri.bin`, içerik 0x00..0xFF (256 bayt): CRC zlib.crc32 ile; yerel 30 + 8 + 256 = 294, merkez 54, toplam 370
bayt. İçerik baytları olduğu gibi yazılır.

## nested-path
`d1/d2/d3/dosya.txt` (`ic`): tek yerel başlık ve tek merkez kayıt; `d1/` gibi dizin kaydı yazılmaz. Ad 18 bayt:
yerel 50, merkez 64, toplam 136 bayt.

## utf8-name
`klasör/çizelge.txt` (18 karakter, 20 bayt: `ö`, `ç` 2'şer bayt) içerik `ab`: yerel 30 + 20 + 2 = 52;
`müzik/🎵.txt` (11 karakter, 15 bayt: `ü` 2, `🎵` 4 bayt) boş: yerel 45, ofset 52. Merkez 66 + 61 = 127 bayt
(ofset 97); toplam 97 + 127 + 22 = 246 bayt. Ad uzunluk alanı bayt sayısıdır; bayrak 0x0800 her üyede.

## dot-components
`.a`, `...`, `a..b/.c` adları geçerli (bileşenleri `.` ya da `..` değil), içerik boş; sırayla yazılır.

## file-order
`files` sırası `z.txt`, `a.txt`, `m.txt` → üyeler ve merkez kayıtlar aynı sırada (ofset 0, 37, 74); sıralama
yapılmaz.

## names-bytewise
`café.txt` birleşik (`63 61 66 C3 A9 …`, 9 bayt) ve ayrışık (`63 61 66 65 CC 81 …`, 10 bayt) iki ayrı üyedir.
Aynı ad iki kez (`a.txt`, `a.txt`) → INVALID_INPUT.

## control-range
`a\\u0080b.txt` (U+0080 = `C2 80`) ve `a\\u00a0b.txt` (U+00A0 = `C2 A0`) geçerli; denetim kümesi yalnız
U+0000–U+001F ve U+007F. U+001F, U+007F ve NUL içeren ad → INVALID_INPUT.

## Geçersizler
`files` boş, eksik, dizi değil; öğede `name` ya da `content_base64` eksik, fazla alan; kökte fazla alan; ad boş,
`../x`, `/x`, `a//b`, `a\\b`, `dir/`, `.`, `a/./b`; yinelenen ad; içerik `aGk` (dolgusuz), `aGl=`
(kanonik değil), boşluklu, satır sonlu, URL alfabesi (`-`, `_`), sayı → INVALID_INPUT.
"""

VEKTORLER = [
    ok("ornek-a-txt", "typical", ["single-file"], "single-file", [("a.txt", b"hi")]),
    ok("multi-file", "typical", ["empty-content", "multi-file", "nested-path"], "multi-file",
       [("a.txt", b"hi"), ("b/c.txt", b"hello\n"), ("bos.dat", b"")]),
    # sınırlar
    ok("file-count-max", "boundary", ["empty-content", "file-count"], "file-count", COK),
    bad("file-count-zero", ["file-count"], {"files": []}),
    bad("file-count-over", ["file-count"], girdi(COK + [("f1000", b"")])),
    ok("name-length-one", "boundary", ["name-length"], "name-length", [("x", b"1")]),
    ok("name-length-max-ascii", "boundary", ["name-length"], "name-length", [(AD255, b"x")]),
    ok("name-length-max-multibyte", "boundary", ["name-length", "utf8-name"], "name-length", [(AD255_C, b"")]),
    ok("name-length-max-path", "boundary", ["name-length", "nested-path"], "name-length", [(AD255_YOL, b"")]),
    bad("name-length-over-multibyte", ["name-length"], tek(AD256_C)),
    bad("name-length-over-ascii", ["name-length"], tek("b" * 256)),
    # uçlar
    ok("empty-content", "edge", ["empty-content"], "empty-content", [("bos.txt", b"")]),
    ok("binary-content", "edge", ["binary-content"], "binary-content", [("veri.bin", TUM_BAYTLAR)]),
    ok("nested-path", "edge", ["nested-path"], "nested-path", [("d1/d2/d3/dosya.txt", b"ic")]),
    ok("utf8-name", "edge", ["utf8-name"], "utf8-name",
       [("klasör/çizelge.txt", b"ab"), ("müzik/\U0001F3B5.txt", b"")]),
    ok("dot-components", "edge", ["dot-components"], "dot-components",
       [(".a", b""), ("...", b""), ("a..b/.c", b"")]),
    ok("file-order", "edge", ["file-order"], "file-order", [("z.txt", b"zz"), ("a.txt", b"aa"), ("m.txt", b"mm")]),
    ok("names-bytewise", "edge", ["names-bytewise", "utf8-name"], "names-bytewise",
       [(E_BIRLESIK, b"1"), (E_AYRISIK, b"2")]),
    ok("control-range-c1", "edge", ["control-range"], "control-range",
       [("a\u0080b.txt", b""), ("a\u00a0b.txt", b"")]),
    bad("control-us", ["control-range"], tek("a\u001fb.txt")),
    bad("control-del", ["control-range"], tek("a\u007fb.txt")),
    bad("control-nul", ["control-range"], tek("a\u0000b.txt")),
    bad("duplicate-name", ["names-bytewise"],
        {"files": [{"name": "a.txt", "content_base64": "aGk="}, {"name": "a.txt", "content_base64": ""}]}),
    bad("dot-only", ["dot-components"], tek(".")),
    bad("dot-middle", ["dot-components"], tek("a/./b")),
    # ad kuralı (zip-slip)
    bad("name-dotdot", [], tek("../x")),
    bad("name-absolute", [], tek("/x")),
    bad("name-empty-component", [], tek("a//b")),
    bad("name-backslash", [], tek("a\\b")),
    bad("name-trailing-slash", [], tek("dir/")),
    bad("name-empty", [], tek("")),
    # Base64
    bad("base64-unpadded", [], tek("a.txt", "aGk")),
    bad("base64-noncanonical", [], tek("a.txt", "aGl=")),
    bad("base64-space", [], tek("a.txt", "aG k=")),
    bad("base64-newline", [], tek("a.txt", "aGk=\n")),
    bad("base64-urlsafe", [], tek("a.txt", "-_8=")),
    # şema
    bad("missing-files", [], {}),
    bad("files-not-array", [], {"files": {"name": "a.txt", "content_base64": "aGk="}}),
    bad("item-missing-name", [], {"files": [{"content_base64": "aGk="}]}),
    bad("item-missing-content", [], {"files": [{"name": "a.txt"}]}),
    bad("item-extra-field", [], {"files": [{"name": "a.txt", "content_base64": "aGk=", "mode": "0644"}]}),
    bad("extra-field", [], {**tek("a.txt"), "compression": "deflate"}),
    bad("content-not-string", [], {"files": [{"name": "a.txt", "content_base64": 1}]}),
]
