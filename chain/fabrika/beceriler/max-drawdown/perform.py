from fractions import Fraction as _MddKesir

_MDD_ALANLAR = ("table", "label_column", "value_column", "running_peak_column", "drawdown_column", "decimals")


def _mdd_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_MDD_ALANLAR):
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
        raise ValueError("gecersiz decimals")


def _mdd_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _mdd_dusus_yaz(dusus, basamak):
    """Kesin düşüş (≤ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa (half_up); -0 yazılmaz."""
    olcek = 10 ** basamak
    birim = (-dusus * olcek + _MddKesir(1, 2)).__floor__()  # büyüklük yuvarlanır, işaret sonra eklenir
    tam, kesir = divmod(birim, olcek)
    metin = str(tam) if basamak == 0 else f"{tam}.{kesir:0{basamak}d}"
    if birim:
        metin = "-" + metin
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _mdd_istek_denetle(request)
    basamak = request["decimals"]
    sutunlar, satirlar = tablo_ac(request["table"])
    etiket_adi, deger_adi = _mdd_ad(request["label_column"]), _mdd_ad(request["value_column"])
    tepe_adi, dusus_adi = _mdd_ad(request["running_peak_column"]), _mdd_ad(request["drawdown_column"])
    sutun_yeri(sutunlar, etiket_adi)  # etiket yalnız var mı diye bakılır; içeriği denetlenmez
    d_yer = sutun_yeri(sutunlar, deger_adi)
    if etiket_adi == deger_adi:
        raise ValueError("etiket ve deger ayni sutun")
    yeni_sutun(sutunlar, tepe_adi)
    yeni_sutun(sutunlar, dusus_adi)
    if tepe_adi == dusus_adi:
        raise ValueError("cikti adlari ayni")

    degerler = []
    for satir in satirlar:  # önce bütün değerler denetlenir: kısmi sonuç yok
        deger = ondalik(satir[d_yer])
        if not deger > 0:
            raise ValueError("deger pozitif degil")
        degerler.append(_MddKesir(deger))

    yeni = []
    tepe, tepe_metni = None, None
    for satir, deger in zip(satirlar, degerler):
        if tepe is None or deger > tepe:  # yalnız kesin büyük değer tepeyi yeniler
            tepe, tepe_metni = deger, satir[d_yer]
        yeni.append(satir + [tepe_metni, _mdd_dusus_yaz((deger - tepe) / tepe, basamak)])
    return {"table": {"columns": sutunlar + [tepe_adi, dusus_adi], "rows": yeni}}
