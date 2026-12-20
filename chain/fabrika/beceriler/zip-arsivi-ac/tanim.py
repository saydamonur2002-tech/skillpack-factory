import base64
import struct
import zlib

AD = "zip-arsivi-ac"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Extract the files of a Base64 ZIP archive (stored or deflate entries) and return each file with its "
            "name and Base64 content, rejecting path traversal, encryption and more than 1 MiB in total.")
GOVDE = (
    "Base64 olarak verilen bir ZIP arşivinin dosyalarını açar ve her dosyayı adı ve Base64 içeriğiyle verir.\n\n"
    "Girdi: `archive_base64`; tek alan, zorunlu. Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır "
    "sonu yok; kanonik olmalı (çözülüp yeniden kodlanınca aynı metin). Değilse girdi geçersizdir. Boş metin `\"\"` "
    "0 baytlık içeriktir.\n\n"
    "ZIP okuma kuralı: merkez dizin sonu kaydı (EOCD, imza `50 4B 05 06`) dosyanın sonundan geriye aranır; geçerli "
    "kayıt, yorum uzunluğu alanı dosyanın sonuna tam oturan son kayıttır. Disk numaraları 0, kayıt sayıları eşit "
    "olmalı; ZIP64 (sayı ya da ofset alanı `FFFF`/`FFFFFFFF`) desteklenmez ve geçersizdir. Merkez dizin kayıtları "
    "(imza `50 4B 01 02`) sırayla okunur; her kaydın gösterdiği yerel başlık (imza `50 4B 03 04`) okunur ve yerel "
    "başlıktaki ad merkez dizindeki adla bayt bayt aynı olmalıdır. Boyutlar ve CRC merkez dizinden alınır. Ad, "
    "bayrak bit 11 (0x0800) açıksa UTF-8, kapalıysa CP437 olarak çözülür.\n\n"
    "Desteklenen yöntemler 0 (stored) ve 8 (deflate); başka yöntem geçersizdir. Bayrak bit 0 (şifreli) açık kayıt "
    "geçersizdir. Adı `/` ile biten ve boyutu 0 olan kayıt dizin kaydıdır, çıktıya yazılmaz; adı `/` ile biten ama "
    "boyutu 0 olmayan kayıt geçersizdir. Dizin kaydı dışındaki her ad, sonundaki `/` olmadan, üye adı kuralına "
    "uymalıdır; uymayan (`../x`, `/x`, `a\\b`) ya da yinelenen ad geçersizdir.\n\n"
    "Üye adı (yol) kuralı: UTF-8 ile 1–255 bayt; `/` ile ayrılmış bileşenler; her bileşen boş değil, `.` ya da `..` "
    "değil; ad `/` ile başlamaz ve bitmez; ters eğik çizgi `\\`, NUL ve denetim karakterleri (U+0000–U+001F, "
    "U+007F) yok. Aynı ad (bayt bayt) iki kez geçemez. Bu kural yol dışına çıkmayı (zip-slip) engeller.\n\n"
    "Açılan içeriğin boyutu ve CRC-32'si merkez dizindekiyle aynı olmalıdır; değilse geçersizdir. Açılan bütün "
    "içeriklerin toplamı 1.048.576 baytı (1 MiB) aşarsa geçersizdir.\n\n"
    "Çıktı: `files`, her öğe `name` ve `content_base64`; sıra merkez dizin sırası. Dosyası olmayan (yalnız dizin "
    "kayıtlı ya da boş) arşivde `files` boş dizidir. Kurala uymayan tek bir alan ya da üye bütün girdiyi "
    "INVALID_INPUT yapar; kısmi sonuç yoktur. Belirlenimlilik: zaman, saat dilimi, kullanıcı, izin ya da sistem "
    "bilgisi çıktıya girmez; aynı girdi her işletim sisteminde bayt bayt aynı çıktıyı verir.")

