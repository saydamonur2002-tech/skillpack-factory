from fractions import Fraction


def _ppm(oran):
    """Kesin oran → milyonda adet, 2 kesir basamağı, yarım yukarı (oran ≥ 0)."""
    birim = (oran * 100000000 + Fraction(1, 2)).__floor__()
    return f"{birim // 100}.{birim % 100:02d}"


def _adet(metin):
    deger = Fraction(ondalik(metin))
    if deger.denominator != 1:
        raise ValueError("adet tam sayi degil")
    return deger


def perform(request):
    sutunlar, satirlar = tablo_ac(request["table"])
    m_yer = sutun_yeri(sutunlar, request["inspected_column"])
    h_yer = sutun_yeri(sutunlar, request["defect_column"])
    cikti = request["output_column"]
    yeni_sutun(sutunlar, cikti)
    yeni = []
    for satir in satirlar:
        muayene = _adet(satir[m_yer])
        hatali = _adet(satir[h_yer])
        if not (muayene > 0 and 0 <= hatali <= muayene):
            raise ValueError("ppm kosulu")
        yeni.append(satir + [_ppm(hatali / muayene)])
    return {"table": {"columns": sutunlar + [cikti], "rows": yeni}}
