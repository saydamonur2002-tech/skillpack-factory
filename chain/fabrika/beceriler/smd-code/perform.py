import re as _smd_re
from decimal import Decimal as _SMD_Decimal

_SMD_ALANLAR = ("table", "code_column", "output_column")
_SMD_EIA96_DESENI = _smd_re.compile(r"([0-9]{2})([ZYRXSABHCDEF])")
_SMD_R_DESENI = _smd_re.compile(r"([0-9]*)R([0-9]*)")
_SMD_RAKAM_DESENI = _smd_re.compile(r"[0-9]{3,4}")
_SMD_EIA96_DEGER = (
    100, 102, 105, 107, 110, 113, 115, 118, 121, 124, 127, 130, 133, 137, 140, 143, 147, 150, 154, 158, 162, 165,
    169, 174, 178, 182, 187, 191, 196, 200, 205, 210, 215, 221, 226, 232, 237, 243, 249, 255, 261, 267, 274, 280,
    287, 294, 301, 309, 316, 324, 332, 340, 348, 357, 365, 374, 383, 392, 402, 412, 422, 432, 442, 453, 464, 475,
    487, 499, 511, 523, 536, 549, 562, 576, 590, 604, 619, 634, 649, 665, 681, 698, 715, 732, 750, 768, 787, 806,
    825, 845, 866, 887, 909, 931, 953, 976)  # k = 01 … 96
_SMD_EIA96_CARPAN = {"Z": _SMD_Decimal("0.001"), "Y": _SMD_Decimal("0.01"), "R": _SMD_Decimal("0.01"),
                     "X": _SMD_Decimal("0.1"), "S": _SMD_Decimal("0.1"), "A": _SMD_Decimal(1),
                     "B": _SMD_Decimal(10), "H": _SMD_Decimal(10), "C": _SMD_Decimal(100),
                     "D": _SMD_Decimal(1000), "E": _SMD_Decimal(10000), "F": _SMD_Decimal(100000)}


def _smd_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_SMD_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _smd_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _smd_ohm(kod):
    """İşaret kodu → kesin ohm (Decimal); biçim tanıma sözleşmedeki sırayla, ilk eşleşen kural."""
    if not isinstance(kod, str):
        raise ValueError("kod metni degil")
    eslesme = _SMD_EIA96_DESENI.fullmatch(kod)
    if eslesme:  # 1. EIA-96; k aralık dışıysa başka biçime düşülmez
        k = int(eslesme.group(1))
        if not 1 <= k <= 96:
            raise ValueError("EIA-96 k aralik disi")
        return BAGLAM.multiply(_SMD_Decimal(_SMD_EIA96_DEGER[k - 1]), _SMD_EIA96_CARPAN[eslesme.group(2)])
    eslesme = _SMD_R_DESENI.fullmatch(kod)
    if eslesme and len(kod) in (3, 4):  # 2. R gösterimi (tek R, geri kalanı rakam)
        tam, kesir = eslesme.group(1) or "0", eslesme.group(2)
        return _SMD_Decimal(tam + ("." + kesir if kesir else ""))
    if _SMD_RAKAM_DESENI.fullmatch(kod):  # 3 ve 4 haneli: anlamlı rakamlar × 10^(son rakam)
        return BAGLAM.multiply(_SMD_Decimal(int(kod[:-1])), _SMD_Decimal(10) ** int(kod[-1]))
    raise ValueError("tanimsiz kod bicimi")


def perform(request):
    _smd_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    k_yer = sutun_yeri(sutunlar, _smd_ad(request["code_column"]))
    cikis = _smd_ad(request["output_column"])
    yeni_sutun(sutunlar, cikis)
    yeni = [satir + [ondalik_yaz(_smd_ohm(satir[k_yer]).normalize(context=BAGLAM))] for satir in satirlar]
    return {"table": {"columns": sutunlar + [cikis], "rows": yeni}}
