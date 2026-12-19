from fractions import Fraction as _FcKesir

_FC_ALANLAR = ("table", "volume_column", "density_column", "bef_column", "root_shoot_column",
               "carbon_fraction_column", "decimals")
_FC_SONUC_ADI = "carbon_t"


def _fc_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_FC_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _fc_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _fc_kesir(metin):
    return _FcKesir(ondalik(metin))


def _fc_yaz(deger, basamak):
    """Kesin değer (≥ 0) → tam `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; 32 tam basamağı aşan ValueError."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _FcKesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    metin = f"{tam}.{kesir:0{basamak}d}" if basamak else str(tam)
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _fc_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [_fc_ad(request[alan]) for alan in _FC_ALANLAR[1:6]]
    if len(set(adlar)) != len(adlar):
        raise ValueError("ayni sutun")
    v_yer, d_yer, b_yer, r_yer, c_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)
    yeni_sutun(sutunlar, _FC_SONUC_ADI)

    yeni = []
    for satir in satirlar:
        hacim, yogunluk, bef = _fc_kesir(satir[v_yer]), _fc_kesir(satir[d_yer]), _fc_kesir(satir[b_yer])
        oran, karbon = _fc_kesir(satir[r_yer]), _fc_kesir(satir[c_yer])
        if hacim < 0 or yogunluk <= 0 or bef <= 0 or oran < 0 or not 0 < karbon <= 1:
            raise ValueError("deger aralik disi")
        stok = hacim * yogunluk * bef * (1 + oran) * karbon
        yeni.append(satir + [_fc_yaz(stok, basamak)])
    return {"table": {"columns": sutunlar + [_FC_SONUC_ADI], "rows": yeni}}
