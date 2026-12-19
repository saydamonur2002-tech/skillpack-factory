import re as _tea_re

_TEA_RAKAM = "0123456789"
_TEA_AYIRICI = ".,"
_TEA_ARALIK = (" ", "\u00a0")
_TEA_HARF = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
_TEA_SAYI = _tea_re.compile(r"[0-9]+(?:[.,][0-9]+)*")
# Uzun kod önce denenir (TRY / TL ayrık ama sıra sabit kalsın diye).
_TEA_SIMGELER = (("₺", "TRY"), ("$", "USD"), ("€", "EUR"), ("£", "GBP"))
_TEA_KODLAR = (("TRY", "TRY"), ("USD", "USD"), ("EUR", "EUR"), ("GBP", "GBP"), ("TL", "TRY"))


def _tea_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != {"text"}:
        raise ValueError("istek alanlari")
    if not isinstance(request["text"], str):
        raise ValueError("text metin degil")


def _tea_harf_mi(metin, i):
    return 0 <= i < len(metin) and metin[i] in _TEA_HARF


def _tea_birim_burada(metin, i):
    """i konumunda başlayan birim: (uzunluk, kod) ya da None. Harfli kod tam sözcük olmalı."""
    for simge, kod in _TEA_SIMGELER:
        if metin.startswith(simge, i):
            return len(simge), kod
    for yazi, kod in _TEA_KODLAR:
        if metin.startswith(yazi, i) and not _tea_harf_mi(metin, i - 1) and not _tea_harf_mi(metin, i + len(yazi)):
            return len(yazi), kod
    return None


def _tea_birim_biten(metin, son):
    """son konumunda (dışlayarak) biten birim: (başlangıç, kod) ya da None."""
    for simge, kod in _TEA_SIMGELER:
        bas = son - len(simge)
        if bas >= 0 and metin.startswith(simge, bas):
            return bas, kod
    for yazi, kod in _TEA_KODLAR:
        bas = son - len(yazi)
        if bas >= 0 and metin.startswith(yazi, bas) and not _tea_harf_mi(metin, bas - 1) \
                and not _tea_harf_mi(metin, son):
            return bas, kod
    return None


def _tea_gruplar_uygun(parcalar):
    return 1 <= len(parcalar[0]) <= 3 and all(len(p) == 3 for p in parcalar[1:])


def _tea_oku(aday):
    """Sayı adayını ondalık metne çevirir; kurala uymazsa None."""
    nokta, virgul = aday.count("."), aday.count(",")
    if nokta and virgul:
        ondalik = aday[max(aday.rfind("."), aday.rfind(","))]
        binlik = "," if ondalik == "." else "."
        if aday.count(ondalik) != 1:
            return None
        tam, kesir = aday.split(ondalik)
        parcalar = tam.split(binlik)
        if not _tea_gruplar_uygun(parcalar):
            return None
        return "".join(parcalar) + "." + kesir
    if not nokta and not virgul:
        return aday
    ayirici = "." if nokta else ","
    parcalar = aday.split(ayirici)
    if len(parcalar) > 2:
        return "".join(parcalar) if _tea_gruplar_uygun(parcalar) else None
    once, sonra = parcalar
    if 1 <= len(once) <= 3 and len(sonra) == 3:
        return once + sonra
    return once + "." + sonra


def _tea_sinir_uygun(metin, bas, son):
    if bas > 0 and (metin[bas - 1] in _TEA_RAKAM or metin[bas - 1] in _TEA_AYIRICI):
        return False
    if son < len(metin):
        if metin[son] in _TEA_RAKAM:
            return False
        if metin[son] in _TEA_AYIRICI and son + 1 < len(metin) and metin[son + 1] in _TEA_RAKAM:
            return False
    return True


def perform(request):
    _tea_istek_denetle(request)
    metin = request["text"]
    satirlar = []
    for e in _TEA_SAYI.finditer(metin):
        bas, son = e.start(), e.end()
        if not _tea_sinir_uygun(metin, bas, son):
            continue
        tutar = _tea_oku(e.group(0))
        if tutar is None:
            continue
        bulgu = None
        for ara in (0, 1):
            if ara and not (son < len(metin) and metin[son] in _TEA_ARALIK):
                break
            birim = _tea_birim_burada(metin, son + ara)
            if birim is not None:
                bulgu = (bas, son + ara + birim[0], birim[1])
                break
        if bulgu is None:
            for ara in (0, 1):
                if ara and not (bas > 0 and metin[bas - 1] in _TEA_ARALIK):
                    break
                birim = _tea_birim_biten(metin, bas - ara)
                if birim is not None:
                    bulgu = (birim[0], son, birim[1])
                    break
        if bulgu is None:
            continue
        b, s, kod = bulgu
        satirlar.append([metin[b:s], tutar, kod, str(b)])
    return {"table": {"columns": ["text", "amount", "currency", "start"], "rows": satirlar}}
