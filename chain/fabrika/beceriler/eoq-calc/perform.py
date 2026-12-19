from decimal import Overflow as _EOQ_Overflow
from fractions import Fraction as _EOQ_Fraction

_EOQ_ALANLAR = ("table", "demand_column", "order_cost_column", "holding_cost_column", "output_column", "decimals")
_EOQ_BAGLAM = Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999,
                      traps=[InvalidOperation, DivisionByZero, _EOQ_Overflow])
_EOQ_SINIR = Decimal(10) ** 32


def _eoq_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_EOQ_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _eoq_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _eoq_kesir(metin):
    return _EOQ_Fraction(ondalik(metin))  # -0 → 0


def _eoq_hesap(talep, siparis, tutma, basamak):
    """Sözleşmenin hesap yolu: q kesin kesir → K.divide → K.sqrt → tek half_up quantize."""
    q = 2 * talep * siparis / tutma
    try:
        if q == 0:
            e50 = Decimal(0)
        else:
            v = _EOQ_BAGLAM.divide(Decimal(q.numerator), Decimal(q.denominator))
            e50 = _EOQ_BAGLAM.sqrt(v)
        sonuc = yuvarla(e50, basamak, "half_up")
    except ArithmeticError as hata:  # InvalidOperation, DivisionByZero, Overflow
        raise ValueError("aritmetik") from hata
    if sonuc >= _EOQ_SINIR:
        raise ValueError("32 tam basamak asildi")
    return ondalik_yaz(sonuc)


def perform(request):
    _eoq_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [_eoq_ad(request[alan]) for alan in ("demand_column", "order_cost_column", "holding_cost_column")]
    if len(set(adlar)) != 3:
        raise ValueError("ayni sutun iki parametrede")
    d_yer, s_yer, h_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)
    cikis = _eoq_ad(request["output_column"])
    yeni_sutun(sutunlar, cikis)

    yeni = []
    for satir in satirlar:
        talep, siparis, tutma = _eoq_kesir(satir[d_yer]), _eoq_kesir(satir[s_yer]), _eoq_kesir(satir[h_yer])
        if talep < 0 or siparis < 0 or tutma <= 0:
            raise ValueError("deger araligi")
        yeni.append(satir + [_eoq_hesap(talep, siparis, tutma, basamak)])
    return {"table": {"columns": sutunlar + [cikis], "rows": yeni}}
