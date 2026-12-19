"""KUDÜS: tar-arsivi-ac 0.1.0 test tanımı.

Girdi arşivleri bu dosyadaki ayrı, küçük başlık yazıcısıyla (`_baslik`) sözleşmedeki ustar/v7 alan tarifine göre
bayt bayt kurulur; bozuk ya da özel başlıklar (tür, sayı alanı biçimi, sağlama toplamı) elle değiştirilir. Beklenen
dosya listesi her vektörde elle yazılmıştır; Base64 ayrı küçük kodlayıcıyla (`_b64`). Beceri kodu ve `tarfile`
kullanılmaz.
"""

AD = "tar-arsivi-ac"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "kismi"
ACIKLAMA = ("Open an uncompressed ustar or v7 TAR archive given as Base64 and return its regular files in archive "
            "order with safe relative names and Base64 content.")
GOVDE = (
    "Base64 olarak verilen sıkıştırmasız bir USTAR ya da eski (v7) TAR arşivinin normal dosyalarını açar, adı ve "
    "Base64 içeriğiyle verir.\n\n"
    "Girdi: `{\"archive_base64\": Base64}`; tek alan, zorunlu, başka alan yok.\n\n"
    "- Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı (çözülüp yeniden "
    "kodlanınca aynı metin). Değilse girdi geçersizdir. Boş metin `\"\"` 0 baytlık içeriktir.\n"
    "- Okuma: arşiv 512 baytlık bloklardır; toplam uzunluk 512'nin katı olmalıdır. Her başlıkta sağlama toplamı "
    "(chksum alanı sekiz boşluk sayılarak, işaretsiz bayt toplamı) alandaki sekizlik değere eşit olmalıdır. Sayısal "
    "alanlar (size, chksum) baştaki boşluklar atlanarak, NUL ya da boşlukla biten sekizlik rakamlar olarak okunur; "
    "ikili (base-256) kodlama geçersizdir.\n"
    "- Arşiv ilk tamamen sıfır blokta biter; sonrası okunmaz. Sıfır blok yoksa arşiv son blokta biter. İçeriği "
    "arşivin sonunu aşan üye geçersizdir.\n"
    "- `magic` `ustar` ise ad = `prefix` boş değilse `prefix + \"/\" + name`, değilse `name` (her alan ilk NUL'da "
    "biter). Değilse (v7) ad = `name`.\n"
    "- typeflag `0` ya da NUL: normal dosya, çıktıya yazılır. typeflag `5`: dizin, çıktıya yazılmaz (boyutu 0 "
    "olmalı). Öteki her tür (bağlantı `1` `2`, aygıt `3` `4` `6`, PAX `x` `g`, GNU `L` `K` ve diğerleri) "
    "geçersizdir.\n"
    "- Dizin adlarının sonundaki `/` atılır. Ad UTF-8 olarak çözülmelidir; normal dosya adı üye adı kuralına "
    "uymalıdır (baştaki `./` kabul edilmez): UTF-8 ile 1–255 bayt; `/` ile ayrılmış bileşenler; her bileşen boş "
    "değil, `.` ya da `..` değil; ad `/` ile başlamaz ve bitmez; `\\`, NUL ve denetim karakterleri (U+0000–U+001F, "
    "U+007F) yok. Aynı ad (bayt bayt) iki kez geçemez.\n"
    "- Açılan içeriklerin toplamı 1.048.576 baytı aşarsa geçersizdir.\n\n"
    "Çıktı: `{\"files\": [{\"name\": ad, \"content_base64\": Base64}, ...]}`; sıra arşiv sırası. Kurala uymayan tek "
    "bir alan ya da üye bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Aynı girdi her işletim sisteminde "
    "bayt bayt aynı çıktıyı verir.")
