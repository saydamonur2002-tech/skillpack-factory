from fractions import Fraction as _HRP_Fraction

_HRP_ZORUNLU = ("table", "mass_flow_column", "cp_column", "inlet_column", "outlet_column", "output_column",
                "decimals")
_HRP_SECIMLI = ("efficiency", "annual")
_HRP_SAAT_UST = 8784  # artık yıl 366 × 24


def _hrp_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(_HRP_ZORUNLU) <= set(request) <= set(_HRP_ZORUNLU + _HRP_SECIMLI):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _hrp_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _hrp_basamak(deger):
    if isinstance(deger, bool) or not isinstance(deger, int) or not 0 <= deger <= 8:
        raise ValueError("gecersiz basamak")
    return deger


def _hrp_aralikli(metin, alt, ust):
    """Ondalık metin → kesin kesir, alt ≤ değer ≤ ust."""
    deger = _HRP_Fraction(ondalik(metin))
    if not alt <= deger <= ust:
        raise ValueError("aralik disi")
    return deger


def _hrp_kaynak(nesne, alt, ust):
    """{"column": ad} | {"constant": metin} → (sütun adı, None) ya da (None, sabit)."""
    if not isinstance(nesne, dict):
        raise ValueError("nesne degil")
    if set(nesne) == {"column"}:
        return _hrp_ad(nesne["column"]), None
    if set(nesne) == {"constant"}:
        return None, _hrp_aralikli(nesne["constant"], alt, ust)
    raise ValueError("tam olarak bir alan icermeli")


def _hrp_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _HRP_Fraction(1, 2)).__floor__()
    metin = f"{birim // olcek}.{birim % olcek:0{basamak}d}" if basamak else str(birim)
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _hrp_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    girdi_adlari = [_hrp_ad(request[alan]) for alan in ("mass_flow_column", "cp_column", "inlet_column",
                                                         "outlet_column")]
    cikis_adlari = [_hrp_ad(request["output_column"])]
    basamak = _hrp_basamak(request["decimals"])

    verim_adi, verim_sabit = None, _HRP_Fraction(100)
    if "efficiency" in request:
        verim_adi, verim_sabit = _hrp_kaynak(request["efficiency"], 0, 100)
        if verim_adi is not None:
            girdi_adlari.append(verim_adi)

    yillik = "annual" in request
    saat_adi, saat_sabit, e_basamak = None, None, None
    if yillik:
        yil = request["annual"]
        if not isinstance(yil, dict) or set(yil) != {"hours", "column", "decimals"}:
            raise ValueError("annual alanlari")
        saat_adi, saat_sabit = _hrp_kaynak(yil["hours"], 0, _HRP_SAAT_UST)
        if saat_adi is not None:
            girdi_adlari.append(saat_adi)
        cikis_adlari.append(_hrp_ad(yil["column"]))
        e_basamak = _hrp_basamak(yil["decimals"])

    if len(set(girdi_adlari)) != len(girdi_adlari):
        raise ValueError("girdi sutunlari ayni")
    if len(set(cikis_adlari)) != len(cikis_adlari):
        raise ValueError("cikis sutunlari ayni")
    m_yer, cp_yer, tg_yer, tc_yer = (sutun_yeri(sutunlar, ad) for ad in girdi_adlari[:4])
    verim_yer = sutun_yeri(sutunlar, verim_adi) if verim_adi is not None else None
    saat_yer = sutun_yeri(sutunlar, saat_adi) if saat_adi is not None else None
    for ad in cikis_adlari:
        yeni_sutun(sutunlar, ad)

    yeni = []
    for satir in satirlar:
        debi = _HRP_Fraction(ondalik(satir[m_yer]))
        if debi < 0:
            raise ValueError("negatif debi")
        cp = _HRP_Fraction(ondalik(satir[cp_yer]))
        if cp <= 0:
            raise ValueError("cp pozitif degil")
        giris = _HRP_Fraction(ondalik(satir[tg_yer]))
        cikis = _HRP_Fraction(ondalik(satir[tc_yer]))
        if cikis > giris:
            raise ValueError("cikis sicakligi giristen buyuk")
        verim = _hrp_aralikli(satir[verim_yer], 0, 100) if verim_yer is not None else verim_sabit
        guc = debi * cp * (giris - cikis) * verim / 100
        hucreler = [_hrp_yaz(guc, basamak)]
        if yillik:
            saat = _hrp_aralikli(satir[saat_yer], 0, _HRP_SAAT_UST) if saat_yer is not None else saat_sabit
            hucreler.append(_hrp_yaz(guc * saat / 1000, e_basamak))
        yeni.append(satir + hucreler)
    return {"table": {"columns": sutunlar + cikis_adlari, "rows": yeni}}
