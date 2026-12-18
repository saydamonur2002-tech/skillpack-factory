from fractions import Fraction

_SSC_ZORUNLU = ("table", "z_column", "margin_column", "proportion_column", "output_column")
_SSC_SECIMLI = ("population_column",)


def _ssc_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(_SSC_ZORUNLU) <= set(request) <= set(_SSC_ZORUNLU + _SSC_SECIMLI):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _ssc_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _ssc_tavan(deger):
    return -((-deger).__floor__())


def perform(request):
    _ssc_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    girdi_adlari = [_ssc_ad(request["z_column"]), _ssc_ad(request["margin_column"]),
                    _ssc_ad(request["proportion_column"])]
    if "population_column" in request:
        girdi_adlari.append(_ssc_ad(request["population_column"]))
    if len(set(girdi_adlari)) != len(girdi_adlari):
        raise ValueError("girdi sutun adlari ayni")
    yerler = [sutun_yeri(sutunlar, ad) for ad in girdi_adlari]
    z_yer, e_yer, p_yer = yerler[:3]
    n_yer = yerler[3] if len(yerler) == 4 else None
    cikti_adi = _ssc_ad(request["output_column"])
    yeni_sutun(sutunlar, cikti_adi)

    yeni = []
    for satir in satirlar:
        z = Fraction(ondalik(satir[z_yer]))
        if z <= 0:
            raise ValueError("z pozitif degil")
        e = Fraction(ondalik(satir[e_yer]))
        if not 0 < e < 1:
            raise ValueError("hata payi aralik disi")
        p = Fraction(ondalik(satir[p_yer]))
        if not 0 <= p <= 1:
            raise ValueError("oran aralik disi")
        evren = None
        if n_yer is not None and satir[n_yer] != "":
            evren = Fraction(ondalik(satir[n_yer]))
            if evren < 1 or evren.denominator != 1:
                raise ValueError("evren tam degil ya da 1'den kucuk")
        n0 = z * z * p * (1 - p) / (e * e)
        if n0 == 0:  # p = 0 ya da p = 1: en az bir gözlem, düzeltme yok
            sonuc = 1
        else:
            n = n0 * evren / (evren + n0 - 1) if evren is not None else n0
            sonuc = _ssc_tavan(n)
        metin = str(sonuc)
        if len(metin) > 32:
            raise ValueError("aralik disi")
        yeni.append(satir + [metin])
    return {"table": {"columns": sutunlar + [cikti_adi], "rows": yeni}}
