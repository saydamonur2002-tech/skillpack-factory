from fractions import Fraction as _WgKesir

_WG_ALANLAR = ("table", "value_column", "mean", "sd", "z_column", "rule_column", "status_column", "decimals")
_WG_KURAL_SIRASI = ("1-2s", "1-3s", "2-2s", "R-4s", "4-1s", "10x")


def _wg_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_WG_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _wg_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _wg_yaz(deger, basamak):
    """Kesin kesir → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa (half_up); -0 yazılmaz."""
    olcek = 10 ** basamak
    mutlak = abs(deger)
    birim = (mutlak * olcek + _WgKesir(1, 2)).__floor__()
    isaret = "-" if deger < 0 and birim != 0 else ""
    metin = f"{isaret}{birim // olcek}" + (f".{birim % olcek:0{basamak}d}" if basamak else "")
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def _wg_kurallar(z, i):
    """i. satırın (0 tabanlı) sağladığı kurallar, sabit sırayla; z kesin kesir listesi."""
    zi = z[i]
    bulunan = []
    if abs(zi) > 2:
        bulunan.append("1-2s")
    if abs(zi) > 3:
        bulunan.append("1-3s")
    if i >= 1:
        once = z[i - 1]
        if (once > 2 and zi > 2) or (once < -2 and zi < -2):
            bulunan.append("2-2s")
        if (once > 2 and zi < -2) or (once < -2 and zi > 2):
            bulunan.append("R-4s")
    if i >= 3:
        pencere = z[i - 3:i + 1]
        if all(d > 1 for d in pencere) or all(d < -1 for d in pencere):
            bulunan.append("4-1s")
    if i >= 9:
        pencere = z[i - 9:i + 1]
        if all(d > 0 for d in pencere) or all(d < 0 for d in pencere):
            bulunan.append("10x")
    return bulunan


def perform(request):
    _wg_istek_denetle(request)
    ortalama = _WgKesir(ondalik(request["mean"]))
    sapma = _WgKesir(ondalik(request["sd"]))
    if sapma <= 0:
        raise ValueError("sd pozitif degil")
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    sutunlar, satirlar = tablo_ac(request["table"])
    d_yer = sutun_yeri(sutunlar, _wg_ad(request["value_column"]))
    z_adi = _wg_ad(request["z_column"])
    kural_adi = _wg_ad(request["rule_column"])
    durum_adi = _wg_ad(request["status_column"])
    for ad in (z_adi, kural_adi, durum_adi):
        yeni_sutun(sutunlar, ad)
    if len({z_adi, kural_adi, durum_adi}) != 3:
        raise ValueError("cikti adlari ayni")

    z = [(_WgKesir(ondalik(satir[d_yer])) - ortalama) / sapma for satir in satirlar]
    yeni = []
    for i, satir in enumerate(satirlar):
        kurallar = _wg_kurallar(z, i)
        if not kurallar:
            durum = "accept"
        elif kurallar == ["1-2s"]:
            durum = "warning"
        else:
            durum = "reject"
        yeni.append(satir + [_wg_yaz(z[i], basamak), ";".join(kurallar), durum])
    return {"table": {"columns": sutunlar + [z_adi, kural_adi, durum_adi], "rows": yeni}}
