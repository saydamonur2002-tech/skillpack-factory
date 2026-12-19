from fractions import Fraction as _SP_Kesir

_SP_CIKIS_ADLARI = ("hf", "hfg", "hg", "vg")
_SP_ALANLAR = ("table", "key_column", "steam_table", "steam_columns", "enthalpy_decimals", "volume_decimals")


def _sp_tablo_bicimi(tablo):
    """Ortak tablonun şemadaki biçimi: iki alan, metin başlıklar, metin hücreli satırlar."""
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


def _sp_basamak(deger):
    if isinstance(deger, bool) or not isinstance(deger, int) or not 0 <= deger <= 8:
        raise ValueError("gecersiz basamak")
    return deger


def _sp_yaz(deger, basamak):
    """Kesin kesir → `basamak` kesir basamağı, half_up (tam yarıda sıfırdan uzağa); -0 yazılmaz."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + _SP_Kesir(1, 2)).__floor__()
    isaret = "-" if deger < 0 and birim != 0 else ""
    tam, kesir = divmod(birim, olcek)
    metin = f"{isaret}{tam}" + (f".{kesir:0{basamak}d}" if basamak else "")
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def _sp_aradegerle(anahtarlar, degerler, x, i):
    """x, anahtarlar[i] ≤ x ≤ anahtarlar[i+1] aralığında (i son satır olabilir: tam eşleşme)."""
    if x == anahtarlar[i]:
        return degerler[i]
    k0, k1, y0, y1 = anahtarlar[i], anahtarlar[i + 1], degerler[i], degerler[i + 1]
    return y0 + (x - k0) * (y1 - y0) / (k1 - k0)


def perform(request):
    if not isinstance(request, dict) or set(request) != set(_SP_ALANLAR):
        raise ValueError("istek alanlari")
    _sp_tablo_bicimi(request["table"])
    _sp_tablo_bicimi(request["steam_table"])
    sutunlar, satirlar = tablo_ac(request["table"])
    d_sutunlar, d_satirlar = tablo_ac(request["steam_table"])
    h_basamak = _sp_basamak(request["enthalpy_decimals"])
    v_basamak = _sp_basamak(request["volume_decimals"])

    eslem = request["steam_columns"]
    if not isinstance(eslem, dict):
        raise ValueError("steam_columns nesne degil")
    if set(eslem) == {"key", "hf", "hg", "vg"}:
        turetilen_hfg = True
    elif set(eslem) == {"key", "hf", "hfg", "vg"}:
        turetilen_hfg = False
    else:
        raise ValueError("steam_columns alanlari")
    ucuncu = "hg" if turetilen_hfg else "hfg"
    d_adlar = [_sp_ad(eslem["key"]), _sp_ad(eslem["hf"]), _sp_ad(eslem[ucuncu]), _sp_ad(eslem["vg"])]
    if len(set(d_adlar)) != len(d_adlar):
        raise ValueError("steam_columns adlari ayni")
    k_yer, hf_yer, uc_yer, vg_yer = [sutun_yeri(d_sutunlar, ad) for ad in d_adlar]

    anahtar_yer = sutun_yeri(sutunlar, _sp_ad(request["key_column"]))
    for ad in _SP_CIKIS_ADLARI:  # yeni yazılacak sütunlar girdi tablosunda yoktur (satır olmasa da)
        yeni_sutun(sutunlar, ad)

    if len(d_satirlar) < 2:
        raise ValueError("doyma tablosu en az iki satir")
    anahtarlar, hf_d, uc_d, vg_d = [], [], [], []
    for satir in d_satirlar:
        k = _SP_Kesir(ondalik(satir[k_yer]))
        if anahtarlar and k <= anahtarlar[-1]:
            raise ValueError("anahtar kesin artan degil")
        v = _SP_Kesir(ondalik(satir[vg_yer]))
        if v <= 0:
            raise ValueError("vg pozitif degil")
        anahtarlar.append(k)
        hf_d.append(_SP_Kesir(ondalik(satir[hf_yer])))
        uc_d.append(_SP_Kesir(ondalik(satir[uc_yer])))
        vg_d.append(v)

    yeni = []
    for satir in satirlar:
        x = _SP_Kesir(ondalik(satir[anahtar_yer]))
        if x < anahtarlar[0] or x > anahtarlar[-1]:
            yeni.append(satir + ["", "", "", ""])
            continue
        alt, ust = 0, len(anahtarlar) - 1  # anahtarlar[alt] ≤ x ≤ anahtarlar[ust]; ikili arama
        while ust - alt > 1:
            orta = (alt + ust) // 2
            if anahtarlar[orta] <= x:
                alt = orta
            else:
                ust = orta
        i = ust if x == anahtarlar[ust] else alt
        hf = _sp_aradegerle(anahtarlar, hf_d, x, i)
        uc = _sp_aradegerle(anahtarlar, uc_d, x, i)
        vg = _sp_aradegerle(anahtarlar, vg_d, x, i)
        if turetilen_hfg:
            hg, hfg = uc, uc - hf
        else:
            hfg, hg = uc, hf + uc
        yeni.append(satir + [_sp_yaz(hf, h_basamak), _sp_yaz(hfg, h_basamak), _sp_yaz(hg, h_basamak),
                             _sp_yaz(vg, v_basamak)])
    return {"table": {"columns": sutunlar + list(_SP_CIKIS_ADLARI), "rows": yeni}}
