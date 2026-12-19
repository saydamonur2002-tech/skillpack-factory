import base64
import struct
import zlib

AD = "zip-butunluk-denetimi"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Test a Base64 ZIP archive without extracting it: report whether its structure is readable and, per "
            "central directory entry, the name, size, CRC-32 and an integrity status.")
GOVDE = (
    "Base64 olarak verilen bir ZIP arşivini açmadan önce sınar (WinRAR \"Test\"): yapı okunabiliyor mu, her kayıt "
    "açılıp CRC-32'si tutuyor mu; sonucu kayıt tablosu olarak verir.\n\n"
    "Girdi: `archive_base64`; tek alan, zorunlu. Base64 geçersizse girdi geçersizdir; Base64 geçerli ama arşiv "
    "bozuksa bu bir sonuçtur, hata değildir. Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu "
    "yok; kanonik olmalı (çözülüp yeniden kodlanınca aynı metin). Boş metin `\"\"` 0 baytlık içeriktir.\n\n"
    "ZIP okuma kuralı: merkez dizin sonu kaydı (EOCD, imza `50 4B 05 06`) dosyanın sonundan geriye aranır; geçerli "
    "kayıt, yorum uzunluğu alanı dosyanın sonuna tam oturan son kayıttır. Disk numaraları 0, kayıt sayıları eşit "
    "olmalı; ZIP64 (sayı ya da ofset alanı `FFFF`/`FFFFFFFF`) desteklenmez. Merkez dizin kayıtları (imza "
    "`50 4B 01 02`) sırayla okunur; her kaydın gösterdiği yerel başlık (imza `50 4B 03 04`) okunur ve yerel "
    "başlıktaki ad merkez dizindeki adla bayt bayt aynı olmalıdır. Boyutlar ve CRC merkez dizinden alınır. Ad, "
    "bayrak bit 11 (0x0800) açıksa UTF-8, kapalıysa CP437 olarak çözülür.\n\n"
    "Çıktı: `structure_ok`, `valid` ve `table` (`columns` [`name`, `size`, `crc32`, `status`]). Yapı okunamıyorsa "
    "(EOCD bulunamıyor, ZIP64, merkez dizin ya da yerel başlık imzası yanlış, ofset dosya dışında, yerel ad merkez "
    "dizindekiyle farklı, sayılar tutmuyor) `structure_ok` false, `valid` false, `rows` boş. Yapı okunuyorsa "
    "`structure_ok` true ve her merkez dizin kaydı için merkez dizin sırasıyla bir satır: `name` (çözülmüş ad), "
    "`size` (merkez dizindeki açık boyut, ondalık tam sayı metni), `crc32` (merkez dizindeki CRC, 8 haneli küçük "
    "harf onaltılık), `status`: `encrypted` (bayrak bit 0 açık, açılmaz), `unsupported_method` (yöntem 0 ya da 8 "
    "değil), `data_error` (açma başarısız, açık boyut ya da CRC-32 tutmuyor), `ok` (açıldı, boyut ve CRC tutuyor). "
    "Dizin kayıtları da (boyut 0) bu kurala göre sınanır. `valid`: `structure_ok` true ve bütün satırlar `ok`; "
    "kaydı olmayan geçerli arşivde `valid` true, `rows` boş. Ad kuralı (zip-slip) burada denetlenmez; ad olduğu "
    "gibi yazılır. Toplam açık boyut sınırı yoktur ama her kaydın merkez dizindeki boyutu 1.048.576 baytı aşarsa o "
    "satır açılmadan `data_error` olur.\n\n"
    "Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Belirlenimlilik: zaman, "
    "saat dilimi, kullanıcı, izin ya da sistem bilgisi çıktıya girmez; aynı girdi her işletim sisteminde bayt bayt "
    "aynı çıktıyı verir.")