B64_DESEN = "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$"
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["archive_base64"],
    "description": "Sıkıştırmasız ustar ya da v7 TAR arşivinin Base64 metni.",
    "properties": {"archive_base64": {"type": "string", "pattern": B64_DESEN}},
}
SONUC_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["files"],
    "properties": {"files": {"type": "array", "items": {
        "type": "object", "additionalProperties": False, "required": ["name", "content_base64"],
        "properties": {"name": {"type": "string", "minLength": 1},
                       "content_base64": {"type": "string", "pattern": B64_DESEN}}}}},
}
BOLUMLER = ["ustar-archive", "v7-archive"]
SINIRLAR = ["block-alignment", "content-to-end", "joined-name-255", "name-field-100"]
UCLAR = ["directory-skipped", "empty-archive", "numeric-field-forms", "typeflag-nul", "unsigned-checksum",
         "v7-ignores-prefix", "zero-block-end"]
KAPSAM = {
    "ustar-archive": "ustar arşivi: sözleşme örneği (tar-arsivi-olustur'un 10240 baytlık `a.txt` arşivi) ve "
                     "`prefix` + `/` + `name` birleşimli üç üye.",
    "v7-archive": "magic alanı NUL olan eski v7 başlıkları; ad yalnız `name` alanından.",
    "name-field-100": "NUL'suz dolu 100 baytlık `name` alanı (ustar ve v7) tam okunur.",
    "joined-name-255": "154 baytlık `prefix` + `/` + 100 baytlık `name` = 255 bayt geçerli; 155 + 1 + 100 = 256 "
                       "bayt INVALID_INPUT.",
    "block-alignment": "512 baytlık tek başlıklı arşiv geçerli; 1025 ve 10239 baytlık arşiv INVALID_INPUT.",
    "content-to-end": "Sıfır bloksuz arşivde içerik son bayta kadar okunur; size 513 iken tek içerik bloğu varsa "
                      "INVALID_INPUT.",
    "zero-block-end": "İlk sıfır bloktan sonraki bozuk ve geçerli başlıklar okunmaz.",
    "empty-archive": "Yalnız sıfır bloklu arşiv ve 0 baytlık arşiv boş liste verir.",
    "typeflag-nul": "typeflag NUL normal dosyadır.",
    "directory-skipped": "typeflag `5`, boyut 0 dizin girdileri çıktıya yazılmaz.",
    "numeric-field-forms": "size ve chksum baştaki boşluklarla, NUL ya da boşluk sonlu, 5–11 haneli sekizlik "
                           "biçimlerde okunur.",
    "unsigned-checksum": "UTF-8 adlı başlıkta 0x80 üstü baytlar işaretsiz toplanır.",
    "v7-ignores-prefix": "v7 başlığında 345. ofsetteki baytlar ada katılmaz.",
}
KAPSANMAYAN = ("Kapsanmayan: açılan içerik toplamının 1.048.576 bayt sınırı. Sıkıştırmasız arşivde içerik "
               "arşivden küçüktür ve 65.536 baytlık girdi sınırı arşivi yaklaşık 49 KB ile sınırlar; bu sınır vektörle "
               "sınanamaz. Bu yüzden doğruluk düzeyi `kismi`.")
ORNEK_GECERLI = "single-block"
ORNEK_GECERSIZ = "content-overrun"
OGRETI = ("Arşiv 512 baytlık bloklar hâlinde baştan okunur; her başlığın sağlama toplamı tutmalı, içerik arşivin "
          "içinde kalmalıdır. İlk sıfır blok arşivin sonudur. Yalnız normal dosyalar verilir, dizinler atlanır, "
          "bağlantı, aygıt ve uzantı başlıkları ile yol dışına çıkabilecek adlar bütün girdiyi geçersiz kılar.")
KAYNAK = (
    "Kaynak: Linear belgesi \"Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları "
    "(19 Ara 2026)\", işlev 38 (\"TAR oluştur / aç\"; not: açarken `filter=\"data\"` güvenliği). Biçim: POSIX ustar "
    "başlığı (IEEE Std 1003.1, pax yardımcı programının ustar arşiv biçimi) ve eski v7 başlığı.\n\n"
    "Bağımsız kıyas: girdi arşivleri test tanımındaki ayrı başlık yazıcısıyla sözleşmedeki ofset:uzunluk tarifine "
    "göre kurulur, beklenen dosya listesi elle yazılır. Karşı sınama (pakete girmez): CPython `tarfile` 15 başarı "
    "vektörünün 13'ünde aynı normal dosyaları okudu. Farklar: v7 başlığında da `prefix` alanını ada katar "
    "(`gizli/kok.txt`; sözleşme v7'de yalnız `name`), 0 baytlık arşive `empty file` hatası verir. Sözleşme "
    "esastır.")

