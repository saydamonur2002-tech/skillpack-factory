"""KUDÜS: uue-kodla 0.1.0 test tanımı.

Beklenen UUE metni bu dosyadaki ayrı, küçük kodlayıcıyla (`_satir`) sözleşmedeki 6 bitlik tarife göre kurulur:
45 baytlık parçalar, uzunluk karakteri chr(32 + n), her 3 baytlık grup 4 karaktere, v = 0 için ters tırnak.
Base64 girdileri ayrı küçük kodlayıcıyla (`_b64`). Beceri kodu ve `binascii` kullanılmaz (`binascii.b2a_uu`
yalnız karalamada karşı sınamadır).
"""

AD = "uue-kodla"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Encode a Base64 file as traditional uuencode text with a begin 644 line, 45-byte data lines using "
            "backtick for zero and an end line.")
GOVDE = (
    "Verilen bir dosyayı UUE (uuencode) metnine kodlar.\n\n"
    "Girdi: `{\"name\": ad, \"content_base64\": Base64}`; iki alan zorunlu, başka alan yok.\n\n"
    "- Base64: RFC 4648 §4 standart alfabe, `=` dolgulu, boşluk ve satır sonu yok; kanonik olmalı (çözülüp yeniden "
    "kodlanınca aynı metin). Değilse girdi geçersizdir. Boş metin `\"\"` 0 baytlık içeriktir.\n"
    "- Ad: UTF-8 ile 1–255 bayt; boşluk karakteri (U+0020) olabilir ama ad boşlukla başlayamaz ve bitemez; NUL, "
    "denetim karakterleri (U+0000–U+001F, U+007F), `/` ve `\\` yok.\n\n"
    "Çıktı: `{\"uue_text\": metin}`. Metin tam olarak: `begin 644 <ad>\\n`; içerik 45 baytlık parçalara bölünür "
    "(sonuncusu kısa olabilir), her parça için bir satır: uzunluk karakteri `chr(32 + n)`, sonra 3'er baytlık "
    "gruplar (son grup sıfır baytla 3'e tamamlanır) 4 karaktere çevrilir: her 6 bitlik değer v için `chr(32 + v)`, "
    "ancak v = 0 için ters tırnak `` ` `` (U+0060); satır `\\n` ile biter. Ardından `` ` `` satırı (sıfır uzunluk) "
    "ve `end\\n`. Boş içerikte yalnız `begin` satırı, `` ` `` satırı ve `end\\n`.\n\n"
    "Kurala uymayan tek bir alan bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Aynı girdi her işletim "
    "sisteminde bayt bayt aynı metni verir.")
B64_DESEN = "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$"
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["name", "content_base64"],
    "description": "Dosya adı (begin satırına yazılır) ve Base64 içerik.",
    "properties": {"name": {"type": "string", "minLength": 1, "maxLength": 255},
                   "content_base64": {"type": "string", "pattern": B64_DESEN}},
}
SONUC_SEMASI = {"type": "object", "additionalProperties": False, "required": ["uue_text"],
                "properties": {"uue_text": {"type": "string", "pattern": "^begin 644 [^\\n]+\\n"}}}
BOLUMLER = ["multi-line", "single-line"]
SINIRLAR = ["empty-content", "line-45-bytes", "name-255-bytes"]
UCLAR = ["all-byte-values", "backtick-for-zero", "name-inner-space", "padding-group", "utf8-name"]
KAPSAM = {
    "single-line": "45 bayttan kısa içerik tek veri satırı (sözleşme örneği `hi` → `\":&D``).",
    "multi-line": "100 baytlık içerik: iki `M` satırı ve 10 baytlık `*` satırı.",
    "empty-content": "0 baytlık içerik: yalnız `begin`, `` ` `` ve `end` satırları; tek baytlık ad geçerli.",
    "line-45-bytes": "44 bayt tek satır (`L`), 45 bayt tek `M` satırı, 46 bayt `M` + `!` satırı, 90 bayt iki `M`.",
    "name-255-bytes": "UTF-8 ile 255 baytlık ad geçerli; 256 bayt INVALID_INPUT.",
    "backtick-for-zero": "Sıfır 6 bitlik değerler boşluk değil ters tırnak yazılır.",
    "padding-group": "1 ve 2 baytlık son grup sıfır baytla 3'e tamamlanır, uzunluk karakteri gerçek bayt sayısı.",
    "all-byte-values": "0x00–0xFF baytlarının tamamı; 0xFF'ler `_` (63) verir.",
    "name-inner-space": "Ad içindeki boşluk korunur; baştaki ve sondaki boşluk INVALID_INPUT.",
    "utf8-name": "Türkçe karakterli ad begin satırına UTF-8 olarak aynen yazılır.",
}
ORNEK_GECERLI = "ornek-hi"
ORNEK_GECERSIZ = "name-slash"
OGRETI = ("Her 3 bayt 24 bit olarak 4 adet 6 bitlik değere bölünür ve her değere 32 eklenerek yazdırılabilir bir "
          "karakter olur; sıfır için boşluk yerine ters tırnak kullanılır. Satır başındaki karakter o satırdaki "
          "gerçek bayt sayısıdır, bu yüzden son grubun dolgu baytları çözülürken atılır.")
