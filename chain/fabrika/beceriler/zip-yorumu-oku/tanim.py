import base64
import struct
import zlib

AD = "zip-yorumu-oku"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Read the archive comment (end of central directory comment) of a Base64 ZIP archive and return it as "
            "Base64 and, when the bytes are valid UTF-8, as text.")
GOVDE = (
    "Base64 olarak verilen ZIP arşivinin arşiv yorumunu (EOCD yorumu) okur.\n\n"
    "Girdi: `archive_base64`; tek alan, zorunlu. Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır "
    "sonu yok; kanonik olmalı (çözülüp yeniden kodlanınca aynı metin). Değilse girdi geçersizdir. Boş metin `\"\"` "
    "0 baytlık içeriktir.\n\n"
    "EOCD (imza `50 4B 05 06`, 22 bayt + yorum) dosyanın sonundan geriye aranır; geçerli kayıt, yorum uzunluğu "
    "alanı dosyanın sonuna tam oturan son kayıttır. Bulunamazsa ya da ZIP64 alanları (`FFFF`/`FFFFFFFF`) varsa "
    "geçersizdir. Merkez dizin okunmaz.\n\n"
    "Çıktı: `comment_base64` (yorum baytları, Base64) ve `comment_text` (yorum baytları geçerli UTF-8 ise çözülmüş "
    "metin, değilse `null`). Yorumsuz arşivde `\"\"` ve `\"\"`.\n\n"
    "Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Belirlenimlilik: zaman, "
    "saat dilimi, kullanıcı, izin ya da sistem bilgisi çıktıya girmez; aynı girdi her işletim sisteminde bayt bayt "
    "aynı çıktıyı verir.")

B64 = "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$"
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["archive_base64"],
    "description": "Yorumu okunacak ZIP arşivi, Base64.",
    "properties": {"archive_base64": {"type": "string", "pattern": B64}},
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["comment_base64", "comment_text"],
    "properties": {"comment_base64": {"type": "string", "pattern": B64},
                   "comment_text": {"type": ["string", "null"]}},
}
BOLUMLER = ["binary-comment", "no-comment", "text-comment"]
SINIRLAR = ["comment-length", "minimal-eocd"]
UCLAR = ["bom", "cd-not-read", "control-chars", "fake-eocd-fits", "fake-eocd-ignored", "invalid-utf8-forms",
         "utf8-multibyte"]
KAPSAM = {
    "no-comment": "Yorumsuz arşiv: `\"\"` ve `\"\"` (sözleşme örneği, 110 bayt).",
    "text-comment": "ASCII ve UTF-8 yorum: Base64 ve metin (sözleşme örneği `not`).",
    "binary-comment": "Geçerli UTF-8 olmayan yorum: Base64 dolu, `comment_text` null.",
    "comment-length": "Uzunluk alanı tam oturmalı: bir fazla ya da bir eksik → INVALID_INPUT; girdi sınırına sığan "
                      "en büyük yorum (49.112 bayt) geçerli.",
    "minimal-eocd": "22 baytlık tek EOCD geçerli; 21 bayt INVALID_INPUT.",
    "fake-eocd-fits": "Yorumun içinde dosya sonuna tam oturan ikinci EOCD imzası: son kayıt odur, onun yorumu okunur.",
    "fake-eocd-ignored": "Yorumdaki EOCD imzası sona oturmuyorsa atlanır; gerçek kaydın bütün yorumu okunur.",
    "invalid-utf8-forms": "Fazla uzun (`C0 80`), vekil (`ED A0 80`) ve yarım (`C3` sonda) diziler null verir.",
    "bom": "`EF BB BF` ile başlayan yorum geçerli UTF-8'dir; metin U+FEFF ile başlar.",
    "control-chars": "NUL ve diğer denetim baytları geçerli UTF-8'dir; metinde olduğu gibi kalır.",
    "cd-not-read": "Merkez dizin ofseti ve boyutu dosya dışında olsa da (ZIP64 değil) yorum okunur.",
    "utf8-multibyte": "İki, üç ve dört baytlık UTF-8 karakterler metne çözülür.",
}
ORNEK_GECERLI = "ornek-text-comment"
ORNEK_GECERSIZ = "not-zip"
OGRETI = ("Arşiv yorumu dosyanın en sonundadır: 22 baytlık dizin sonu kaydının son iki baytı yorumun uzunluğudur ve "
          "yorum dosyanın sonuna kadar sürer. Kayıt sondan geriye aranır; sonuna tam oturan ilk bulunan (dosyada en "
          "sondaki) kayıt geçerlidir. Yorum her zaman Base64 olarak verilir; metin yalnız baytlar geçerli UTF-8 ise "
          "verilir.")