B64 = "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$"
SUTUNLAR = ["name", "size", "crc32", "status"]
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["archive_base64"],
    "description": "Sınanacak ZIP arşivi, Base64.",
    "properties": {"archive_base64": {"type": "string", "pattern": B64}},
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["structure_ok", "valid", "table"],
    "properties": {
        "structure_ok": {"type": "boolean"},
        "valid": {"type": "boolean"},
        "table": {"type": "object", "additionalProperties": False, "required": ["columns", "rows"], "properties": {
            "columns": {"const": SUTUNLAR},
            "rows": {"type": "array", "items": {
                "type": "array", "minItems": 4, "maxItems": 4, "prefixItems": [
                    {"type": "string"},
                    {"type": "string", "pattern": "^(?:0|[1-9][0-9]*)$"},
                    {"type": "string", "pattern": "^[0-9a-f]{8}$"},
                    {"enum": ["data_error", "encrypted", "ok", "unsupported_method"]}]}}}},
    },
}
BOLUMLER = ["damaged-entries", "intact-archive", "unreadable-structure"]
SINIRLAR = ["empty-archive", "entry-size-limit", "short-input"]
UCLAR = ["cd-order", "cp437-name", "crc-leading-zero", "data-descriptor", "directory-entry", "names-unchecked",
         "no-total-limit", "prefix-data"]
KAPSAM = {
    "intact-archive": "Sağlam arşiv: bütün satırlar `ok`, `valid` true (sözleşme örneği; stored + deflate).",
    "damaged-entries": "Yapı sağlam, kayıtlar bozuk: içerik baytı değişmiş, şifreli, yöntem 12, CRC ve deflate "
                       "hataları; `valid` false.",
    "unreadable-structure": "Yapı okunamaz (imza, EOCD, ZIP64, ofset, ad, sayı): `structure_ok` false, `rows` boş; "
                            "hata değil, sonuç.",
    "empty-archive": "22 baytlık kayıtsız arşiv: `structure_ok` true, `valid` true, `rows` boş.",
    "entry-size-limit": "Merkez dizin boyutu 1.048.576 olan kayıt açılır (`ok`); 1.048.577 açılmadan `data_error`.",
    "short-input": "0 ve 21 bayt (EOCD sığmaz) → `structure_ok` false; Base64 geçerli olduğu için hata değil.",
    "cd-order": "Satır sırası merkez dizin sırasıdır.",
    "cp437-name": "Bayrak bit 11 kapalı ad CP437 ile çözülür.",
    "crc-leading-zero": "CRC 8 haneye sıfırla tamamlanır (`00314cf8`).",
    "data-descriptor": "Bayrak bit 3 ve yerel başlıkta sıfır alanlar: CRC ve boyut merkez dizinden.",
    "directory-entry": "`d/` (boyut 0, CRC 0) `ok`; CRC'si 0 olmayan boş dizin kaydı `data_error`.",
    "names-unchecked": "`../evil`, `/abs`, `a\\b` adları denetlenmez, olduğu gibi yazılır.",
    "no-total-limit": "İki adet 1.048.576 baytlık kayıt (toplam 2 MiB) ikisi de `ok`.",
    "prefix-data": "Arşivin önünde 8 bayt; ofsetler dosya başından, yapı sağlam.",
}
ORNEK_GECERLI = "ornek-intact"
ORNEK_GECERSIZ = "base64-noncanonical"
OGRETI = ("Önce yapı, sonra kayıtlar sınanır. Yapı bozuksa tablo boş kalır ve `structure_ok` false olur; bu bir "
          "sonuçtur. Yapı sağlamsa her merkez dizin kaydı kendi satırını alır: şifreli ve desteklenmeyen kayıtlar "
          "açılmaz, diğerleri açılıp merkez dizindeki boyut ve CRC ile karşılaştırılır. Arşiv yalnız bütün satırlar "
          "`ok` ise geçerlidir. Girdi hatası yalnız Base64 ve alan düzeyindedir.")
KAYNAK = (
    "Görev kaynağı: Linear belgesi \"Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları "
    "(19 Ara 2026)\", işlev 37 (WinRAR \"Test\"). Biçim referansı: PKWARE APPNOTE.TXT (.ZIP File Format "
    "Specification) §4.3 ve §4.4; ham deflate RFC 1951; Base64 RFC 4648 §4.\n\n"
    "Bağımsız kıyas: girdi arşivleri bu tanımdaki ayrı `struct` yazıcısıyla alan alan kurulur; her satırın beklenen "
    "durumu kurulurken bilerek konan bozulmadan (değişmiş bayt, bayrak, yöntem, yanlış CRC) elle belirlenir. Deflate "
    "verileri bir kez `zlib.compressobj` (wbits -15) ile üretilip sabit metin olarak yazıldı.")


