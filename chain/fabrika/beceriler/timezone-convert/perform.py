import re as _re_tz
from datetime import date as _date_tz

_TZ_ZAMAN_DESENI = _re_tz.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}")
_TZ_ZORUNLU = ("table", "time_column", "source_zone", "target_zone", "ambiguous", "output_column")
_TZ_SECIMLI = ("offset_column",)
_TZ_YIL_ALT, _TZ_YIL_UST = 2017, 2099

# Dilim → (standart ofset, yaz saati ofseti ya da None, kural adı ya da None); ofsetler tamsayı dakika.
_TZ_DILIMLER = {
    "UTC": (0, None, None),
    "Europe/Istanbul": (180, None, None),
    "Europe/London": (0, 60, "ab"),
    "Europe/Berlin": (60, 120, "ab"),
    "Europe/Paris": (60, 120, "ab"),
    "America/New_York": (-300, -240, "abd"),
    "Asia/Tokyo": (540, None, None),
    "Asia/Dubai": (240, None, None),
}


def _tz_istek_denetle(request):
    if not isinstance(request, dict):
        raise ValueError("istek nesne degil")
    anahtarlar = set(request)
    if not set(_TZ_ZORUNLU) <= anahtarlar <= set(_TZ_ZORUNLU) | set(_TZ_SECIMLI):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _tz_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _tz_dilim(deger):
    if not isinstance(deger, str) or deger not in _TZ_DILIMLER:
        raise ValueError("desteklenmeyen dilim")
    return _TZ_DILIMLER[deger]


def _tz_pazar(yil, ay, sira):
    """Ayın sira'ncı pazarının gün sırası; sira -1 ise son pazarı."""
    if sira == -1:
        son = _date_tz(yil + 1, 1, 1) if ay == 12 else _date_tz(yil, ay + 1, 1)
        gun = son.toordinal() - 1
        return gun - (_date_tz.fromordinal(gun).weekday() - 6) % 7
    ilk = _date_tz(yil, ay, 1).toordinal()
    ilk_pazar = ilk + (6 - _date_tz.fromordinal(ilk).weekday()) % 7
    return ilk_pazar + 7 * (sira - 1)


def _tz_yaz_araligi(kural, yil):
    """[başlangıç, bitiş) UTC anları, mutlak dakika."""
    if kural == "ab":
        return _tz_pazar(yil, 3, -1) * 1440 + 60, _tz_pazar(yil, 10, -1) * 1440 + 60
    return _tz_pazar(yil, 3, 2) * 1440 + 420, _tz_pazar(yil, 11, 1) * 1440 + 360


def _tz_ofset(dilim, u):
    standart, yaz, kural = dilim
    if yaz is None:
        return standart
    bas, bit = _tz_yaz_araligi(kural, _date_tz.fromordinal(u // 1440).year)
    return yaz if bas <= u < bit else standart


def _tz_dakika(metin):
    if not isinstance(metin, str) or not _TZ_ZAMAN_DESENI.fullmatch(metin):
        raise ValueError("zaman degil")
    yil = int(metin[0:4])
    if not _TZ_YIL_ALT <= yil <= _TZ_YIL_UST:
        raise ValueError("yil araligi disi")
    gun = _date_tz(yil, int(metin[5:7]), int(metin[8:10]))  # olmayan gün → ValueError
    saat, dakika = int(metin[11:13]), int(metin[14:16])
    if saat > 23 or dakika > 59:
        raise ValueError("saat ya da dakika disi")
    return gun.toordinal() * 1440 + saat * 60 + dakika


def _tz_yaz(m):
    gun = _date_tz.fromordinal(m // 1440)
    if not _TZ_YIL_ALT <= gun.year <= _TZ_YIL_UST:
        raise ValueError("sonuc yil araligi disi")
    kalan = m % 1440
    return "%04d-%02d-%02d %02d:%02d" % (gun.year, gun.month, gun.day, kalan // 60, kalan % 60)


def _tz_ofset_yaz(o):
    isaret = "-" if o < 0 else "+"
    o = abs(o)
    return "%s%02d:%02d" % (isaret, o // 60, o % 60)


def _tz_utc(dilim, yerel, belirsiz):
    standart, yaz, _ = dilim
    ofsetler = [standart] if yaz is None else [standart, yaz]
    adaylar = sorted(yerel - o for o in ofsetler if _tz_ofset(dilim, yerel - o) == o)
    if not adaylar:
        raise ValueError("olmayan yerel saat")
    return adaylar[0] if belirsiz == "earlier" else adaylar[-1]


def perform(request):
    _tz_istek_denetle(request)
    kaynak = _tz_dilim(request["source_zone"])
    hedef = _tz_dilim(request["target_zone"])
    belirsiz = request["ambiguous"]
    if not isinstance(belirsiz, str) or belirsiz not in ("earlier", "later"):
        raise ValueError("ambiguous")
    sutunlar, satirlar = tablo_ac(request["table"])
    z_yer = sutun_yeri(sutunlar, _tz_ad(request["time_column"]))
    cikti_adi = _tz_ad(request["output_column"])
    yeni_sutun(sutunlar, cikti_adi)
    ekler = [cikti_adi]
    ofset_var = "offset_column" in request
    if ofset_var:
        ofset_adi = _tz_ad(request["offset_column"])
        yeni_sutun(sutunlar, ofset_adi)
        if ofset_adi == cikti_adi:
            raise ValueError("cikti adlari ayni")
        ekler.append(ofset_adi)

    yeni = []
    for satir in satirlar:
        u = _tz_utc(kaynak, _tz_dakika(satir[z_yer]), belirsiz)
        o = _tz_ofset(hedef, u)
        ek = [_tz_yaz(u + o)]
        if ofset_var:
            ek.append(_tz_ofset_yaz(o))
        yeni.append(satir + ek)
    return {"table": {"columns": sutunlar + ekler, "rows": yeni}}