KAYNAK = (
    "Görev kaynağı: Linear belgesi \"Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları "
    "(19 Ara 2026)\", işlev 50 (\"Arşiv yorumu oku / yaz\", CPython zipfile). Biçim referansı: PKWARE APPNOTE.TXT "
    "(.ZIP File Format Specification) §4.3.16 (end of central directory record); UTF-8 geçerliliği RFC 3629; "
    "Base64 RFC 4648 §4.\n\n"
    "Bağımsız kıyas: girdi arşivleri bu tanımdaki ayrı `struct` yazıcısıyla kurulur; beklenen yorum arşive konan "
    "bilinen baytlardır, metin bu baytların UTF-8 olarak elle belirlenmiş geçerliliğidir.")


# ---- bağımsız ZIP kurucu (PKWARE APPNOTE §4.3; zipfile kullanılmaz) ---------------------------------------------
def b64(veri):
    return base64.b64encode(veri).decode("ascii")


def crc32(veri):
    return zlib.crc32(veri) & 0xFFFFFFFF


def zip_kur(dosyalar, *, yorum=b"", eocd=None, sonek=b""):
    yerel, merkez = b"", b""
    for ad, veri in dosyalar:
        adb, crc, ofset = ad.encode("utf-8"), crc32(veri), len(yerel)
        yerel += struct.pack("<4sHHHHHLLLHH", b"PK\x03\x04", 20, 0x0800, 0, 0, 0x0021, crc, len(veri), len(veri),
                             len(adb), 0) + adb + veri
        merkez += struct.pack("<4sHHHHHHLLLHHHHHLL", b"PK\x01\x02", 0x0314, 20, 0x0800, 0, 0, 0x0021, crc, len(veri),
                              len(veri), len(adb), 0, 0, 0, 0, 0x81A40000, ofset) + adb
    a = {"disk": 0, "merkez_disk": 0, "bu_disk": len(dosyalar), "toplam": len(dosyalar), "boyut": len(merkez),
         "ofset": len(yerel), "yorum": len(yorum)}
    a.update(eocd or {})
    son = struct.pack("<4sHHHHLLH", b"PK\x05\x06", a["disk"], a["merkez_disk"], a["bu_disk"], a["toplam"],
                      a["boyut"], a["ofset"], a["yorum"])
    return yerel + merkez + son + yorum + sonek


def sahte_eocd(uzunluk):
    return struct.pack("<4sHHHHLLH", b"PK\x05\x06", 0, 0, 0, 0, 0, 0, uzunluk)


def gir(veri):
    return {"archive_base64": b64(veri)}


def yorum(baytlar, metin):
    return {"comment_base64": b64(baytlar), "comment_text": metin}


def ok(kimlik, case, covers, oracle, arsiv, beklenen):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle, "input": gir(arsiv), "expected": beklenen}


def bad(kimlik, covers, giris):
    return {"id": kimlik, "case": "invalid", "covers": covers, "oracle": "sozlesme", "input": giris}


