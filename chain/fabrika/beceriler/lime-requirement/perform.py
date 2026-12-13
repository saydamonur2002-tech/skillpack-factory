from fractions import Fraction as _KirKesir

_KIR_ALANLAR = ("table", "current_ph_column", "target_ph_column", "buffer_column", "efficiency",
                "output_column", "decimals")


def _kir_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_KIR_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _kir_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _kir_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _KirKesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    if tam >= 10 ** 32:
        raise ValueError("32 tam basamak asildi")
    return f"{tam}.{kesir:0{basamak}d}" if basamak else str(tam)


def _kir_ph(metin):
    deger = _KirKesir(ondalik(metin))
    if not 0 <= deger <= 14:
        raise ValueError("pH 0-14 disi")
    return deger


def perform(request):
    _kir_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    etkinlik = _KirKesir(ondalik(request["efficiency"]))  # JSON sayısı ondalik()'ta ValueError verir
    if not 0 < etkinlik <= 1:
        raise ValueError("etkinlik 0 < e <= 1 disi")
    sutunlar, satirlar = tablo_ac(request["table"])
    m_adi = _kir_ad(request["current_ph_column"])
    y_adi = _kir_ad(request["target_ph_column"])
    b_adi = _kir_ad(request["buffer_column"])
    if len({m_adi, y_adi, b_adi}) != 3:
        raise ValueError("girdi sutun adlari ayni")
    m_yer, y_yer, b_yer = (sutun_yeri(sutunlar, m_adi), sutun_yeri(sutunlar, y_adi),
                           sutun_yeri(sutunlar, b_adi))
    cikti_adi = _kir_ad(request["output_column"])
    yeni_sutun(sutunlar, cikti_adi)

    yeni = []
    for satir in satirlar:
        mevcut, hedef = _kir_ph(satir[m_yer]), _kir_ph(satir[y_yer])
        tampon = _KirKesir(ondalik(satir[b_yer]))
        if tampon < 0:
            raise ValueError("negatif tampon")
        fark = hedef - mevcut
        ihtiyac = fark * tampon / etkinlik if fark > 0 else _KirKesir(0)
        yeni.append(satir + [_kir_yaz(ihtiyac, basamak)])
    return {"table": {"columns": sutunlar + [cikti_adi], "rows": yeni}}
