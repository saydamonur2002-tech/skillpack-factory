from fractions import Fraction as _VD_Fraction

_VD_ALANLAR = ("table", "vin", "r1", "r2", "vout_column", "current_column", "vout_decimals", "current_decimals")
_VD_KAYNAKLAR = ("vin", "r1", "r2")


def _vd_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_VD_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _vd_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _vd_basamak(deger):
    if isinstance(deger, bool) or not isinstance(deger, int) or not 0 <= deger <= 8:
        raise ValueError("gecersiz basamak")
    return deger


def _vd_deger(metin, direnc):
    """Ondalık metin → kesin Fraction; direnç için > 0 koşulu."""
    deger = _VD_Fraction(ondalik(metin))
    if direnc and deger <= 0:
        raise ValueError("direnc pozitif degil")
    return deger


def _vd_yaz(deger, basamak):
    """Kesin değer → `basamak` kesir basamağı, half_up (tam yarıda sıfırdan uzağa); -0 yazılmaz."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + _VD_Fraction(1, 2)).__floor__()
    isaret = "-" if deger < 0 and birim != 0 else ""
    tam, kesir = divmod(birim, olcek)
    metin = f"{isaret}{tam}" + (f".{kesir:0{basamak}d}" if basamak else "")
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _vd_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    kaynaklar = {}  # ad → (sütun yeri, None) ya da (None, sabit değer)
    sutun_adlari = []
    for alan in _VD_KAYNAKLAR:
        kaynak = request[alan]
        if not isinstance(kaynak, dict):
            raise ValueError("kaynak nesne degil")
        if set(kaynak) == {"column"}:
            ad = _vd_ad(kaynak["column"])
            sutun_adlari.append(ad)
            kaynaklar[alan] = (sutun_yeri(sutunlar, ad), None)
        elif set(kaynak) == {"constant"}:
            kaynaklar[alan] = (None, _vd_deger(kaynak["constant"], alan != "vin"))
        else:
            raise ValueError("kaynak tam olarak bir alan icermeli")
    if len(set(sutun_adlari)) != len(sutun_adlari):
        raise ValueError("kaynak sutunlari ayni")
    v_basamak = _vd_basamak(request["vout_decimals"])
    i_basamak = _vd_basamak(request["current_decimals"])
    v_adi, i_adi = _vd_ad(request["vout_column"]), _vd_ad(request["current_column"])
    if v_adi == i_adi:
        raise ValueError("cikti adlari ayni")
    yeni_sutun(sutunlar, v_adi)
    yeni_sutun(sutunlar, i_adi)

    def oku(satir, alan):
        yer, sabit = kaynaklar[alan]
        return _vd_deger(satir[yer], alan != "vin") if yer is not None else sabit

    yeni = []
    for satir in satirlar:
        vin, r1, r2 = oku(satir, "vin"), oku(satir, "r1"), oku(satir, "r2")
        toplam = r1 + r2
        yeni.append(satir + [_vd_yaz(vin * r2 / toplam, v_basamak), _vd_yaz(vin / toplam, i_basamak)])
    return {"table": {"columns": sutunlar + [v_adi, i_adi], "rows": yeni}}
