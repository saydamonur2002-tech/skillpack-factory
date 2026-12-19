import base64
import struct
import zlib

_ZAA_TOPLAM_SINIR = 1048576


def _zaa_b64_coz(metin):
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


def _zaa_ad_gecerli(ad):
    """Üye adı (yol) kuralı: UTF-8 1–255 bayt, boş/./.. bileşen yok, \\ ve denetim karakteri yok."""
    if not 1 <= len(ad.encode("utf-8")) <= 255:
        return False
    if "\\" in ad or any(ord(c) < 0x20 or ord(c) == 0x7F for c in ad):
        return False
    return all(parca not in ("", ".", "..") for parca in ad.split("/"))


def _zaa_kayitlar(veri):
    """ZIP okuma kuralına göre merkez dizin kayıtları; yapı okunamazsa ValueError."""
    n = len(veri)
    yer = None
    for p in range(n - 22, max(0, n - 22 - 0xFFFF) - 1, -1):
        if veri[p:p + 4] == b"PK\x05\x06" and p + 22 + struct.unpack_from("<H", veri, p + 20)[0] == n:
            yer = p
            break
    if yer is None:
        raise ValueError("EOCD bulunamadi")
    disk, dizin_disk, bu_disk, toplam, dizin_boy, dizin_ofset = struct.unpack_from("<HHHHII", veri, yer + 4)
    if 0xFFFF in (disk, dizin_disk, bu_disk, toplam) or 0xFFFFFFFF in (dizin_boy, dizin_ofset):
        raise ValueError("ZIP64 desteklenmez")
    if disk != 0 or dizin_disk != 0 or bu_disk != toplam:
        raise ValueError("disk ya da kayit sayisi")
    dizin_son = dizin_ofset + dizin_boy
    if dizin_son > yer:
        raise ValueError("merkez dizin dosya disinda")
    kayitlar = []
    konum = dizin_ofset
    for _ in range(toplam):
        if konum + 46 > dizin_son or veri[konum:konum + 4] != b"PK\x01\x02":
            raise ValueError("merkez dizin imzasi")
        (bayrak, yontem, crc, sikili, acik, ad_uz, ek_uz, yorum_uz,
         yerel_ofset) = struct.unpack_from("<8xHH4xIIIHHH8xI", veri, konum)
        ad_bayt = veri[konum + 46:konum + 46 + ad_uz]
        konum += 46 + ad_uz + ek_uz + yorum_uz
        if konum > dizin_son:
            raise ValueError("merkez dizin kaydi tasiyor")
        if 0xFFFFFFFF in (sikili, acik, yerel_ofset):
            raise ValueError("ZIP64 desteklenmez")
        if yerel_ofset + 30 > n or veri[yerel_ofset:yerel_ofset + 4] != b"PK\x03\x04":
            raise ValueError("yerel baslik")
        yerel_ad_uz, yerel_ek_uz = struct.unpack_from("<HH", veri, yerel_ofset + 26)
        veri_bas = yerel_ofset + 30 + yerel_ad_uz + yerel_ek_uz
        if veri_bas > n or veri[yerel_ofset + 30:yerel_ofset + 30 + yerel_ad_uz] != ad_bayt:
            raise ValueError("yerel ad farkli")
        try:
            ad = ad_bayt.decode("utf-8") if bayrak & 0x0800 else ad_bayt.decode("cp437")
        except UnicodeDecodeError:
            raise ValueError("ad cozulemedi") from None
        kayitlar.append({"ad": ad, "bayrak": bayrak, "yontem": yontem, "crc": crc, "sikili": sikili,
                         "acik": acik, "veri_bas": veri_bas})
    if konum != dizin_son:
        raise ValueError("merkez dizin boyutu tutmuyor")
    return kayitlar


def _zaa_icerik(veri, kayit, sinir):
    """Kaydı açar; açık boyut sinir'i aşamaz, boyut ve CRC-32 merkez dizinle aynı olmalı."""
    if kayit["acik"] > sinir:
        raise ValueError("boyut siniri")
    son = kayit["veri_bas"] + kayit["sikili"]
    if son > len(veri):
        raise ValueError("veri dosya disinda")
    ham = veri[kayit["veri_bas"]:son]
    if kayit["yontem"] == 0:
        icerik = ham
    else:
        acici = zlib.decompressobj(-15)
        try:
            icerik = acici.decompress(ham, kayit["acik"] + 1)
        except zlib.error:
            raise ValueError("deflate bozuk") from None
        if len(icerik) == kayit["acik"] and not acici.eof:
            raise ValueError("deflate eksik")
    if len(icerik) != kayit["acik"] or zlib.crc32(icerik) & 0xFFFFFFFF != kayit["crc"]:
        raise ValueError("boyut ya da CRC tutmuyor")
    return icerik


def perform(request):
    if not isinstance(request, dict) or set(request) != {"archive_base64"}:
        raise ValueError("istek alanlari")
    veri = _zaa_b64_coz(request["archive_base64"])
    kayitlar = _zaa_kayitlar(veri)
    cikti = []
    gorulen = set()
    toplam = 0
    for kayit in kayitlar:
        if kayit["bayrak"] & 0x0001:
            raise ValueError("sifreli kayit")
        if kayit["yontem"] not in (0, 8):
            raise ValueError("desteklenmeyen yontem")
        ad = kayit["ad"]
        dizin = ad.endswith("/")
        if dizin and kayit["acik"] != 0:
            raise ValueError("bos olmayan dizin kaydi")
        if not _zaa_ad_gecerli(ad[:-1] if dizin else ad):
            raise ValueError("gecersiz ad")
        if ad in gorulen:
            raise ValueError("yinelenen ad")
        gorulen.add(ad)
        icerik = _zaa_icerik(veri, kayit, _ZAA_TOPLAM_SINIR - toplam)
        toplam += len(icerik)
        if not dizin:
            cikti.append({"name": ad, "content_base64": base64.b64encode(icerik).decode("ascii")})
    return {"files": cikti}