# ---- bağımsız ZIP kurucu (PKWARE APPNOTE §4.3; zipfile kullanılmaz) ---------------------------------------------
def b64(veri):
    return base64.b64encode(veri).decode("ascii")


def crc32(veri):
    return zlib.crc32(veri) & 0xFFFFFFFF


def uye(ad, icerik=b"", *, veri=None, yontem=0, bayrak=0x0800, crc=None, boyut=None, sboyut=None, yerel_ad=None,
        yerel_ek=b"", yerel_imza=b"PK\x03\x04", yerel_alanlar=None, sonek=b"", ofset=None):
    adb = ad if isinstance(ad, bytes) else ad.encode("utf-8")
    veri = icerik if veri is None else veri
    u = {"ad": adb, "veri": veri, "yontem": yontem, "bayrak": bayrak,
         "crc": crc32(icerik) if crc is None else crc, "boyut": len(icerik) if boyut is None else boyut,
         "sboyut": len(veri) if sboyut is None else sboyut, "yerel_ad": adb if yerel_ad is None else yerel_ad,
         "yerel_ek": yerel_ek, "yerel_imza": yerel_imza, "sonek": sonek, "ofset": ofset}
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
                              u["crc"], u["sboyut"], u["boyut"], len(u["ad"]), 0, 0, 0, 0, 0x81A40000,
                              ofsetler[i] if u["ofset"] is None else u["ofset"])
        merkez += u["ad"]
    a = {"disk": 0, "merkez_disk": 0, "bu_disk": len(sira), "toplam": len(sira), "boyut": len(merkez),
         "ofset": len(govde), "yorum": len(yorum)}
    a.update(eocd or {})
    son = struct.pack("<4sHHHHLLH", b"PK\x05\x06", a["disk"], a["merkez_disk"], a["bu_disk"], a["toplam"],
                      a["boyut"], a["ofset"], a["yorum"])
    return bytes(govde + merkez + son + yorum + sonek)


# Ham deflate (RFC 1951) sabitleri: bir kez zlib.compressobj(9, DEFLATED, -15) ile üretildi, burada donduruldu.
DEF_HELLO = base64.b64decode("y0jNyckHAA==")                                       # b"hello"
DEF_SIFIR_1048576 = base64.b64decode("7cExAQAAAMKg9U9tCF+g" + "A" * 1355 + "+Aw==")
DEF_SIFIR_1048577 = base64.b64decode("7cExAQAAAMKg9U9tCF+g" + "A" * 1354 + "BOAw==")
MIB = 1048576


def gir(veri):
    return {"archive_base64": b64(veri)}


def satir(ad, boyut, crc, durum):
    return [ad, str(boyut), f"{crc:08x}", durum]


def tablo(yapi, satirlar):
    return {"structure_ok": yapi, "valid": yapi and all(s[3] == "ok" for s in satirlar),
            "table": {"columns": SUTUNLAR, "rows": satirlar}}


BOZUK = {"structure_ok": False, "valid": False, "table": {"columns": SUTUNLAR, "rows": []}}
CRC_HI = 0xD8932AAC
ORNEK = zip_kur([uye("a.txt", b"hi")])                                 # 110 bayt
ORNEK_BAYT = ORNEK[:36] + b"j" + ORNEK[37:]                            # ofset 36: içerik `hi` → `hj`
ORNEK_IMZA = b"XK\x03\x04" + ORNEK[4:]                                 # yerel imza bozuk


def ok(kimlik, case, covers, oracle, arsiv, beklenen):
    return {"id": kimlik, "case": case, "covers": covers, "oracle": oracle, "input": gir(arsiv), "expected": beklenen}


def yapi_bozuk(kimlik, arsiv, covers=("unreadable-structure",)):
    return ok(kimlik, "typical", list(covers), "unreadable-structure", arsiv, BOZUK)


def bad(kimlik, covers, giris):
    return {"id": kimlik, "case": "invalid", "covers": covers, "oracle": "sozlesme", "input": giris}


