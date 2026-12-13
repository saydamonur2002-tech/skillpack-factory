from decimal import ROUND_HALF_EVEN as _VD_YARIM_CIFT, Context as _VD_Baglam, Decimal as _VD_Ondalik

_VD_ALANLAR = ("table", "current_column", "length_column", "section_column", "conductivity", "power_factor",
               "system", "nominal_voltage", "drop_v_column", "drop_percent_column", "v_decimals",
               "percent_decimals")
_VD_B = _VD_Baglam(prec=50, rounding=_VD_YARIM_CIFT, Emin=-999999, Emax=999999)
_VD_SISTEMLER = ("1ph", "3ph")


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


def _vd_sayi_kosulu(sinir_alt_sifir_dahil, ust_bir):
    """Ondalık metin → Decimal ve aralık koşulu: ≥ 0 (dahil) ya da > 0; istenirse ≤ 1."""
    def coz(metin):
        deger = ondalik(metin)
        if deger < 0 or (not sinir_alt_sifir_dahil and deger.is_zero()):
            raise ValueError("aralik disi")
        if ust_bir and deger > 1:
            raise ValueError("bir'den buyuk")
        return deger
    return coz


def _vd_sistem(metin):
    if not isinstance(metin, str) or metin not in _VD_SISTEMLER:
        raise ValueError("gecersiz sistem")
    return metin


_VD_POZITIF = _vd_sayi_kosulu(False, False)
_VD_NEGATIFSIZ = _vd_sayi_kosulu(True, False)
_VD_ORAN = _vd_sayi_kosulu(False, True)


def _vd_kaynak(kaynak, coz):
    """{"column": ad} → ("column", ad); {"constant": metin} → ("constant", çözülmüş değer)."""
    if not isinstance(kaynak, dict) or len(kaynak) != 1:
        raise ValueError("kaynak tam olarak bir alan icermeli")
    if "column" in kaynak:
        return "column", _vd_ad(kaynak["column"])
    if "constant" in kaynak:
        if not isinstance(kaynak["constant"], str):
            raise ValueError("sabit metin degil")
        return "constant", coz(kaynak["constant"])
    raise ValueError("bilinmeyen kaynak alani")


def _vd_yaz(deger, basamak):
    """Tek yuvarlama (half_up, 100 basamaklı bağlam); 32 tam basamağı aşan ya da bağlamı taşan sonuç ValueError."""
    try:
        yuvarlanmis = yuvarla(deger, basamak, "half_up")
    except ArithmeticError:
        raise ValueError("aralik disi") from None
    return ondalik_yaz(yuvarlanmis)


def perform(request):
    _vd_istek_denetle(request)
    v_basamak = _vd_basamak(request["v_decimals"])
    p_basamak = _vd_basamak(request["percent_decimals"])
    kaynaklar = [
        _vd_kaynak(request["conductivity"], _VD_POZITIF),
        _vd_kaynak(request["power_factor"], _VD_ORAN),
        _vd_kaynak(request["system"], _vd_sistem),
        _vd_kaynak(request["nominal_voltage"], _VD_POZITIF),
    ]
    sutunlar, satirlar = tablo_ac(request["table"])
    girdi_adlari = [_vd_ad(request["current_column"]), _vd_ad(request["length_column"]),
                    _vd_ad(request["section_column"])]
    girdi_adlari += [deger for tur, deger in kaynaklar if tur == "column"]
    if len(set(girdi_adlari)) != len(girdi_adlari):
        raise ValueError("sutun adlari ayni")
    i_yer, l_yer, s_yer = (sutun_yeri(sutunlar, ad) for ad in girdi_adlari[:3])
    kaynak_yerleri = [(sutun_yeri(sutunlar, deger), None) if tur == "column" else (None, deger)
                      for tur, deger in kaynaklar]
    v_adi, p_adi = _vd_ad(request["drop_v_column"]), _vd_ad(request["drop_percent_column"])
    yeni_sutun(sutunlar, v_adi)
    yeni_sutun(sutunlar, p_adi)
    if v_adi == p_adi:
        raise ValueError("cikti adlari ayni")

    cozuculer = (_VD_POZITIF, _VD_ORAN, _vd_sistem, _VD_POZITIF)
    kok3 = _VD_B.sqrt(_VD_Ondalik(3))
    yeni = []
    for satir in satirlar:
        akim = _VD_NEGATIFSIZ(satir[i_yer])
        uzunluk = _VD_NEGATIFSIZ(satir[l_yer])
        kesit = _VD_POZITIF(satir[s_yer])
        kappa, cosfi, sistem, un = (coz(satir[yer]) if yer is not None else sabit
                                    for (yer, sabit), coz in zip(kaynak_yerleri, cozuculer))
        k = _VD_Ondalik(2) if sistem == "1ph" else kok3
        a3 = _VD_B.multiply(_VD_B.multiply(_VD_B.multiply(k, akim), uzunluk), cosfi)
        du = _VD_B.divide(a3, _VD_B.multiply(kappa, kesit))
        yuzde = _VD_B.divide(_VD_B.multiply(du, _VD_Ondalik(100)), un)
        yeni.append(satir + [_vd_yaz(du, v_basamak), _vd_yaz(yuzde, p_basamak)])
    return {"table": {"columns": sutunlar + [v_adi, p_adi], "rows": yeni}}
