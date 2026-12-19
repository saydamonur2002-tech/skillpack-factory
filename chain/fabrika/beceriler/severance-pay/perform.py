from fractions import Fraction as _SV_Fraction
import re as _re_sv

_SV_ALANLAR = ("table", "id_column", "days_column", "wage_column", "ceiling", "min_days", "days_per_year",
               "stamp_rate", "eligible_column", "capped_wage_column", "gross_column", "stamp_column", "net_column",
               "decimals")
_SV_GUN_DESENI = _re_sv.compile(r"(?:0|[1-9][0-9]{0,4})")
_SV_SINIR = 10 ** 32


def _sv_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_SV_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _sv_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _sv_tamsayi(deger, alt, ust):
    if isinstance(deger, bool) or not isinstance(deger, int) or not alt <= deger <= ust:
        raise ValueError("tam sayi alani")
    return deger


def _sv_oran(metin):
    """Ondalık metin → kesin Fraction (desen tablo.py'deki ortak desen)."""
    return _SV_Fraction(ondalik(metin))


def _sv_yuvarla(deger, basamak):
    """Kesin değer (≥ 0) `basamak` kesir basamağına, tam yarıda sıfırdan uzağa; sonuç yine Fraction."""
    olcek = 10 ** basamak
    return _SV_Fraction((deger * olcek + _SV_Fraction(1, 2)).__floor__(), olcek)


def _sv_yaz(deger, basamak):
    """Zaten `basamak`a yuvarlanmış kesin değer (≥ 0) → tam `basamak` kesir basamaklı metin; ≥ 10^32 ValueError."""
    if deger < 0:
        raise ValueError("negatif sonuc")
    if deger >= _SV_SINIR:
        raise ValueError("aralik disi")
    olcek = 10 ** basamak
    birim = deger * olcek
    if birim.denominator != 1:
        raise ValueError("yuvarlanmamis deger")
    birim = birim.numerator
    if basamak == 0:
        return str(birim)
    return f"{birim // olcek}.{birim % olcek:0{basamak}d}"


def perform(request):
    _sv_istek_denetle(request)
    basamak = _sv_tamsayi(request["decimals"], 0, 8)
    esik = _sv_tamsayi(request["min_days"], 0, 3650)
    yil = request["days_per_year"]
    if isinstance(yil, bool) or not isinstance(yil, int) or yil not in (360, 365):
        raise ValueError("days_per_year")
    tavan = request["ceiling"]
    if tavan is not None:
        tavan = _sv_oran(tavan)  # dizgi değilse ondalik ValueError verir
        if tavan < 0:
            raise ValueError("negatif tavan")
    damga_orani = _sv_oran(request["stamp_rate"])
    if not 0 <= damga_orani <= 1:
        raise ValueError("damga orani aralik disi")

    sutunlar, satirlar = tablo_ac(request["table"])
    girdi_adlari = [_sv_ad(request[a]) for a in ("id_column", "days_column", "wage_column")]
    if len(set(girdi_adlari)) != 3:
        raise ValueError("girdi sutunlari ayni")
    k_yer, g_yer, u_yer = (sutun_yeri(sutunlar, ad) for ad in girdi_adlari)
    yeni_adlar = [_sv_ad(request[a]) for a in ("eligible_column", "capped_wage_column", "gross_column",
                                                 "stamp_column", "net_column")]
    for ad in yeni_adlar:
        yeni_sutun(sutunlar, ad)
    if len(set(yeni_adlar)) != 5:
        raise ValueError("yeni sutunlar ayni")

    gorulen = set()
    sifir = _sv_yaz(_SV_Fraction(0), basamak)
    yeni = []
    for satir in satirlar:
        kimlik = satir[k_yer]
        if kimlik == "" or kimlik in gorulen:
            raise ValueError("kimlik bos ya da yinelenen")
        gorulen.add(kimlik)
        gun_metni = satir[g_yer]
        if not _SV_GUN_DESENI.fullmatch(gun_metni):
            raise ValueError("gun degil")
        gun = int(gun_metni)
        if gun > 36600:
            raise ValueError("gun aralik disi")
        ucret = _sv_oran(satir[u_yer])
        if ucret < 0:
            raise ValueError("negatif ucret")
        if gun < esik:
            yeni.append(satir + ["false", sifir, sifir, sifir, sifir])
            continue
        esas = ucret if tavan is None else min(ucret, tavan)
        brut = _sv_yuvarla(esas * gun / yil, basamak)
        damga = _sv_yuvarla(brut * damga_orani, basamak)
        net = brut - damga
        yeni.append(satir + ["true", _sv_yaz(_sv_yuvarla(esas, basamak), basamak), _sv_yaz(brut, basamak),
                             _sv_yaz(damga, basamak), _sv_yaz(net, basamak)])
    return {"table": {"columns": sutunlar + yeni_adlar, "rows": yeni}}
