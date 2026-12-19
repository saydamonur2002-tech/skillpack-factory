from fractions import Fraction as _PertKesir

_PERT_ZORUNLU = ("table", "optimistic_column", "most_likely_column", "pessimistic_column", "expected_column",
                 "stdev_column", "decimals")
_PERT_SECIMLI = ("variance_column",)
_PERT_BOSLUK = " \t\n\r"


def _pert_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(_PERT_ZORUNLU) <= set(request) <= set(_PERT_ZORUNLU) | set(
            _PERT_SECIMLI):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _pert_ad(deger):
    """Boş olmayan, yalnız U+0020/sekme/U+000A/U+000D'den oluşmayan metin; kırpılmadan döner."""
    if not isinstance(deger, str) or not deger.strip(_PERT_BOSLUK):
        raise ValueError("sutun adi")
    return deger


def _pert_sure(metin):
    """Ondalık metin ≥ 0 (-0 sıfırdır) → kesin kesir."""
    deger = _PertKesir(ondalik(metin))
    if deger < 0:
        raise ValueError("negatif sure")
    return deger


def _pert_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _PertKesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    metin = f"{tam}.{kesir:0{basamak}d}" if basamak else str(tam)
    if not ONDALIK_DESENI.fullmatch(metin):  # 32 tam basamağı aşan sonuç
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _pert_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")
    sutunlar, satirlar = tablo_ac(request["table"])

    girdi_adlari = [_pert_ad(request[alan]) for alan in ("optimistic_column", "most_likely_column",
                                                          "pessimistic_column")]
    if len(set(girdi_adlari)) != len(girdi_adlari):
        raise ValueError("girdi sutunlari ayni")
    o_yer, m_yer, p_yer = (sutun_yeri(sutunlar, ad) for ad in girdi_adlari)

    cikti_adlari = [_pert_ad(request["expected_column"]), _pert_ad(request["stdev_column"])]
    varyans = "variance_column" in request
    if varyans:
        cikti_adlari.append(_pert_ad(request["variance_column"]))
    if len(set(cikti_adlari)) != len(cikti_adlari):
        raise ValueError("cikti sutunlari ayni")
    for ad in cikti_adlari:
        yeni_sutun(sutunlar, ad)

    yeni = []
    for satir in satirlar:
        o, m, p = _pert_sure(satir[o_yer]), _pert_sure(satir[m_yer]), _pert_sure(satir[p_yer])
        if not o <= m <= p:
            raise ValueError("o <= m <= p degil")
        fark = p - o
        sonuc = [_pert_yaz((o + 4 * m + p) / 6, basamak), _pert_yaz(fark / 6, basamak)]
        if varyans:
            sonuc.append(_pert_yaz(fark * fark / 36, basamak))
        yeni.append(satir + sonuc)
    return {"table": {"columns": sutunlar + cikti_adlari, "rows": yeni}}