_ABC = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"


def _b64(veri):
    """RFC 4648 §4: 3 bayt → 4 karakter, eksik grup `=` ile."""
    parcalar = []
    for i in range(0, len(veri), 3):
        grup = veri[i:i + 3]
        sayi = int.from_bytes(grup + b"\0" * (3 - len(grup)), "big")
        harf = [_ABC[(sayi >> kay) & 63] for kay in (18, 12, 6, 0)]
        if len(grup) < 3:
            harf[len(grup) + 1:] = ["="] * (3 - len(grup))
        parcalar.append("".join(harf))
    return "".join(parcalar)


USTAR = b"ustar\0"
V7 = b"\0" * 6


def _baslik(ad, boyut=0, tur=b"0", prefix=b"", magic=USTAR, size_alani=None, chksum_yaz=None, ek=(), fark=0):
    """Sözleşmedeki başlık alanları. ad/prefix bayt. size_alani: 12 baytlık elle yazılmış size alanı.
    chksum_yaz: toplamdan 8 baytlık alan üreten işlev. ek: (ofset, bayt) elle eklenen baytlar. fark: toplamı
    bilerek bozmak için eklenen sayı."""
    h = bytearray(512)
    h[0:len(ad)] = ad
    h[100:108] = b"0000644\0"
    h[108:116] = b"0000000\0"
    h[116:124] = b"0000000\0"
    h[124:136] = size_alani if size_alani is not None else format(boyut, "o").rjust(11, "0").encode() + b"\0"
    h[136:148] = b"00000000000\0"
    h[148:156] = b" " * 8
    h[156:157] = tur
    h[257:263] = magic
    if magic == USTAR:
        h[263:265] = b"00"
        h[329:337] = b"0000000\0"
        h[337:345] = b"0000000\0"
        h[345:345 + len(prefix)] = prefix
    for ofset, bayt in ek:
        h[ofset:ofset + len(bayt)] = bayt
    toplam = sum(h) + fark
    h[148:156] = chksum_yaz(toplam) if chksum_yaz else format(toplam, "o").rjust(6, "0").encode() + b"\0 "
    assert len(h) == 512
    return bytes(h)


def _uye(ad, icerik=b"", **kw):
    ad = ad.encode("utf-8") if isinstance(ad, str) else ad
    kw.setdefault("boyut", len(icerik))
    return _baslik(ad, **kw) + icerik + b"\0" * (-len(icerik) % 512)


def _kapat(veri, kayit=True):
    """İki sıfır blok; kayit ise 10240'ın katına tamamlar."""
    veri += b"\0" * 1024
    return veri + (b"\0" * (-len(veri) % 10240) if kayit else b"")


def _girdi(veri):
    return {"archive_base64": _b64(veri)}


def _sonuc(*dosyalar):
    return {"files": [{"name": ad, "content_base64": _b64(icerik)} for ad, icerik in dosyalar]}


TUM = bytes(range(256))
X512 = b"x" * 512
A100 = "a" * 96 + ".txt"
B100 = "b" * 96 + ".txt"
P154 = "p" * 154
N100 = "n" * 96 + ".txt"
ORNEK = _kapat(_uye("a.txt", b"hi"))
COP = b"\xab" * 512

