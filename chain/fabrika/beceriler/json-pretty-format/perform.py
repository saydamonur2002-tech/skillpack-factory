import re as _jpf_re

_JPF_BOSLUK = " \t\n\r"
_JPF_SAYI = _jpf_re.compile(r"-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][-+]?[0-9]+)?")
_JPF_ONALTI = _jpf_re.compile(r"[0-9a-fA-F]{4}")
_JPF_KACIS = {'"': '"', "\\": "\\", "/": "/", "b": "\b", "f": "\f", "n": "\n", "r": "\r", "t": "\t"}
_JPF_YAZ_KACIS = {'"': '\\"', "\\": "\\\\", "\b": "\\b", "\t": "\\t", "\n": "\\n", "\f": "\\f", "\r": "\\r"}
_JPF_EN_DERIN = 100


def _jpf_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != {"json_text", "indent", "sort_keys"}:
        raise ValueError("istek alanlari")
    if not isinstance(request["json_text"], str):
        raise ValueError("json_text metin degil")
    girinti = request["indent"]
    if isinstance(girinti, bool) or not isinstance(girinti, int) or not 0 <= girinti <= 8:
        raise ValueError("indent")
    if not isinstance(request["sort_keys"], bool):
        raise ValueError("sort_keys")


def _jpf_bosluk_atla(metin, i):
    while i < len(metin) and metin[i] in _JPF_BOSLUK:
        i += 1
    return i


def _jpf_onalti(metin, i):
    if not _JPF_ONALTI.fullmatch(metin, i, i + 4):
        raise ValueError("\\u kacisi")
    return int(metin[i:i + 4], 16)


def _jpf_dizgi(metin, i):
    """metin[i] açılış tırnağı; (çözülmüş değer, kapanıştan sonraki konum)."""
    parcalar = []
    i += 1
    uzunluk = len(metin)
    while True:
        if i >= uzunluk:
            raise ValueError("kapanmamis dizgi")
        c = metin[i]
        if c == '"':
            return "".join(parcalar), i + 1
        if c == "\\":
            if i + 1 >= uzunluk:
                raise ValueError("yarim kacis")
            k = metin[i + 1]
            if k in _JPF_KACIS:
                parcalar.append(_JPF_KACIS[k])
                i += 2
                continue
            if k != "u":
                raise ValueError("gecersiz kacis")
            kod = _jpf_onalti(metin, i + 2)
            i += 6
            if 0xD800 <= kod <= 0xDBFF:
                if not (metin.startswith("\\u", i)):
                    raise ValueError("esi olmayan vekil")
                alt = _jpf_onalti(metin, i + 2)
                if not 0xDC00 <= alt <= 0xDFFF:
                    raise ValueError("esi olmayan vekil")
                kod = 0x10000 + ((kod - 0xD800) << 10) + (alt - 0xDC00)
                i += 6
            elif 0xDC00 <= kod <= 0xDFFF:
                raise ValueError("esi olmayan vekil")
            parcalar.append(chr(kod))
            continue
        o = ord(c)
        if o < 0x20:
            raise ValueError("kacissiz denetim karakteri")
        if 0xD800 <= o <= 0xDFFF:
            raise ValueError("esi olmayan vekil")
        parcalar.append(c)
        i += 1


