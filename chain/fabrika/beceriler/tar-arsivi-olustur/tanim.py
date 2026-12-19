"""KUDÜS: tar-arsivi-olustur 0.1.0 test tanımı.

Beklenen arşiv baytları bu dosyadaki ayrı, küçük USTAR yazıcısıyla (`_baslik`, `_arsiv`) sözleşmedeki alan alan
tarife göre kurulur; beceri kodu ve `tarfile` kullanılmaz. Uzun adların `prefix`/`name` bölmesi her vektörde elle
yazılmıştır (yazıcı bölme yapmaz). Base64 kodlaması da ayrı küçük kodlayıcıyla (`_b64`, RFC 4648 §4 tablosu).
"""

AD = "tar-arsivi-olustur"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "kismi"
ACIKLAMA = ("Build an uncompressed POSIX ustar TAR archive from named Base64 files with fixed, system-independent "
            "header fields and return the archive as Base64.")
GOVDE = (
    "Verilen dosyalardan sıkıştırmasız bir USTAR (POSIX.1-1988) TAR arşivi kurar ve Base64 olarak verir.\n\n"
    "Girdi: `{\"files\": [{\"name\": üye adı, \"content_base64\": Base64}, ...]}`; 1–1000 öğe, iki alan zorunlu, "
    "başka alan yok.\n\n"
    "- Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı (çözülüp yeniden "
    "kodlanınca aynı metin). Değilse girdi geçersizdir. Boş metin `\"\"` 0 baytlık içeriktir.\n"
    "- Üye adı (yol): UTF-8 ile 1–255 bayt; `/` ile ayrılmış bileşenler; her bileşen boş değil, `.` ya da `..` "
    "değil; ad `/` ile başlamaz ve bitmez; ters eğik çizgi `\\`, NUL ve denetim karakterleri (U+0000–U+001F, "
    "U+007F) yok. Aynı ad (bayt bayt) iki kez geçemez.\n"
    "- USTAR ad sınırı: UTF-8 ad 100 bayta sığarsa `name` alanına yazılır, `prefix` boş. Sığmazsa ad, `prefix` en "
    "çok 155 bayt ve `name` 1–100 bayt olacak biçimde bölünebildiği ilk (en soldaki) `/` işaretinden bölünür; bu "
    "`/` hiçbir alana yazılmaz. Hiçbir bölme uymazsa girdi geçersizdir.\n"
    "- İçerik boyutu en çok 8^11 − 1 bayttır.\n\n"
    "Arşiv: her üye için 512 baytlık başlık, ardından içerik, içerik 512'nin katına NUL ile tamamlanır. Başlık "
    "alanları (ofset:uzunluk): name 0:100 (NUL dolgu), mode 100:8 = `0000644\\0`, uid 108:8 = `0000000\\0`, gid "
    "116:8 = `0000000\\0`, size 124:12 = 11 haneli sekizlik + `\\0`, mtime 136:12 = `00000000000\\0`, chksum 148:8, "
    "typeflag 156:1 = `0`, linkname 157:100 NUL, magic 257:6 = `ustar\\0`, version 263:2 = `00`, uname 265:32 NUL, "
    "gname 297:32 NUL, devmajor 329:8 = `0000000\\0`, devminor 337:8 = `0000000\\0`, prefix 345:155 (NUL dolgu), "
    "500:12 NUL. Sağlama toplamı: chksum alanı sekiz boşluk sayılarak başlığın 512 baytının işaretsiz toplamı; 6 "
    "haneli sekizlik + `\\0` + boşluk. Üyelerden sonra iki adet 512 baytlık sıfır blok; bütün arşiv 10240 baytın "
    "katına sıfırla tamamlanır.\n\n"
    "Çıktı: `{\"archive_base64\": Base64}`. Kurala uymayan tek bir alan ya da üye bütün girdiyi INVALID_INPUT yapar; "
    "kısmi sonuç yoktur. Zaman, kullanıcı, izin ya da sistem bilgisi çıktıya girmez; aynı girdi her işletim "
    "sisteminde bayt bayt aynı arşivi verir.")
