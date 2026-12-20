import base64 as _uuk_base64
import binascii as _uuk_binascii


def _uuk_b64_coz(metin):
    """Kanonik standart Base64 (RFC 4648 §4, dolgulu, boşluksuz); değilse ValueError."""
    if not isinstance(metin, str):
        raise ValueError("base64 metin degil")
    try:
        veri = _uuk_base64.b64decode(metin, validate=True)
    except (_uuk_binascii.Error, ValueError):
        raise ValueError("gecersiz base64") from None
    if _uuk_base64.b64encode(veri).decode("ascii") != metin:
        raise ValueError("kanonik olmayan base64")
    return veri


def _uuk_ad_denetle(ad):
    """UTF-8 ile 1-255 bayt; boşlukla başlamaz/bitmez; denetim karakteri, '/' ve '\\' yok."""
    if not isinstance(ad, str):
        raise ValueError("ad metin degil")
    try:
        baytlar = ad.encode("utf-8")
    except UnicodeEncodeError:
        raise ValueError("ad utf-8 degil") from None
    if not 1 <= len(baytlar) <= 255:
        raise ValueError("ad uzunlugu")
    if ad[0] == " " or ad[-1] == " ":
        raise ValueError("ad boslukla basliyor ya da bitiyor")
    for k in ad:
        if ord(k) <= 0x1F or ord(k) == 0x7F or k in "/\\":
            raise ValueError("ad yasak karakter")


def _uuk_karakter(v):
    return "`" if v == 0 else chr(32 + v)


def _uuk_satir(parca):
    """Bir veri satırı: uzunluk karakteri + 3 baytlık grupların 4 karakteri + '\\n'."""
    n = len(parca)
    tam = parca + b"\x00" * (-n % 3)
    karakterler = [_uuk_karakter(n)]
    for i in range(0, len(tam), 3):
        sayi = (tam[i] << 16) | (tam[i + 1] << 8) | tam[i + 2]
        karakterler += [_uuk_karakter((sayi >> kayma) & 63) for kayma in (18, 12, 6, 0)]
    return "".join(karakterler) + "\n"


def perform(request):
    if not isinstance(request, dict) or set(request) != {"name", "content_base64"}:
        raise ValueError("istek alanlari")
    ad = request["name"]
    _uuk_ad_denetle(ad)
    icerik = _uuk_b64_coz(request["content_base64"])
    satirlar = [f"begin 644 {ad}\n"]
    satirlar += [_uuk_satir(icerik[i:i + 45]) for i in range(0, len(icerik), 45)]
    satirlar += ["`\n", "end\n"]
    return {"uue_text": "".join(satirlar)}
