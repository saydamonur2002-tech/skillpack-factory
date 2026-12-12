from fractions import Fraction as _WM_Kesir

_WM_CIKTILAR = ("deposited_kg", "wire_kg")


def _wm_istek_denetle(request, alanlar):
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


def _wm_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _wm_basamak(deger):
    if isinstance(deger, bool) or not isinstance(deger, int) or not 0 <= deger <= 8:
        raise ValueError("decimals")
    return deger


def _wm_pozitif(metin):
    """Ondalık metin → kesin kesir, > 0 (-0 sıfırdır, geçmez)."""
    deger = _WM_Kesir(ondalik(metin))
    if deger <= 0:
        raise ValueError("pozitif degil")
    return deger


def _wm_verim(metin):
    deger = _wm_pozitif(metin)
    if deger > 100:
        raise ValueError("verim 100'u asiyor")
    return deger


def _wm_yaz(deger, basamak):
    """Kesin değer → `basamak` kesir basamağı, half_up (tam yarıda sıfırdan uzağa); -0 yazılmaz."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + _WM_Kesir(1, 2)).__floor__()
    isaret = "-" if deger < 0 and birim else ""
    metin = f"{isaret}{birim // olcek}" + (f".{birim % olcek:0{basamak}d}" if basamak else "")
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def _wm_kaynak(d, adlar, denetle):
    """{"column": ad} | {"constant": metin} → (sütun adı, None) | (None, denetlenmiş sabit)."""
    if not isinstance(d, dict) or len(d) != 1:
        raise ValueError("tam olarak bir alan")
    if "column" in d:
        adlar.append(_wm_ad(d["column"]))
        return d["column"], None
    if "constant" in d:
        return None, denetle(d["constant"])
    raise ValueError("bilinmeyen alan")


def perform(request):
    _wm_istek_denetle(request, ("table", "weld_type_column", "size_column", "length_column", "density",
                                "efficiency", "decimals"))
    basamak = _wm_basamak(request["decimals"])
    sutunlar, satirlar = tablo_ac(request["table"])
    for ad in _WM_CIKTILAR:
        yeni_sutun(sutunlar, ad)
    adlar = [_wm_ad(request["weld_type_column"]), _wm_ad(request["size_column"]), _wm_ad(request["length_column"])]
    y_adi, y_sabit = _wm_kaynak(request["density"], adlar, _wm_pozitif)
    v_adi, v_sabit = _wm_kaynak(request["efficiency"], adlar, _wm_verim)
    if len(set(adlar)) != len(adlar):
        raise ValueError("ayni sutun birden cok kez")
    t_yer = sutun_yeri(sutunlar, request["weld_type_column"])
    s_yer = sutun_yeri(sutunlar, request["size_column"])
    l_yer = sutun_yeri(sutunlar, request["length_column"])
    y_yer = sutun_yeri(sutunlar, y_adi) if y_adi is not None else None
    v_yer = sutun_yeri(sutunlar, v_adi) if v_adi is not None else None

    yeni = []
    for satir in satirlar:
        tip = satir[t_yer]
        olcu = _wm_pozitif(satir[s_yer])
        if tip == "fillet":
            alan = olcu * olcu
        elif tip == "area":
            alan = olcu
        else:
            raise ValueError("bilinmeyen dikis tipi")
        boy = _wm_pozitif(satir[l_yer])
        rho = y_sabit if y_yer is None else _wm_pozitif(satir[y_yer])
        verim = v_sabit if v_yer is None else _wm_verim(satir[v_yer])
        yigilan = alan * boy * rho / 1000000
        tel = yigilan * 100 / verim
        yeni.append(satir + [_wm_yaz(yigilan, basamak), _wm_yaz(tel, basamak)])
    return {"table": {"columns": sutunlar + list(_WM_CIKTILAR), "rows": yeni}}
