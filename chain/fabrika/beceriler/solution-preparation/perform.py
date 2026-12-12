from fractions import Fraction as _SP_Kesir


def _sp_istek_denetle(request, alanlar):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(alanlar):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _sp_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _sp_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _SP_Kesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    metin = f"{tam}.{kesir:0{basamak}d}" if basamak else str(tam)
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _sp_istek_denetle(request, ("table", "molarity_column", "volume_column", "molar_mass_column", "purity_column",
                                "output_column", "decimals"))
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")
    adlar = [_sp_ad(request[alan]) for alan in ("molarity_column", "volume_column", "molar_mass_column",
                                                "purity_column")]
    if len(set(adlar)) != len(adlar):
        raise ValueError("ayni girdi sutunu")
    sutunlar, satirlar = tablo_ac(request["table"])
    c_yer, v_yer, mw_yer, s_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)
    cikti_adi = _sp_ad(request["output_column"])
    yeni_sutun(sutunlar, cikti_adi)
    yeni = []
    for satir in satirlar:
        molarite = _SP_Kesir(ondalik(satir[c_yer]))
        hacim = _SP_Kesir(ondalik(satir[v_yer]))
        mol_kutlesi = _SP_Kesir(ondalik(satir[mw_yer]))
        saflik = _SP_Kesir(ondalik(satir[s_yer]))
        if molarite <= 0 or hacim <= 0 or mol_kutlesi <= 0 or not 0 < saflik <= 100:
            raise ValueError("deger araligi")
        kutle = molarite * (hacim / 1000) * mol_kutlesi * 100 / saflik
        yeni.append(satir + [_sp_yaz(kutle, basamak)])
    return {"table": {"columns": sutunlar + [cikti_adi], "rows": yeni}}
