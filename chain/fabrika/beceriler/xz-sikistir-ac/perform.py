import base64 as _xza_base64
import lzma as _xza_lzma

_XZA_SINIR = 32768


def _xza_b64_coz(metin):
    """Kanonik standart Base64 (RFC 4648 §4, dolgulu, boşluksuz) metnini baytlara çevirir."""
    if not isinstance(metin, str):
        raise ValueError("base64 metin degil")
    try:
        veri = _xza_base64.b64decode(metin, validate=True)
    except (ValueError, TypeError):
        raise ValueError("gecersiz base64") from None
    if _xza_base64.b64encode(veri).decode("ascii") != metin:
        raise ValueError("kanonik olmayan base64")
    return veri


def _xza_sikistir(veri):
    if len(veri) > _XZA_SINIR:
        raise ValueError("girdi boyut siniri")
    return _xza_lzma.compress(veri, format=_xza_lzma.FORMAT_XZ, check=_xza_lzma.CHECK_CRC64, preset=6)


def _xza_ac(veri):
    """Art arda tam .xz akışları; akış dolgusu ya da artık bayt kabul edilmez, çıktı sınırında durur."""
    if not veri:
        raise ValueError("bos girdi")
    cikti = bytearray()
    kalan = veri
    while kalan:
        acici = _xza_lzma.LZMADecompressor(format=_xza_lzma.FORMAT_XZ)
        tampon = kalan
        try:
            while True:
                parca = acici.decompress(tampon, _XZA_SINIR - len(cikti) + 1)
                tampon = b""
                cikti += parca
                if len(cikti) > _XZA_SINIR:
                    raise ValueError("cikti boyut siniri")
                if acici.eof:
                    break
                if acici.needs_input:
                    raise ValueError("kesik akis")
        except (_xza_lzma.LZMAError, EOFError):
            raise ValueError("bozuk xz akisi") from None
        kalan = acici.unused_data
    return bytes(cikti)


def perform(request):
    if not isinstance(request, dict) or set(request) != {"mode", "data_base64"}:
        raise ValueError("istek alanlari")
    kip = request["mode"]
    if not isinstance(kip, str) or kip not in ("compress", "decompress"):
        raise ValueError("gecersiz mode")
    veri = _xza_b64_coz(request["data_base64"])
    sonuc = _xza_sikistir(veri) if kip == "compress" else _xza_ac(veri)
    return {"data_base64": _xza_base64.b64encode(sonuc).decode("ascii")}
