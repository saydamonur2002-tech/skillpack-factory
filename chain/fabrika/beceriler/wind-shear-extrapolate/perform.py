from decimal import Context as _WS_Context, ROUND_HALF_EVEN as _WS_HALF_EVEN
from fractions import Fraction as _WS_Fraction

# Genel durum için geniş bağlam: v* < 10^33 iken göreli hata ~1e-115 → mutlak hata < 1e-40.
_WS_BAGLAM = _WS_Context(prec=150, rounding=_WS_HALF_EVEN, Emin=-999999, Emax=999999,
                         traps=[InvalidOperation, DivisionByZero, Overflow])
_WS_SINIR = Decimal(10) ** 33


def _ws_istek_denetle(request, alanlar):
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


def _ws_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _ws_kaynak(kaynak, sutunlar):
    """{"column": ad} → (yer, None); {"constant": metin} → (None, Decimal)."""
    if not isinstance(kaynak, dict) or len(kaynak) != 1:
        raise ValueError("kaynak tam olarak bir alan icermeli")
    if "column" in kaynak:
        return sutun_yeri(sutunlar, _ws_ad(kaynak["column"])), None
    if "constant" in kaynak:
        return None, ondalik(kaynak["constant"])
    raise ValueError("kaynak alani")


def _ws_yukseklik(deger):
    if deger <= 0:
        raise ValueError("yukseklik pozitif degil")
    return deger


def _ws_us(deger):
    if not 0 <= deger <= 1:
        raise ValueError("alpha aralik disi")
    return deger


def _ws_kesin_yaz(deger, basamak):
    """Kesin kesir (≥ 0) → `basamak` kesir basamağı, half_up; her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _WS_Fraction(1, 2)).__floor__()
    metin = str(birim // olcek) if basamak == 0 else f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _ws_istek_denetle(request, ("table", "speed_column", "measurement_height", "target_height", "alpha",
                                "output_column", "decimals"))
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")
    sutunlar, satirlar = tablo_ac(request["table"])
    hiz_adi = _ws_ad(request["speed_column"])
    v_yer = sutun_yeri(sutunlar, hiz_adi)
    h1_yer, h1_sabit = _ws_kaynak(request["measurement_height"], sutunlar)
    h2_yer, h2_sabit = _ws_kaynak(request["target_height"], sutunlar)
    a_yer, a_sabit = _ws_kaynak(request["alpha"], sutunlar)
    if h1_sabit is not None:
        _ws_yukseklik(h1_sabit)
    if h2_sabit is not None:
        _ws_yukseklik(h2_sabit)
    if a_sabit is not None:
        _ws_us(a_sabit)
    adlar = [hiz_adi] + [request[alan]["column"] for alan, yer in
                         (("measurement_height", h1_yer), ("target_height", h2_yer), ("alpha", a_yer))
                         if yer is not None]
    if len(set(adlar)) != len(adlar):
        raise ValueError("girdi sutunlari ayni")
    cikti_adi = _ws_ad(request["output_column"])
    yeni_sutun(sutunlar, cikti_adi)

    ln_onbellek = {}

    def _ln(deger):
        if deger not in ln_onbellek:
            ln_onbellek[deger] = deger.ln(_WS_BAGLAM)
        return ln_onbellek[deger]

    yeni = []
    for satir in satirlar:
        v1 = ondalik(satir[v_yer])
        if v1 < 0:
            raise ValueError("negatif hiz")
        h1 = _ws_yukseklik(ondalik(satir[h1_yer]) if h1_yer is not None else h1_sabit)
        h2 = _ws_yukseklik(ondalik(satir[h2_yer]) if h2_yer is not None else h2_sabit)
        alpha = _ws_us(ondalik(satir[a_yer]) if a_yer is not None else a_sabit)
        oran = _WS_Fraction(h2) / _WS_Fraction(h1)
        if v1.is_zero():
            metin = _ws_kesin_yaz(_WS_Fraction(0), basamak)
        elif oran == 1 or alpha.is_zero():
            metin = _ws_kesin_yaz(_WS_Fraction(v1), basamak)
        elif alpha == 1:
            metin = _ws_kesin_yaz(_WS_Fraction(v1) * oran, basamak)
        else:
            us = _WS_BAGLAM.multiply(alpha, _WS_BAGLAM.subtract(_ln(h2), _ln(h1)))
            v = _WS_BAGLAM.multiply(v1, us.exp(_WS_BAGLAM))
            if v >= _WS_SINIR:
                raise ValueError("aralik disi")
            ara = v.quantize(Decimal(1).scaleb(-30), rounding=_WS_HALF_EVEN, context=_WS_BAGLAM)
            metin = ondalik_yaz(yuvarla(ara, basamak, "half_up"))
        yeni.append(satir + [metin])
    return {"table": {"columns": sutunlar + [cikti_adi], "rows": yeni}}
