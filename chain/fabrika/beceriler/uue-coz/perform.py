import base64 as _uuc_base64


def _uuc_ad_denetle(ad):
    """uue-kodla ad kuralı: UTF-8 ile 1-255 bayt; boşlukla başlamaz/bitmez; denetim karakteri, '/', '\\' yok."""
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


def _uuc_veri_satiri(satir):
    """(n, baytlar); satır kurala uymazsa ValueError."""
    if not satir:
        raise ValueError("uzunluk karakteri yok")
    n = (ord(satir[0]) - 32) & 63
    if n > 45:
        raise ValueError("satir uzunlugu 45'i asiyor")
    gerekli = 4 * ((n + 2) // 3)
    karakterler = satir[1:1 + gerekli]
    if len(karakterler) < gerekli:
        raise ValueError("kisa veri satiri")
    degerler = []
    for k in karakterler:
        if not 0x20 <= ord(k) <= 0x60:
            raise ValueError("gecersiz veri karakteri")
        degerler.append((ord(k) - 32) & 63)
    cikti = bytearray()
    for i in range(0, gerekli, 4):
        sayi = (degerler[i] << 18) | (degerler[i + 1] << 12) | (degerler[i + 2] << 6) | degerler[i + 3]
        cikti += bytes(((sayi >> 16) & 255, (sayi >> 8) & 255, sayi & 255))
    return n, bytes(cikti[:n])


def perform(request):
    if not isinstance(request, dict) or set(request) != {"uue_text"}:
        raise ValueError("istek alanlari")
    metin = request["uue_text"]
    if not isinstance(metin, str):
        raise ValueError("uue_text metin degil")
    satirlar = [s[:-1] if s.endswith("\r") else s for s in metin.split("\n")]
    bas = next((i for i, s in enumerate(satirlar) if s.startswith("begin ")), None)
    if bas is None:
        raise ValueError("begin satiri yok")
    baslik = satirlar[bas]
    kip = baslik[6:9]
    if len(kip) != 3 or any(k not in "01234567" for k in kip) or baslik[9:10] != " ":
        raise ValueError("gecersiz kip")
    ad = baslik[10:]
    _uuc_ad_denetle(ad)
    icerik = bytearray()
    i = bas + 1
    while True:
        if i >= len(satirlar):
            raise ValueError("end satiri yok")
        satir = satirlar[i]
        if satir == "end":
            raise ValueError("sifir uzunluk satiri olmadan end")
        n, veri = _uuc_veri_satiri(satir)
        i += 1
        if n == 0:
            break
        icerik += veri
    if i >= len(satirlar) or satirlar[i] != "end":
        raise ValueError("end satiri yok")
    return {"name": ad, "mode": kip, "content_base64": _uuc_base64.b64encode(bytes(icerik)).decode("ascii")}
