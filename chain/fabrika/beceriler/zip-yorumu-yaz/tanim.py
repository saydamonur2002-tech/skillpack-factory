import base64
import struct
import zlib

AD = "zip-yorumu-yaz"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Replace the archive comment (end of central directory comment) of a Base64 ZIP archive with the given "
            "text while every byte before the comment length field stays unchanged.")
GOVDE = (
    "Base64 olarak verilen ZIP arşivinin arşiv yorumunu (EOCD yorumu) verilen metinle değiştirir; arşivin geri "
    "kalanı bayt bayt aynı kalır.\n\n"
    "Girdi: `archive_base64` ve `comment`; iki alan zorunlu, başka alan yok. `comment` UTF-8 ile 0–65535 bayt; boş "
    "metin yorumu siler. Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı "
    "(çözülüp yeniden kodlanınca aynı metin). Değilse girdi geçersizdir. Boş metin `\"\"` 0 baytlık içeriktir.\n\n"
    "EOCD (imza `50 4B 05 06`, 22 bayt + yorum) dosyanın sonundan geriye aranır; geçerli kayıt, yorum uzunluğu "
    "alanı dosyanın sonuna tam oturan son kayıttır. Bulunamazsa ya da ZIP64 alanları (`FFFF`/`FFFFFFFF`) varsa "
    "geçersizdir.\n\n"
    "Çıktı: `archive_base64`: eski arşivin EOCD'nin yorum uzunluğu alanına kadar olan baytları, yeni yorum "
    "uzunluğu (2 bayt küçük endian) ve yeni yorumun UTF-8 baytları.\n\n"
    "Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Belirlenimlilik: zaman, "
    "saat dilimi, kullanıcı, izin ya da sistem bilgisi çıktıya girmez; aynı girdi her işletim sisteminde bayt bayt "
    "aynı çıktıyı verir.")

B64 = "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$"
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["archive_base64", "comment"],
    "description": "ZIP arşivi (Base64) ve yeni arşiv yorumu (UTF-8 ile 0–65535 bayt).",
    "properties": {"archive_base64": {"type": "string", "pattern": B64},
                   "comment": {"type": "string", "maxLength": 65535}},
}
SONUC_SEMASI = {"type": "object", "additionalProperties": False, "required": ["archive_base64"],
                "properties": {"archive_base64": {"type": "string", "pattern": B64}}}
BOLUMLER = ["add-comment", "remove-comment", "replace-comment"]
SINIRLAR = ["comment-length", "minimal-eocd"]
UCLAR = ["control-chars", "eocd-like-new-comment", "fake-eocd-in-old-comment", "old-comment-binary", "prefix-data",
         "utf8-comment"]
KAPSAM = {
    "add-comment": "Yorumsuz arşive yorum: sözleşme örneği (110 bayt + `not` → 113 bayt).",
    "replace-comment": "Var olan yorum yenisiyle değişir; uzunluk alanı yeni bayt sayısıdır.",
    "remove-comment": "Boş `comment` yorumu siler; yorumsuz arşivde çıktı girdiyle aynı.",
    "comment-length": "Uzunluk UTF-8 baytıdır; girdi sınırına sığan en büyük yorum (65.470 bayt, girdi tam 65.536 "
                      "bayt) geçerli; 0 bayt geçerli.",
    "minimal-eocd": "22 baytlık tek EOCD'ye yorum yazılır; 21 bayt INVALID_INPUT.",
    "utf8-comment": "Türkçe ve dört baytlık karakterler: uzunluk alanı karakter değil bayt sayısıdır.",
    "control-chars": "LF, sekme ve NUL içeren yorum UTF-8 baytlarıyla aynen yazılır.",
    "fake-eocd-in-old-comment": "Eski yorumda sona tam oturan ikinci EOCD: son kayıt odur; gerçek EOCD ve eski "
                                "yorumun öncesi korunur, yalnız içteki kaydın yorumu değişir.",
    "eocd-like-new-comment": "Yeni yorum EOCD'ye benzeyen baytlar taşısa da çıktı kuralı mekaniktir.",
    "old-comment-binary": "UTF-8 olmayan eski yorum da silinip yenisi yazılır.",
    "prefix-data": "Arşivin önündeki baytlar, yerel başlıklar ve merkez dizin bayt bayt aynı kalır.",
}
ORNEK_GECERLI = "ornek-add-comment"
ORNEK_GECERSIZ = "not-zip"
OGRETI = ("Yorum yazmak arşivin yalnız son kısmını değiştirir: dizin sonu kaydı bulunur, onun ilk 20 baytına kadar "
          "her şey aynen kopyalanır, sonra yeni yorumun bayt uzunluğu ve yorumun kendisi eklenir. Merkez dizin ve "
          "dosyalar dokunulmaz. Uzunluk karakter değil UTF-8 baytıdır.")
