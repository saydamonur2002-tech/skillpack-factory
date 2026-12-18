from fractions import Fraction as _PS_Kesir

_PS_ALANLAR = ("table", "copies_column", "formes_column", "formes_per_sheet_column", "waste_rate_column")
_PS_CIKTI_ADLARI = ("net_sheets", "waste_sheets", "total_sheets")
_PS_SINIR = 10 ** 32


def _ps_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_PS_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _ps_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _ps_tavan(deger):
    """En küçük tam sayı ≥ değer (kesin)."""
    return -((-deger) // 1)


def _ps_tam(metin, en_az):
    """Tam sayı değerli ondalık metin (1000.0 kabul), ≥ en_az."""
    deger = _PS_Kesir(ondalik(metin))
    if deger.denominator != 1 or deger < en_az:
        raise ValueError("tam sayi degil ya da aralik disi")
    return deger.numerator


def _ps_yaz(deger):
    if not 0 <= deger < _PS_SINIR:
        raise ValueError("32 basamak siniri")
    return str(deger)


def perform(request):
    _ps_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [_ps_ad(request[alan]) for alan in _PS_ALANLAR[1:]]
    if len(set(adlar)) != len(adlar):
        raise ValueError("ayni sutun adi")
    t_yer, f_yer, b_yer, o_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)
    for ad in _PS_CIKTI_ADLARI:  # satırsız tabloda da denetlenir
        yeni_sutun(sutunlar, ad)

    yeni = []
    for satir in satirlar:
        tiraj = _ps_tam(satir[t_yer], 1)
        forma = _PS_Kesir(ondalik(satir[f_yer]))
        if forma <= 0 or (forma * 2).denominator != 1:
            raise ValueError("forma sayisi")
        tabaka_basi = _ps_tam(satir[b_yer], 1)
        fire = _PS_Kesir(ondalik(satir[o_yer]))
        if not 0 <= fire < 1:
            raise ValueError("fire orani")
        net = _ps_tavan(tiraj * forma / tabaka_basi)
        toplam = _ps_tavan(net * (1 + fire))
        yeni.append(satir + [_ps_yaz(net), _ps_yaz(toplam - net), _ps_yaz(toplam)])
    return {"table": {"columns": sutunlar + list(_PS_CIKTI_ADLARI), "rows": yeni}}
