from decimal import DecimalException as _CTE_DecimalException

_CTE_PARAMETRELER = ("thickness", "diffusivity", "melt_temp", "mold_temp", "eject_temp")
_CTE_ALANLAR = ("table",) + _CTE_PARAMETRELER + ("output_column", "decimals")
_CTE_PI = Decimal("3.1415926535897932384626433832795028841971693993751")
_CTE_K = Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999,
                 traps=[InvalidOperation, DivisionByZero, Overflow])
_CTE_SINIR = Decimal(10) ** 32


def _cte_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_CTE_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _cte_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _cte_degerler(s, a, tm, tw, te):
    """Bilinen (None olmayan) değerler için s > 0, a > 0 ve Tw < Te < Tm ilişkileri."""
    if s is not None and s <= 0:
        raise ValueError("kalinlik pozitif degil")
    if a is not None and a <= 0:
        raise ValueError("yayinim pozitif degil")
    if tw is not None and te is not None and not tw < te:
        raise ValueError("Tw < Te degil")
    if te is not None and tm is not None and not te < tm:
        raise ValueError("Te < Tm degil")
    if tw is not None and tm is not None and not tw < tm:
        raise ValueError("Tw < Tm degil")


def _cte_sure(s, a, tm, tw, te):
    """Sözleşmedeki 11 adım, 50 basamaklı K bağlamında, bu sırayla."""
    k = _CTE_K
    d1 = k.subtract(tm, tw)
    d2 = k.subtract(te, tw)
    n = k.multiply(Decimal(4), d1)
    m = k.multiply(_CTE_PI, d2)
    q = k.divide(n, m)
    ln_q = k.ln(q)
    p = k.multiply(_CTE_PI, _CTE_PI)
    w = k.multiply(p, a)
    s2 = k.multiply(s, s)
    f = k.divide(s2, w)
    return k.multiply(f, ln_q)


def _cte_yaz(t50, basamak):
    if t50 >= _CTE_SINIR:  # yuvarlama 10^32'nin altındaki değeri en çok 10^32'ye çıkarabilir
        raise ValueError("aralik disi")
    t = yuvarla(t50, basamak, "half_up")
    if t >= _CTE_SINIR:
        raise ValueError("aralik disi")
    return ondalik_yaz(t)


def perform(request):
    _cte_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])

    yerler, sabitler, sutun_adlari = {}, {}, []
    for alan in _CTE_PARAMETRELER:
        p = request[alan]
        if not isinstance(p, dict):
            raise ValueError("parametre nesne degil")
        if set(p) == {"column"}:
            ad = _cte_ad(p["column"])
            sutun_adlari.append(ad)
            yerler[alan] = sutun_yeri(sutunlar, ad)
        elif set(p) == {"constant"}:
            sabitler[alan] = ondalik(p["constant"])
        else:
            raise ValueError("parametre tam olarak bir alan icermeli")
    if len(set(sutun_adlari)) != len(sutun_adlari):
        raise ValueError("ayni sutun iki parametrede")
    _cte_degerler(*(sabitler.get(alan) for alan in _CTE_PARAMETRELER))

    cikti_adi = _cte_ad(request["output_column"])
    yeni_sutun(sutunlar, cikti_adi)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")

    yeni = []
    for satir in satirlar:
        degerler = [ondalik(satir[yerler[alan]]) if alan in yerler else sabitler[alan]
                    for alan in _CTE_PARAMETRELER]
        _cte_degerler(*degerler)  # sıra denetimi hesaptan önce; geçersiz satırda ln ya da bölme çalışmaz
        try:
            t50 = _cte_sure(*degerler)
            sonuc = _cte_yaz(t50, basamak)
        except _CTE_DecimalException:
            raise ValueError("ondalik hesap hatasi") from None
        yeni.append(satir + [sonuc])
    return {"table": {"columns": sutunlar + [cikti_adi], "rows": yeni}}
