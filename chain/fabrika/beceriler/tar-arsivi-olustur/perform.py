import base64 as _tao_base64
import binascii as _tao_binascii


def _tao_b64_coz(metin):
    """Kanonik standart Base64 (RFC 4648 §4, dolgulu, boşluksuz); değilse ValueError."""
    if not isinstance(metin, str):
        raise ValueError("base64 metin degil")
    try:
        veri = _tao_base64.b64decode(metin, validate=True)
    except (_tao_binascii.Error, ValueError):
        raise ValueError("gecersiz base64") from None
    if _tao_base64.b64encode(veri).decode("ascii") != metin:
        raise ValueError("kanonik olmayan base64")
    return veri


def _tao_ad_baytlari(ad):
    """Üye adı kuralı (zip-slip engeli); UTF-8 baytlarını verir."""
    if not isinstance(ad, str):
        raise ValueError("ad metin degil")
    try:
        baytlar = ad.encode("utf-8")
    except UnicodeEncodeError:
        raise ValueError("ad utf-8 degil") from None
    if not 1 <= len(baytlar) <= 255:
        raise ValueError("ad uzunlugu")
    if any(ord(k) <= 0x1F or ord(k) == 0x7F or k == "\\" for k in ad):
        raise ValueError("ad yasak karakter")
    if ad.startswith("/") or ad.endswith("/"):
        raise ValueError("ad / ile basliyor ya da bitiyor")
    if any(b in ("", ".", "..") for b in ad.split("/")):
        raise ValueError("gecersiz yol bileseni")
    return baytlar


def _tao_bol(baytlar):
    """(prefix, name): 100 bayta sığarsa prefix boş; değilse uyan en soldaki '/' işaretinden bölünür."""
    if len(baytlar) <= 100:
        return b"", baytlar
    for yer, bayt in enumerate(baytlar):
        if bayt == 0x2F and yer <= 155 and 1 <= len(baytlar) - yer - 1 <= 100:
            return baytlar[:yer], baytlar[yer + 1:]
    raise ValueError("ad ustar alanlarina bolunemiyor")


def _tao_alan(deger, uzunluk):
    return deger + b"\x00" * (uzunluk - len(deger))


def _tao_baslik(onek, ad, boyut):
    baslik = b"".join([
        _tao_alan(ad, 100),                  # name 0:100
        b"0000644\x00",                      # mode 100:8
        b"0000000\x00",                      # uid 108:8
        b"0000000\x00",                      # gid 116:8
        b"%011o\x00" % boyut,                # size 124:12
        b"00000000000\x00",                  # mtime 136:12
        b" " * 8,                            # chksum 148:8 (hesapta boşluk)
        b"0",                                # typeflag 156:1
        b"\x00" * 100,                       # linkname 157:100
        b"ustar\x00",                        # magic 257:6
        b"00",                               # version 263:2
        b"\x00" * 32,                        # uname 265:32
        b"\x00" * 32,                        # gname 297:32
        b"0000000\x00",                      # devmajor 329:8
        b"0000000\x00",                      # devminor 337:8
        _tao_alan(onek, 155),                # prefix 345:155
        b"\x00" * 12,                        # 500:12
    ])
    toplam = sum(baslik)
    return baslik[:148] + b"%06o\x00 " % toplam + baslik[156:]


def perform(request):
    if not isinstance(request, dict) or set(request) != {"files"}:
        raise ValueError("istek alanlari")
    dosyalar = request["files"]
    if not isinstance(dosyalar, list) or not 1 <= len(dosyalar) <= 1000:
        raise ValueError("dosya listesi")
    gorulen = set()
    parcalar = []
    for oge in dosyalar:
        if not isinstance(oge, dict) or set(oge) != {"name", "content_base64"}:
            raise ValueError("oge alanlari")
        baytlar = _tao_ad_baytlari(oge["name"])
        if baytlar in gorulen:
            raise ValueError("yinelenen ad")
        gorulen.add(baytlar)
        onek, ad = _tao_bol(baytlar)
        icerik = _tao_b64_coz(oge["content_base64"])
        if len(icerik) > 8 ** 11 - 1:
            raise ValueError("icerik cok buyuk")
        parcalar += [_tao_baslik(onek, ad, len(icerik)), icerik, b"\x00" * (-len(icerik) % 512)]
    parcalar.append(b"\x00" * 1024)
    arsiv = b"".join(parcalar)
    arsiv += b"\x00" * (-len(arsiv) % 10240)
    return {"archive_base64": _tao_base64.b64encode(arsiv).decode("ascii")}
