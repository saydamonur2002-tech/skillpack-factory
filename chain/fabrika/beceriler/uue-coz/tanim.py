"""KUDÜS: uue-coz 0.1.0 test tanımı.

Girdi UUE metinleri ya elle yazılır (uç durumlar) ya da bu dosyadaki ayrı, küçük kodlayıcıyla (`_satir`) bilinen
baytlardan sözleşmedeki 6 bitlik tarife göre kurulur; beklenen içerik o bilinen baytlardır. Base64 ayrı küçük
kodlayıcıyla (`_b64`). Beceri kodu ve `binascii` kullanılmaz (`binascii.a2b_uu` yalnız karalamada karşı
sınamadır).
"""

AD = "uue-coz"
SURUM = "0.1.0"
GOMULU = []
DOGRULUK = "bagimsiz"
ACIKLAMA = ("Decode uuencode text between its begin and end lines and return the file name, the three-digit octal "
            "mode and the content as Base64.")
GOVDE = (
    "UUE (uuencode) metnini çözer ve dosya adını, izin kipini ve içeriği verir.\n\n"
    "Girdi: `{\"uue_text\": metin}`; tek alan, zorunlu, başka alan yok.\n\n"
    "- Satırlar `\\n` ile ayrılır; her satırın sonundaki tek `\\r` atılır. `begin` satırından önceki satırlar ve "
    "`end` satırından sonraki her şey yok sayılır.\n"
    "- İlk `begin ` ile başlayan satır: `begin <kip> <ad>`; kip tam 3 sekizlik rakam (`000`–`777`); kipten sonra "
    "tek boşluk ve ad (satırın geri kalanı). Ad UTF-8 ile 1–255 bayt, boşlukla başlamaz ve bitmez, NUL, denetim "
    "karakteri (U+0000–U+001F, U+007F), `/`, `\\` yok. `begin` satırı yoksa geçersizdir.\n"
    "- Sonraki satırlar veri satırıdır, `end` satırına kadar: ilk karakter uzunluk n = (kod − 32) & 63 (`` ` `` ve "
    "boşluk 0 sayılır), n 0–45; satırda en az 4·⌈n/3⌉ karakter daha olmalı, her karakter U+0020–U+0060 "
    "aralığında; fazladan karakterler yok sayılır. Her karakter (kod − 32) & 63 değerini verir. n = 0 olan "
    "satır veri sonudur; ondan sonra gelen ilk satır tam `end` olmalıdır.\n"
    "- `end` satırı yoksa ya da sıfır uzunluk satırı olmadan `end` gelirse geçersizdir.\n\n"
    "Çıktı: `{\"name\": ad, \"mode\": kip, \"content_base64\": Base64}`; kip olduğu gibi 3 hane metin. Kurala "
    "uymayan tek bir satır bütün girdiyi INVALID_INPUT yapar; kısmi sonuç yoktur. Aynı girdi her işletim sisteminde "
    "bayt bayt aynı çıktıyı verir.")
GIRDI_SEMASI = {
    "type": "object", "additionalProperties": False, "required": ["uue_text"],
    "description": "Çözülecek UUE metni (begin satırı, veri satırları, sıfır uzunluk satırı, end).",
    "properties": {"uue_text": {"type": "string"}},
}
SONUC_SEMASI = {"type": "object", "additionalProperties": False, "required": ["name", "mode", "content_base64"],
                "properties": {"name": {"type": "string", "minLength": 1},
                               "mode": {"type": "string", "pattern": "^[0-7]{3}$"},
                               "content_base64": {"type": "string",
                                                  "pattern": "^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|"
                                                             "[A-Za-z0-9+/]{3}=)?$"}}}
BOLUMLER = ["empty-content", "multi-line", "single-line"]
SINIRLAR = ["line-length-45", "line-min-chars", "mode-digits", "name-255-bytes"]
UCLAR = ["crlf-lines", "extra-chars-ignored", "group-tail-dropped", "no-final-newline", "preamble-ignored",
         "space-as-zero", "trailer-ignored"]