KAYNAK = (
    "Kaynak: Linear belgesi \"Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları "
    "(19 Ara 2026)\", işlev 49 (\"UUE kodla / çöz\", CPython binascii, PSF-2.0). Biçim: POSIX uuencode "
    "(IEEE Std 1003.1, uuencode yardımcı programının geleneksel, historical biçimi).\n\n"
    "Bağımsız kıyas: beklenen metin test tanımındaki ayrı kodlayıcıyla sözleşmedeki 6 bitlik tarife göre kurulur. "
    "Karşı sınama (pakete girmez): CPython `binascii.b2a_uu(parça, backtick=True)` bütün başarı vektörlerinde aynı "
    "satırları verdi.")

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


def _karakter(v):
    return "`" if v == 0 else chr(32 + v)


def _satir(parca):
    """Bir veri satırı: chr(32 + n), sonra her 3 bayt (sıfırla tamamlanmış) → 4 × 6 bit."""
    dolu = parca + b"\0" * (-len(parca) % 3)
    metin = chr(32 + len(parca))
    for i in range(0, len(dolu), 3):
        sayi = (dolu[i] << 16) | (dolu[i + 1] << 8) | dolu[i + 2]
        metin += "".join(_karakter((sayi >> kay) & 63) for kay in (18, 12, 6, 0))
    return metin + "\n"


def _uue(ad, icerik):
    return ("begin 644 " + ad + "\n" + "".join(_satir(icerik[i:i + 45]) for i in range(0, len(icerik), 45))
            + "`\nend\n")