B64 = "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$"
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["archive_base64"],
    "description": "Açılacak ZIP arşivi, Base64.",
    "properties": {"archive_base64": {"type": "string", "pattern": B64}},
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["files"],
    "properties": {"files": {"type": "array", "items": {
        "type": "object", "additionalProperties": False, "required": ["name", "content_base64"],
        "properties": {"name": {"type": "string", "minLength": 1},
                       "content_base64": {"type": "string", "pattern": B64}}}}},
}
BOLUMLER = ["deflate-entries", "stored-entries"]
SINIRLAR = ["empty-archive", "name-length", "total-size"]
UCLAR = ["archive-comment", "cd-order", "cp437-name", "data-descriptor", "directory-entry", "empty-file",
         "extra-fields", "prefix-data", "utf8-name"]
KAPSAM = {
    "stored-entries": "Yöntem 0 kayıtlar; sözleşme örneği (110 bayt, `a.txt`, `hi`).",
    "deflate-entries": "Yöntem 8 (ham deflate, RFC 1951) kayıtlar; stored ile karışık arşiv.",
    "empty-archive": "Yalnız 22 baytlık EOCD: `files` boş; yalnız dizin kayıtlı arşiv de boş.",
    "name-length": "255 baytlık ad geçerli; 256 bayt INVALID_INPUT; CP437 adda ölçü çözülmüş adın UTF-8 baytıdır.",
    "total-size": "1 MiB (1.048.576) toplamı aşan açık içerik INVALID_INPUT (tek kayıtta ve iki kayıt toplamında); "
                  "çıktı sınırına sığan en büyük içerik (393.162 bayt) geçerli.",
    "archive-comment": "EOCD yorumu (içinde `PK` baytları olsa da) çıktıyı etkilemez.",
    "cd-order": "Çıktı sırası merkez dizin sırasıdır, yerel başlık sırası değil.",
    "cp437-name": "Bayrak bit 11 kapalı ad CP437 ile çözülür (`0x87` → `ç`, `0x80` → `Ç`).",
    "data-descriptor": "Bayrak bit 3 ve yerel başlıkta sıfır CRC/boyut: değerler merkez dizinden alınır.",
    "directory-entry": "`/` ile biten 0 boyutlu kayıt yazılmaz; `/` ile biten dolu kayıt INVALID_INPUT.",
    "empty-file": "0 baytlık dosya `content_base64` `\"\"` ile yazılır.",
    "extra-fields": "Yerel ek alan, merkez ek alan ve merkez kayıt yorumu atlanarak veri ve sonraki kayıt bulunur.",
    "prefix-data": "Arşivin önünde 8 baytlık başka veri (kendi açılan arşiv kökü); ofsetler dosya başından.",
    "utf8-name": "Bayrak bit 11 açık Türkçe ad UTF-8 olarak çözülür.",
}
ORNEK_GECERLI = "ornek-stored"
ORNEK_GECERSIZ = "name-dotdot"
OGRETI = ("Arşiv sondan okunur: önce dizin sonu kaydı, oradan merkez dizin, her kayıttan yerel başlık ve veri. "
          "Merkez dizin tek doğruluk kaynağıdır (boyut, CRC, sıra); yerel başlık yalnız imzası ve adıyla doğrulanır. "
          "Açılan her içerik boyut ve CRC ile sınanır; tek bozuk, şifreli, desteklenmeyen ya da yol dışına çıkan "
          "kayıt bütün arşivi reddettirir. Sınır açık içerik toplamına uygulanır; sıkıştırılmış boyuta değil.")
KAYNAK = (
    "Görev kaynağı: Linear belgesi \"Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları "
    "(19 Ara 2026)\", işlev 36 (\"ZIP aç\"; not: zip-slip, şifreli kayıt ve 1 MiB üstü reddedilir). Biçim "
    "referansı: PKWARE APPNOTE.TXT (.ZIP File Format Specification) §4.3 ve §4.4; ham deflate RFC 1951; CP437 "
    "eşlemi APPNOTE Ek D; Base64 RFC 4648 §4.\n\n"
    "Bağımsız kıyas: girdi arşivleri bu tanımdaki ayrı `struct` yazıcısıyla alan alan kurulur; beklenen içerikler "
    "arşive konan bilinen baytlardır. Deflate verileri bir kez `zlib.compressobj` (wbits -15) ile üretilip sabit "
    "Base64 metni olarak bu tanıma yazıldı; böylece girdi zlib sürümünden bağımsızdır.")