B64_DESEN = "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$"
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["files"],
    "description": "Arşive girecek dosyalar: 1–1000 öğe, her biri üye adı ve Base64 içerik.",
    "properties": {
        "files": {"type": "array", "minItems": 1, "maxItems": 1000, "items": {
            "type": "object", "additionalProperties": False, "required": ["name", "content_base64"],
            "properties": {"name": {"type": "string", "minLength": 1, "maxLength": 255},
                           "content_base64": {"type": "string", "pattern": B64_DESEN}}}},
    },
}
SONUC_SEMASI = {"type": "object", "additionalProperties": False, "required": ["archive_base64"],
                "properties": {"archive_base64": {"type": "string", "minLength": 1, "pattern": B64_DESEN}}}
BOLUMLER = ["multi-file", "single-file"]
SINIRLAR = ["content-block-padding", "member-count", "name-255-bytes", "name-field-100", "prefix-155",
            "record-padding"]
UCLAR = ["bytewise-names", "empty-content", "member-order", "split-leftmost", "utf8-name-bytes"]
KAPSAM = {
    "single-file": "Tek üye (sözleşme örneği `a.txt` = `hi`): 10240 baytlık arşiv, size alanı `00000000002`.",
    "multi-file": "Alt dizinli adlar, ikili içerik ve boş içerikle üç üye.",
    "member-count": "1 üye geçerli; 0 ve 1001 üye INVALID_INPUT. 1000 üyeli başarı vektörü yok: en küçük 1000 "
                    "üyeli arşiv 522240 bayt, Base64'ü 524.288 baytlık çıktı sınırını aşar.",
    "name-field-100": "100 baytlık ad `name` alanını NUL'suz doldurur; 101 baytlık `/`'sız ad INVALID_INPUT.",
    "prefix-155": "155 baytlık `prefix` geçerli; tek bölme yeri 156 baytlık `prefix` veriyorsa INVALID_INPUT.",
    "name-255-bytes": "255 baytlık ad (155 + `/` + 99) geçerli; 256 bayt, USTAR'a sığsa da INVALID_INPUT.",
    "content-block-padding": "511, 512 ve 513 baytlık içerik 1, 1 ve 2 bloğa NUL ile tamamlanır.",
    "record-padding": "Tam 10240 baytlık arşiv dolgusuz kalır; 1 bayt fazlası 20480 bayta tamamlanır.",
    "split-leftmost": "Birden çok bölme uyduğunda en soldaki seçilir; en soldaki uymuyorsa sonraki denenir.",
    "utf8-name-bytes": "Ad sınırları karakterle değil UTF-8 baytıyla sayılır (`ş` 2 bayt).",
    "bytewise-names": "NFC ve NFD yazılmış aynı görünen adlar bayt bayt farklıdır, ikisi de yazılır.",
    "member-order": "Üyeler girdi sırasıyla yazılır, sıralanmaz.",
    "empty-content": "0 baytlık içerik: yalnız başlık, size `00000000000`, içerik bloğu yok.",
}
KAPSANMAYAN = ("Kapsanmayan: 1000 üyelik üst sınırın başarı vektörü (çıktı sınırı nedeniyle kurulamaz; 1001 "
               "INVALID_INPUT sınanır) ve 8^11 − 1 baytlık içerik sınırı (65.536 baytlık girdi sınırı altında "
               "erişilemez). Bu yüzden doğruluk düzeyi `kismi`.")
ORNEK_GECERLI = "ornek-a-txt"
ORNEK_GECERSIZ = "name-parent-dir"
OGRETI = ("Her üye 512 baytlık sabit alanlı bir başlık ve 512'ye tamamlanmış içerikle yazılır; zaman, kullanıcı ve "
          "izin alanları sabittir, bu yüzden arşiv her makinede aynıdır. 100 bayta sığmayan ad en soldaki uygun "
          "`/` işaretinden `prefix` ve `name` alanlarına bölünür. Yol dışına çıkabilecek ya da yinelenen tek bir ad "
          "bütün girdiyi geçersiz kılar.")
