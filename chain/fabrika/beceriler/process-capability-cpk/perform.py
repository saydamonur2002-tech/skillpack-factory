from fractions import Fraction as _PC_Kesir

_PC_SABIT_ADLAR = ("n", "mean", "stdev", "cp", "cpk")
_PC_BAGLAM = Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999,
                     traps=[InvalidOperation, DivisionByZero, Overflow])


def _istek_denetle(request, zorunlu, secimli=()):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(zorunlu) <= set(request) <= set(zorunlu) | set(secimli):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _pc_sinir(sutunlar, tanim):
    """{"column": ad} → (sütun yeri, None); {"constant": metin} → (None, Decimal)."""
    if not isinstance(tanim, dict):
        raise ValueError("sinir nesne degil")
    if set(tanim) == {"column"}:
        return sutun_yeri(sutunlar, _ad(tanim["column"])), None
    if set(tanim) == {"constant"}:
        return None, ondalik(tanim["constant"])
    raise ValueError("sinir tam olarak bir alan icermeli")


def _pc_grup_siniri(satirlar, yer, sabit):
    """Grubun sınırı: sabit ya da bütün satırlarda sayısal değerce aynı sütun değeri."""
    if yer is None:
        return sabit
    degerler = [ondalik(satir[yer]) for satir in satirlar]
    if any(d != degerler[0] for d in degerler):
        raise ValueError("sinir grupta degisken")
    return degerler[0]


def _pc_kesir_ondalik(kesir):
    """Kesin kesir → 50 basamaklı Decimal (pay/payda bağlam bölmesi)."""
    return _PC_BAGLAM.divide(Decimal(kesir.numerator), Decimal(kesir.denominator))


def _pc_yaz_kesir(kesir):
    """Kesin değer → 4 kesir basamağı, tam yarıda sıfırdan uzağa; -0 yazılmaz."""
    isaret = -1 if kesir < 0 else 1
    birim = isaret * (abs(kesir) * 10000 + _PC_Kesir(1, 2)).__floor__()
    return ondalik_yaz(Decimal(f"{birim}E-4"))


def _pc_yaz_ondalik(deger):
    """50 basamaklı Decimal → 4 kesir basamağı half_up; desen dışı (32 tam basamaktan büyük) sonuç ValueError."""
    if deger.adjusted() > 40:
        raise ValueError("aralik disi")
    return ondalik_yaz(yuvarla(deger, 4, "half_up"))


def perform(request):
    _istek_denetle(request, ("table", "value_column", "lsl", "usl"), ("group_column",))
    sutunlar, satirlar = tablo_ac(request["table"])
    d_yer = sutun_yeri(sutunlar, _ad(request["value_column"]))
    grup_adi = None
    if "group_column" in request:
        grup_adi = _ad(request["group_column"])
        if grup_adi in _PC_SABIT_ADLAR:
            raise ValueError("grup sutunu sabit adla ayni")
        g_yer = sutun_yeri(sutunlar, grup_adi)
    a_yer, a_sabit = _pc_sinir(sutunlar, request["lsl"])
    u_yer, u_sabit = _pc_sinir(sutunlar, request["usl"])
    if a_sabit is not None and u_sabit is not None and not a_sabit < u_sabit:
        raise ValueError("lsl usl'den kucuk degil")

    gruplar = {}  # grup → satırlar (ilk görülme sırası: dict ekleme sırası)
    for satir in satirlar:
        gruplar.setdefault(satir[g_yer] if grup_adi is not None else "", []).append(satir)

    yeni = []
    for ad, grup in gruplar.items():
        degerler = [_PC_Kesir(ondalik(satir[d_yer])) for satir in grup]
        lsl = _pc_grup_siniri(grup, a_yer, a_sabit)
        usl = _pc_grup_siniri(grup, u_yer, u_sabit)
        if not lsl < usl:
            raise ValueError("lsl usl'den kucuk degil")
        n = len(degerler)
        if n < 2:
            raise ValueError("grupta n < 2")
        mu = sum(degerler, _PC_Kesir(0)) / n
        varyans = sum(((x - mu) ** 2 for x in degerler), _PC_Kesir(0)) / (n - 1)
        if varyans == 0:
            raise ValueError("s sifir")
        s = _PC_BAGLAM.sqrt(_pc_kesir_ondalik(varyans))
        alti_s = _PC_BAGLAM.multiply(Decimal(6), s)
        uc_s = _PC_BAGLAM.multiply(Decimal(3), s)
        cp_pay = BAGLAM.subtract(usl, lsl)  # kesin (en çok 42 basamak)
        cpk_pay = min(_PC_Kesir(usl) - mu, mu - _PC_Kesir(lsl))
        cp = _PC_BAGLAM.divide(cp_pay, alti_s)
        cpk = _PC_BAGLAM.divide(_pc_kesir_ondalik(cpk_pay), uc_s)
        satir_yeni = [str(n), _pc_yaz_kesir(mu), _pc_yaz_ondalik(s), _pc_yaz_ondalik(cp), _pc_yaz_ondalik(cpk)]
        yeni.append(([ad] if grup_adi is not None else []) + satir_yeni)
    basliklar = ([grup_adi] if grup_adi is not None else []) + list(_PC_SABIT_ADLAR)
    return {"table": {"columns": basliklar, "rows": yeni}}