# ---- bağımsız ZIP kurucu (PKWARE APPNOTE §4.3; zipfile kullanılmaz) ---------------------------------------------
def b64(veri):
    return base64.b64encode(veri).decode("ascii")


def crc32(veri):
    return zlib.crc32(veri) & 0xFFFFFFFF


def uye(ad, icerik=b"", *, veri=None, yontem=0, bayrak=0x0800, crc=None, boyut=None, sboyut=None, yerel_ad=None,
        yerel_ek=b"", merkez_ek=b"", merkez_yorum=b"", yerel_imza=b"PK\x03\x04", yerel_alanlar=None, sonek=b""):
    """icerik: açık baytlar (CRC ve boyut için); veri: arşive yazılan baytlar (stored'da icerik)."""
    adb = ad if isinstance(ad, bytes) else ad.encode("utf-8")
    veri = icerik if veri is None else veri
    u = {"ad": adb, "veri": veri, "yontem": yontem, "bayrak": bayrak,
         "crc": crc32(icerik) if crc is None else crc, "boyut": len(icerik) if boyut is None else boyut,
         "sboyut": len(veri) if sboyut is None else sboyut, "yerel_ad": adb if yerel_ad is None else yerel_ad,
         "yerel_ek": yerel_ek, "merkez_ek": merkez_ek, "merkez_yorum": merkez_yorum, "yerel_imza": yerel_imza,
         "sonek": sonek}
    u["yerel_alanlar"] = (u["crc"], u["sboyut"], u["boyut"]) if yerel_alanlar is None else yerel_alanlar
    return u


def zip_kur(uyeler, *, yorum=b"", onek=b"", sira=None, merkez_imza=b"PK\x01\x02", eocd=None, sonek=b""):
    govde, ofsetler = bytearray(onek), []
    for u in uyeler:
        ofsetler.append(len(govde))
        crc, sb, b = u["yerel_alanlar"]
        govde += struct.pack("<4sHHHHHLLLHH", u["yerel_imza"], 20, u["bayrak"], u["yontem"], 0, 0x0021, crc, sb, b,
                             len(u["yerel_ad"]), len(u["yerel_ek"]))
        govde += u["yerel_ad"] + u["yerel_ek"] + u["veri"] + u["sonek"]
    sira = list(range(len(uyeler))) if sira is None else sira
    merkez = bytearray()
    for i in sira:
        u = uyeler[i]
        merkez += struct.pack("<4sHHHHHHLLLHHHHHLL", merkez_imza, 0x0314, 20, u["bayrak"], u["yontem"], 0, 0x0021,
                              u["crc"], u["sboyut"], u["boyut"], len(u["ad"]), len(u["merkez_ek"]),
                              len(u["merkez_yorum"]), 0, 0, 0x81A40000, ofsetler[i])
        merkez += u["ad"] + u["merkez_ek"] + u["merkez_yorum"]
    a = {"disk": 0, "merkez_disk": 0, "bu_disk": len(sira), "toplam": len(sira), "boyut": len(merkez),
         "ofset": len(govde), "yorum": len(yorum)}
    a.update(eocd or {})
    son = struct.pack("<4sHHHHLLH", b"PK\x05\x06", a["disk"], a["merkez_disk"], a["bu_disk"], a["toplam"],
                      a["boyut"], a["ofset"], a["yorum"])
    return bytes(govde + merkez + son + yorum + sonek)


