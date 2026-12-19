from fractions import Fraction as _LpFraction

_LP_ZORUNLU = ("table", "id_column", "balance_column", "accrued_column", "fee_column", "total_column", "decimals")


def _lp_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict):
        raise ValueError("istek nesne degil")
    anahtarlar = set(request)
    oran_alanlari = anahtarlar & {"fee_rate", "fee_rate_column"}
    if len(oran_alanlari) != 1 or anahtarlar - oran_alanlari != set(_LP_ZORUNLU):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _lp_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _lp_sifir_ustu(metin):
    """Ondalık metin → kesin Fraction, ≥ 0 (`-0` sıfırdır)."""
    deger = _LpFraction(ondalik(metin))
    if deger < 0:
        raise ValueError("negatif deger")
    return deger


def _lp_oran(metin):
    deger = _lp_sifir_ustu(metin)
    if deger > 1:
        raise ValueError("oran 1'den buyuk")
    return deger


def _lp_yaz(deger, basamak):
    """Kesin değer (≥ 0) → tam `basamak` kesir basamağı, tam yarıda sıfırdan uzağa (half_up)."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _LpFraction(1, 2)).__floor__()
    if basamak:
        metin = f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    else:
        metin = str(birim)
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _lp_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    sabit_oran = _lp_oran(request["fee_rate"]) if "fee_rate" in request else None

    sutunlar, satirlar = tablo_ac(request["table"])
    girdi_adlari = [_lp_ad(request["id_column"]), _lp_ad(request["balance_column"]),
                    _lp_ad(request["accrued_column"])]
    if sabit_oran is None:
        girdi_adlari.append(_lp_ad(request["fee_rate_column"]))
    if len(set(girdi_adlari)) != len(girdi_adlari):
        raise ValueError("girdi sutunlari ayni")
    yerler = [sutun_yeri(sutunlar, ad) for ad in girdi_adlari]
    k_yer, b_yer, f_yer = yerler[0], yerler[1], yerler[2]
    o_yer = yerler[3] if sabit_oran is None else None

    komisyon_adi, toplam_adi = _lp_ad(request["fee_column"]), _lp_ad(request["total_column"])
    yeni_sutun(sutunlar, komisyon_adi)
    yeni_sutun(sutunlar, toplam_adi)
    if komisyon_adi == toplam_adi:
        raise ValueError("cikti adlari ayni")

    gorulen = set()
    yeni = []
    for satir in satirlar:
        kimlik = satir[k_yer]
        if kimlik == "" or kimlik in gorulen:
            raise ValueError("bos ya da yinelenen kimlik")
        gorulen.add(kimlik)
        anapara = _lp_sifir_ustu(satir[b_yer])
        faiz = _lp_sifir_ustu(satir[f_yer])
        oran = sabit_oran if o_yer is None else _lp_oran(satir[o_yer])
        komisyon = oran * anapara  # kesin; toplamda yuvarlanmamış hâli kullanılır
        toplam = anapara + faiz + komisyon
        yeni.append(satir + [_lp_yaz(komisyon, basamak), _lp_yaz(toplam, basamak)])
    return {"table": {"columns": sutunlar + [komisyon_adi, toplam_adi], "rows": yeni}}
