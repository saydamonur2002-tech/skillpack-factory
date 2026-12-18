import re as _re_dtc
from datetime import date as _date_dtc

_DTC_TARIH = _re_dtc.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_DTC_SURE = _re_dtc.compile(r"[1-9][0-9]{0,3}")
_DTC_ETKINLIK = ("drive", "break", "rest", "other")
_DTC_SUTUN_ALANLARI = ("driver_column", "date_column", "activity_column", "minutes_column")
_DTC_SINIRLAR = (("max_continuous", 1, 20160), ("break_full", 1, 1440), ("break_split_first", 1, 1440),
                 ("break_split_second", 1, 1440), ("daily_max", 1, 1440), ("daily_ext", 1, 1440),
                 ("ext_per_week", 0, 7), ("weekly_max", 1, 10080), ("fortnight_max", 1, 20160))
_DTC_ALANLAR = ("table",) + _DTC_SUTUN_ALANLARI + tuple(ad for ad, _, _ in _DTC_SINIRLAR)
_DTC_CIKIS = ["driver", "date", "iso_week", "drive_minutes", "daily_status", "break_status", "week_minutes",
              "week_status", "fortnight_status"]


def _dtc_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_DTC_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _dtc_sinirlar(request):
    """Dokuz sınır: JSON tam sayısı (bool ve float değil), aralık içinde, daily_max ≤ daily_ext."""
    sinir = {}
    for ad, alt, ust in _DTC_SINIRLAR:
        deger = request[ad]
        if type(deger) is not int or not alt <= deger <= ust:
            raise ValueError("sinir")
        sinir[ad] = deger
    if sinir["daily_max"] > sinir["daily_ext"]:
        raise ValueError("daily_max daily_ext'ten buyuk")
    return sinir


def _dtc_surucu(metin):
    if metin.strip(" \t\n\r") == "":
        raise ValueError("bos surucu")
    return metin


def _dtc_tarih(metin):
    """YYYY-MM-DD → Gregoryen gün sırası (1900-01-01 … 9999-12-31)."""
    if not _DTC_TARIH.fullmatch(metin):
        raise ValueError("tarih degil")
    yil = int(metin[0:4])
    if yil < 1900:
        raise ValueError("tarih araligi disi")
    return _date_dtc(yil, int(metin[5:7]), int(metin[8:10])).toordinal()  # olmayan gün → ValueError


def _dtc_sure(metin):
    if not _DTC_SURE.fullmatch(metin):
        raise ValueError("sure degil")
    deger = int(metin)
    if deger > 1440:
        raise ValueError("sure araligi disi")
    return deger


def _dtc_hafta(gun_sirasi):
    """Gün sırası → (ISO yılı, ISO haftası)."""
    takvim = _date_dtc.fromordinal(gun_sirasi).isocalendar()
    return (takvim[0], takvim[1])


def perform(request):
    _dtc_istek_denetle(request)
    sinir = _dtc_sinirlar(request)
    adlar = [request[alan] for alan in _DTC_SUTUN_ALANLARI]
    if not all(isinstance(ad, str) for ad in adlar) or len(set(adlar)) != len(adlar):
        raise ValueError("sutun adlari")
    sutunlar, satirlar = tablo_ac(request["table"])
    s_yer, t_yer, e_yer, m_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)

    suruculer = {}  # sürücü → {"son": son gün sırası, "c", "ilk", "ihlal", "gunler": {gün sırası: kayıt}}
    for satir in satirlar:
        surucu = _dtc_surucu(satir[s_yer])
        gun = _dtc_tarih(satir[t_yer])
        etkinlik = satir[e_yer]
        if etkinlik not in _DTC_ETKINLIK:
            raise ValueError("etkinlik")
        m = _dtc_sure(satir[m_yer])
        durum = suruculer.get(surucu)
        if durum is None:
            durum = suruculer[surucu] = {"son": gun, "c": 0, "ilk": False, "ihlal": False, "gunler": {}}
        elif gun < durum["son"]:
            raise ValueError("tarih geri gidiyor")
        durum["son"] = gun
        kayit = durum["gunler"].get(gun)
        if kayit is None:
            kayit = durum["gunler"][gun] = {"metin": satir[t_yer], "d": 0, "eksik": False}
        sifirla = False
        if etkinlik == "drive":
            kayit["d"] += m
            durum["c"] += m
            if durum["c"] > sinir["max_continuous"] and not durum["ihlal"]:
                kayit["eksik"] = True
                durum["ihlal"] = True
        elif etkinlik == "break":
            if m >= sinir["break_full"]:
                sifirla = True
            elif durum["ilk"] and m >= sinir["break_split_second"]:
                sifirla = True
            elif m >= sinir["break_split_first"]:
                durum["ilk"] = True
        elif etkinlik == "rest":
            sifirla = True
        if sifirla:
            durum["c"], durum["ilk"], durum["ihlal"] = 0, False, False

    yeni = []
    for surucu, durum in suruculer.items():
        gunler = sorted(durum["gunler"])
        hafta_toplam, uzatma_sayisi = {}, {}
        for gun in gunler:
            hafta = _dtc_hafta(gun)
            hafta_toplam[hafta] = hafta_toplam.get(hafta, 0) + durum["gunler"][gun]["d"]
        for gun in gunler:
            kayit = durum["gunler"][gun]
            hafta = _dtc_hafta(gun)
            d = kayit["d"]
            if d <= sinir["daily_max"]:
                gunluk = "ok"
            elif d > sinir["daily_ext"]:
                gunluk = "over"
            else:
                sira = uzatma_sayisi.get(hafta, 0) + 1
                uzatma_sayisi[hafta] = sira
                gunluk = "extended" if sira <= sinir["ext_per_week"] else "over"
            w = hafta_toplam[hafta]
            onceki = hafta_toplam.get(_dtc_hafta(gun - 7), 0)
            yeni.append([surucu, kayit["metin"], "%04d-W%02d" % hafta, str(d), gunluk,
                         "missing" if kayit["eksik"] else "ok", str(w),
                         "over" if w > sinir["weekly_max"] else "ok",
                         "over" if w + onceki > sinir["fortnight_max"] else "ok"])
    return {"table": {"columns": list(_DTC_CIKIS), "rows": yeni}}