# Ham deflate (RFC 1951) sabitleri: bir kez zlib.compressobj(9, DEFLATED, -15) ile üretildi, burada donduruldu.
DEF_HELLO = base64.b64decode("y0jNyckHAA==")                       # b"hello"
DEF_HELLO3 = base64.b64decode("y0jNyclXyECQXAA=")                  # b"hello hello hello\n"
DEF_METIN = base64.b64decode("c0pNTi3KVHBLTCrKzE4szrRSSCwqzixTSEnNS81NVchNLcnL1FNwGlU1qmpYqQIA")
METIN = b"Beceri Fabrikasi: arsiv deneme metni. " * 20             # 760 bayt
DEF_FF_393162 = base64.b64decode("7cEBDQAAAMKg/qlvDwcU" + "A" * 506 + "Dwbw==")   # 393.162 × 0xFF
DEF_SIFIR_1048577 = base64.b64decode("7cExAQAAAMKg9U9tCF+g" + "A" * 1354 + "BOAw==")
DEF_SIFIR_524288 = base64.b64decode("7cGBAAAAAMOg+VPf4ARVAQ" + "A" * 675 + "HwD")
DEF_SIFIR_524289 = base64.b64decode("7cGBAAAAAMOg+VMf4QJVAQ" + "A" * 675 + "BwD")
BUYUK = 393162   # çıktı (JCS + LF) 524.286 bayt ≤ 524.288


def gir(veri):
    return {"archive_base64": b64(veri)}


def dosyalar(*ciftler):
    return {"files": [{"name": ad, "content_base64": b64(icerik)} for ad, icerik in ciftler]}


def ok(kimlik, case, covers, oracle, arsiv, beklenen):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle, "input": gir(arsiv), "expected": beklenen}


def bad(kimlik, covers, giris):
    return {"id": kimlik, "case": "invalid", "covers": covers, "oracle": "sozlesme", "input": giris}


ORNEK = zip_kur([uye("a.txt", b"hi")])   # 110 bayt
AD255 = "n" * 251 + ".txt"
CP437_255 = b"\x87" * 127 + b"a"           # 128 bayt; çözülmüş ad 127 × ç + a = 255 UTF-8 bayt
CP437_256 = b"\x87" * 128                  # 128 bayt; çözülmüş ad 256 UTF-8 bayt
DESC_CRC = crc32(b"hello hello hello\n")

BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Girdi arşivleri bu tanımdaki ayrı yazıcıyla kuruldu: yerel başlık 30 + ad + yerel ek + veri; merkez kayıt 46 + ad
+ ek + yorum (yapan sürüm 0x0314, dış öznitelik 0x81A40000); EOCD 22 + yorum. Aksi yazılmadıkça bayrak 0x0800,
saat 0, tarih 0x0021, CRC ve boyutlar doğru. Beklenen `files`, arşive konan açık baytların kendisidir (Base64).
Deflate verileri sabittir (SOURCE.md); `zlib` yalnız sabitleri bir kez üretmek ve CRC için kullanıldı.

Varsayımlar: CP437 adın 255 bayt sınırı, çözülmüş adın UTF-8 baytıyla ölçülür (kural "UTF-8 ile 1–255 bayt").

Ulaşılamayan sınır: toplamı tam 1.048.576 bayt olan arşiv geçerlidir ama çıktısı (Base64 ~1,4 MB) künyenin
524.288 baytlık çıktı sınırını aşar; başarı vektörü olamaz. Çıktı sınırına sığan en büyük içerik 393.162 bayttır
(Base64 524.216 karakter; zarf + LF ile 524.286 bayt). Sınırın hemen dışı 1.048.577 bayt INVALID_INPUT.

## stored-entries
Sözleşme örneği: 110 bayt (yerel 37, merkez 51 ofset 37, EOCD kayıt 1 boyut 51 ofset 88) → `a.txt`, `aGk=`.

## deflate-entries
`metin.txt`: 760 baytlık metin (`Beceri Fabrikasi: arsiv deneme metni. ` × 20), deflate 48 bayt; `merhaba.txt`:
`hello hello hello\\n` (18 bayt), deflate 11 bayt → iki dosya, merkez dizin sırasıyla. Karışık arşiv: stored
`a.txt` (`hi`) + deflate `b.txt` (`hello`, 7 bayt) → `aGk=`, `aGVsbG8=`.

