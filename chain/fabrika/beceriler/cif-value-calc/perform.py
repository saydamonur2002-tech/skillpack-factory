_CIF_ZORUNLU = ("table", "id_column", "fob_column", "freight_column", "insurance_out_column", "cif_column",
                "decimals")
_CIF_SECIMLI = ("insurance_column", "insurance_rate")


def _cif_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict):
        raise ValueError("istek nesne degil")
    anahtarlar = set(request)
    if not set(_CIF_ZORUNLU) <= anahtarlar or not anahtarlar <= set(_CIF_ZORUNLU) | set(_CIF_SECIMLI):
        raise ValueError("istek alanlari")
    if ("insurance_column" in request) == ("insurance_rate" in request):
        raise ValueError("sigorta icin tam olarak bir alan")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _cif_ad(deger):
    """İstekteki sütun adı: metin, boş değil, yalnız boşluk değil; kırpılmaz."""
    if not isinstance(deger, str) or not deger or deger.isspace():
        raise ValueError("sutun adi")
    return deger


def _cif_tutar(metin):
    """Ondalık metin, ≥ 0 (-0 sıfırdır)."""
    deger = ondalik(metin)
    if deger < 0:
        raise ValueError("negatif tutar")
    return deger


def _cif_yaz(deger, basamak):
    return ondalik_yaz(yuvarla(deger, basamak, "half_up"))


def perform(request):
    _cif_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    oran = None
    if "insurance_rate" in request:
        oran = ondalik(request["insurance_rate"])
        if not 0 <= oran <= 1:
            raise ValueError("oran aralik disi")

    sutunlar, satirlar = tablo_ac(request["table"])
    girdi_adlari = [_cif_ad(request["id_column"]), _cif_ad(request["fob_column"]),
                    _cif_ad(request["freight_column"])]
    if oran is None:
        girdi_adlari.append(_cif_ad(request["insurance_column"]))
    if len(set(girdi_adlari)) != len(girdi_adlari):
        raise ValueError("girdi sutunlari ayni")
    yerler = [sutun_yeri(sutunlar, ad) for ad in girdi_adlari]
    sig_adi, cif_adi = _cif_ad(request["insurance_out_column"]), _cif_ad(request["cif_column"])
    yeni_sutun(sutunlar, sig_adi)
    yeni_sutun(sutunlar, cif_adi)
    if sig_adi == cif_adi:
        raise ValueError("cikti adlari ayni")

    kimlikler = set()
    yeni = []
    for satir in satirlar:
        kimlik = satir[yerler[0]]
        if not kimlik or kimlik.isspace():
            raise ValueError("bos kimlik")
        if kimlik in kimlikler:
            raise ValueError("yinelenen kimlik")
        kimlikler.add(kimlik)
        taban = BAGLAM.add(_cif_tutar(satir[yerler[1]]), _cif_tutar(satir[yerler[2]]))  # FOB + navlun
        sigorta = BAGLAM.multiply(oran, taban) if oran is not None else _cif_tutar(satir[yerler[3]])
        cif = BAGLAM.add(taban, sigorta)  # kesin sigortadan; yuvarlanmış sigortadan değil
        yeni.append(satir + [_cif_yaz(sigorta, basamak), _cif_yaz(cif, basamak)])
    return {"table": {"columns": sutunlar + [sig_adi, cif_adi], "rows": yeni}}