# (girdi arşivi, beklenen dosyalar, BEKLENEN_MD açıklaması) — başarı vektörleri
BASARI = {
    "ornek-a-txt": (ORNEK, [("a.txt", b"hi")],
                    "Sözleşme örneği: tar-arsivi-olustur'un `a.txt` = `hi` arşivi (10240 bayt: başlık, içerik "
                    "bloğu, 18 sıfır blok). size `00000000002` → 2 bayt `hi` = `aGk=`."),
    "ustar-prefix-multi": (
        _kapat(_uye("notlar/a.txt", b"merhaba\n") + _uye("b.bin", TUM, prefix=b"uzun/dizin") + _uye("c.txt")),
        [("notlar/a.txt", b"merhaba\n"), ("uzun/dizin/b.bin", TUM), ("c.txt", b"")],
        "Üç ustar üyesi: `notlar/a.txt` (prefix boş), prefix `uzun/dizin` + name `b.bin` → `uzun/dizin/b.bin` "
        "(0x00–0xFF), `c.txt` 0 bayt. Arşiv sırası korunur."),
    "v7-archive": (
        _kapat(_uye("eski.txt", b"v7 icerik", magic=V7) + _uye("alt/dosya.txt", b"\0\1\2", magic=V7), kayit=False),
        [("eski.txt", b"v7 icerik"), ("alt/dosya.txt", b"\0\1\2")],
        "İki v7 başlığı (magic 6 NUL, version NUL), ardından iki sıfır blok; 10240'a tamamlanmamış 3072 bayt."),
    "name-field-100": (
        _kapat(_uye(A100, b"u") + _uye(B100, b"v", magic=V7)),
        [(A100, b"u"), (B100, b"v")],
        "`a`×96 + `.txt` (ustar) ve `b`×96 + `.txt` (v7): 100 baytlık `name` alanında NUL yok, ad 100 bayt."),
    "joined-name-255": (
        _kapat(_uye(N100, b"w", prefix=P154.encode())),
        [(P154 + "/" + N100, b"w")],
        "prefix `p`×154 + `/` + name `n`×96 + `.txt` (100) = 255 bayt."),
    "single-block": (
        _uye("tek"),
        [("tek", b"")],
        "Yalnız 512 baytlık tek başlık (size 0), sıfır blok yok: arşiv son blokta biter."),
    "content-to-end": (
        _uye("dolu.bin", X512),
        [("dolu.bin", X512)],
        "Başlık + 512 baytlık içerik = 1024 bayt, sıfır blok yok; içerik arşivin son baytında biter."),
    "zero-block-end": (
        _uye("a.txt", b"hi") + b"\0" * 512 + COP + _uye("gizli.txt", b"okunmaz"),
        [("a.txt", b"hi")],
        "`a.txt`, bir sıfır blok, ardından sağlama toplamı tutmayan 0xAB bloğu ve geçerli `gizli.txt` başlığı: ilk "
        "sıfır blokta durulur, sonrası okunmaz."),
    "empty-archive-zero-blocks": (
        b"\0" * 10240, [],
        "10240 sıfır bayt: ilk blok sıfır, arşiv hemen biter → boş liste."),
    "empty-archive-no-bytes": (
        b"", [],
        "Base64 `\"\"` = 0 bayt: uzunluk 512'nin katı (0), blok yok → boş liste (yorum: sözleşmedeki 'sıfır blok "
        "yoksa son blokta biter' kuralının blok olmayan hâli)."),
    "typeflag-nul": (
        _kapat(_uye("nul.txt", b"eski tur", tur=b"\0")),
        [("nul.txt", b"eski tur")],
        "typeflag NUL (0x00): normal dosya."),
    "directory-skipped": (
        _kapat(_uye("d/", tur=b"5") + _uye("d/a.txt", b"ic") + _uye("d/e/", tur=b"5")),
        [("d/a.txt", b"ic")],
        "`d/` ve `d/e/` dizin girdileri (typeflag `5`, size 0) atlanır; yalnız `d/a.txt` verilir."),
    "numeric-field-forms": (
        _kapat(_uye("s1", b"ab", size_alani=b" " * 10 + b"2\0")
               + _uye("s2", b"abc", size_alani=b"00000000003 ",
                      chksum_yaz=lambda t: format(t, "o").rjust(7, "0").encode() + b"\0")
               + _uye("s3", b"abcd", size_alani=b" 4" + b"\0" * 10,
                      chksum_yaz=lambda t: b" " + format(t, "o").rjust(5, "0").encode() + b"\0 ")),
        [("s1", b"ab"), ("s2", b"abc"), ("s3", b"abcd")],
        "s1: size `" + " " * 10 + "2\\0` (10 boşluk, 2, NUL), chksum `%06o\\0 `. s2: size `00000000003 ` (boşluk "
        "sonlu), chksum `%07o\\0`. s3: size ` 4\\0…` (baştaki boşluk, 1 hane), chksum ` %05o\\0 `."),
    "unsigned-checksum": (
        _kapat(_uye("çay/şeker.txt", "tatlı".encode())),
        [("çay/şeker.txt", "tatlı".encode())],
        "Ad UTF-8 (`ç` C3 A7, `ş` C5 9F): 0x80 üstü baytlar işaretsiz toplanır (işaretli toplamda değer farklı "
        "olurdu). Ad UTF-8 olarak çözülür."),
    "v7-ignores-prefix": (
        _kapat(_uye("kok.txt", b"v7", magic=V7, ek=((345, b"gizli"),))),
        [("kok.txt", b"v7")],
        "v7 başlığı (magic NUL), 345. ofsette `gizli` baytları: v7'de ad yalnız `name` → `kok.txt`."),
}


