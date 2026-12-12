import re as _re_zaman
from datetime import date as _date_zaman

_ZAMAN_DESENI = _re_zaman.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}")


def _istek_denetle(request, zorunlu, secimli=()):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(zorunlu) <= set(request) <= set(zorunlu) | set(secimli):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _dakika(metin):
    """YYYY-MM-DD HH:MM → mutlak dakika (proleptik Gregoryen, yıl 0001–9999); desen önce denetlenir."""
    if not isinstance(metin, str) or not _ZAMAN_DESENI.fullmatch(metin):
        raise ValueError("zaman degil")
    gun = _date_zaman(int(metin[0:4]), int(metin[5:7]), int(metin[8:10]))  # yıl 0 ya da olmayan gün → ValueError
    saat, dakika = int(metin[11:13]), int(metin[14:16])
    if saat > 23 or dakika > 59:
        raise ValueError("saat ya da dakika disi")
    return gun.toordinal() * 1440 + saat * 60 + dakika


def perform(request):
    _istek_denetle(request, ("table", "group_column", "time_column", "value_column", "count_column",
                             "minutes_column"), ("lower", "upper"))
    if "lower" not in request and "upper" not in request:
        raise ValueError("esik yok")
    alt = ondalik(request["lower"]) if "lower" in request else None
    ust = ondalik(request["upper"]) if "upper" in request else None
    if alt is not None and ust is not None and alt > ust:
        raise ValueError("lower upper'dan buyuk")
    sutunlar, satirlar = tablo_ac(request["table"])
    g_yer = sutun_yeri(sutunlar, _ad(request["group_column"]))
    z_yer = sutun_yeri(sutunlar, _ad(request["time_column"]))
    d_yer = sutun_yeri(sutunlar, _ad(request["value_column"]))
    sayi_adi, dakika_adi = _ad(request["count_column"]), _ad(request["minutes_column"])
    yeni_sutun(sutunlar, sayi_adi)
    yeni_sutun(sutunlar, dakika_adi)
    if sayi_adi == dakika_adi:
        raise ValueError("cikti adlari ayni")

    gruplar = {}  # grup → [olay sayısı, toplam dakika, son zaman, son ölçüm eşik dışı mı]
    for satir in satirlar:
        zaman = _dakika(satir[z_yer])
        deger = ondalik(satir[d_yer])
        disari = (alt is not None and deger < alt) or (ust is not None and deger > ust)
        grup = gruplar.get(satir[g_yer])
        if grup is None:
            gruplar[satir[g_yer]] = [1 if disari else 0, 0, zaman, disari]
            continue
        if zaman <= grup[2]:
            raise ValueError("zaman kesin artan degil")
        if grup[3]:
            grup[1] += zaman - grup[2]
        if disari and not grup[3]:
            grup[0] += 1
        grup[2], grup[3] = zaman, disari
    yeni = [[ad, str(olay), str(dakika)] for ad, (olay, dakika, _, _) in gruplar.items()]
    return {"table": {"columns": [request["group_column"], sayi_adi, dakika_adi], "rows": yeni}}
