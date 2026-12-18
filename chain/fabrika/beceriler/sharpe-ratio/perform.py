import math as _math_sr
from fractions import Fraction as _Fraction_sr

_SR_ALANLAR = ("table", "return_column", "risk_free_rate", "periods_per_year", "count_column", "mean_column",
               "stdev_column", "annual_volatility_column", "sharpe_column", "decimals")
_SR_CIKTI_ALANLARI = ("count_column", "mean_column", "stdev_column", "annual_volatility_column", "sharpe_column")


def _sr_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_SR_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _sr_tam_sayi(deger, alt, ust):
    if isinstance(deger, bool) or not isinstance(deger, int) or not alt <= deger <= ust:
        raise ValueError("tam sayi araligi")
    return deger


def _sr_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _sr_kesir(metin):
    """Ondalık metin → kesin Fraction (desen tablo.py ondalik ile denetlenir)."""
    ondalik(metin)
    return _Fraction_sr(metin)


def _sr_yarim_yukari(deger, basamak):
    """Kesin kesri basamak kesir basamağına half_up (sıfırdan uzağa) → (işaret eksi mi, N)."""
    olcek = deger * 10 ** basamak
    mutlak = abs(olcek)
    n = _math_sr.floor(mutlak + _Fraction_sr(1, 2))
    return olcek < 0, n


def _sr_karekok(x, basamak):
    """√x'in basamak kesir basamağına half_up yuvarlanmışı için N (sözleşmedeki karekök kuralı)."""
    if x < 0:
        raise ValueError("eksi karekok")
    y = _math_sr.floor(4 * x * 10 ** (2 * basamak))
    return (_math_sr.isqrt(y) + 1) // 2


def _sr_yaz(eksi, n, basamak):
    """N × 10^-basamak (eksi ise −) → metin; tam basamak, negatif sıfır yok, desen dışı ValueError."""
    rakamlar = str(n).rjust(basamak + 1, "0")
    if basamak:
        metin = rakamlar[:-basamak] + "." + rakamlar[-basamak:]
    else:
        metin = rakamlar
    if eksi and n != 0:
        metin = "-" + metin
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _sr_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    r_yer = sutun_yeri(sutunlar, _sr_ad(request["return_column"]))
    adlar = [_sr_ad(request[alan]) for alan in _SR_CIKTI_ALANLARI]
    if len(set(adlar)) != len(adlar):
        raise ValueError("cikti adlari ayni")
    rf = _sr_kesir(request["risk_free_rate"])
    p = _sr_tam_sayi(request["periods_per_year"], 1, 366)
    d = _sr_tam_sayi(request["decimals"], 0, 8)
    if len(satirlar) < 2:
        raise ValueError("en az iki satir")

    getiriler = [_sr_kesir(satir[r_yer]) for satir in satirlar]
    n = len(getiriler)
    mu = sum(getiriler, _Fraction_sr(0)) / n
    v = sum(((x - mu) ** 2 for x in getiriler), _Fraction_sr(0)) / (n - 1)
    if v == 0:
        raise ValueError("standart sapma sifir")

    ortalama = _sr_yaz(*_sr_yarim_yukari(mu, d), d)
    sd = _sr_yaz(False, _sr_karekok(v, d), d)
    oynaklik = _sr_yaz(False, _sr_karekok(v * p, d), d)
    e = mu - rf
    sharpe = _sr_yaz(e < 0, _sr_karekok(e * e * p / v, d), d)
    return {"table": {"columns": adlar, "rows": [[str(n), ortalama, sd, oynaklik, sharpe]]}}