def _jpf_deger(metin, i, derinlik):
    """metin[i] bir değerin başı (boşluk atlanmış); (düğüm, sonraki konum).

    Düğümler: ("ham", metin) sayı ve sabitler için, ("dizgi", değer), ("dizi", [düğüm]),
    ("nesne", [(anahtar, düğüm)])."""
    if i >= len(metin):
        raise ValueError("deger bekleniyor")
    c = metin[i]
    if c == "{":
        if derinlik + 1 > _JPF_EN_DERIN:
            raise ValueError("derinlik")
        ogeler = []
        anahtarlar = set()
        i = _jpf_bosluk_atla(metin, i + 1)
        if i < len(metin) and metin[i] == "}":
            return ("nesne", ogeler), i + 1
        while True:
            if i >= len(metin) or metin[i] != '"':
                raise ValueError("anahtar bekleniyor")
            anahtar, i = _jpf_dizgi(metin, i)
            if anahtar in anahtarlar:
                raise ValueError("yinelenen anahtar")
            anahtarlar.add(anahtar)
            i = _jpf_bosluk_atla(metin, i)
            if i >= len(metin) or metin[i] != ":":
                raise ValueError("':' bekleniyor")
            i = _jpf_bosluk_atla(metin, i + 1)
            dugum, i = _jpf_deger(metin, i, derinlik + 1)
            ogeler.append((anahtar, dugum))
            i = _jpf_bosluk_atla(metin, i)
            if i < len(metin) and metin[i] == ",":
                i = _jpf_bosluk_atla(metin, i + 1)
                continue
            if i < len(metin) and metin[i] == "}":
                return ("nesne", ogeler), i + 1
            raise ValueError("',' ya da '}' bekleniyor")
    if c == "[":
        if derinlik + 1 > _JPF_EN_DERIN:
            raise ValueError("derinlik")
        ogeler = []
        i = _jpf_bosluk_atla(metin, i + 1)
        if i < len(metin) and metin[i] == "]":
            return ("dizi", ogeler), i + 1
        while True:
            dugum, i = _jpf_deger(metin, i, derinlik + 1)
            ogeler.append(dugum)
            i = _jpf_bosluk_atla(metin, i)
            if i < len(metin) and metin[i] == ",":
                i = _jpf_bosluk_atla(metin, i + 1)
                continue
            if i < len(metin) and metin[i] == "]":
                return ("dizi", ogeler), i + 1
            raise ValueError("',' ya da ']' bekleniyor")
    if c == '"':
        deger, i = _jpf_dizgi(metin, i)
        return ("dizgi", deger), i
    for sabit in ("true", "false", "null"):
        if metin.startswith(sabit, i):
            return ("ham", sabit), i + len(sabit)
    eslesme = _JPF_SAYI.match(metin, i)
    if eslesme is None:
        raise ValueError("deger bekleniyor")
    return ("ham", eslesme.group()), eslesme.end()


def _jpf_ayristir(metin):
    i = _jpf_bosluk_atla(metin, 0)
    dugum, i = _jpf_deger(metin, i, 0)
    if _jpf_bosluk_atla(metin, i) != len(metin):
        raise ValueError("fazladan veri")
    return dugum


def _jpf_dizgi_yaz(deger):
    parcalar = ['"']
    for c in deger:
        if c in _JPF_YAZ_KACIS:
            parcalar.append(_JPF_YAZ_KACIS[c])
        elif ord(c) < 0x20:
            parcalar.append("\\u%04x" % ord(c))
        else:
            parcalar.append(c)
    parcalar.append('"')
    return "".join(parcalar)


def _jpf_utf16_anahtar(oge):
    # UTF-16BE baytlarının sözlük sırası, 16 bitlik kod birimlerinin sırasıyla aynıdır.
    return oge[0].encode("utf-16-be")


def _jpf_yaz(dugum, girinti, sirala, derinlik, cikti):
    tur, deger = dugum
    if tur == "ham":
        cikti.append(deger)
        return
    if tur == "dizgi":
        cikti.append(_jpf_dizgi_yaz(deger))
        return
    acilis, kapanis = ("[", "]") if tur == "dizi" else ("{", "}")
    if not deger:
        cikti.append(acilis + kapanis)
        return
    ogeler = deger
    if tur == "nesne" and sirala:
        ogeler = sorted(deger, key=_jpf_utf16_anahtar)
    ic = "\n" + " " * (girinti * (derinlik + 1)) if girinti else ""
    dis = "\n" + " " * (girinti * derinlik) if girinti else ""
    ayrac = ": " if girinti else ":"
    cikti.append(acilis)
    for sira, oge in enumerate(ogeler):
        if sira:
            cikti.append(",")
        cikti.append(ic)
        if tur == "nesne":
            cikti.append(_jpf_dizgi_yaz(oge[0]))
            cikti.append(ayrac)
            _jpf_yaz(oge[1], girinti, sirala, derinlik + 1, cikti)
        else:
            _jpf_yaz(oge, girinti, sirala, derinlik + 1, cikti)
    cikti.append(dis)
    cikti.append(kapanis)


def perform(request):
    _jpf_istek_denetle(request)
    dugum = _jpf_ayristir(request["json_text"])
    cikti = []
    _jpf_yaz(dugum, request["indent"], request["sort_keys"], 0, cikti)
    return {"text": "".join(cikti)}