A = [("a.txt", b"hi")]
ORNEK = zip_kur(A)                                                     # 110 bayt
TR = "Arşiv notu: çğıöşü İ € \U0001F4E6"
TR_B = TR.encode("utf-8")
BUYUK_N = 49112   # 22 + 49.112 = 49.134 bayt → Base64 65.512 karakter → girdi 65.533 bayt
BUYUK = (b"Beceri Fabrikasi arsiv yorumu satiri. " * 1300)[:BUYUK_N]
IC = b"ic yorum"
SAHTE_UYAN = b"onceki kisim " + sahte_eocd(len(IC)) + IC              # içteki kayıt sona tam oturur
SAHTE_UYMAYAN = b"x" + sahte_eocd(99) + b"y"                           # içteki kayıt oturmaz

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Girdi arşivleri bu tanımdaki ayrı yazıcıyla kuruldu (stored, sözleşmedeki alan tarifi). EOCD: `50 4B 05 06`,
disk 0, disk 0, kayıt, kayıt, boyut, ofset, yorum uzunluğu (küçük endian), sonra yorum baytları. Beklenen
`comment_base64` arşive konan yorum baytlarının Base64'ü; `comment_text` bu baytlar RFC 3629'a göre geçerli
UTF-8 ise metin, değilse null (elle belirlendi).

Varsayımlar: BOM (`EF BB BF`) geçerli UTF-8 baytıdır, atılmaz; metin U+FEFF ile başlar. Ulaşılamayan sınır:
65.535 baytlık yorum alanı sözleşmede geçerlidir ama böyle bir arşivin Base64'ü 65.536 baytlık girdi sınırını
aşar; ulaşılabilen en büyük yorum 49.112 bayttır.

## no-comment
Sözleşme örneği 110 bayt (EOCD son 22 bayt, yorum uzunluğu 0) → `""`, `""`.

## text-comment
110 baytlık arşiv, yorum `not` (uzunluk 3) → `bm90`, `not` (sözleşme örneği). Türkçe yorum `Arşiv notu: çğıöşü İ €
📦` (UTF-8 37 bayt) → metin aynen.

## binary-comment
Yorum `FF FE 00 01` → Base64 `//4AAQ==`, metin null.

## comment-length
Yorum `not`, uzunluk alanı 4 (bir fazla) ya da 2 (bir eksik) → hiçbir kayıt sona oturmaz → INVALID_INPUT. EOCD
sonrası fazladan `X` baytı da aynı. En büyük: 22 baytlık boş arşiv + 49.112 baytlık ASCII yorum (49.134 bayt,
Base64 65.512 karakter, girdi 65.533 bayt) → yorum aynen.

## minimal-eocd
22 bayt (`50 4B 05 06` + 18 sıfır) → `""`, `""`. 21 bayt (`50 4B 05 06` + 17 sıfır) → INVALID_INPUT.

## fake-eocd-fits
Gerçek EOCD yorumu (43 bayt): `onceki kisim ` + 22 baytlık ikinci EOCD (alanlar 0, yorum uzunluğu 8) + `ic yorum`.
İkinci kayıt dosyada daha sonra ve sona tam oturur → son kayıt odur → `ic yorum` (`aWMgeW9ydW0=`).

## fake-eocd-ignored
Gerçek yorum (24 bayt): `x` + ikinci EOCD imzası (yorum uzunluğu 99, sona oturmaz) + `y` → bütün 24 bayt yorumdur;
baytların hepsi ASCII (denetimler dahil) → metin aynen.

## invalid-utf8-forms
`61 C0 80` (fazla uzun), `61 ED A0 80` (vekil), `61 62 63 C3` (yarım) → metin null, Base64 dolu.

## bom
`EF BB BF 6E 6F 74` → metin `\\ufeffnot`.

## control-chars
`61 00 62 09 0A 7F` → metin `a\\u0000b\\t\\n\\u007f`.

## cd-not-read
`veri` (4 bayt) + EOCD (kayıt 5/5, boyut 1000, ofset 1000) + `yorum` → `eW9ydW0=`, `yorum`; merkez dizine bakılmaz.

## utf8-multibyte
Türkçe yorumda `ş` (2), `€` (3), `📦` (4 bayt) karakterleri metne çözülür.

