import base64
import struct


def _zyo_b64_coz(metin):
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


def _zyo_eocd(veri):
    """Sondan geriye: imzası tutan ve yorum uzunluğu dosya sonuna tam oturan son EOCD'nin yeri."""
    n = len(veri)
    for yer in range(n - 22, max(0, n - 22 - 0xFFFF) - 1, -1):
        if veri[yer:yer + 4] == b"PK\x05\x06" and yer + 22 + struct.unpack_from("<H", veri, yer + 20)[0] == n:
            alanlar = struct.unpack_from("<HHHHII", veri, yer + 4)
            if any(a == 0xFFFF for a in alanlar[:4]) or any(a == 0xFFFFFFFF for a in alanlar[4:]):
                raise ValueError("ZIP64 desteklenmez")
            return yer
    raise ValueError("EOCD bulunamadi")


def perform(request):
    if not isinstance(request, dict) or set(request) != {"archive_base64"}:
        raise ValueError("istek alanlari")
    veri = _zyo_b64_coz(request["archive_base64"])
    yorum = veri[_zyo_eocd(veri) + 22:]
    try:
        metin = yorum.decode("utf-8")
    except UnicodeDecodeError:
        metin = None
    return {"comment_base64": base64.b64encode(yorum).decode("ascii"), "comment_text": metin}
