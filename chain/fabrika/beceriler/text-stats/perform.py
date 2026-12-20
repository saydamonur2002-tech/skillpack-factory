def _tst_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != {"text"}:
        raise ValueError("istek alanlari")
    if not isinstance(request["text"], str):
        raise ValueError("text metin degil")


def _tst_satirlar(metin):
    """LF, CRLF, CR satır sonu (CRLF tek); satır sonu satıra dahil değil; sondaki satır sonundan sonra boş satır yok."""
    satirlar = []
    bas = 0
    i = 0
    uzunluk = len(metin)
    while i < uzunluk:
        c = metin[i]
        if c == "\n" or c == "\r":
            satirlar.append(metin[bas:i])
            if c == "\r" and i + 1 < uzunluk and metin[i + 1] == "\n":
                i += 1
            bas = i + 1
        i += 1
    if bas < uzunluk:
        satirlar.append(metin[bas:])
    return satirlar


def _tst_sozcuk_sayisi(metin):
    """Boşluk karakteri (str.isspace) olmayan karakterlerin en uzun kesintisiz dizileri."""
    sayi = 0
    icinde = False
    for c in metin:
        if c.isspace():
            icinde = False
        elif not icinde:
            icinde = True
            sayi += 1
    return sayi


def perform(request):
    _tst_istek_denetle(request)
    metin = request["text"]
    satirlar = _tst_satirlar(metin)
    return {
        "characters": len(metin),
        "bytes_utf8": len(metin.encode("utf-8")),
        "lines": len(satirlar),
        "blank_lines": sum(1 for s in satirlar if all(c.isspace() for c in s)),
        "words": _tst_sozcuk_sayisi(metin),
        "longest_line": max((len(s) for s in satirlar), default=0),
    }