KAYNAK = (
    "Kaynak: Linear belgesi \"Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları "
    "(19 Ara 2026)\", işlev 38 (\"TAR oluştur / aç\", iki ayrı paket). Biçim: POSIX ustar başlığı (IEEE Std "
    "1003.1, pax yardımcı programının ustar arşiv biçimi).\n\n"
    "Bağımsız kıyas: beklenen arşiv baytları test tanımındaki ayrı yazıcıyla, sözleşmedeki ofset:uzunluk tarifine "
    "göre `bytearray` üzerinde alan alan kurulur; sağlama toplamı aynı yazıcıda toplanır. Uzun adların bölmesi her "
    "vektörde elle verilmiştir. Karşı sınama (pakete girmez): CPython `tarfile` (USTAR_FORMAT, mtime 0, kip 0o644, "
    "boş kullanıcı adları) normal dosyada devmajor/devminor alanlarını NUL yazar; sözleşme `0000000\\0` ister. "
    "Bu iki alan sözleşmeye göre düzeltilip sağlama toplamı yeniden hesaplanınca bütün başarı vektörlerinde "
    "baytlar aynıdır; `tarfile` arşivleri geri okuyup aynı adları verir.")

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


def _baslik(prefix, ad, boyut):
    """Sözleşmedeki ustar alanları; `prefix` ve `ad` bayt olarak elle verilir."""
    h = bytearray(512)
    h[0:len(ad)] = ad
    h[100:108] = b"0000644\0"
    h[108:116] = b"0000000\0"
    h[116:124] = b"0000000\0"
    h[124:136] = format(boyut, "o").rjust(11, "0").encode("ascii") + b"\0"
    h[136:148] = b"00000000000\0"
    h[148:156] = b" " * 8
    h[156:157] = b"0"
    h[257:263] = b"ustar\0"
    h[263:265] = b"00"
    h[329:337] = b"0000000\0"
    h[337:345] = b"0000000\0"
    h[345:345 + len(prefix)] = prefix
    toplam = sum(h)
    h[148:156] = format(toplam, "o").rjust(6, "0").encode("ascii") + b"\0 "
    return bytes(h)


def _arsiv(uyeler):
    """uyeler: (prefix metni, name metni, içerik baytı)."""
    veri = b""
    for prefix, ad, icerik in uyeler:
        veri += _baslik(prefix.encode("utf-8"), ad.encode("utf-8"), len(icerik))
        veri += icerik + b"\0" * (-len(icerik) % 512)
    veri += b"\0" * 1024
    return veri + b"\0" * (-len(veri) % 10240)


def _sonuc(uyeler):
    return {"archive_base64": _b64(_arsiv(uyeler))}


def _girdi(*dosyalar):
    return {"files": [{"name": ad, "content_base64": _b64(icerik)} for ad, icerik in dosyalar]}


def _ham(*dosyalar):
    return {"files": [{"name": ad, "content_base64": b64} for ad, b64 in dosyalar]}


