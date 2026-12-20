import base64
import struct
import zlib

_ZBD_KAYIT_SINIR = 1048576


def _zbd_b64_coz(metin):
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


class _ZbdYapiHatasi(Exception):
    """Arşiv yapısı okunamadı (sonuçtur, girdi hatası değildir)."""


def _zbd_kayitlar(veri):
    """ZIP okuma kuralına göre merkez dizin kayıtları; yapı okunamazsa _ZbdYapiHatasi."""
    n = len(veri)
    yer = None
    for p in range(n - 22, max(0, n - 22 - 0xFFFF) - 1, -1):
        if veri[p:p + 4] == b"PK\x05\x06" and p + 22 + struct.unpack_from("<H", veri, p + 20)[0] == n:
            yer = p
            break
    if yer is None:
        raise _ZbdYapiHatasi("EOCD bulunamadi")
    disk, dizin_disk, bu_disk, toplam, dizin_boy, dizin_ofset = struct.unpack_from("<HHHHII", veri, yer + 4)
    if 0xFFFF in (disk, dizin_disk, bu_disk, toplam) or 0xFFFFFFFF in (dizin_boy, dizin_ofset):
        raise _ZbdYapiHatasi("ZIP64 desteklenmez")
    if disk != 0 or dizin_disk != 0 or bu_disk != toplam:
        raise _ZbdYapiHatasi("disk ya da kayit sayisi")
    dizin_son = dizin_ofset + dizin_boy
    if dizin_son > yer:
        raise _ZbdYapiHatasi("merkez dizin dosya disinda")
    kayitlar = []
    konum = dizin_ofset
    for _ in range(toplam):
        if konum + 46 > dizin_son or veri[konum:konum + 4] != b"PK\x01\x02":
            raise _ZbdYapiHatasi("merkez dizin imzasi")
        (bayrak, yontem, crc, sikili, acik, ad_uz, ek_uz, yorum_uz,
         yerel_ofset) = struct.unpack_from("<8xHH4xIIIHHH8xI", veri, konum)
        ad_bayt = veri[konum + 46:konum + 46 + ad_uz]
        konum += 46 + ad_uz + ek_uz + yorum_uz
        if konum > dizin_son:
            raise _ZbdYapiHatasi("merkez dizin kaydi tasiyor")
        if 0xFFFFFFFF in (sikili, acik, yerel_ofset):
            raise _ZbdYapiHatasi("ZIP64 desteklenmez")
        if yerel_ofset + 30 > n or veri[yerel_ofset:yerel_ofset + 4] != b"PK\x03\x04":
            raise _ZbdYapiHatasi("yerel baslik")
        yerel_ad_uz, yerel_ek_uz = struct.unpack_from("<HH", veri, yerel_ofset + 26)
        veri_bas = yerel_ofset + 30 + yerel_ad_uz + yerel_ek_uz
        if veri_bas > n or veri[yerel_ofset + 30:yerel_ofset + 30 + yerel_ad_uz] != ad_bayt:
            raise _ZbdYapiHatasi("yerel ad farkli")
        try:
            ad = ad_bayt.decode("utf-8") if bayrak & 0x0800 else ad_bayt.decode("cp437")
        except UnicodeDecodeError:
            raise _ZbdYapiHatasi("ad cozulemedi") from None
        kayitlar.append({"ad": ad, "bayrak": bayrak, "yontem": yontem, "crc": crc, "sikili": sikili,
                         "acik": acik, "veri_bas": veri_bas})
    if konum != dizin_son:
        raise _ZbdYapiHatasi("merkez dizin boyutu tutmuyor")
    return kayitlar


def _zbd_durum(veri, kayit):
    if kayit["bayrak"] & 0x0001:
        return "encrypted"
    if kayit["yontem"] not in (0, 8):
        return "unsupported_method"
    if kayit["acik"] > _ZBD_KAYIT_SINIR:
        return "data_error"
    son = kayit["veri_bas"] + kayit["sikili"]
    if son > len(veri):
        return "data_error"
    ham = veri[kayit["veri_bas"]:son]
    if kayit["yontem"] == 0:
        icerik = ham
    else:
        acici = zlib.decompressobj(-15)
        try:
            icerik = acici.decompress(ham, kayit["acik"] + 1)
        except zlib.error:
            return "data_error"
        if len(icerik) == kayit["acik"] and not acici.eof:
            return "data_error"
    if len(icerik) != kayit["acik"] or zlib.crc32(icerik) & 0xFFFFFFFF != kayit["crc"]:
        return "data_error"
    return "ok"


def perform(request):
    if not isinstance(request, dict) or set(request) != {"archive_base64"}:
        raise ValueError("istek alanlari")
    veri = _zbd_b64_coz(request["archive_base64"])
    sutunlar = ["name", "size", "crc32", "status"]
    try:
        kayitlar = _zbd_kayitlar(veri)
    except _ZbdYapiHatasi:
        return {"structure_ok": False, "valid": False, "table": {"columns": sutunlar, "rows": []}}
    satirlar = [[k["ad"], str(k["acik"]), format(k["crc"], "08x"), _zbd_durum(veri, k)] for k in kayitlar]
    return {"structure_ok": True, "valid": all(s[3] == "ok" for s in satirlar),
            "table": {"columns": sutunlar, "rows": satirlar}}
