import base64 as _apb_base64
import binascii as _apb_binascii


def _apb_b64_coz(metin):
    """Kanonik standart Base64 (RFC 4648 §4, dolgulu, boşluksuz); değilse ValueError."""
    if not isinstance(metin, str):
        raise ValueError("base64 metin degil")
    try:
        veri = _apb_base64.b64decode(metin, validate=True)
    except (_apb_binascii.Error, ValueError):
        raise ValueError("gecersiz base64") from None
    if _apb_base64.b64encode(veri).decode("ascii") != metin:
        raise ValueError("kanonik olmayan base64")
    return veri


def perform(request):
    if not isinstance(request, dict) or set(request) != {"parts"}:
        raise ValueError("istek alanlari")
    parcalar = request["parts"]
    if not isinstance(parcalar, list) or not 1 <= len(parcalar) <= 1000:
        raise ValueError("parca listesi")
    birlesik = bytearray()
    for parca in parcalar:
        veri = _apb_b64_coz(parca)
        if not veri:
            raise ValueError("bos parca")
        birlesik += veri
    return {"content_base64": _apb_base64.b64encode(bytes(birlesik)).decode("ascii")}