KAYNAK = (
    "Görev kaynağı: Linear belgesi \"Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları "
    "(19 Ara 2026)\", işlev 50 (\"Arşiv yorumu oku / yaz\", CPython zipfile). Biçim referansı: PKWARE APPNOTE.TXT "
    "(.ZIP File Format Specification) §4.3.16 (end of central directory record); Base64 RFC 4648 §4.\n\n"
    "Bağımsız kıyas: girdi arşivleri bu tanımdaki ayrı `struct` yazıcısıyla kurulur; beklenen arşiv, EOCD'nin "
    "konumu kurulurken bilindiği için eski baytların ilgili ön kısmı + `struct` ile 2 baytlık uzunluk + yeni "
    "yorumun UTF-8 baytları olarak elle birleştirilir.")


# ---- bağımsız ZIP kurucu (PKWARE APPNOTE §4.3; zipfile kullanılmaz) ---------------------------------------------
def b64(veri):
    return base64.b64encode(veri).decode("ascii")


def crc32(veri):
    return zlib.crc32(veri) & 0xFFFFFFFF


def zip_kur(dosyalar, *, yorum=b"", onek=b"", eocd=None, sonek=b""):
    yerel, merkez = bytes(onek), b""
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


def yaz_beklenen(arsiv, eocd_konumu, yeni):
    """Kurulumdan bilinen EOCD konumu: ilk konum + 20 bayt aynen, sonra yeni uzunluk ve yeni yorum."""
    b = yeni.encode("utf-8")
    return {"archive_base64": b64(arsiv[:eocd_konumu + 20] + struct.pack("<H", len(b)) + b)}


def gir(arsiv, yorum_metni):
    return {"archive_base64": b64(arsiv), "comment": yorum_metni}


def ok(kimlik, case, covers, oracle, arsiv, yorum_metni, eocd_konumu):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle, "input": gir(arsiv, yorum_metni),
            "expected": yaz_beklenen(arsiv, eocd_konumu, yorum_metni)}


def bad(kimlik, covers, giris):
    return {"id": kimlik, "case": "invalid", "covers": covers, "oracle": "sozlesme", "input": giris}


A = [("a.txt", b"hi")]
ORNEK = zip_kur(A)                       # 110 bayt; EOCD ofset 88
ESKI = zip_kur(A, yorum=b"eski yorum")   # EOCD ofset 88
BOS = zip_kur([])                        # 22 bayt; EOCD ofset 0
EN_BUYUK = 65470                         # {"archive_base64":"<32>","comment":"<n>"} = 66 + n = 65.536 bayt
BUYUK = ("Beceri Fabrikasi arsiv yorumu satiri. " * 1800)[:EN_BUYUK]
TR = "Yorum: çğıöşü İ € \U0001F4E6"     # 19 karakter, 31 UTF-8 bayt
IC = b"ic"
SAHTE = b"onceki " + sahte_eocd(len(IC)) + IC        # eski yorum; içteki EOCD sona tam oturur
SAHTELI = zip_kur(A, yorum=SAHTE)                    # gerçek EOCD 88, içteki EOCD 88 + 22 + 7 = 117
ONEK = zip_kur([("a.txt", b"hi"), ("b/c.txt", b"veri")], onek=b"SFX-STUB", yorum=b"eski")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Girdi arşivleri bu tanımdaki ayrı yazıcıyla kuruldu; EOCD'nin konumu kurulumdan bilinir. Beklenen arşiv: eski
baytların [0, EOCD + 20) kısmı aynen + yeni yorumun UTF-8 bayt sayısı (2 bayt küçük endian) + yeni yorumun UTF-8
baytları. Uzunluklar elle sayıldı.

Ulaşılamayan sınır: 65.535 baytlık yorum geçerli, 65.536 bayt INVALID_INPUT olmalıdır; ama en küçük arşivle (22
bayt, Base64 32 karakter) girdi 66 + n bayttır; n = 65.470'te girdi tam 65.536 bayta ulaşır. Daha uzun yorum
INPUT_TOO_LARGE olur (INVALID_INPUT değil), bu yüzden 65.535 ve 65.536 bayt vektörle sınanamaz.

## add-comment
Sözleşme örneği: 110 baytlık arşiv (EOCD 88), `not` → ilk 108 bayt aynı, `03 00`, `6E 6F 74`: 113 bayt.

## replace-comment
110 + `eski yorum` (10 bayt, toplam 120) → yeni `yeni` → ilk 108 bayt + `04 00` + `yeni`: 114 bayt.

## remove-comment
120 baytlık arşiv, `comment` `""` → ilk 108 bayt + `00 00`: 110 bayt (yorumsuz örnekle aynı). Yorumsuz 110
baytlık arşive `""` → girdiyle aynı 110 bayt.

## comment-length
22 baytlık boş arşiv + 65.470 baytlık ASCII yorum → 20 bayt + `BE FF` + yorum: 65.492 bayt. Boş yorum: remove-comment.

## minimal-eocd
22 bayt (EOCD 0) + `x` → ilk 20 bayt + `01 00` + `x`: 23 bayt. 21 bayt → INVALID_INPUT.