## empty-archive
22 bayt: `50 4B 05 06` + 18 sıfır bayt → `files` []. Yalnız `d/` ve `d/e/` dizin kayıtlı arşiv → [].

## name-length
251 × `n` + `.txt` (255 bayt), içerik `x` → aynen. 256 baytlık ad → INVALID_INPUT. CP437 (bayrak 0): `0x87` × 127
+ `a` (128 ham bayt) → `ç` × 127 + `a` (255 UTF-8 bayt), geçerli; `0x87` × 128 → 256 UTF-8 bayt → INVALID_INPUT.

## total-size
`z.bin`, deflate 393.162 × 0xFF bayt (sabit, 397 bayt) → içerik 393.162 × 0xFF (Base64 `/` × 524.216). Tek kayıtta
1.048.577 sıfır bayt → INVALID_INPUT; iki kayıtta 524.288 + 524.289 = 1.048.577 → INVALID_INPUT (her kayıt
tek başına doğru CRC ve boyutta).

## archive-comment
110 baytlık arşive `arsiv notu PK` yorumu (13 bayt, uzunluk alanı 13) → çıktı yorumsuz arşivle aynı.

## cd-order
Yerel sıra `a.txt` (`1`), `b.txt` (`2`); merkez dizin sırası b, a → `files` [b.txt, a.txt].

## cp437-name
Bayrak 0: `87 6F 6B 2E 74 78 74` → `çok.txt`; `80 81 94 2E 74 78 74` → `Çüö.txt`. İçerikler `a`, `b`.

## data-descriptor
Bayrak 0x0808, yöntem 8, yerel CRC/boyut 0; veriden sonra `50 4B 07 08` + CRC + 11 + 18. Merkez dizinde doğru
değerler → `merhaba.txt`, `hello hello hello\\n`.

## directory-entry
`d/` (boyut 0) + `d/f.txt` (`x`) → yalnız `d/f.txt`. `d/` boyutu 1 → INVALID_INPUT.

## empty-file
`bos.txt` stored 0 bayt (CRC 0) + `a.txt` (`hi`) → `""` ve `aGk=`.

## extra-fields
Yerel ek alan `FE CA 04 00 01 02 03 04` (8 bayt), merkez ek alan `FE CA 00 00` (4 bayt), merkez yorum `not`;
iki kayıt `a.txt` (`hi`), `b.txt` (deflate `hello`) → içerikler aynen.

## prefix-data
`SFX-STUB` (8 bayt) + arşiv; yerel ofset 8, merkez dizin ofseti 8 + 37 = 45 → `a.txt`, `hi`.

## utf8-name
Bayrak 0x0800: `klasör/çizelge.txt` (20 bayt) içerik `tablo` → aynen.

