from fractions import Fraction as _MFN_Kesir

_MFN_ALANLAR = ("table", "amount_column", "rate_column", "fee_column", "commission_column", "net_column",
                "decimals")


def _mfn_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_MFN_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _mfn_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _mfn_sayi(metin):
    """Ondalık metin → kesin kesir; desen dışı (boş, boşluklu, virgüllü, üslü...) ValueError."""
    return _MFN_Kesir(ondalik(metin))


def _mfn_yaz(deger, basamak):
    """Kesin değer → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; -0 yazılmaz; 32 tam basamak sınırı."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + _MFN_Kesir(1, 2)).__floor__()
    isaret = "-" if deger < 0 and birim != 0 else ""
    tam, kesir = divmod(birim, olcek)
    metin = f"{isaret}{tam}.{kesir:0{basamak}d}" if basamak else f"{isaret}{tam}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _mfn_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    sutunlar, satirlar = tablo_ac(request["table"])
    tutar_adi, oran_adi, bedel_adi = (_mfn_ad(request["amount_column"]), _mfn_ad(request["rate_column"]),
                                      _mfn_ad(request["fee_column"]))
    komisyon_adi, net_adi = _mfn_ad(request["commission_column"]), _mfn_ad(request["net_column"])
    if len({tutar_adi, oran_adi, bedel_adi}) != 3:
        raise ValueError("girdi sutunlari ayni")
    t_yer = sutun_yeri(sutunlar, tutar_adi)
    o_yer = sutun_yeri(sutunlar, oran_adi)
    b_yer = sutun_yeri(sutunlar, bedel_adi)
    yeni_sutun(sutunlar, komisyon_adi)
    yeni_sutun(sutunlar, net_adi)
    if komisyon_adi == net_adi:
        raise ValueError("cikti adlari ayni")

    yuz = _MFN_Kesir(100)
    yeni = []
    for satir in satirlar:
        tutar = _mfn_sayi(satir[t_yer])
        oran = _mfn_sayi(satir[o_yer])
        bedel = _mfn_sayi(satir[b_yer])
        if tutar < 0 or bedel < 0 or not 0 <= oran <= yuz:
            raise ValueError("deger aralik disi")
        komisyon_metni = _mfn_yaz(tutar * oran / yuz, basamak)
        komisyon = _mfn_sayi(komisyon_metni)  # yazılan (yuvarlanmış) komisyon; net bundan hesaplanır
        net_metni = _mfn_yaz(tutar - komisyon - bedel, basamak)
        yeni.append(satir + [komisyon_metni, net_metni])
    return {"table": {"columns": sutunlar + [komisyon_adi, net_adi], "rows": yeni}}
