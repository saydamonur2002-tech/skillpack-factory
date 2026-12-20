import base64
import struct
import zlib

_ZAO_EN_FAZLA_UYE = 1000


def _zao_b64_coz(metin):
    """Kanonik standart Base64 (RFC 4648 §4, dolgulu, boşluksuz) metnini baytlara çevirir."""
    if not isinstance(metin, str):
        raise ValueError("base64 metin degil")
    try:
        veri = base64.b64decode(metin, validate=True)
    except (ValueError, TypeError):
        raise ValueError("gecersiz base64") from None
    if base64.b64encode(veri).decode("ascii") != metin:
        raise ValueError("kanonik olmayan base64")
    return veri


def _zao_ad_baytlari(ad):
    """Üye adı kuralına uyan adın UTF-8 baytları; uymazsa ValueError."""
    if not isinstance(ad, str):
        raise ValueError("ad metin degil")
    try:
        bayt = ad.encode("utf-8")
    except UnicodeEncodeError:
        raise ValueError("ad UTF-8 degil") from None
    if not 1 <= len(bayt) <= 255:
        raise ValueError("ad uzunlugu")
    if "\\" in ad or any(ord(c) < 0x20 or ord(c) == 0x7F for c in ad):
        raise ValueError("yasak karakter")
    if any(parca in ("", ".", "..") for parca in ad.split("/")):
        raise ValueError("gecersiz yol bileseni")
    return bayt


def perform(request):
    if not isinstance(request, dict) or set(request) != {"files"}:
        raise ValueError("istek alanlari")
    dosyalar = request["files"]
    if not isinstance(dosyalar, list) or not 1 <= len(dosyalar) <= _ZAO_EN_FAZLA_UYE:
        raise ValueError("files listesi")
    uyeler = []
    gorulen = set()
    for oge in dosyalar:
        if not isinstance(oge, dict) or set(oge) != {"name", "content_base64"}:
            raise ValueError("uye alanlari")
        ad = _zao_ad_baytlari(oge["name"])
        if ad in gorulen:
            raise ValueError("yinelenen ad")
        gorulen.add(ad)
        uyeler.append((ad, _zao_b64_coz(oge["content_base64"])))

    yerel = []
    merkez = []
    ofset = 0
    for ad, icerik in uyeler:
        crc = zlib.crc32(icerik) & 0xFFFFFFFF
        boyut = len(icerik)
        if boyut > 0xFFFFFFFE:
            raise ValueError("uye cok buyuk")
        baslik = struct.pack("<4sHHHHHIIIHH", b"PK\x03\x04", 20, 0x0800, 0, 0x0000, 0x0021,
                             crc, boyut, boyut, len(ad), 0) + ad
        merkez.append(struct.pack("<4sHHHHHHIIIHHHHHII", b"PK\x01\x02", 0x0314, 20, 0x0800, 0, 0x0000, 0x0021,
                                  crc, boyut, boyut, len(ad), 0, 0, 0, 0, 0x81A40000, ofset) + ad)
        yerel.append(baslik)
        yerel.append(icerik)
        ofset += len(baslik) + boyut
    dizin = b"".join(merkez)
    if ofset > 0xFFFFFFFE or len(dizin) > 0xFFFFFFFE:
        raise ValueError("arsiv cok buyuk")
    son = struct.pack("<4sHHHHIIH", b"PK\x05\x06", 0, 0, len(uyeler), len(uyeler), len(dizin), ofset, 0)
    arsiv = b"".join(yerel) + dizin + son
    return {"archive_base64": base64.b64encode(arsiv).decode("ascii")}