## Geçersizler
ZIP olmayan metin, boş bayt dizisi, 21 bayt, EOCD sonrası fazladan bayt, ZIP64 kayıt sayısı `FFFF`, ZIP64 ofset
`FFFFFFFF`, kanonik olmayan ya da dolgusuz Base64, eksik alan, fazla alan, yanlış tip → INVALID_INPUT.
"""

VEKTORLER = [
    ok("ornek-no-comment", "typical", ["no-comment"], "no-comment", ORNEK, yorum(b"", "")),
    ok("ornek-text-comment", "typical", ["text-comment"], "text-comment", zip_kur(A, yorum=b"not"),
       yorum(b"not", "not")),
    ok("turkish-comment", "typical", ["text-comment", "utf8-multibyte"], "text-comment", zip_kur(A, yorum=TR_B),
       yorum(TR_B, TR)),
    ok("binary-comment", "typical", ["binary-comment"], "binary-comment", zip_kur(A, yorum=b"\xff\xfe\x00\x01"),
       yorum(b"\xff\xfe\x00\x01", None)),
    # sınırlar
    ok("minimal-eocd", "boundary", ["minimal-eocd", "no-comment"], "minimal-eocd", zip_kur([]), yorum(b"", "")),
    bad("minimal-eocd-short", ["minimal-eocd"], gir(b"PK\x05\x06" + bytes(17))),
    ok("comment-length-largest", "boundary", ["comment-length", "text-comment"], "comment-length",
       zip_kur([], yorum=BUYUK), yorum(BUYUK, BUYUK.decode("ascii"))),
    bad("comment-length-one-over", ["comment-length"], gir(zip_kur(A, yorum=b"not", eocd={"yorum": 4}))),
    bad("comment-length-one-under", ["comment-length"], gir(zip_kur(A, yorum=b"not", eocd={"yorum": 2}))),
    bad("trailing-garbage", ["comment-length"], gir(ORNEK + b"X")),
    # uçlar
    ok("fake-eocd-fits", "edge", ["fake-eocd-fits"], "fake-eocd-fits", zip_kur(A, yorum=SAHTE_UYAN), yorum(IC, "ic yorum")),
    ok("fake-eocd-ignored", "edge", ["fake-eocd-ignored"], "fake-eocd-ignored", zip_kur(A, yorum=SAHTE_UYMAYAN),
       yorum(SAHTE_UYMAYAN, SAHTE_UYMAYAN.decode("ascii"))),
    ok("utf8-overlong", "edge", ["invalid-utf8-forms"], "invalid-utf8-forms", zip_kur(A, yorum=b"a\xc0\x80"),
       yorum(b"a\xc0\x80", None)),
    ok("utf8-surrogate", "edge", ["invalid-utf8-forms"], "invalid-utf8-forms", zip_kur(A, yorum=b"a\xed\xa0\x80"),
       yorum(b"a\xed\xa0\x80", None)),
    ok("utf8-truncated", "edge", ["invalid-utf8-forms"], "invalid-utf8-forms", zip_kur(A, yorum=b"abc\xc3"),
       yorum(b"abc\xc3", None)),
    ok("bom", "edge", ["bom"], "bom", zip_kur(A, yorum=b"\xef\xbb\xbfnot"), yorum(b"\xef\xbb\xbfnot", "\ufeffnot")),
    ok("control-chars", "edge", ["control-chars"], "control-chars", zip_kur(A, yorum=b"a\x00b\t\n\x7f"),
       yorum(b"a\x00b\t\n\x7f", "a\u0000b\t\n\u007f")),
    ok("cd-not-read", "edge", ["cd-not-read"], "cd-not-read",
       b"veri" + struct.pack("<4sHHHHLLH", b"PK\x05\x06", 0, 0, 5, 5, 1000, 1000, 5) + b"yorum",
       yorum(b"yorum", "yorum")),
    # geçersizler
    bad("not-zip", [], gir(b"bu bir zip degil")),
    bad("empty-bytes", [], {"archive_base64": ""}),
    bad("zip64-count", [], gir(zip_kur(A, eocd={"bu_disk": 0xFFFF, "toplam": 0xFFFF}))),
    bad("zip64-offset", [], gir(zip_kur(A, eocd={"ofset": 0xFFFFFFFF}))),
    bad("base64-noncanonical", [], {"archive_base64": b64(ORNEK)[:-2] + "Z="}),
    bad("base64-unpadded", [], {"archive_base64": b64(ORNEK)[:-1]}),
    bad("missing-field", [], {}),
    bad("extra-field", [], {**gir(ORNEK), "encoding": "utf-8"}),
    bad("wrong-type", [], {"archive_base64": ["UEsFBg=="]}),
]
