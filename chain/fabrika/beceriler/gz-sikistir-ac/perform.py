import base64 as _gza_base64
import struct as _gza_struct
import zlib as _gza_zlib

_GZA_SINIR = 32768
_GZA_BASLIK = bytes((0x1F, 0x8B, 0x08, 0x00, 0x00, 0x00, 0x00, 0x00, 0x02, 0xFF))
_GZA_FHCRC, _GZA_FEXTRA, _GZA_FNAME, _GZA_FCOMMENT, _GZA_AYRILMIS = 0x02, 0x04, 0x08, 0x10, 0xE0


def _gza_b64_coz(metin):
    """Kanonik standart Base64 (RFC 4648 §4, dolgulu, boşluksuz) metnini baytlara çevirir."""
    if not isinstance(metin, str):
        raise ValueError("base64 metin degil")
    try:
        veri = _gza_base64.b64decode(metin, validate=True)
    except (ValueError, TypeError):
        raise ValueError("gecersiz base64") from None
    if _gza_base64.b64encode(veri).decode("ascii") != metin:
        raise ValueError("kanonik olmayan base64")
    return veri


def _gza_sikistir(veri):
    if len(veri) > _GZA_SINIR:
        raise ValueError("girdi boyut siniri")
    sikistirici = _gza_zlib.compressobj(9, _gza_zlib.DEFLATED, -15, 8, _gza_zlib.Z_DEFAULT_STRATEGY)
    govde = sikistirici.compress(veri) + sikistirici.flush()
    return _GZA_BASLIK + govde + _gza_struct.pack("<II", _gza_zlib.crc32(veri) & 0xFFFFFFFF,
                                                  len(veri) & 0xFFFFFFFF)


def _gza_baslik_sonu(veri, bas):
    """RFC 1952 üye başlığını ayrıştırır; gövdenin başladığı konumu döndürür."""
    if len(veri) - bas < 10:
        raise ValueError("kesik baslik")
    if veri[bas] != 0x1F or veri[bas + 1] != 0x8B:
        raise ValueError("gzip imzasi yok")
    if veri[bas + 2] != 8:
        raise ValueError("yontem 8 degil")
    bayrak = veri[bas + 3]
    if bayrak & _GZA_AYRILMIS:
        raise ValueError("ayrilmis bayrak biti")
    konum = bas + 10
    if bayrak & _GZA_FEXTRA:
        if len(veri) - konum < 2:
            raise ValueError("kesik XLEN")
        xlen = _gza_struct.unpack_from("<H", veri, konum)[0]
        konum += 2 + xlen
        if konum > len(veri):
            raise ValueError("kesik FEXTRA")
    for bit in (_GZA_FNAME, _GZA_FCOMMENT):
        if bayrak & bit:
            son = veri.find(b"\x00", konum)
            if son < 0:
                raise ValueError("kesik ad ya da yorum")
            konum = son + 1
    if bayrak & _GZA_FHCRC:
        if len(veri) - konum < 2:
            raise ValueError("kesik FHCRC")
        if _gza_struct.unpack_from("<H", veri, konum)[0] != _gza_zlib.crc32(veri[bas:konum]) & 0xFFFF:
            raise ValueError("baslik CRC tutmuyor")
        konum += 2
    return konum


def _gza_ac(veri):
    if not veri:
        raise ValueError("bos girdi")
    cikti = bytearray()
    kalan = veri
    while kalan:
        govde_bas = _gza_baslik_sonu(kalan, 0)
        acici = _gza_zlib.decompressobj(-15)
        uye_bas = len(cikti)
        tampon = kalan[govde_bas:]
        try:
            while True:
                parca = acici.decompress(tampon, _GZA_SINIR - len(cikti) + 1)
                cikti += parca
                if len(cikti) > _GZA_SINIR:
                    raise ValueError("cikti boyut siniri")
                if acici.eof:
                    break
                tampon = acici.unconsumed_tail
                if not parca and not tampon:
                    raise ValueError("kesik deflate")
        except _gza_zlib.error:
            raise ValueError("deflate bozuk") from None
        artan = acici.unused_data
        if len(artan) < 8:
            raise ValueError("kesik kuyruk")
        crc, isize = _gza_struct.unpack_from("<II", artan, 0)
        uye = bytes(cikti[uye_bas:])
        if crc != _gza_zlib.crc32(uye) & 0xFFFFFFFF or isize != len(uye) & 0xFFFFFFFF:
            raise ValueError("CRC ya da ISIZE tutmuyor")
        kalan = artan[8:]
    return bytes(cikti)


def perform(request):
    if not isinstance(request, dict) or set(request) != {"mode", "data_base64"}:
        raise ValueError("istek alanlari")
    kip = request["mode"]
    if not isinstance(kip, str) or kip not in ("compress", "decompress"):
        raise ValueError("gecersiz mode")
    veri = _gza_b64_coz(request["data_base64"])
    sonuc = _gza_sikistir(veri) if kip == "compress" else _gza_ac(veri)
    return {"data_base64": _gza_base64.b64encode(sonuc).decode("ascii")}
