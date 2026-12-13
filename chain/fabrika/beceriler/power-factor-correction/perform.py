from decimal import ROUND_HALF_EVEN as _PFC_YARIM_CIFT, Context as _PFC_Context, Decimal as _PFC_Decimal

# Sözleşmedeki ara hesap bağlamı: 50 anlamlı basamak, yarımda çift.
_PFC_B = _PFC_Context(prec=50, rounding=_PFC_YARIM_CIFT, Emin=-999999, Emax=999999,
                      traps=[InvalidOperation, DivisionByZero, Overflow])
_PFC_ALANLAR = ("table", "power_column", "pf_current_column", "pf_target", "output_column", "decimals")


def _pfc_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_PFC_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _pfc_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _pfc_pf(metin):
    """Ondalık metin, 0 < pf ≤ 1."""
    pf = ondalik(metin)
    if not 0 < pf <= 1:
        raise ValueError("pf aralik disi")
    return pf


def _pfc_tan(pf):
    """tan φ = √(1 − pf²) / pf; her adım 50 basamaklı bağlamda."""
    a = _PFC_B.subtract(_PFC_Decimal(1), _PFC_B.multiply(pf, pf))
    r = _PFC_B.sqrt(a)
    return _PFC_B.divide(r, pf)


def perform(request):
    _pfc_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    guc_adi = _pfc_ad(request["power_column"])
    pf1_adi = _pfc_ad(request["pf_current_column"])
    cikis_adi = _pfc_ad(request["output_column"])
    hedef = request["pf_target"]
    if not isinstance(hedef, dict):
        raise ValueError("pf_target nesne degil")
    if set(hedef) == {"column"}:
        pf2_adi, sabit = _pfc_ad(hedef["column"]), None
    elif set(hedef) == {"constant"}:
        pf2_adi, sabit = None, _pfc_pf(hedef["constant"])
    else:
        raise ValueError("pf_target tam olarak bir alan icermeli")
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")

    girdi_adlari = [guc_adi, pf1_adi] + ([pf2_adi] if pf2_adi is not None else [])
    if len(set(girdi_adlari)) != len(girdi_adlari):
        raise ValueError("girdi sutunlari ayni")
    p_yer = sutun_yeri(sutunlar, guc_adi)
    pf1_yer = sutun_yeri(sutunlar, pf1_adi)
    pf2_yer = sutun_yeri(sutunlar, pf2_adi) if pf2_adi is not None else None
    yeni_sutun(sutunlar, cikis_adi)

    tan_sabit = _pfc_tan(sabit) if sabit is not None else None
    yeni = []
    for satir in satirlar:
        guc = ondalik(satir[p_yer])
        if guc < 0:
            raise ValueError("negatif guc")
        pf1 = _pfc_pf(satir[pf1_yer])
        pf2 = _pfc_pf(satir[pf2_yer]) if pf2_yer is not None else sabit
        if pf2 < pf1:
            raise ValueError("hedef pf mevcut pf'den kucuk")
        tan2 = _pfc_tan(pf2) if pf2_yer is not None else tan_sabit
        fark = _PFC_B.subtract(_pfc_tan(pf1), tan2)
        qc = _PFC_B.multiply(guc, fark)
        yeni.append(satir + [ondalik_yaz(yuvarla(qc, basamak, "half_up"))])
    return {"table": {"columns": sutunlar + [cikis_adi], "rows": yeni}}