def _md():
    import hashlib
    satirlar = [
        "# Önceden belirlenmiş beklenen sonuçlar", "",
        "Girdi arşivleri sözleşmedeki başlık tarifine göre ayrı yazıcıyla kurulur (mode `0000644\\0`, uid/gid "
        "`0000000\\0`, mtime `00000000000\\0`; ustar'da magic `ustar\\0`, version `00`, devmajor/devminor "
        "`0000000\\0`; v7'de magic ve version NUL). chksum, alan 8 boşlukken 512 baytın işaretsiz toplamıdır. "
        "Beklenen dosya listesi her bölümde elle yazılmıştır; içerik Base64 (RFC 4648 §4).", "",
        "Varsayımlar: `empty-archive-no-bytes` bölümündeki yorum. Erişilemeyen sınır: 1.048.576 baytlık açılan "
        "içerik toplamı (girdi en çok 65.536 bayt JSON, arşiv en çok ≈49 KB).", "",
    ]
    for kimlik, (veri, dosyalar, aciklama) in BASARI.items():
        satirlar += [f"## {kimlik}", "", aciklama, "",
                     f"Girdi arşivi {len(veri)} bayt, SHA-256 `{hashlib.sha256(veri).hexdigest()}`. Beklenen: "
                     + (", ".join(f"`{ad}` ({len(icerik)} bayt)" for ad, icerik in dosyalar) or "boş liste") + ".", ""]
    satirlar += ["## Geçersizler", "",
                 "Sağlama toplamı 1 fazla; typeflag `1`, `2`, `3`, `6`, `x`, `L`; boyutu 1 olan dizin; `../x`, `/etc/x`, "
                 "`./a.txt`, `a\\b`, 0xFF baytlı (UTF-8 olmayan) ad, U+0001 içeren ad, yinelenen `a.txt`; 256 "
                 "baytlık birleşik ad; base-256 (0x80 önekli) size; `9` içeren size; 1025 ve 10239 baytlık arşiv; "
                 "size 513 iken tek içerik bloğu; dolgusuz ya da kanonik olmayan Base64; eksik, fazla ya da yanlış "
                 "tipte alan → INVALID_INPUT.", ""]
    return "\n".join(satirlar)


BEKLENEN_MD = _md()