def _metin(uzunluk):
    return (b"skillpack arsiv denemesi\n" * (uzunluk // 25 + 1))[:uzunluk]


TUM = bytes(range(256))
A100 = "a" * 96 + ".txt"
D101 = "dizin/" + "b" * 91 + ".txt"
P155 = "p" * 155
Q255 = "q" * 155 + "/" + "r" * 95 + ".txt"
SOL1 = "d1/d2/" + "f" * 91 + ".txt"
SOL2 = "a/" + "b" * 120 + "/c.txt"
S50 = "ş" * 50
NFC = "\u00e9.txt"
NFD = "e\u0301.txt"

# Elle belirlenmiş üye listeleri (prefix, name, içerik): beklenen arşivin tarifi.
UYELER = {
    "single-file": [("", "a.txt", b"hi")],
    "multi-file": [("", "notlar/a.txt", b"merhaba\n"), ("", "veri/b.bin", TUM), ("", "c.txt", b"")],
    "name-field-100": [("", A100, b"x")],
    "name-split-101": [("dizin", "b" * 91 + ".txt", b"y")],
    "prefix-155": [(P155, "dosya.txt", b"z")],
    "name-255-bytes": [("q" * 155, "r" * 95 + ".txt", b"q")],
    "content-block-padding": [("", "k511", _metin(511)), ("", "k512", _metin(512)), ("", "k513", _metin(513))],
    "record-exact": [("", "tam.bin", _metin(8704))],
    "record-over": [("", "fazla.bin", _metin(8705))],
    "split-leftmost": [("d1", "d2/" + "f" * 91 + ".txt", b"1")],
    "split-second": [("a/" + "b" * 120, "c.txt", b"2")],
    "utf8-name-bytes": [("", S50, "şeker".encode("utf-8")), ("", "çalışma/özet.txt", "öğün".encode("utf-8"))],
    "bytewise-names": [("", NFC, b"nfc"), ("", NFD, b"nfd")],
    "member-order": [("", "z.txt", b"son"), ("", "a.txt", b"ilk"), ("", "m/b.txt", b"orta")],
    "empty-content": [("", "bos.txt", b"")],
}


def _md():
    satirlar = [
        "# Önceden belirlenmiş beklenen sonuçlar", "",
        "Her üye: 512 baytlık başlık (sözleşmedeki ofset:uzunluk tarifi) + içerik + 512'ye NUL dolgu; sonra 1024 "
        "sıfır bayt; toplam 10240'ın katına sıfırla tamamlanır. chksum = chksum alanı 8 boşlukken 512 baytın "
        "işaretsiz toplamı, `%06o\\0 ` biçiminde. Sabit alanlar: mode `0000644\\0`, uid/gid `0000000\\0`, mtime "
        "`00000000000\\0`, typeflag `0`, magic `ustar\\0`, version `00`, devmajor/devminor `0000000\\0`.", "",
        "Uzun adlarda `prefix` ve `name` aşağıda elle yazılmıştır (bölme yeri sözleşmedeki en soldaki uygun `/`). "
        "Her bölümde arşiv uzunluğu ve SHA-256 özeti test tanımındaki ayrı yazıcıdan alınmıştır.", "",
        "Varsayımlar: yok. Erişilemeyen sınırlar: 1000 üyeli başarı (en küçük arşiv 1000·512 + 1024 = 513024 → "
        "522240 bayt, Base64 696320 karakter > 524.288 baytlık çıktı sınırı) ve 8^11 − 1 baytlık içerik (65.536 "
        "baytlık girdi sınırı) vektörle sınanmaz.", "",
    ]
    import hashlib
    aciklama = {
        "single-file": "Sözleşme örneği: `a.txt`, içerik `hi` (2 bayt). Başlık 512 + içerik bloğu 512 + 1024 = 2048 "
                       "→ 10240 bayt. size `00000000002\\0`.",
        "multi-file": "`notlar/a.txt` (8 bayt, 1 blok), `veri/b.bin` (0x00–0xFF, 256 bayt, 1 blok), `c.txt` (0 bayt, "
                      "blok yok). 3·512 + 2·512 + 1024 = 3584 → 10240.",
        "name-field-100": "Ad `a`×96 + `.txt` = 100 bayt, `name` alanı NUL'suz dolu, `prefix` boş.",
        "name-split-101": "Ad `dizin/` + `b`×91 + `.txt` = 101 bayt: `prefix` = `dizin` (5), `name` = 95 bayt.",
        "prefix-155": "`p`×155 + `/dosya.txt`: `prefix` 155 bayt (alan tam dolu), `name` `dosya.txt`.",
        "name-255-bytes": "`q`×155 + `/` + `r`×95 + `.txt` = 255 bayt: `prefix` `q`×155, `name` 99 bayt.",
        "content-block-padding": "İçerikler 511, 512, 513 bayt → 1, 1, 2 blok. 3·512 + 4·512 + 1024 = 4608 → 10240.",
        "record-exact": "İçerik 8704 bayt (17 blok): 512 + 8704 + 1024 = 10240, dolgu yok.",
        "record-over": "İçerik 8705 bayt (18 blok): 512 + 9216 + 1024 = 10752 → 20480.",
        "split-leftmost": "`d1/d2/` + `f`×91 + `.txt` = 101 bayt. İlk `/`: `prefix` `d1`, `name` `d2/…` 98 bayt "
                          "uyar; ikinci bölme de uyardı ama en soldaki seçilir.",
        "split-second": "`a/` + `b`×120 + `/c.txt` = 128 bayt. İlk `/`: `name` 126 bayt > 100 uymaz; ikinci `/`: "
                        "`prefix` `a/` + `b`×120 (122 bayt), `name` `c.txt`.",
        "utf8-name-bytes": "`ş`×50 = 100 bayt `name` alanına sığar; `çalışma/özet.txt` UTF-8 baytlarıyla yazılır. "
                           "`ş`×50 + `a` = 101 bayt `/`'sız → INVALID_INPUT.",
        "bytewise-names": "`\\u00e9.txt` (C3 A9) ve `e\\u0301.txt` (65 CC 81) farklı baytlardır; iki üye.",
        "member-order": "Girdi sırası `z.txt`, `a.txt`, `m/b.txt` arşivde aynen.",
        "empty-content": "`bos.txt`, 0 bayt: size `00000000000\\0`, başlıktan hemen sonra sıfır bloklar. "
                         "512 + 1024 → 10240.",
    }
    for kimlik, uyeler in UYELER.items():
        veri = _arsiv(uyeler)
        satirlar += [f"## {kimlik}", "", aciklama[kimlik], "",
                     f"Arşiv {len(veri)} bayt, SHA-256 `{hashlib.sha256(veri).hexdigest()}`.", ""]
    satirlar += ["## member-count", "", "1 üye: `single-file` arşivi. 0 üye ve 1001 üye (`f0001`…`f1001`, boş "
                 "içerik) → INVALID_INPUT.", "",
                 "## Geçersizler", "", "`../x`, `/x`, `a\\b`, `a/`, `a//b`, `./a`, NUL, LF, U+007F içeren "
                 "ad; yinelenen ad; 101 baytlık `/`'sız ad; 156 baytlık `prefix` gerektiren ad; 256 baytlık ad; "
                 "dolgusuz, kanonik olmayan, ya da boşluklu Base64; eksik, fazla ya da yanlış tipte alan "
                 "→ INVALID_INPUT.", ""]
    return "\n".join(satirlar)


BEKLENEN_MD = _md()


def _bas(kimlik, case, covers, bolum, *dosyalar):
    """bolum: UYELER anahtarı ve BEKLENEN_MD bölüm kimliği."""
    return {"id": kimlik, "case": case, "covers": covers, "oracle": bolum, "input": _girdi(*dosyalar),
            "expected": _sonuc(UYELER[bolum])}


def _gec(kimlik, girdi, covers=None):
    return {"id": kimlik, "case": "invalid", "covers": covers or [], "oracle": "sozlesme", "input": girdi}


VEKTORLER = [
    _bas("ornek-a-txt", "typical", ["member-count", "single-file"], "single-file", ("a.txt", b"hi")),
    _bas("multi-file", "typical", ["empty-content", "multi-file"], "multi-file",
         ("notlar/a.txt", b"merhaba\n"), ("veri/b.bin", TUM), ("c.txt", b"")),
    # sınırlar
    _bas("name-field-100", "boundary", ["name-field-100"], "name-field-100", (A100, b"x")),
    _bas("name-split-101", "boundary", ["name-field-100"], "name-split-101", (D101, b"y")),
    _gec("name-101-no-slash", _girdi(("c" * 97 + ".txt", b"x")), ["name-field-100"]),
    _bas("prefix-155", "boundary", ["prefix-155"], "prefix-155", (P155 + "/dosya.txt", b"z")),
    _gec("prefix-156", _girdi(("p" * 156 + "/dosya.txt", b"z")), ["prefix-155"]),
    _bas("name-255-bytes", "boundary", ["name-255-bytes", "prefix-155"], "name-255-bytes", (Q255, b"q")),
    _gec("name-256-bytes", _girdi(("q" * 155 + "/" + "r" * 96 + ".txt", b"q")), ["name-255-bytes"]),
    _bas("content-block-padding", "boundary", ["content-block-padding"], "content-block-padding",
         ("k511", _metin(511)), ("k512", _metin(512)), ("k513", _metin(513))),
    _bas("record-exact", "boundary", ["record-padding"], "record-exact", ("tam.bin", _metin(8704))),
    _bas("record-over", "boundary", ["record-padding"], "record-over", ("fazla.bin", _metin(8705))),
    _gec("files-empty", {"files": []}, ["member-count"]),
    _gec("files-1001", _girdi(*[(f"f{i:04d}", b"") for i in range(1, 1002)]), ["member-count"]),
    # uçlar
    _bas("split-leftmost", "edge", ["split-leftmost"], "split-leftmost", (SOL1, b"1")),
    _bas("split-second", "edge", ["split-leftmost"], "split-second", (SOL2, b"2")),
    _bas("utf8-name-bytes", "edge", ["utf8-name-bytes"], "utf8-name-bytes", (S50, "şeker".encode("utf-8")),
         ("çalışma/özet.txt", "öğün".encode("utf-8"))),
    _gec("utf8-name-101-bytes", _girdi((S50 + "a", b"x")), ["utf8-name-bytes"]),
    _bas("bytewise-names", "edge", ["bytewise-names"], "bytewise-names", (NFC, b"nfc"), (NFD, b"nfd")),
    _bas("member-order", "edge", ["member-order"], "member-order", ("z.txt", b"son"), ("a.txt", b"ilk"),
         ("m/b.txt", b"orta")),
    _bas("empty-content", "edge", ["empty-content"], "empty-content", ("bos.txt", b"")),
    # yol kuralı
    _gec("name-parent-dir", _girdi(("../x", b"x"))),
    _gec("name-absolute", _girdi(("/x", b"x"))),
    _gec("name-backslash", _girdi(("a\\b", b"x"))),
    _gec("name-trailing-slash", _girdi(("a/", b"x"))),
    _gec("name-empty-component", _girdi(("a//b", b"x"))),
    _gec("name-dot-component", _girdi(("./a", b"x"))),
    _gec("name-nul", _girdi(("a\u0000b", b"x"))),
    _gec("name-newline", _girdi(("a\nb", b"x"))),
    _gec("name-del", _girdi(("a\u007fb", b"x"))),
    _gec("name-duplicate", _girdi(("a.txt", b"1"), ("a.txt", b"2"))),
    # Base64
    _gec("base64-unpadded", _ham(("a.txt", "aGk"))),
    _gec("base64-non-canonical", _ham(("a.txt", "aGl="))),
    _gec("base64-space", _ham(("a.txt", "aG k="))),
    # şema
    _gec("missing-files", {}),
    _gec("files-not-array", {"files": "a.txt"}),
    _gec("member-missing-content", {"files": [{"name": "a.txt"}]}),
    _gec("member-extra-field", {"files": [{"name": "a.txt", "content_base64": "aGk=", "mode": "0644"}]}),
    _gec("extra-top-field", {"files": [{"name": "a.txt", "content_base64": "aGk="}], "mtime": 0}),
    _gec("name-not-string", {"files": [{"name": 7, "content_base64": "aGk="}]}),
]
