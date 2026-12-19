import re as _re_sgd

_SGD_NUMARA_DESENI = _re_sgd.compile(r"[1-9][0-9]{0,17}")  # fullmatch: yalnız ASCII rakam, en çok 18 hane
_SGD_BOSLUK_KARAKTERLERI = frozenset("\t\n\x0b\x0c\r ")
_SGD_ALANLAR = ("table", "series_column", "number_column", "series_output_column", "kind_output_column",
                "first_output_column", "last_output_column", "count_output_column", "gap_label", "duplicate_label")
_SGD_CIKIS_ALANLARI = ("series_output_column", "kind_output_column", "first_output_column", "last_output_column",
                       "count_output_column")


def _sgd_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_SGD_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")
    for alan in _SGD_ALANLAR[1:]:
        if not isinstance(request[alan], str):
            raise ValueError("alan metin degil")


def _sgd_dolu(deger):
    """Boş değil ve yalnız (U+0009–U+000D, U+0020) boşluktan oluşmayan metin."""
    if not isinstance(deger, str) or not deger or all(c in _SGD_BOSLUK_KARAKTERLERI for c in deger):
        raise ValueError("bos ya da yalniz bosluk")
    return deger


def _sgd_numara(metin):
    if not isinstance(metin, str) or not _SGD_NUMARA_DESENI.fullmatch(metin):
        raise ValueError("gecersiz sira numarasi")
    return int(metin)


def perform(request):
    _sgd_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    seri_adi, numara_adi = request["series_column"], request["number_column"]
    if seri_adi == numara_adi:
        raise ValueError("ayni sutun")
    s_yer = sutun_yeri(sutunlar, seri_adi)
    n_yer = sutun_yeri(sutunlar, numara_adi)
    cikis = [_sgd_dolu(request[alan]) for alan in _SGD_CIKIS_ALANLARI]
    if len(set(cikis)) != len(cikis):
        raise ValueError("cikis adlari ayni")
    bosluk_etiketi, mukerrer_etiketi = _sgd_dolu(request["gap_label"]), _sgd_dolu(request["duplicate_label"])
    if bosluk_etiketi == mukerrer_etiketi:
        raise ValueError("etiketler ayni")

    seriler = {}  # seri → {numara: geçiş sayısı}
    for satir in satirlar:
        seri = _sgd_dolu(satir[s_yer])
        numara = _sgd_numara(satir[n_yer])
        sayac = seriler.setdefault(seri, {})
        sayac[numara] = sayac.get(numara, 0) + 1

    kayitlar = []  # (seri, ilk, tür sırası: 0 mükerrer / 1 boşluk, son, adet)
    for seri, sayac in seriler.items():
        numaralar = sorted(sayac)
        for i, n in enumerate(numaralar):
            if sayac[n] >= 2:
                kayitlar.append((seri, n, 0, n, sayac[n] - 1))
            if i + 1 < len(numaralar):
                b = numaralar[i + 1]
                if b - n >= 2:
                    kayitlar.append((seri, n + 1, 1, b - 1, b - n - 1))
    kayitlar.sort(key=lambda k: (k[0], k[1], k[2]))  # seri (kod noktası), ilk (sayısal), mükerrer önce
    etiketler = (mukerrer_etiketi, bosluk_etiketi)
    yeni = [[seri, etiketler[tur], str(ilk), str(son), str(adet)] for seri, ilk, tur, son, adet in kayitlar]
    return {"table": {"columns": cikis, "rows": yeni}}