COVERS = {
    "ornek-a-txt": ("typical", ["ustar-archive"]),
    "ustar-prefix-multi": ("typical", ["ustar-archive"]),
    "v7-archive": ("typical", ["v7-archive"]),
    "name-field-100": ("boundary", ["name-field-100"]),
    "joined-name-255": ("boundary", ["joined-name-255"]),
    "single-block": ("boundary", ["block-alignment"]),
    "content-to-end": ("boundary", ["block-alignment", "content-to-end"]),
    "zero-block-end": ("edge", ["zero-block-end"]),
    "empty-archive-zero-blocks": ("edge", ["empty-archive"]),
    "empty-archive-no-bytes": ("edge", ["empty-archive"]),
    "typeflag-nul": ("edge", ["typeflag-nul"]),
    "directory-skipped": ("edge", ["directory-skipped"]),
    "numeric-field-forms": ("edge", ["numeric-field-forms"]),
    "unsigned-checksum": ("edge", ["unsigned-checksum"]),
    "v7-ignores-prefix": ("edge", ["v7-ignores-prefix"]),
}


def _gec(kimlik, veri, covers=None):
    girdi = veri if isinstance(veri, dict) else _girdi(veri)
    return {"id": kimlik, "case": "invalid", "covers": covers or [], "oracle": "sozlesme", "input": girdi}


ORNEK_B64 = _b64(ORNEK)
VEKTORLER = [
    {"id": k, "case": COVERS[k][0], "covers": COVERS[k][1], "oracle": k, "input": _girdi(veri),
     "expected": _sonuc(*dosyalar)} for k, (veri, dosyalar, _a) in BASARI.items()
] + [
    # sınırların dışı
    _gec("joined-name-256", _kapat(_uye(N100, b"w", prefix=b"p" * 155)), ["joined-name-255"]),
    _gec("length-1025", _uye("dolu.bin", X512) + b"\0", ["block-alignment"]),
    _gec("length-10239", ORNEK[:-1], ["block-alignment"]),
    _gec("content-overrun", _uye("tasan.bin", X512, boyut=513), ["content-to-end"]),
    # başlık kuralları
    _gec("bad-checksum", _kapat(_uye("a.txt", b"hi", fark=1))),
    _gec("hardlink", _kapat(_uye("a.txt") + _uye("b.txt", tur=b"1", ek=((157, b"a.txt"),)))),
    _gec("symlink", _kapat(_uye("a.txt", b"hi") + _uye("b.txt", tur=b"2", ek=((157, b"a.txt"),)))),
    _gec("char-device", _kapat(_uye("tty", tur=b"3"))),
    _gec("fifo", _kapat(_uye("boru", tur=b"6"))),
    _gec("pax-header", _kapat(_uye("PaxHeader/a.txt", b"16 path=a.txt\n", tur=b"x") + _uye("a.txt", b"hi"))),
    _gec("gnu-longname", _kapat(_uye("@LongLink", b"uzun.txt\0", tur=b"L") + _uye("uzun.txt", b"hi"))),
    _gec("directory-with-size", _kapat(_uye("d/", b"z", tur=b"5"))),
    _gec("size-base256", _kapat(_uye("a.txt", b"hi", size_alani=b"\x80" + b"\0" * 10 + b"\x02"))),
    _gec("size-non-octal", _kapat(_uye("a.txt", b"hi", size_alani=b"00000000009\0"))),
    # ad kuralı
    _gec("name-parent-dir", _kapat(_uye("../x", b"hi"))),
    _gec("name-absolute", _kapat(_uye("/etc/x", b"hi"))),
    _gec("name-dot-slash", _kapat(_uye("./a.txt", b"hi"))),
    _gec("name-backslash", _kapat(_uye("a\\b", b"hi"))),
    _gec("name-not-utf8", _kapat(_uye(b"\xff.txt", b"hi"))),
    _gec("name-control", _kapat(_uye("a\u0001b", b"hi"))),
    _gec("name-duplicate", _kapat(_uye("a.txt", b"1") + _uye("a.txt", b"2"))),
    # Base64 ve şema
    _gec("base64-non-canonical", {"archive_base64": ORNEK_B64[:-4] + "AB=="}),
    _gec("base64-unpadded", {"archive_base64": ORNEK_B64[:-2]}),
    _gec("missing-field", {}),
    _gec("extra-field", {"archive_base64": ORNEK_B64, "filter": "data"}),
    _gec("wrong-type", {"archive_base64": 10240}),
]