## Geçersizler
ZIP olmayan metin, boş bayt dizisi, EOCD sonrası fazladan bayt, EOCD disk 1, kayıt sayıları 1/2, ZIP64 sayı
`FFFF`, ZIP64 ofset `FFFFFFFF`, merkez imza `50 4B 01 03`, yerel imza `50 4B 03 05`, yerel ad `b.txt` (merkez
`a.txt`), şifreli kayıt (bayrak 0x0801), yöntem 12, adlar `../evil`, `/x`, `a\\b`, yinelenen `a.txt`, CRC
uyuşmazlığı, deflate açık boyut 5 iken merkez 4, bozuk deflate (blok türü 3), kanonik olmayan Base64, eksik/fazla
alan, yanlış tip → INVALID_INPUT.
"""

VEKTORLER = [
    ok("ornek-stored", "typical", ["stored-entries"], "stored-entries", ORNEK, dosyalar(("a.txt", b"hi"))),
    ok("deflate-entries", "typical", ["deflate-entries"], "deflate-entries",
       zip_kur([uye("metin.txt", METIN, veri=DEF_METIN, yontem=8),
                uye("merhaba.txt", b"hello hello hello\n", veri=DEF_HELLO3, yontem=8)]),
       dosyalar(("metin.txt", METIN), ("merhaba.txt", b"hello hello hello\n"))),
    ok("mixed-methods", "typical", ["deflate-entries", "stored-entries"], "deflate-entries",
       zip_kur([uye("a.txt", b"hi"), uye("b.txt", b"hello", veri=DEF_HELLO, yontem=8)]),
       dosyalar(("a.txt", b"hi"), ("b.txt", b"hello"))),
    # sınırlar
    ok("empty-archive", "boundary", ["empty-archive"], "empty-archive", zip_kur([]), {"files": []}),
    ok("directories-only", "boundary", ["directory-entry", "empty-archive"], "empty-archive",
       zip_kur([uye("d/"), uye("d/e/")]), {"files": []}),
    ok("name-length-max", "boundary", ["name-length"], "name-length", zip_kur([uye(AD255, b"x")]),
       dosyalar((AD255, b"x"))),
    bad("name-length-over", ["name-length"], gir(zip_kur([uye("n" * 252 + ".txt", b"x")]))),
    ok("cp437-name-length-max", "boundary", ["cp437-name", "name-length"], "name-length",
       zip_kur([uye(CP437_255, b"", bayrak=0)]), dosyalar(("ç" * 127 + "a", b""))),
    bad("cp437-name-length-over", ["cp437-name", "name-length"], gir(zip_kur([uye(CP437_256, b"", bayrak=0)]))),
    ok("total-size-largest-output", "boundary", ["deflate-entries", "total-size"], "total-size",
       zip_kur([uye("z.bin", b"\xff" * BUYUK, veri=DEF_FF_393162, yontem=8)]), dosyalar(("z.bin", b"\xff" * BUYUK))),
    bad("total-size-over-single", ["total-size"],
        gir(zip_kur([uye("z.bin", bytes(1048577), veri=DEF_SIFIR_1048577, yontem=8)]))),
    bad("total-size-over-sum", ["total-size"],
        gir(zip_kur([uye("y.bin", bytes(524288), veri=DEF_SIFIR_524288, yontem=8),
                     uye("z.bin", bytes(524289), veri=DEF_SIFIR_524289, yontem=8)]))),
    # uçlar
    ok("archive-comment", "edge", ["archive-comment"], "archive-comment",
       zip_kur([uye("a.txt", b"hi")], yorum=b"arsiv notu PK"), dosyalar(("a.txt", b"hi"))),
    ok("cd-order", "edge", ["cd-order"], "cd-order", zip_kur([uye("a.txt", b"1"), uye("b.txt", b"2")], sira=[1, 0]),
       dosyalar(("b.txt", b"2"), ("a.txt", b"1"))),
    ok("cp437-name", "edge", ["cp437-name"], "cp437-name",
       zip_kur([uye(b"\x87ok.txt", b"a", bayrak=0), uye(b"\x80\x81\x94.txt", b"b", bayrak=0)]),
       dosyalar(("çok.txt", b"a"), ("Çüö.txt", b"b"))),
    ok("data-descriptor", "edge", ["data-descriptor", "deflate-entries"], "data-descriptor",
       zip_kur([uye("merhaba.txt", b"hello hello hello\n", veri=DEF_HELLO3, yontem=8, bayrak=0x0808,
                    yerel_alanlar=(0, 0, 0), sonek=struct.pack("<4sLLL", b"PK\x07\x08", DESC_CRC, 11, 18))]),
       dosyalar(("merhaba.txt", b"hello hello hello\n"))),
    ok("directory-entry", "edge", ["directory-entry"], "directory-entry",
       zip_kur([uye("d/"), uye("d/f.txt", b"x")]), dosyalar(("d/f.txt", b"x"))),
    bad("directory-nonzero", ["directory-entry"], gir(zip_kur([uye("d/", b"x")]))),
    ok("empty-file", "edge", ["empty-file"], "empty-file", zip_kur([uye("bos.txt"), uye("a.txt", b"hi")]),
       dosyalar(("bos.txt", b""), ("a.txt", b"hi"))),
    ok("extra-fields", "edge", ["extra-fields"], "extra-fields",
       zip_kur([uye("a.txt", b"hi", yerel_ek=b"\xfe\xca\x04\x00\x01\x02\x03\x04", merkez_ek=b"\xfe\xca\x00\x00",
                    merkez_yorum=b"not"),
                uye("b.txt", b"hello", veri=DEF_HELLO, yontem=8, yerel_ek=b"\xfe\xca\x04\x00\x01\x02\x03\x04",
                    merkez_ek=b"\xfe\xca\x00\x00", merkez_yorum=b"not")]),
       dosyalar(("a.txt", b"hi"), ("b.txt", b"hello"))),
    ok("prefix-data", "edge", ["prefix-data"], "prefix-data", zip_kur([uye("a.txt", b"hi")], onek=b"SFX-STUB"),
       dosyalar(("a.txt", b"hi"))),
    ok("utf8-name", "edge", ["utf8-name"], "utf8-name", zip_kur([uye("klasör/çizelge.txt", b"tablo")]),
       dosyalar(("klasör/çizelge.txt", b"tablo"))),
    # yapı
    bad("not-zip", [], gir(b"bu bir zip degil")),
    bad("empty-bytes", [], {"archive_base64": ""}),
    bad("trailing-garbage", [], gir(ORNEK + b"X")),
    bad("eocd-disk-nonzero", [], gir(zip_kur([uye("a.txt", b"hi")], eocd={"disk": 1, "merkez_disk": 1}))),
    bad("eocd-count-mismatch", [], gir(zip_kur([uye("a.txt", b"hi")], eocd={"toplam": 2}))),
    bad("zip64-count", [], gir(zip_kur([uye("a.txt", b"hi")], eocd={"bu_disk": 0xFFFF, "toplam": 0xFFFF}))),
    bad("zip64-offset", [], gir(zip_kur([uye("a.txt", b"hi")], eocd={"ofset": 0xFFFFFFFF}))),
    bad("cd-signature", [], gir(zip_kur([uye("a.txt", b"hi")], merkez_imza=b"PK\x01\x03"))),
    bad("local-signature", [], gir(zip_kur([uye("a.txt", b"hi", yerel_imza=b"PK\x03\x05")]))),
    bad("local-name-differs", [], gir(zip_kur([uye("a.txt", b"hi", yerel_ad=b"b.txt")]))),
    # kayıt
    bad("encrypted", [], gir(zip_kur([uye("a.txt", b"hi", veri=b"\x00" * 12 + b"hi", bayrak=0x0801)]))),
    bad("method-bzip2", [], gir(zip_kur([uye("a.txt", b"hi", yontem=12)]))),
    bad("name-dotdot", [], gir(zip_kur([uye("../evil", b"x")]))),
    bad("name-absolute", [], gir(zip_kur([uye("/x", b"x")]))),
    bad("name-backslash", [], gir(zip_kur([uye("a\\b", b"x")]))),
    bad("duplicate-name", [], gir(zip_kur([uye("a.txt", b"1"), uye("a.txt", b"2")]))),
    bad("crc-mismatch", [], gir(zip_kur([uye("a.txt", b"hi", crc=crc32(b"ho"))]))),
    bad("deflate-size-mismatch", [], gir(zip_kur([uye("b.txt", b"hello", veri=DEF_HELLO, yontem=8, boyut=4)]))),
    bad("deflate-corrupt", [], gir(zip_kur([uye("b.txt", b"hi", veri=b"\x07\x00", yontem=8)]))),
    # Base64 ve şema
    bad("base64-noncanonical", [], {"archive_base64": b64(ORNEK)[:-2] + "Z="}),
    bad("missing-field", [], {}),
    bad("extra-field", [], {**gir(ORNEK), "password": "x"}),
    bad("wrong-type", [], {"archive_base64": 110}),
]
