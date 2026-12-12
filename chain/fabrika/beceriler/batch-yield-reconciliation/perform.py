from fractions import Fraction as _BYR_Kesir

_BYR_SABIT_ADLAR = ("yield_pct", "accounted_pct", "unaccounted")


def _byr_istek_denetle(request, alanlar):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(alanlar):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _byr_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _byr_yuzde(pay, payda, basamak):
    """pay / payda × 100 (≥ 0), `basamak` kesir basamağına half_up; her zaman tam `basamak` basamak."""
    olcek = 10 ** basamak
    birim = (_BYR_Kesir(pay) * 100 * olcek / _BYR_Kesir(payda) + _BYR_Kesir(1, 2)).__floor__()
    if birim // olcek >= 10 ** 32:
        raise ValueError("aralik disi")
    if basamak == 0:
        return str(birim)
    return f"{birim // olcek}.{birim % olcek:0{basamak}d}"


def _byr_kisa(deger):
    """Kesin Decimal → en kısa metin: sondaki kesir sıfırları ve boş nokta atılır, -0 yazılmaz, üs yok."""
    if deger.is_zero():
        return "0"
    metin = format(deger, "f")
    if "." in metin:
        metin = metin.rstrip("0").rstrip(".")
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _byr_istek_denetle(request, ("table", "input_column", "output_column", "loss_columns", "decimals"))
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    kayip_adlari = request["loss_columns"]
    if not isinstance(kayip_adlari, list):
        raise ValueError("loss_columns dizi degil")
    girdi_adi = _byr_ad(request["input_column"])
    cikti_adi = _byr_ad(request["output_column"])
    adlar = [girdi_adi, cikti_adi] + [_byr_ad(ad) for ad in kayip_adlari]
    if len(set(adlar)) != len(adlar):
        raise ValueError("sutun adlari ayni")
    sutunlar, satirlar = tablo_ac(request["table"])
    for sabit in _BYR_SABIT_ADLAR:  # satır olmasa da
        yeni_sutun(sutunlar, sabit)
    i_yer = sutun_yeri(sutunlar, girdi_adi)
    o_yer = sutun_yeri(sutunlar, cikti_adi)
    l_yerler = [sutun_yeri(sutunlar, ad) for ad in kayip_adlari]

    yeni = []
    for satir in satirlar:
        girdi = ondalik(satir[i_yer])
        if girdi <= 0:
            raise ValueError("girdi pozitif degil")
        cikti = ondalik(satir[o_yer])
        if cikti < 0:
            raise ValueError("negatif cikti")
        hesaba_katilan = cikti
        for yer in l_yerler:
            kayip = ondalik(satir[yer])
            if kayip < 0:
                raise ValueError("negatif kayip")
            hesaba_katilan = BAGLAM.add(hesaba_katilan, kayip)
        yeni.append(satir + [_byr_yuzde(cikti, girdi, basamak), _byr_yuzde(hesaba_katilan, girdi, basamak),
                             _byr_kisa(BAGLAM.subtract(girdi, hesaba_katilan))])
    return {"table": {"columns": sutunlar + list(_BYR_SABIT_ADLAR), "rows": yeni}}
