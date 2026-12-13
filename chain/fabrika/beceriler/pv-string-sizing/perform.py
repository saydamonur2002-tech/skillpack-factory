from fractions import Fraction as _PvsKesir

_PVS_SUTUN_ALANLARI = ("voc_column", "vmp_column", "beta_voc_column", "beta_vmp_column", "t_min_column",
                       "t_max_column", "inverter_max_voltage_column", "mppt_min_voltage_column")
_PVS_YENI_ADLAR = ("voc_max", "vmp_min", "n_max", "n_min")


def _pvs_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != {"table", "decimals"} | set(_PVS_SUTUN_ALANLARI):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("decimals")


def _pvs_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _pvs_yaz(deger, basamak):
    """Kesin değer (> 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _PvsKesir(1, 2)).__floor__()
    metin = str(birim // olcek) if basamak == 0 else f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def _pvs_tam_yaz(sayi):
    metin = str(sayi)
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _pvs_istek_denetle(request)
    basamak = request["decimals"]
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [_pvs_ad(request[alan]) for alan in _PVS_SUTUN_ALANLARI]
    if len(set(adlar)) != len(adlar):
        raise ValueError("sutun adlari ayni")
    yerler = [sutun_yeri(sutunlar, ad) for ad in adlar]
    for ad in _PVS_YENI_ADLAR:
        yeni_sutun(sutunlar, ad)

    yeni = []
    for satir in satirlar:
        voc, vmp, b_voc, b_vmp, t_min, t_max, v_inv, v_mppt = (_PvsKesir(ondalik(satir[y])) for y in yerler)
        if not 0 < vmp < voc:
            raise ValueError("0 < Vmp < Voc degil")
        if not t_min <= t_max:
            raise ValueError("Tmin > Tmax")
        if not 0 < v_mppt < v_inv:
            raise ValueError("0 < Vmppt_min < Vinv_max degil")
        voc_max = voc * (1 + b_voc / 100 * (t_min - 25))
        vmp_min = vmp * (1 + b_vmp / 100 * (t_max - 25))
        if voc_max <= 0 or vmp_min <= 0:
            raise ValueError("gerilim sifir ya da negatif")
        n_max = (v_inv / voc_max).__floor__()
        n_min = (v_mppt / vmp_min).__ceil__()
        if n_max < 1 or n_min > n_max:
            n_max_metin = n_min_metin = ""
        else:
            n_max_metin, n_min_metin = _pvs_tam_yaz(n_max), _pvs_tam_yaz(n_min)
        yeni.append(satir + [_pvs_yaz(voc_max, basamak), _pvs_yaz(vmp_min, basamak), n_max_metin, n_min_metin])
    return {"table": {"columns": sutunlar + list(_PVS_YENI_ADLAR), "rows": yeni}}
