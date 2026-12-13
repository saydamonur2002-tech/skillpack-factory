from fractions import Fraction as _RpKesir


def _rp_istek_denetle(request, zorunlu, secimli=()):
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


def _rp_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _rp_yuvarla(deger, basamak):
    """Kesin kesir → `basamak` kesir basamağına half_up (tam yarıda sıfırdan uzağa); kesir döner."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + _RpKesir(1, 2)).__floor__()
    return _RpKesir(-birim if deger < 0 else birim, olcek)


def _rp_yaz(deger, basamak):
    """Ondalığı en çok `basamak` olan kesin kesir → tam `basamak` kesir basamağı; -0 yok."""
    olcek = 10 ** basamak
    birim = deger * olcek
    if birim.denominator != 1:
        raise ValueError("basamak tasmasi")
    tam, kesir = divmod(abs(birim.numerator), olcek)
    metin = str(tam) if basamak == 0 else f"{tam}.{kesir:0{basamak}d}"
    if birim.numerator < 0:
        metin = "-" + metin
    if not ONDALIK_DESENI.fullmatch(metin):  # tam kısım 32 basamağı aşarsa (yuvarlamayla 10^32 dahil)
        raise ValueError("aralik disi")
    return metin


def _rp_kisa_yaz(deger):
    """Kesin kesir → en kısa ondalık (sondaki sıfırlar ve boş nokta yok); en çok 8 kesir basamağı."""
    for basamak in range(9):
        if (deger * 10 ** basamak).denominator == 1:
            return _rp_yaz(deger, basamak)
    raise ValueError("aralik disi")


def perform(request):
    _rp_istek_denetle(request, ("table", "demand_column", "lead_time_column", "safety_stock_column", "decimals"),
                      ("on_hand_column",))
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [_rp_ad(request["demand_column"]), _rp_ad(request["lead_time_column"]),
             _rp_ad(request["safety_stock_column"])]
    stoklu = "on_hand_column" in request
    if stoklu:
        adlar.append(_rp_ad(request["on_hand_column"]))
    if len(set(adlar)) != len(adlar):
        raise ValueError("sutun adlari ayni")
    yerler = [sutun_yeri(sutunlar, ad) for ad in adlar]
    eklenen = ["rop", "stock_gap", "reorder"] if stoklu else ["rop"]
    for sabit in eklenen:
        yeni_sutun(sutunlar, sabit)

    yeni = []
    for satir in satirlar:
        d, l, ss = (_RpKesir(ondalik(satir[yer])) for yer in yerler[:3])
        if d < 0 or l < 0 or ss < 0:
            raise ValueError("negatif tuketim, tedarik suresi ya da emniyet stogu")
        rop = _rp_yuvarla(d * l + ss, basamak)
        ekler = [_rp_yaz(rop, basamak)]
        if stoklu:
            s = _RpKesir(ondalik(satir[yerler[3]]))
            ekler += [_rp_kisa_yaz(s - rop), "yes" if s <= rop else "no"]
        yeni.append(satir + ekler)
    return {"table": {"columns": sutunlar + eklenen, "rows": yeni}}