## utf8-comment
`Yorum: çğıöşü İ € 📦` → 31 bayt, 19 karakter (`ç ğ ı ö ş ü İ` 2'şer, `€` 3, `📦` 4): ilk 108 bayt + `1F 00` + baytlar: 141 bayt.

## control-chars
`satir1\\nsatir2\\tson\\u0000` → 18 bayt: ilk 108 + `12 00` + baytlar: 128 bayt.

## fake-eocd-in-old-comment
110 + eski yorum (31 bayt: `onceki ` + ikinci EOCD (yorum uzunluğu 2) + `ic`). İçteki EOCD ofset 88 + 22 + 7 =
117'de ve sona oturur → son kayıt odur. Yeni yorum `yeni` → ilk 137 bayt (gerçek EOCD ve `onceki ` dahil) +
`04 00` + `yeni`: 143 bayt.

## eocd-like-new-comment
110 baytlık arşive yorum `PK\\u0005\\u0006` + 18 × `\\u0000` (22 bayt) → ilk 108 + `16 00` + 22 bayt: 132 bayt.

## old-comment-binary
110 + eski yorum `FF FE` (112 bayt) → `yeni` → ilk 108 + `04 00` + `yeni`: 114 bayt.

## prefix-data
`SFX-STUB` (8) + iki üye (`a.txt` 37, `b/c.txt` 41 bayt yerel) + merkez 51 + 53 + EOCD (ofset 190) + `eski` →
`son` → ilk 210 bayt aynen + `03 00` + `son`: 215 bayt.

## Geçersizler
ZIP olmayan metin, boş bayt dizisi, 21 bayt, EOCD sonrası fazladan bayt, ZIP64 kayıt sayısı `FFFF`, ZIP64 ofset
`FFFFFFFF`; `comment` eksik, sayı, null; `archive_base64` eksik; fazla alan; kanonik olmayan ya da dolgusuz Base64
→ INVALID_INPUT.
"""

VEKTORLER = [
    ok("ornek-add-comment", "typical", ["add-comment"], "add-comment", ORNEK, "not", 88),
    ok("replace-comment", "typical", ["replace-comment"], "replace-comment", ESKI, "yeni", 88),
    ok("remove-comment", "typical", ["comment-length", "remove-comment"], "remove-comment", ESKI, "", 88),
    ok("remove-comment-none", "typical", ["remove-comment"], "remove-comment", ORNEK, "", 88),
    # sınırlar
    ok("comment-length-largest", "boundary", ["add-comment", "comment-length"], "comment-length", BOS, BUYUK, 0),
    ok("minimal-eocd", "boundary", ["add-comment", "minimal-eocd"], "minimal-eocd", BOS, "x", 0),
    bad("minimal-eocd-short", ["minimal-eocd"], gir(b"PK\x05\x06" + bytes(17), "x")),
    # uçlar
    ok("utf8-comment", "edge", ["utf8-comment"], "utf8-comment", ORNEK, TR, 88),
    ok("control-chars", "edge", ["control-chars"], "control-chars", ORNEK, "satir1\nsatir2\tson\u0000", 88),
    ok("fake-eocd-in-old-comment", "edge", ["fake-eocd-in-old-comment"], "fake-eocd-in-old-comment", SAHTELI,
       "yeni", 117),
    ok("eocd-like-new-comment", "edge", ["eocd-like-new-comment"], "eocd-like-new-comment", ORNEK,
       "PK\u0005\u0006" + "\u0000" * 18, 88),
    ok("old-comment-binary", "edge", ["old-comment-binary", "replace-comment"], "old-comment-binary",
       zip_kur(A, yorum=b"\xff\xfe"), "yeni", 88),
    ok("prefix-data", "edge", ["prefix-data"], "prefix-data", ONEK, "son", 190),
    # geçersizler
    bad("not-zip", [], gir(b"bu bir zip degil", "not")),
    bad("empty-bytes", [], {"archive_base64": "", "comment": "not"}),
    bad("trailing-garbage", [], gir(ORNEK + b"X", "not")),
    bad("comment-length-field-wrong", [], gir(zip_kur(A, yorum=b"not", eocd={"yorum": 4}), "x")),
    bad("zip64-count", [], gir(zip_kur(A, eocd={"bu_disk": 0xFFFF, "toplam": 0xFFFF}), "x")),
    bad("zip64-offset", [], gir(zip_kur(A, eocd={"ofset": 0xFFFFFFFF}), "x")),
    bad("missing-comment", [], {"archive_base64": b64(ORNEK)}),
    bad("missing-archive", [], {"comment": "not"}),
    bad("comment-number", [], {"archive_base64": b64(ORNEK), "comment": 3}),
    bad("comment-null", [], {"archive_base64": b64(ORNEK), "comment": None}),
    bad("extra-field", [], {**gir(ORNEK, "not"), "encoding": "utf-8"}),
    bad("base64-noncanonical", [], {"archive_base64": b64(ORNEK)[:-2] + "Z=", "comment": "not"}),
    bad("base64-unpadded", [], {"archive_base64": b64(ORNEK)[:-1], "comment": "not"}),
]
