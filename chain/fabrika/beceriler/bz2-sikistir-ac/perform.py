import base64 as _bza_base64
import bz2 as _bza_bz2

_BZA_SINIR = 32768


def _bza_b64_coz(metin):
    """Kanonik standart Base64 (RFC 4648 §4, dolgulu, boşluksuz) metnini baytlara çevirir."""
    if not isinstance(metin, str):
        raise ValueError("base64 metin degil")
    try:
        veri = _bza_base64.b64decode(metin, validate=True)
    except (ValueError, TypeError):
        raise ValueError("gecersiz base64") from None
    if _bza_base64.b64encode(veri).decode("ascii") != metin:
        raise ValueError("kanonik olmayan base64")
    return veri


def _bza_sikistir(veri):
    if len(veri) > _BZA_SINIR:
        raise ValueError("girdi boyut siniri")
    return _bza_bz2.compress(veri, 9)


def _bza_ac(veri):
    """Art arda tam bzip2 akışları; son akıştan sonra bayt kalamaz, çıktı sınırı aşılınca durur."""
    if not veri:
        raise ValueError("bos girdi")
    cikti = bytearray()
    kalan = veri
    while kalan:
        acici = _bza_bz2.BZ2Decompressor()
        tampon = kalan
        try:
            while True:
                parca = acici.decompress(tampon, _BZA_SINIR - len(cikti) + 1)
                tampon = b""
                cikti += parca
                if len(cikti) > _BZA_SINIR:
                    raise ValueError("cikti boyut siniri")
                if acici.eof:
                    break
                if acici.needs_input:
                    raise ValueError("kesik akis")
        except (OSError, EOFError):
            raise ValueError("bozuk bzip2 akisi") from None
        kalan = acici.unused_data
    return bytes(cikti)


def perform(request):
    if not isinstance(request, dict) or set(request) != {"mode", "data_base64"}:
        raise ValueError("istek alanlari")
    kip = request["mode"]
    if not isinstance(kip, str) or kip not in ("compress", "decompress"):
        raise ValueError("gecersiz mode")
    veri = _bza_b64_coz(request["data_base64"])
    sonuc = _bza_sikistir(veri) if kip == "compress" else _bza_ac(veri)
    return {"data_base64": _bza_base64.b64encode(sonuc).decode("ascii")}
