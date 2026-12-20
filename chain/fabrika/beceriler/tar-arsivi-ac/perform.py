import base64 as _taa_base64
import binascii as _taa_binascii


def _taa_b64_coz(metin):
    """Kanonik standart Base64 (RFC 4648 §4, dolgulu, boşluksuz); değilse ValueError."""
    if not isinstance(metin, str):
        raise ValueError("base64 metin degil")
    try:
        veri = _taa_base64.b64decode(metin, validate=True)
    except (_taa_binascii.Error, ValueError):
        raise ValueError("gecersiz base64") from None
    if _taa_base64.b64encode(veri).decode("ascii") != metin:
        raise ValueError("kanonik olmayan base64")
    return veri


def _taa_sekizlik(alan):
    """Baştaki boşluklar atlanır; en az bir sekizlik rakam, ardından NUL ya da boşluk (alan içinde) gelmeli."""
    i = 0
    while i < len(alan) and alan[i] == 0x20:
        i += 1
    bas = i
    while i < len(alan) and 0x30 <= alan[i] <= 0x37:
        i += 1
    if i == bas or i >= len(alan) or alan[i] not in (0x00, 0x20):
        raise ValueError("gecersiz sekizlik alan")
    return int(alan[bas:i], 8)


def _taa_nul_kes(alan):
    yer = alan.find(b"\x00")
    return alan if yer < 0 else alan[:yer]


def _taa_ad_denetle(ad):
    """Üye adı kuralı (zip-slip engeli)."""
    if not 1 <= len(ad.encode("utf-8")) <= 255:
        raise ValueError("ad uzunlugu")
    if any(ord(k) <= 0x1F or ord(k) == 0x7F or k == "\\" for k in ad):
        raise ValueError("ad yasak karakter")
    if ad.startswith("/") or ad.endswith("/"):
        raise ValueError("ad / ile basliyor ya da bitiyor")
    if any(b in ("", ".", "..") for b in ad.split("/")):
        raise ValueError("gecersiz yol bileseni")


def perform(request):
    if not isinstance(request, dict) or set(request) != {"archive_base64"}:
        raise ValueError("istek alanlari")
    veri = _taa_b64_coz(request["archive_base64"])
    if len(veri) % 512:
        raise ValueError("arsiv 512'nin kati degil")
    dosyalar = []
    gorulen = set()
    toplam = 0
    yer = 0
    while yer < len(veri):
        blok = veri[yer:yer + 512]
        if not any(blok):
            break
        if _taa_sekizlik(blok[148:156]) != sum(blok[:148]) + 8 * 0x20 + sum(blok[156:]):
            raise ValueError("saglama toplami tutmuyor")
        boyut = _taa_sekizlik(blok[124:136])
        tur = blok[156:157]
        ad_baytlari = _taa_nul_kes(blok[0:100])
        if _taa_nul_kes(blok[257:263]) == b"ustar":
            onek = _taa_nul_kes(blok[345:500])
            if onek:
                ad_baytlari = onek + b"/" + ad_baytlari
        try:
            ad = ad_baytlari.decode("utf-8")
        except UnicodeDecodeError:
            raise ValueError("ad utf-8 degil") from None
        bas = yer + 512
        son = bas + boyut
        if son > len(veri):
            raise ValueError("icerik arsiv sonunu asiyor")
        if tur in (b"0", b"\x00"):
            _taa_ad_denetle(ad)
            if ad in gorulen:
                raise ValueError("yinelenen ad")
            gorulen.add(ad)
            toplam += boyut
            if toplam > 1048576:
                raise ValueError("acilan icerik siniri")
            dosyalar.append({"name": ad,
                             "content_base64": _taa_base64.b64encode(veri[bas:son]).decode("ascii")})
        elif tur == b"5":
            if boyut != 0:
                raise ValueError("dizin boyutu 0 degil")
        else:
            raise ValueError("desteklenmeyen uye turu")
        yer = bas + boyut + (-boyut % 512)
    return {"files": dosyalar}
