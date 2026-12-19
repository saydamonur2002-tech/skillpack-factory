import re as _jtr_re

# RFC 8259 sayı dilbilgisi; yazım aynen korunur (json modülünün sayı ayrıştırmasına güvenilmez).
_JTR_SAYI = _jtr_re.compile(r"-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?")
_JTR_ONALTI = _jtr_re.compile(r"[0-9a-fA-F]{4}")
_JTR_KACIS = {'"': '"', "\\": "\\", "/": "/", "b": "\b", "f": "\f", "n": "\n", "r": "\r", "t": "\t"}
_JTR_BOSLUK = " \t\n\r"


def _jtr_kar(metin, i):
    return metin[i] if i < len(metin) else ""


def _jtr_bosluk_gec(metin, i):
    while i < len(metin) and metin[i] in _JTR_BOSLUK:
        i += 1
    return i


def _jtr_onalti(metin, i):
    parca = metin[i:i + 4]
    if not _JTR_ONALTI.fullmatch(parca):
        raise ValueError("gecersiz \\u kacisi")
    return int(parca, 16)


def _jtr_metin(metin, i):
    """metin[i] == '"'; (çözülmüş metin, sonraki konum). Eşsiz vekil (surrogate) geçersiz."""
    i += 1
    parca = []
    while True:
        c = _jtr_kar(metin, i)
        if c == "":
            raise ValueError("kapanmamis metin")
        if c == '"':
            return "".join(parca), i + 1
        if c == "\\":
            e = _jtr_kar(metin, i + 1)
            if e in _JTR_KACIS:
                parca.append(_JTR_KACIS[e])
                i += 2
            elif e == "u":
                kod = _jtr_onalti(metin, i + 2)
                i += 6
                if 0xD800 <= kod <= 0xDBFF:
                    if metin[i:i + 2] != "\\u":
                        raise ValueError("essiz vekil")
                    alt = _jtr_onalti(metin, i + 2)
                    if not 0xDC00 <= alt <= 0xDFFF:
                        raise ValueError("essiz vekil")
                    kod = 0x10000 + ((kod - 0xD800) << 10) + (alt - 0xDC00)
                    i += 6
                elif 0xDC00 <= kod <= 0xDFFF:
                    raise ValueError("essiz vekil")
                parca.append(chr(kod))
            else:
                raise ValueError("gecersiz kacis")
        elif ord(c) < 0x20 or 0xD800 <= ord(c) <= 0xDFFF:
            raise ValueError("kacirilmamis denetim karakteri")
        else:
            parca.append(c)
            i += 1


def _jtr_deger(metin, i):
    """Yalnız sayıl (scalar) değer; dizi ya da nesne burada geçersizdir (derinlik en çok 2)."""
    c = _jtr_kar(metin, i)
    if c == '"':
        return _jtr_metin(metin, i)
    for yazim, hucre in (("true", "true"), ("false", "false"), ("null", "")):
        if metin.startswith(yazim, i):
            return hucre, i + len(yazim)
    eslesme = _JTR_SAYI.match(metin, i)
    if eslesme:
        return eslesme.group(), eslesme.end()
    raise ValueError("gecersiz deger")


def _jtr_nesne(metin, i):
    """metin[i] == '{'; ({anahtar: hücre}, sonraki konum). Yinelenen anahtar geçersiz."""
    nesne = {}
    i = _jtr_bosluk_gec(metin, i + 1)
    if _jtr_kar(metin, i) == "}":
        return nesne, i + 1
    while True:
        i = _jtr_bosluk_gec(metin, i)
        if _jtr_kar(metin, i) != '"':
            raise ValueError("anahtar bekleniyor")
        anahtar, i = _jtr_metin(metin, i)
        if anahtar in nesne:
            raise ValueError("yinelenen anahtar")
        i = _jtr_bosluk_gec(metin, i)
        if _jtr_kar(metin, i) != ":":
            raise ValueError("iki nokta bekleniyor")
        i = _jtr_bosluk_gec(metin, i + 1)
        nesne[anahtar], i = _jtr_deger(metin, i)
        i = _jtr_bosluk_gec(metin, i)
        c = _jtr_kar(metin, i)
        if c == ",":
            i += 1
        elif c == "}":
            return nesne, i + 1
        else:
            raise ValueError("virgul ya da kapanis bekleniyor")


def _jtr_dizi(metin):
    """Tüm metin: boşluk, nesne dizisi, boşluk; artık karakter geçersiz."""
    nesneler = []
    i = _jtr_bosluk_gec(metin, 0)
    if _jtr_kar(metin, i) != "[":
        raise ValueError("dizi degil")
    i = _jtr_bosluk_gec(metin, i + 1)
    if _jtr_kar(metin, i) == "]":
        i += 1
    else:
        while True:
            i = _jtr_bosluk_gec(metin, i)
            if _jtr_kar(metin, i) != "{":
                raise ValueError("oge nesne degil")
            nesne, i = _jtr_nesne(metin, i)
            nesneler.append(nesne)
            i = _jtr_bosluk_gec(metin, i)
            c = _jtr_kar(metin, i)
            if c == ",":
                i += 1
            elif c == "]":
                i += 1
                break
            else:
                raise ValueError("virgul ya da kapanis bekleniyor")
    if _jtr_bosluk_gec(metin, i) != len(metin):
        raise ValueError("artik karakter")
    return nesneler


def perform(request):
    if not isinstance(request, dict) or set(request) != {"json_text", "columns"}:
        raise ValueError("istek alanlari")
    metin, sutunlar = request["json_text"], request["columns"]
    if not isinstance(metin, str):
        raise ValueError("json_text metin degil")
    if not isinstance(sutunlar, list) or not 1 <= len(sutunlar) <= 256 or \
            not all(isinstance(ad, str) and ad for ad in sutunlar) or len(set(sutunlar)) != len(sutunlar):
        raise ValueError("gecersiz sutunlar")
    beklenen = set(sutunlar)
    satirlar = []
    for nesne in _jtr_dizi(metin):
        if set(nesne) != beklenen:
            raise ValueError("eksik ya da fazla anahtar")
        satirlar.append([nesne[ad] for ad in sutunlar])
    tablo = {"columns": list(sutunlar), "rows": satirlar}
    tablo_ac(tablo)
    return {"table": tablo}