def _metin(n):
    return (b"Skillpack UUE denemesi, satir satir. " * (n // 37 + 1))[:n]


TUM = bytes(range(256))
U255 = "ü" * 127 + "a"
# (ad, içerik, BEKLENEN_MD açıklaması)
BASARI = {
    "ornek-hi": ("a.txt", b"hi", "Sözleşme örneği: `hi` = 0x68 0x69 (+0x00) → 6 bit 26, 6, 36, 0 → `:`, `&`, `D`, "
                                 "`` ` ``; uzunluk 2 → `\"`. Metin `begin 644 a.txt\\n\":&D`\\n`\\nend\\n`."),
    "single-line": ("merhaba.txt", "Merhaba dünya\n".encode("utf-8"),
                    "15 bayt (`ü` 2 bayt) → uzunluk `/` (32 + 15), 5 grup, 20 karakter."),
    "multi-line": ("uzun.txt", _metin(100), "100 bayt → `M` (45) + `M` (45) + `*` (10, son grup 1 bayt + 2 sıfır)."),
    "empty-content": ("x", b"", "0 bayt: `begin 644 x\\n`, `` `\\n ``, `end\\n`; veri satırı yok."),
    "line-44": ("l44", _metin(44), "44 bayt → tek satır, uzunluk `L` (76), 15 grup (son grup 2 bayt + 1 sıfır)."),
    "line-45": ("l45", _metin(45), "45 bayt → tek satır, uzunluk `M` (77), 15 tam grup, 60 karakter."),
    "line-46": ("l46", _metin(46), "46 bayt → `M` satırı + `!` (33) satırı: 1 bayt + 2 sıfır bayt → 4 karakter."),
    "line-90": ("l90", _metin(90), "90 bayt → iki `M` satırı, kısa satır yok."),
    "name-255-bytes": (U255, b"ad", "Ad `ü`×127 + `a` = 254 + 1 = 255 bayt (128 karakter), begin satırına aynen."),
    "backtick-for-zero": ("sifir.bin", b"\0\0\0\0\x40\0",
                          "İlk grup 00 00 00 → 6 bit 0, 0, 0, 0 → dört ters tırnak; ikinci grup 00 40 00 → 6 bit "
                          "0, 4, 0, 0 → ters tırnak, `$`, ters tırnak, ters tırnak; uzunluk 6 → `&`. Boşluk "
                          "kullanılmaz."),
    "padding-group": ("dolgu", b"A",
                      "`A` = 0x41 → 0x41 0x00 0x00 → 6 bit 16, 16, 0, 0 → `00``; uzunluk 1 → `!`."),
    "all-byte-values": ("tum.bin", TUM, "256 bayt → 5 × `M` (225) + `?` (31) satırı; 0xFF 0xFF 0xFF → `____`."),
    "name-inner-space": ("benim dosyam.txt", b"bosluk", "Ad içindeki tek boşluk korunur: `begin 644 benim dosyam.txt`."),
    "utf8-name": ("özet_çıktı.txt", b"tr", "Ad `özet_çıktı.txt` UTF-8 karakterleriyle aynen; içerik `tr` (0x74 0x72 + 0x00) → 6 bit "
                                       "29, 7, 8, 0 → `=`, `'`, `(`, ters tırnak; uzunluk 2 → `\"`."),
}
COVERS = {
    "ornek-hi": ("typical", ["padding-group", "single-line"]),
    "single-line": ("typical", ["single-line", "utf8-name"]),
    "multi-line": ("typical", ["multi-line"]),
    "empty-content": ("boundary", ["empty-content"]),
    "line-44": ("boundary", ["line-45-bytes"]),
    "line-45": ("boundary", ["line-45-bytes"]),
    "line-46": ("boundary", ["line-45-bytes"]),
    "line-90": ("boundary", ["line-45-bytes"]),
    "name-255-bytes": ("boundary", ["name-255-bytes"]),
    "backtick-for-zero": ("edge", ["backtick-for-zero"]),
    "padding-group": ("edge", ["padding-group"]),
    "all-byte-values": ("edge", ["all-byte-values", "backtick-for-zero"]),
    "name-inner-space": ("edge", ["name-inner-space"]),
    "utf8-name": ("edge", ["utf8-name"]),
}


def _md():
    satirlar = [
        "# Önceden belirlenmiş beklenen sonuçlar", "",
        "Tarif: `begin 644 <ad>\\n`; içerik 45 baytlık parçalar; satır = chr(32 + n) + her 3 bayt (sıfırla "
        "tamamlanmış) için 4 karakter, 6 bitlik değer v → chr(32 + v), v = 0 → `` ` ``; satır sonu `\\n`; ardından "
        "`` `\\n `` ve `end\\n`.", "",
        "Varsayımlar: yok.", "",
    ]
    for kimlik, (ad, icerik, aciklama) in BASARI.items():
        metin = _uue(ad, icerik)
        satirlar += [f"## {kimlik}", "", aciklama, "", f"İçerik {len(icerik)} bayt; metin "
                     f"{len(metin.encode('utf-8'))} bayt, {metin.count(chr(10))} satır.", ""]
        if len(metin) <= 200:
            satirlar += ["```text", metin.rstrip("\n"), "```", ""]
    satirlar += ["## Geçersizler", "",
                 "Boş ad; `/`, `\\`, LF, sekme, NUL, U+007F içeren ad; boşlukla başlayan ya da biten ad; 256 baytlık "
                 "ad; dolgusuz, kanonik olmayan ya da boşluklu Base64; eksik, fazla ya da yanlış tipte alan → "
                 "INVALID_INPUT.", ""]
    return "\n".join(satirlar)


BEKLENEN_MD = _md()


def _gec(kimlik, girdi, covers=None):
    return {"id": kimlik, "case": "invalid", "covers": covers or [], "oracle": "sozlesme", "input": girdi}


VEKTORLER = [
    {"id": k, "case": COVERS[k][0], "covers": COVERS[k][1], "oracle": k,
     "input": {"name": ad, "content_base64": _b64(icerik)}, "expected": {"uue_text": _uue(ad, icerik)}}
    for k, (ad, icerik, _a) in BASARI.items()
] + [
    _gec("name-256-bytes", {"name": "ü" * 128, "content_base64": "aGk="}, ["name-255-bytes"]),
    _gec("name-leading-space", {"name": " a.txt", "content_base64": "aGk="}, ["name-inner-space"]),
    _gec("name-trailing-space", {"name": "a.txt ", "content_base64": "aGk="}, ["name-inner-space"]),
    _gec("name-empty", {"name": "", "content_base64": "aGk="}),
    _gec("name-slash", {"name": "a/b", "content_base64": "aGk="}),
    _gec("name-backslash", {"name": "a\\b", "content_base64": "aGk="}),
    _gec("name-newline", {"name": "a.txt\nend", "content_base64": "aGk="}),
    _gec("name-tab", {"name": "a\tb", "content_base64": "aGk="}),
    _gec("name-nul", {"name": "a\u0000", "content_base64": "aGk="}),
    _gec("name-del", {"name": "a\u007f", "content_base64": "aGk="}),
    _gec("base64-unpadded", {"name": "a.txt", "content_base64": "aGk"}),
    _gec("base64-non-canonical", {"name": "a.txt", "content_base64": "aGl="}),
    _gec("base64-space", {"name": "a.txt", "content_base64": "aG k="}),
    _gec("missing-name", {"content_base64": "aGk="}),
    _gec("missing-content", {"name": "a.txt"}),
    _gec("extra-field", {"name": "a.txt", "content_base64": "aGk=", "mode": "755"}),
    _gec("name-not-string", {"name": 644, "content_base64": "aGk="}),
    _gec("content-not-string", {"name": "a.txt", "content_base64": None}),
]
