from fractions import Fraction as _AwbKesir

_AWB_ALANLAR = ("table", "group_column", "weight_column", "arm_column", "empty_weight", "empty_moment",
                "max_weight", "cg_min", "cg_max", "total_weight_column", "total_moment_column", "cg_column",
                "status_column", "decimals")
_AWB_SINIR = 10 ** 32


def _awb_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_AWB_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _awb_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _awb_kesir(metin):
    """Ondalık metin → kesin Fraction (desen tablo.ondalik ile denetlenir)."""
    return _AwbKesir(ondalik(metin))


def _awb_yaz(deger, basamak):
    """Kesin değer → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; -0 yok; |değer| ≥ 10^32 ValueError."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + _AwbKesir(1, 2)).__floor__()
    if birim >= _AWB_SINIR * olcek:
        raise ValueError("aralik disi")
    isaret = "-" if deger < 0 and birim != 0 else ""
    tam, kesir = divmod(birim, olcek)
    return f"{isaret}{tam}.{kesir:0{basamak}d}" if basamak else f"{isaret}{tam}"


def perform(request):
    _awb_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    bos_agirlik = _awb_kesir(request["empty_weight"])
    bos_moment = _awb_kesir(request["empty_moment"])
    azami = _awb_kesir(request["max_weight"])
    cg_alt = _awb_kesir(request["cg_min"])
    cg_ust = _awb_kesir(request["cg_max"])
    if bos_agirlik <= 0 or azami <= 0:
        raise ValueError("agirlik siniri sifir ya da eksi")
    if not cg_alt < cg_ust:
        raise ValueError("cg_min cg_max'tan kucuk degil")

    grup_adi = _awb_ad(request["group_column"])
    agirlik_adi = _awb_ad(request["weight_column"])
    kol_adi = _awb_ad(request["arm_column"])
    if len({grup_adi, agirlik_adi, kol_adi}) != 3:
        raise ValueError("girdi sutunlari ayni")
    cikis = [grup_adi] + [_awb_ad(request[a]) for a in
                          ("total_weight_column", "total_moment_column", "cg_column", "status_column")]
    if len(set(cikis)) != len(cikis):
        raise ValueError("cikis sutunlari ayni")

    sutunlar, satirlar = tablo_ac(request["table"])
    g_yer = sutun_yeri(sutunlar, grup_adi)
    a_yer = sutun_yeri(sutunlar, agirlik_adi)
    k_yer = sutun_yeri(sutunlar, kol_adi)

    gruplar = {}  # grup → [Σ ağırlık, Σ moment]; dict ekleme sırası = ilk görülme sırası
    for satir in satirlar:
        grup = satir[g_yer]
        if not grup.strip():
            raise ValueError("bos grup")
        agirlik = _awb_kesir(satir[a_yer])
        kol = _awb_kesir(satir[k_yer])
        if agirlik < 0:
            raise ValueError("negatif agirlik")
        toplam = gruplar.setdefault(grup, [_AwbKesir(0), _AwbKesir(0)])
        toplam[0] += agirlik
        toplam[1] += agirlik * kol

    yeni = []
    for grup, (agirlik, moment) in gruplar.items():
        w = bos_agirlik + agirlik
        m = bos_moment + moment
        cg = m / w
        if w > azami:
            durum = "overweight"
        elif cg < cg_alt:
            durum = "forward"
        elif cg > cg_ust:
            durum = "aft"
        else:
            durum = "ok"
        yeni.append([grup, _awb_yaz(w, basamak), _awb_yaz(m, basamak), _awb_yaz(cg, basamak), durum])
    return {"table": {"columns": cikis, "rows": yeni}}
