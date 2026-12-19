import re as _re_la
from fractions import Fraction as _Kesir_la

_LA_ALANLAR = ("table", "age_column", "qx_column", "interest_rate", "radix", "lx_column", "dx_column",
               "annuity_due_column", "insurance_column", "decimals", "factor_decimals")
_LA_YAS_DESENI = _re_la.compile(r"0|[1-9][0-9]{0,2}")
_LA_RADIX_DESENI = _re_la.compile(r"[1-9][0-9]{0,31}")


def _la_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_LA_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _la_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _la_tamsayi(deger, alt, ust):
    if isinstance(deger, bool) or not isinstance(deger, int) or not alt <= deger <= ust:
        raise ValueError("basamak")
    return deger


def _la_yaz(deger, basamak):
    """Kesin değer (≥ 0) → tam `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; tam kısım ≤ 32 basamak."""
    if deger < 0:
        raise ValueError("negatif deger")
    olcek = 10 ** basamak
    birim = (deger * olcek + _Kesir_la(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    if tam >= 10 ** 32:
        raise ValueError("aralik disi")
    return f"{tam}.{kesir:0{basamak}d}" if basamak else str(tam)


def perform(request):
    _la_istek_denetle(request)
    i_metin = request["interest_rate"]
    i = _Kesir_la(ondalik(i_metin)) if isinstance(i_metin, str) else None
    if i is None or not 0 < i <= 1:
        raise ValueError("faiz")
    radix_metin = request["radix"]
    if not isinstance(radix_metin, str) or not _LA_RADIX_DESENI.fullmatch(radix_metin):
        raise ValueError("radix")
    radix = _Kesir_la(int(radix_metin))
    basamak = _la_tamsayi(request["decimals"], 0, 8)
    f_basamak = _la_tamsayi(request["factor_decimals"], 1, 10)

    sutunlar, satirlar = tablo_ac(request["table"])
    yas_adi, q_adi = _la_ad(request["age_column"]), _la_ad(request["qx_column"])
    if yas_adi == q_adi:
        raise ValueError("girdi sutunlari ayni")
    yas_yer, q_yer = sutun_yeri(sutunlar, yas_adi), sutun_yeri(sutunlar, q_adi)
    yeni_adlar = [_la_ad(request[alan]) for alan in
                  ("lx_column", "dx_column", "annuity_due_column", "insurance_column")]
    for ad in yeni_adlar:
        yeni_sutun(sutunlar, ad)
    if len(set(yeni_adlar)) != len(yeni_adlar):
        raise ValueError("cikti adlari ayni")

    qlar = []
    onceki = None
    for satir in satirlar:
        yas_metin = satir[yas_yer]
        if not _LA_YAS_DESENI.fullmatch(yas_metin):
            raise ValueError("yas")
        yas = int(yas_metin)
        if yas > 130 or (onceki is not None and yas != onceki + 1):
            raise ValueError("yas dizisi")
        onceki = yas
        q = _Kesir_la(ondalik(satir[q_yer]))
        if not 0 <= q <= 1:
            raise ValueError("q aralik disi")
        qlar.append(q)
    if qlar and qlar[-1] != 1:
        raise ValueError("tablo kapanmiyor")

    v = 1 / (1 + i)
    n = len(qlar)
    l_ler, d_ler = [], []
    l = radix
    for q in qlar:
        l_ler.append(l)
        d_ler.append(l * q)
        l = l * (1 - q)
    a_ler, s_ler = [None] * n, [None] * n
    a_sonraki, s_sonraki = _Kesir_la(0), _Kesir_la(0)
    for k in range(n - 1, -1, -1):
        q = qlar[k]
        a_sonraki = 1 + v * (1 - q) * a_sonraki
        s_sonraki = v * q + v * (1 - q) * s_sonraki
        a_ler[k], s_ler[k] = a_sonraki, s_sonraki

    yeni = []
    for k, satir in enumerate(satirlar):
        yeni.append(satir + [_la_yaz(l_ler[k], basamak), _la_yaz(d_ler[k], basamak),
                             _la_yaz(a_ler[k], f_basamak), _la_yaz(s_ler[k], f_basamak)])
    return {"table": {"columns": sutunlar + yeni_adlar, "rows": yeni}}