KAPSAM = {
    "single-line": "Tek veri satırı (sözleşme örneği `\":&D``` → `hi`).",
    "multi-line": "200 bayt: dört `M` satırı ve 20 baytlık `4` satırı; kip `640`.",
    "empty-content": "Veri satırı olmadan doğrudan sıfır uzunluk satırı: boş içerik.",
    "line-length-45": "n = 45 (`M`) geçerli; n = 46 (`N`) INVALID_INPUT.",
    "line-min-chars": "Satırda tam 4·⌈n/3⌉ karakter geçerli; bir eksik INVALID_INPUT.",
    "mode-digits": "Kip `000` ve `777` olduğu gibi döner; `64`, `888`, `6444` INVALID_INPUT.",
    "name-255-bytes": "UTF-8 ile 255 baytlık ad geçerli; 256 bayt INVALID_INPUT.",
    "space-as-zero": "Eski biçim: veri ve sıfır satırında ters tırnak yerine boşluk.",
    "crlf-lines": "Her satır `\\r\\n` ile biter; `\\r` atılır, ada girmez.",
    "preamble-ignored": "`begin` satırından önceki metin (`begin` ve `beginner` ile başlayan satırlar dahil) yok "
                        "sayılır.",
    "trailer-ignored": "`end` satırından sonraki her şey (ikinci bir begin bloğu dahil) yok sayılır.",
    "extra-chars-ignored": "Gereken karakterlerden sonra gelen aralık içi karakterler yok sayılır.",
    "group-tail-dropped": "Son grubun n'yi aşan baytları sıfır olmasa da atılır.",
    "no-final-newline": "Son satır `end`'den sonra `\\n` olmadan biter.",
}
ORNEK_GECERLI = "ornek-hi"
ORNEK_GECERSIZ = "no-begin"
OGRETI = ("Çözücü ilk `begin ` satırını bulur, kipi ve adı ondan alır; her veri satırının ilk karakteri o satırdaki "
          "bayt sayısıdır, ardından her 4 karakter 3 bayt verir ve yalnız ilk n bayt alınır. Sıfır uzunluk "
          "satırından hemen sonra `end` gelmelidir; begin'den önceki ve end'den sonraki metne bakılmaz.")
KAYNAK = (
    "Kaynak: Linear belgesi \"Beceri kataloğu — açık küçük LLM’ler, PDF siteleri ve arşiv uygulamaları "
    "(19 Ara 2026)\", işlev 49 (\"UUE kodla / çöz\"). Biçim: POSIX uuencode/uudecode (IEEE Std 1003.1, geleneksel "
    "biçim).\n\n"
    "Bağımsız kıyas: girdi metinleri bilinen baytlardan test tanımındaki ayrı kodlayıcıyla ya da elle yazılır; "
    "beklenen içerik o baytlardır. Karşı sınama (pakete girmez): CPython `binascii.a2b_uu` 14 başarı vektörünün veri "
    "satırlarında aynı baytları verdi; aralık içi fazladan karakter ve sıfır olmayan grup kuyruğu taşıyan iki "
    "vektörde `Trailing garbage` hatası verir, n = 46 ve kısa satırı ise kabul eder. Sözleşme esastır.")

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


def _satir(parca):
    """chr(32 + n), sonra her 3 bayt (sıfırla tamamlanmış) → 4 × 6 bit, v = 0 → ters tırnak. Satır sonu yok."""
    dolu = parca + b"\0" * (-len(parca) % 3)
    metin = chr(32 + len(parca))
    for i in range(0, len(dolu), 3):
        sayi = (dolu[i] << 16) | (dolu[i + 1] << 8) | dolu[i + 2]
        metin += "".join("`" if v == 0 else chr(32 + v) for v in ((sayi >> k) & 63 for k in (18, 12, 6, 0)))
    return metin


def _veri(icerik):
    return "".join(_satir(icerik[i:i + 45]) + "\n" for i in range(0, len(icerik), 45))


def _uue(ad, icerik, kip="644"):
    return f"begin {kip} {ad}\n" + _veri(icerik) + "`\nend\n"


