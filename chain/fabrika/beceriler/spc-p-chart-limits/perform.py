from decimal import Context as _PC_Baglam, Decimal as _PC_Ondalik, ROUND_HALF_EVEN as _PC_YARIM_CIFT
from decimal import DivisionByZero as _PC_SifirBolme, InvalidOperation as _PC_Gecersiz, Overflow as _PC_Tasma
from fractions import Fraction as _PC_Kesir

_PC_SABIT_ADLAR = ("p", "p_cl", "p_ucl", "p_lcl")
# Sözleşmenin 50 basamaklı bağlamı (karekök ve limitler bununla, sıra değişmeden)
_PC_C = _PC_Baglam(prec=50, rounding=_PC_YARIM_CIFT, Emin=-999999, Emax=999999,
                   traps=[_PC_Gecersiz, _PC_SifirBolme, _PC_Tasma])


def _pc_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != {"table", "inspected_column", "defective_column",
                                                        "decimals"}:
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("decimals")
    for alan in ("inspected_column", "defective_column"):
        if not isinstance(request[alan], str) or not request[alan]:
            raise ValueError("sutun adi")
    if request["inspected_column"] == request["defective_column"]:
        raise ValueError("ayni sutun")


def _pc_tamsayi(metin):
    deger = _PC_Kesir(ondalik(metin))
    if deger.denominator != 1:
        raise ValueError("tam sayi degil")
    return deger.numerator


def _pc_kesir_yaz(deger, basamak):
    """Kesin kesir (≥ 0) → tam `basamak` kesir basamağı, tam yarıda yukarı (half_up)."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _PC_Kesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    return ondalik_yaz(_PC_Ondalik(f"{tam}" if basamak == 0 else f"{tam}.{kesir:0{basamak}d}"))


def perform(request):
    _pc_istek_denetle(request)
    basamak = request["decimals"]
    sutunlar, satirlar = tablo_ac(request["table"])
    for sabit in _PC_SABIT_ADLAR:
        yeni_sutun(sutunlar, sabit)
    n_yer = sutun_yeri(sutunlar, request["inspected_column"])
    d_yer = sutun_yeri(sutunlar, request["defective_column"])

    ciftler = []
    for satir in satirlar:
        adet, hatali = _pc_tamsayi(satir[n_yer]), _pc_tamsayi(satir[d_yer])
        if adet < 1 or not 0 <= hatali <= adet:
            raise ValueError("adet ya da hatali aralik disi")
        ciftler.append((adet, hatali))
    sutunlar_yeni = sutunlar + list(_PC_SABIT_ADLAR)
    if not ciftler:
        return {"table": {"columns": sutunlar_yeni, "rows": []}}

    toplam_d = sum(h for _, h in ciftler)
    toplam_n = sum(a for a, _ in ciftler)
    p_cl = _pc_kesir_yaz(_PC_Kesir(toplam_d, toplam_n), basamak)
    pb = _PC_C.divide(_PC_Ondalik(toplam_d), _PC_Ondalik(toplam_n))
    limit_onbellek = {}  # adet → (ucl, lcl) metni; aynı n_i aynı limit
    yeni = []
    for satir, (adet, hatali) in zip(satirlar, ciftler):
        if adet not in limit_onbellek:
            v_kesir = _PC_Kesir(toplam_d * (toplam_n - toplam_d), toplam_n * toplam_n * adet)
            v = _PC_C.divide(_PC_Ondalik(v_kesir.numerator), _PC_Ondalik(v_kesir.denominator))
            s = _PC_C.sqrt(v)
            m = _PC_C.multiply(_PC_Ondalik(3), s)
            u = _PC_C.add(pb, m)
            l = _PC_C.subtract(pb, m)
            ucl = _PC_Ondalik(1) if u > 1 else u
            lcl = _PC_Ondalik(0) if l < 0 else l
            limit_onbellek[adet] = (ondalik_yaz(yuvarla(ucl, basamak, "half_up")),
                                    ondalik_yaz(yuvarla(lcl, basamak, "half_up")))
        ucl_metin, lcl_metin = limit_onbellek[adet]
        yeni.append(satir + [_pc_kesir_yaz(_PC_Kesir(hatali, adet), basamak), p_cl, ucl_metin, lcl_metin])
    return {"table": {"columns": sutunlar_yeni, "rows": yeni}}