BEKLENEN_MD = """# Önceden belirlenmiş beklenen sonuçlar

Girdi arşivleri bu tanımdaki ayrı yazıcıyla kuruldu (yerel başlık 30 + ad + veri; merkez kayıt 46 + ad; EOCD 22).
Her satırın durumu, kurulurken bilerek yapılan değişiklikten elle belirlendi; `size` merkez dizindeki açık boyut,
`crc32` merkez dizindeki CRC (8 hane, küçük harf). Yapı bozuksa sonuç `{structure_ok:false, valid:false, rows:[]}`.
CRC değerleri zlib.crc32 (IEEE 802.3): `hi` d8932aac, `hello` 3610a686, `kayit-116` 00314cf8, boş içerik
00000000. 1.048.576 ve 1.048.577 sıfır baytın CRC'si zlib.crc32 ile; deflate verileri sabit (SOURCE.md).

Varsayımlar: yok. Kayıt durumları çakıştırılmadı (şifreli kayıt yöntem 0, desteklenmeyen kayıt şifresiz).

## intact-archive
Sözleşme örneği 110 bayt → `[a.txt, 2, d8932aac, ok]`, `valid` true. İki kayıt: stored `a.txt` (`hi`) ve
deflate `b.txt` (`hello`, 7 bayt) → ikisi `ok`; `klasör/çizelge.txt` (UTF-8 ad) `tablo` → `ok`.

## damaged-entries
110 baytlık örnekte ofset 36'daki bayt (`i` → `j`): yapı sağlam, CRC tutmaz → `[a.txt, 2, d8932aac, data_error]`, `valid`
false. Karışık arşiv: `ok.txt` ok; `sifreli.txt` bayrak 0x0801 → encrypted; `bzip.txt` yöntem 12 →
unsupported_method; `crc.txt` merkez CRC `ho`'nun CRC'si → data_error; `bozuk.txt` deflate blok türü 3 →
data_error; `boy.txt` deflate `hello` ama merkez boyut 4 → data_error.

## unreadable-structure
Yerel imza `XK 03 04`; ZIP olmayan metin; EOCD sonrası fazladan bayt; ZIP64 sayı `FFFF`; ZIP64 ofset `FFFFFFFF`;
merkez imza `50 4B 01 03`; yerel ad `b.txt` (merkez `a.txt`); merkez dizin ofseti 5000 (dosya 110 bayt);
yerel başlık ofseti 5000; kayıt sayıları 1 ve 2; EOCD 2 kayıt der ama merkez dizinde 1 kayıt var (ikinci kayıt
yerine EOCD imzası); EOCD disk 1 → hepsinde `structure_ok` false, `rows` [].

## empty-archive
22 bayt (`50 4B 05 06` + 18 sıfır) → `structure_ok` true, `valid` true, `rows` [].

## entry-size-limit
`m.bin` 1.048.576 sıfır bayt (deflate 1.033 bayt) → açılır, `ok`. `n.bin` 1.048.577 sıfır bayt, CRC ve veri
doğru → boyut sınırı aşıldığı için açılmadan `data_error`.

## short-input
Base64 `""` (0 bayt) ve `PK 05 06` + 17 sıfır (21 bayt) → EOCD sığmaz → `structure_ok` false.

## cd-order
Yerel sıra `a.txt`, `b.txt`; merkez sırası b, a → satırlar b, a.

## cp437-name
Bayrak 0: `87 6F 6B 2E 74 78 74` → `çok.txt`, içerik `a` → `[çok.txt, 1, e8b7be43, ok]`.

## crc-leading-zero
`k.txt` içerik `kayit-116` (9 bayt) → `[k.txt, 9, 00314cf8, ok]`.

## data-descriptor
Bayrak 0x0808, yöntem 8 (`hello`), yerel alanlar 0, veriden sonra `50 4B 07 08` tanımlayıcı → `ok`.

## directory-entry
`d/` boyut 0 CRC 0 → `[d/, 0, 00000000, ok]`; `e/` boyut 0, merkez CRC 12345678 → açılan 0 bayt CRC 0 →
`[e/, 0, 12345678, data_error]`.

## names-unchecked
`../evil`, `/abs`, `a\\b` adlı sağlam kayıtlar → üçü de `ok`, adlar olduğu gibi; `valid` true.

## no-total-limit
`m1.bin` ve `m2.bin`, her biri 1.048.576 sıfır bayt → iki satır `ok` (toplam sınırı yok).

## prefix-data
`SFX-STUB` (8 bayt) + 110 baytlık örnek (ofsetler 8'den) → `[a.txt, 2, d8932aac, ok]`.

## Geçersizler
Kanonik olmayan, dolgusuz, boşluklu Base64; eksik alan, fazla alan, yanlış tip → INVALID_INPUT.
"""