def _metin(n):
    return (b"Skillpack UUE cozumu, satir satir. " * (n // 35 + 1))[:n]


HI = 'begin 644 a.txt\n":&D`\n`\nend\n'
U255 = "ü" * 127 + "a"
# (girdi metni, ad, kip, içerik, BEKLENEN_MD açıklaması)
BASARI = {
    "ornek-hi": (HI, "a.txt", "644", b"hi",
                 "Sözleşme örneği: `\"` → n = 2; `:&D`` → 26, 6, 36, 0 → 0x68 0x69 0x00 → ilk 2 bayt `hi`."),
    "single-line": (_uue("rapor.txt", "Rapor: tamam ✓\n".encode("utf-8")), "rapor.txt", "644",
                    "Rapor: tamam ✓\n".encode("utf-8"), "17 bayt (✓ 3 bayt UTF-8) tek satır, uzunluk `1` (49)."),
    "multi-line": (_uue("uzun.txt", _metin(200), "640"), "uzun.txt", "640", _metin(200),
                   "200 bayt = 4 × 45 + 20: dört `M` satırı, bir `4` (52) satırı; kip `640`."),
    "empty-content": ("begin 644 bos.txt\n`\nend\n", "bos.txt", "644", b"",
                      "Veri satırı yok; ilk satır sıfır uzunluk → içerik 0 bayt, Base64 `\"\"`."),
    "line-45": (_uue("l45", _metin(45)), "l45", "644", _metin(45), "n = 45 (`M`), 60 karakter, tek satır."),
    "line-min-chars": ("begin 644 t.txt\n$=&5S=```\n`\nend\n", "t.txt", "644", b"test",
                       "`$` → n = 4, ⌈4/3⌉ = 2 grup, tam 8 karakter `=&5S=```: 29, 6, 21, 51 → `tes`; 29, 0, 0, 0 → "
                       "0x74 0x00 0x00 → ilk bayt `t`. İçerik `test`."),
    "mode-000": ('begin 000 a.txt\n":&D`\n`\nend\n', "a.txt", "000", b"hi", "Kip `000` olduğu gibi."),
    "mode-777": ('begin 777 a.txt\n":&D`\n`\nend\n', "a.txt", "777", b"hi", "Kip `777` olduğu gibi."),
    "name-255-bytes": (_uue(U255, b"ad"), U255, "644", b"ad", "Ad `ü`×127 + `a` = 255 bayt."),
    "space-as-zero": ('begin 644 a.txt\n":&D \n \nend\n', "a.txt", "644", b"hi",
                      "Sözleşmedeki boşluklu eski biçim: `D ` son karakter boşluk = 0; sıfır satırı tek boşluk."),
    "crlf-lines": ('begin 644 a.txt\r\n":&D`\r\n`\r\nend\r\n', "a.txt", "644", b"hi",
                   "Her satır sonundaki tek `\\r` atılır; ad `a.txt`, `end\\r` → `end`."),
    "preamble-ignored": ("Konu: ek\nbegin\nbeginner notu\n\nbegin 755 betik.sh\n" + _veri(b"echo tamam\n")
                         + "`\nend\n", "betik.sh", "755", b"echo tamam\n",
                         "`begin` (boşluksuz), `beginner notu` ve boş satır `begin ` ile başlamaz, yok sayılır; ilk "
                         "begin satırı `begin 755 betik.sh`."),
    "trailer-ignored": (HI + "begin 644 ikinci.txt\n" + _veri(b"okunmaz") + "`\nend\n--\nimza\n", "a.txt", "644",
                        b"hi", "`end`'den sonraki ikinci begin bloğu ve imza yok sayılır."),
    "extra-chars-ignored": ('begin 644 a.txt\n":&D`XYZ[\n`\nend\n', "a.txt", "644", b"hi",
                            "n = 2 için 4 karakter gerekir; sonraki `XYZ[` (aralık içi) yok sayılır."),
    "group-tail-dropped": ("begin 644 a\n!00__\n`\nend\n", "a", "644", b"A",
                           "`!` → n = 1; `00__` → 16, 16, 63, 63 → 0x41 0x0F 0xFF; yalnız ilk bayt `A`."),
    "no-final-newline": ('begin 644 a.txt\n":&D`\n`\nend', "a.txt", "644", b"hi",
                         "Metin `end` ile biter, son `\\n` yok."),
}
COVERS = {
    "ornek-hi": ("typical", ["line-min-chars", "single-line"]),
    "single-line": ("typical", ["single-line"]),
    "multi-line": ("typical", ["mode-digits", "multi-line"]),
    "empty-content": ("typical", ["empty-content"]),
    "line-45": ("boundary", ["line-length-45"]),
    "line-min-chars": ("boundary", ["line-min-chars"]),
    "mode-000": ("boundary", ["mode-digits"]),
    "mode-777": ("boundary", ["mode-digits"]),
    "name-255-bytes": ("boundary", ["name-255-bytes"]),
    "space-as-zero": ("edge", ["space-as-zero"]),
    "crlf-lines": ("edge", ["crlf-lines"]),
    "preamble-ignored": ("edge", ["preamble-ignored"]),
    "trailer-ignored": ("edge", ["trailer-ignored"]),
    "extra-chars-ignored": ("edge", ["extra-chars-ignored"]),
    "group-tail-dropped": ("edge", ["group-tail-dropped"]),
    "no-final-newline": ("edge", ["no-final-newline"]),
}


def _md():
    satirlar = [
        "# Önceden belirlenmiş beklenen sonuçlar", "",
        "Her veri karakteri c için değer (ord(c) − 32) & 63; dört değer a, b, c, d → baytlar (a<<2 | b>>4), "
        "((b&15)<<4 | c>>2), ((c&3)<<6 | d); satırdan ilk n bayt alınır, n = (ord(ilk) − 32) & 63. Uzun girdiler "
        "bilinen baytlardan sözleşmedeki kodlama tarifiyle kuruldu; beklenen içerik o baytlardır.", "",
        "Varsayımlar: yok.", "",
    ]
    for kimlik, (metin, ad, kip, icerik, aciklama) in BASARI.items():
        satirlar += [f"## {kimlik}", "", aciklama, "",
                     f"Beklenen: ad `{ad if len(ad) < 40 else ad[:12] + '…'}`, kip `{kip}`, içerik {len(icerik)} bayt, "
                     f"Base64 `{_b64(icerik)[:60]}`" + ("…" if len(_b64(icerik)) > 60 else "") + ".", ""]
    satirlar += ["## Geçersizler", "",
                 "begin satırı yok; `end` yok; sıfır satırı olmadan `end`; sıfır satırından sonra `end ` ya da `END`; "
                 "n = 46 (`N`) satırı; bir karakteri eksik satır; aralık dışı `a` karakteri; kip `64`, `888`, "
                 "`6444`; ad `a/b`, sekmeli ad, boşlukla başlayan ad, boş ad, adsız begin satırı, 256 baytlık ad; "
                 "eksik, fazla ya da yanlış tipte alan → INVALID_INPUT.", ""]
    return "\n".join(satirlar)


BEKLENEN_MD = _md()


def _gec(kimlik, metin, covers=None):
    girdi = metin if isinstance(metin, dict) else {"uue_text": metin}
    return {"id": kimlik, "case": "invalid", "covers": covers or [], "oracle": "sozlesme", "input": girdi}


VEKTORLER = [
    {"id": k, "case": COVERS[k][0], "covers": COVERS[k][1], "oracle": k, "input": {"uue_text": metin},
     "expected": {"name": ad, "mode": kip, "content_base64": _b64(icerik)}}
    for k, (metin, ad, kip, icerik, _a) in BASARI.items()
] + [
    _gec("line-46", "begin 644 l46\n" + _satir(_metin(46)) + "\n`\nend\n", ["line-length-45"]),
    _gec("line-short", 'begin 644 a.txt\n":&\n`\nend\n', ["line-min-chars"]),
    _gec("mode-two-digits", 'begin 64 a.txt\n":&D`\n`\nend\n', ["mode-digits"]),
    _gec("mode-non-octal", 'begin 888 a.txt\n":&D`\n`\nend\n', ["mode-digits"]),
    _gec("mode-four-digits", 'begin 6444 a.txt\n":&D`\n`\nend\n', ["mode-digits"]),
    _gec("name-256-bytes", _uue("ü" * 128, b"ad"), ["name-255-bytes"]),
    _gec("no-begin", '":&D`\n`\nend\n'),
    _gec("no-end", 'begin 644 a.txt\n":&D`\n`\n'),
    _gec("end-without-zero-line", 'begin 644 a.txt\n":&D`\nend\n'),
    _gec("end-with-trailing-space", 'begin 644 a.txt\n":&D`\n`\nend \n'),
    _gec("end-uppercase", 'begin 644 a.txt\n":&D`\n`\nEND\n'),
    _gec("char-out-of-range", 'begin 644 a.txt\n":&a`\n`\nend\n'),
    _gec("name-slash", 'begin 644 a/b\n":&D`\n`\nend\n'),
    _gec("name-tab", 'begin 644 a\tb\n":&D`\n`\nend\n'),
    _gec("name-leading-space", 'begin 644  a.txt\n":&D`\n`\nend\n'),
    _gec("name-empty", 'begin 644 \n":&D`\n`\nend\n'),
    _gec("begin-without-name", 'begin 644\n":&D`\n`\nend\n'),
    _gec("missing-field", {}),
    _gec("extra-field", {"uue_text": HI, "strict": True}),
    _gec("wrong-type", {"uue_text": ["begin 644 a.txt"]}),
]
