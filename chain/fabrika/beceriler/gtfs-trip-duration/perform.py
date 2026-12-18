import re as _re_gtfs

_GTFS_SIRA_DESENI = _re_gtfs.compile(r"[0-9]{1,32}")
_GTFS_ZAMAN_DESENI = _re_gtfs.compile(r"([0-9]{1,2}):([0-9]{2}):([0-9]{2})")
_GTFS_ALANLAR = ("table", "trip_column", "sequence_column", "arrival_column", "departure_column",
                 "first_departure_column", "last_arrival_column", "duration_column", "stops_column", "decimals")


def _gtfs_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_GTFS_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _gtfs_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _gtfs_saniye(metin):
    """"" → None; H:MM:SS / HH:MM:SS (saat 0–47, dakika ve saniye 00–59) → hizmet günü saniyesi."""
    if metin == "":
        return None
    eslesme = _GTFS_ZAMAN_DESENI.fullmatch(metin)
    if eslesme is None:
        raise ValueError("zaman degil")
    saat, dakika, saniye = (int(parca) for parca in eslesme.groups())
    if saat > 47 or dakika > 59 or saniye > 59:
        raise ValueError("zaman araligi disi")
    return saat * 3600 + dakika * 60 + saniye


def _gtfs_zaman_yaz(saniye):
    return "%02d:%02d:%02d" % (saniye // 3600, saniye // 60 % 60, saniye % 60)


def _gtfs_dakika_yaz(saniye, basamak):
    """saniye / 60 dakika, basamak kesir basamağına half_up (negatif olmayan değer; kesin tam sayı hesabı)."""
    olcek = 10 ** basamak
    bolum, kalan = divmod(saniye * olcek, 60)
    if 2 * kalan >= 60:
        bolum += 1
    if basamak == 0:
        return str(bolum)
    tam, kesir = divmod(bolum, olcek)
    return "%d.%0*d" % (tam, basamak, kesir)


def perform(request):
    _gtfs_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")
    sutunlar, satirlar = tablo_ac(request["table"])
    girdi_adlari = [_gtfs_ad(request[alan]) for alan in
                    ("trip_column", "sequence_column", "arrival_column", "departure_column")]
    if len(set(girdi_adlari)) != 4:
        raise ValueError("girdi sutunlari ayni")
    s_yer, q_yer, v_yer, k_yer = (sutun_yeri(sutunlar, ad) for ad in girdi_adlari)
    cikis_adlari = [girdi_adlari[0]] + [_gtfs_ad(request[alan]) for alan in
                                        ("first_departure_column", "last_arrival_column", "duration_column",
                                         "stops_column")]
    if len(set(cikis_adlari)) != 5:
        raise ValueError("cikis sutunlari ayni")

    seferler = {}  # sefer → {sıra değeri: (varış saniyesi, kalkış saniyesi)}
    sefer_sirasi = []
    for satir in satirlar:
        sefer = satir[s_yer]
        if not sefer.strip():
            raise ValueError("bos sefer")
        if not _GTFS_SIRA_DESENI.fullmatch(satir[q_yer]):
            raise ValueError("sira degil")
        sira = int(satir[q_yer])
        varis, kalkis = _gtfs_saniye(satir[v_yer]), _gtfs_saniye(satir[k_yer])
        duraklar = seferler.get(sefer)
        if duraklar is None:
            duraklar = seferler[sefer] = {}
            sefer_sirasi.append(sefer)
        if sira in duraklar:
            raise ValueError("yinelenen sira")
        duraklar[sira] = (varis, kalkis)

    yeni = []
    for sefer in sefer_sirasi:
        duraklar = seferler[sefer]
        if len(duraklar) < 2:
            raise ValueError("tek satirli sefer")
        sirali = [duraklar[sira] for sira in sorted(duraklar)]
        enbuyuk = None
        for varis, kalkis in sirali:
            for zaman in (varis, kalkis):
                if zaman is None:
                    continue
                if enbuyuk is not None and zaman < enbuyuk:
                    raise ValueError("zaman azaliyor")
                enbuyuk = zaman
        ilk_varis, ilk_kalkis = sirali[0]
        son_varis, son_kalkis = sirali[-1]
        ilk = ilk_kalkis if ilk_kalkis is not None else ilk_varis
        son = son_varis if son_varis is not None else son_kalkis
        if ilk is None or son is None:
            raise ValueError("uc satirda zaman yok")
        if son < ilk:
            raise ValueError("negatif sure")
        yeni.append([sefer, _gtfs_zaman_yaz(ilk), _gtfs_zaman_yaz(son), _gtfs_dakika_yaz(son - ilk, basamak),
                     str(len(sirali))])
    return {"table": {"columns": cikis_adlari, "rows": yeni}}