CRC_SIFIR_MIB = crc32(bytes(MIB))
CRC_SIFIR_MIB1 = crc32(bytes(MIB + 1))

VEKTORLER = [
    ok("ornek-intact", "typical", ["intact-archive"], "intact-archive", ORNEK,
       tablo(True, [satir("a.txt", 2, CRC_HI, "ok")])),
    ok("intact-mixed-methods", "typical", ["intact-archive"], "intact-archive",
       zip_kur([uye("a.txt", b"hi"), uye("b.txt", b"hello", veri=DEF_HELLO, yontem=8),
                uye("klasör/çizelge.txt", b"tablo")]),
       tablo(True, [satir("a.txt", 2, CRC_HI, "ok"), satir("b.txt", 5, crc32(b"hello"), "ok"),
                    satir("klasör/çizelge.txt", 5, crc32(b"tablo"), "ok")])),
    ok("ornek-byte-changed", "typical", ["damaged-entries"], "damaged-entries", ORNEK_BAYT,
       tablo(True, [satir("a.txt", 2, CRC_HI, "data_error")])),
    ok("mixed-statuses", "typical", ["damaged-entries"], "damaged-entries",
       zip_kur([uye("ok.txt", b"hi"),
                uye("sifreli.txt", b"hi", veri=b"\x00" * 12 + b"hi", bayrak=0x0801),
                uye("bzip.txt", b"hi", yontem=12),
                uye("crc.txt", b"hi", crc=crc32(b"ho")),
                uye("bozuk.txt", b"hi", veri=b"\x07\x00", yontem=8),
                uye("boy.txt", b"hello", veri=DEF_HELLO, yontem=8, boyut=4)]),
       tablo(True, [satir("ok.txt", 2, CRC_HI, "ok"), satir("sifreli.txt", 2, CRC_HI, "encrypted"),
                    satir("bzip.txt", 2, CRC_HI, "unsupported_method"),
                    satir("crc.txt", 2, crc32(b"ho"), "data_error"), satir("bozuk.txt", 2, CRC_HI, "data_error"),
                    satir("boy.txt", 4, crc32(b"hello"), "data_error")])),
    yapi_bozuk("ornek-signature-broken", ORNEK_IMZA),
    yapi_bozuk("not-zip", b"bu bir zip degil"),
    yapi_bozuk("trailing-garbage", ORNEK + b"X"),
    yapi_bozuk("zip64-count", zip_kur([uye("a.txt", b"hi")], eocd={"bu_disk": 0xFFFF, "toplam": 0xFFFF})),
    yapi_bozuk("zip64-offset", zip_kur([uye("a.txt", b"hi")], eocd={"ofset": 0xFFFFFFFF})),
    yapi_bozuk("cd-signature", zip_kur([uye("a.txt", b"hi")], merkez_imza=b"PK\x01\x03")),
    yapi_bozuk("local-name-differs", zip_kur([uye("a.txt", b"hi", yerel_ad=b"b.txt")])),
    yapi_bozuk("cd-offset-outside", zip_kur([uye("a.txt", b"hi")], eocd={"ofset": 5000})),
    yapi_bozuk("local-offset-outside", zip_kur([uye("a.txt", b"hi", ofset=5000)])),
    yapi_bozuk("count-mismatch", zip_kur([uye("a.txt", b"hi")], eocd={"toplam": 2})),
    yapi_bozuk("count-exceeds-records", zip_kur([uye("a.txt", b"hi")], eocd={"bu_disk": 2, "toplam": 2})),
    yapi_bozuk("eocd-disk-nonzero", zip_kur([uye("a.txt", b"hi")], eocd={"disk": 1, "merkez_disk": 1})),
    # sınırlar
    ok("empty-archive", "boundary", ["empty-archive"], "empty-archive", zip_kur([]), tablo(True, [])),
    ok("entry-size-at-limit", "boundary", ["entry-size-limit"], "entry-size-limit",
       zip_kur([uye("m.bin", bytes(MIB), veri=DEF_SIFIR_1048576, yontem=8)]),
       tablo(True, [satir("m.bin", MIB, CRC_SIFIR_MIB, "ok")])),
    ok("entry-size-over", "boundary", ["entry-size-limit"], "entry-size-limit",
       zip_kur([uye("n.bin", bytes(MIB + 1), veri=DEF_SIFIR_1048577, yontem=8)]),
       tablo(True, [satir("n.bin", MIB + 1, CRC_SIFIR_MIB1, "data_error")])),
    ok("short-input-empty", "boundary", ["short-input", "unreadable-structure"], "short-input", b"", BOZUK),
    ok("short-input-21", "boundary", ["short-input", "unreadable-structure"], "short-input",
       b"PK\x05\x06" + bytes(17), BOZUK),
    # uçlar
    ok("cd-order", "edge", ["cd-order"], "cd-order", zip_kur([uye("a.txt", b"1"), uye("b.txt", b"2")], sira=[1, 0]),
       tablo(True, [satir("b.txt", 1, crc32(b"2"), "ok"), satir("a.txt", 1, crc32(b"1"), "ok")])),
    ok("cp437-name", "edge", ["cp437-name"], "cp437-name", zip_kur([uye(b"\x87ok.txt", b"a", bayrak=0)]),
       tablo(True, [satir("çok.txt", 1, crc32(b"a"), "ok")])),
    ok("crc-leading-zero", "edge", ["crc-leading-zero"], "crc-leading-zero", zip_kur([uye("k.txt", b"kayit-116")]),
       tablo(True, [satir("k.txt", 9, 0x00314CF8, "ok")])),
    ok("data-descriptor", "edge", ["data-descriptor"], "data-descriptor",
       zip_kur([uye("b.txt", b"hello", veri=DEF_HELLO, yontem=8, bayrak=0x0808, yerel_alanlar=(0, 0, 0),
                    sonek=struct.pack("<4sLLL", b"PK\x07\x08", crc32(b"hello"), 7, 5))]),
       tablo(True, [satir("b.txt", 5, crc32(b"hello"), "ok")])),
    ok("directory-entry", "edge", ["directory-entry"], "directory-entry",
       zip_kur([uye("d/"), uye("e/", crc=0x12345678)]),
       tablo(True, [satir("d/", 0, 0, "ok"), satir("e/", 0, 0x12345678, "data_error")])),
    ok("names-unchecked", "edge", ["names-unchecked"], "names-unchecked",
       zip_kur([uye("../evil", b"x"), uye("/abs", b"y"), uye("a\\b", b"z")]),
       tablo(True, [satir("../evil", 1, crc32(b"x"), "ok"), satir("/abs", 1, crc32(b"y"), "ok"),
                    satir("a\\b", 1, crc32(b"z"), "ok")])),
    ok("no-total-limit", "edge", ["entry-size-limit", "no-total-limit"], "no-total-limit",
       zip_kur([uye("m1.bin", bytes(MIB), veri=DEF_SIFIR_1048576, yontem=8),
                uye("m2.bin", bytes(MIB), veri=DEF_SIFIR_1048576, yontem=8)]),
       tablo(True, [satir("m1.bin", MIB, CRC_SIFIR_MIB, "ok"), satir("m2.bin", MIB, CRC_SIFIR_MIB, "ok")])),
    ok("prefix-data", "edge", ["prefix-data"], "prefix-data", zip_kur([uye("a.txt", b"hi")], onek=b"SFX-STUB"),
       tablo(True, [satir("a.txt", 2, CRC_HI, "ok")])),
    # girdi hataları (yalnız Base64 ve alan düzeyi)
    bad("base64-noncanonical", [], {"archive_base64": b64(ORNEK)[:-2] + "Z="}),
    bad("base64-unpadded", [], {"archive_base64": b64(ORNEK)[:-1]}),
    bad("base64-space", [], {"archive_base64": b64(ORNEK)[:8] + " " + b64(ORNEK)[8:]}),
    bad("missing-field", [], {}),
    bad("extra-field", [], {**gir(ORNEK), "repair": True}),
    bad("wrong-type", [], {"archive_base64": None}),
]
