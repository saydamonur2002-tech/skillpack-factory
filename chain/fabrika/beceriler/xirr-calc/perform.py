import re as _re_xirr
from datetime import date as _date_xirr

_XIRR_TARIH_DESENI = _re_xirr.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_XIRR_ALANLAR = ("table", "date_column", "amount_column", "lower_rate", "upper_rate", "output_column",
                 "decimals")
_XIRR_CIKIS = ("flow_count", "first_date", "last_date")
# Sözleşmenin iç hesap bağlamı; küresel bağlam kullanılmaz.
_XIRR_C = Context(prec=60, rounding=ROUND_HALF_EVEN, Emin=-999999999, Emax=999999999,
                  traps=[InvalidOperation, DivisionByZero, Overflow])
_XIRR_BIR = Decimal(1)
_XIRR_GUN_TABANI = Decimal(365)


def _xirr_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_XIRR_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _xirr_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _xirr_gun(metin):
    """YYYY-MM-DD → gün sırası (önceden uzatılmış Gregoryen, yıl 0001–9999); desen önce denetlenir."""
    if not isinstance(metin, str) or not _XIRR_TARIH_DESENI.fullmatch(metin):
        raise ValueError("tarih degil")
    return _date_xirr(int(metin[0:4]), int(metin[5:7]), int(metin[8:10])).toordinal()  # yıl 0, olmayan gün → ValueError


def _xirr_isaret(x, sureler, tutarlar):
    """g(x): sözleşmedeki işlem sırasıyla S'nin işareti (1, -1 ya da 0)."""
    c = _XIRR_C
    log = c.ln(c.add(_XIRR_BIR, x))
    toplam = Decimal(0)
    for t, a in zip(sureler, tutarlar):
        toplam = c.add(toplam, c.multiply(a, c.exp(c.minus(c.multiply(t, log)))))
    if toplam.is_zero():
        return 0
    return -1 if toplam.is_signed() else 1


def _xirr_half_up(deger, basamak):
    """deger'in basamak kesir basamağına yarımda sıfırdan uzağa yuvarlanmışının 10^basamak katı (tam sayı)."""
    olcekli = _XIRR_C.multiply(deger, Decimal("1E%d" % basamak))  # en çok 42 anlamlı basamak: kesin
    return int(olcekli.to_integral_value(rounding=ROUND_HALF_UP, context=_XIRR_C))


def _xirr_yaz(n, basamak):
    """n × 10^−basamak, tam basamak kesir haneleriyle; eksi sıfır yazılmaz."""
    rakam = str(abs(n)).rjust(basamak + 1, "0")
    return ("-" if n < 0 else "") + rakam[:-basamak] + "." + rakam[-basamak:]


def perform(request):
    _xirr_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    t_yer = sutun_yeri(sutunlar, _xirr_ad(request["date_column"]))
    a_yer = sutun_yeri(sutunlar, _xirr_ad(request["amount_column"]))
    if t_yer == a_yer:
        raise ValueError("tarih ve tutar sutunu ayni")
    cikis_adi = _xirr_ad(request["output_column"])
    if cikis_adi in _XIRR_CIKIS:
        raise ValueError("cikis sutun adi cakisiyor")
    if not 2 <= len(satirlar) <= 1000:
        raise ValueError("satir sayisi")
    alt, ust = ondalik(request["lower_rate"]), ondalik(request["upper_rate"])
    if not (alt > -1 and ust <= 100 and alt < ust):
        raise ValueError("oran araligi")
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 1 <= basamak <= 8:
        raise ValueError("decimals")

    gunler, tutarlar = [], []
    for satir in satirlar:
        gunler.append(_xirr_gun(satir[t_yer]))
        tutarlar.append(ondalik(satir[a_yer]))
    if not any(a > 0 for a in tutarlar) or not any(a < 0 for a in tutarlar):
        raise ValueError("isaret kosulu")
    ilk_gun, son_gun = min(gunler), max(gunler)
    ilk_tarih = satirlar[gunler.index(ilk_gun)][t_yer]
    son_tarih = satirlar[gunler.index(son_gun)][t_yer]
    # t_i yalnız tarihe bağlıdır; her g çağrısında aynı işlemle aynı değeri verdiği için bir kez kurulur.
    sureler = [_XIRR_C.divide(Decimal(g - ilk_gun), _XIRR_GUN_TABANI) for g in gunler]

    s_lo = _xirr_isaret(alt, sureler, tutarlar)
    s_hi = _xirr_isaret(ust, sureler, tutarlar)
    if s_lo == 0:
        n = _xirr_half_up(alt, basamak)
    elif s_hi == 0:
        n = _xirr_half_up(ust, basamak)
    elif s_lo == s_hi:
        raise ValueError("aralik uclarinda ayni isaret")
    else:
        lo, hi = _xirr_half_up(alt, basamak), _xirr_half_up(ust, basamak)
        n = None
        while hi - lo >= 1:
            mid = (lo + hi) // 2
            yarim = Decimal("%dE-%d" % (10 * mid + 5, basamak + 1))  # kesin, bağlamsız kurulur
            s = _xirr_isaret(yarim, sureler, tutarlar)
            if s == 0:
                n = mid + 1 if mid >= 0 else mid
                break
            if s == s_lo:
                lo = mid + 1
            else:
                hi = mid
        if n is None:
            n = lo
    satir = [str(len(satirlar)), ilk_tarih, son_tarih, _xirr_yaz(n, basamak)]
    return {"table": {"columns": list(_XIRR_CIKIS) + [cikis_adi], "rows": [satir]}}
