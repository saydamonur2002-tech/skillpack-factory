from fractions import Fraction as _ADC_Kesir

_ADC_ZORUNLU = ("table", "temperature_column", "pressure_column", "decimals")
_ADC_SECIMLI = ("speed_column", "reference_density")
_ADC_R = _ADC_Kesir(28705, 100)  # J/(kg·K), sözleşmede sabit 287.05
_ADC_KELVIN = _ADC_Kesir(27315, 100)


def _adc_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(_ADC_ZORUNLU) <= set(request) <= set(_ADC_ZORUNLU + _ADC_SECIMLI):
        raise ValueError("istek alanlari")
    if ("speed_column" in request) != ("reference_density" in request):
        raise ValueError("speed_column ve reference_density birlikte verilir")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _adc_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _adc_kesir(metin):
    return _ADC_Kesir(ondalik(metin))  # desen denetimi ondalik'te; -0 → 0


def _adc_kup_kok_tam(n):
    """⌊n^(1/3)⌋, n ≥ 0 tam sayı; tam sayı Newton yinelemesi (yukarıdan iner), sonuç sınanır."""
    if n == 0:
        return 0
    x = 1 << ((n.bit_length() + 2) // 3)  # x ≥ n^(1/3)
    while True:
        y = (2 * x + n // (x * x)) // 3
        if y >= x:
            break
        x = y
    if not x ** 3 <= n < (x + 1) ** 3:
        raise ValueError("kup kok")  # erişilmez
    return x


def _adc_birim(deger, basamak):
    """Kesin kesir (≥ 0) → half_up ile `basamak` kesir basamağında tam birim sayısı."""
    return (deger * 10 ** basamak + _ADC_Kesir(1, 2)).__floor__()


def _adc_kup_kok_birim(deger, basamak):
    """deger^(1/3)'ün half_up ile `basamak` kesir basamağındaki tam birim sayısı (kesin; kayan nokta yok).

    y = deger·10^(3·basamak) için m = ⌊y^(1/3)⌋ = ⌊⌊y⌋^(1/3)⌋; (m + 1/2)³ ≤ y ise yukarı (tam yarı dahil).
    Sözleşmedeki iki adımlı Decimal yöntemi (|v − v*| < 1e-40, 30 basamak half_even, sonra half_up)
    test türü girdilerde half_up(v*) verir; burada half_up(v*) doğrudan ve kesin hesaplanır."""
    y = deger * 10 ** (3 * basamak)
    m = _adc_kup_kok_tam(y.numerator // y.denominator)
    return m + 1 if (2 * m + 1) ** 3 <= 8 * y else m


def _adc_yaz(birim, basamak):
    tam, kesir = divmod(birim, 10 ** basamak)
    if birim < 0 or tam >= 10 ** 32:
        raise ValueError("aralik disi")
    return f"{tam}.{kesir:0{basamak}d}" if basamak else str(tam)


def perform(request):
    _adc_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    hizli = "speed_column" in request
    rho0 = None
    if hizli:
        rho0 = _adc_kesir(request["reference_density"])
        if rho0 <= 0:
            raise ValueError("reference_density pozitif degil")
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [_adc_ad(request["temperature_column"]), _adc_ad(request["pressure_column"])]
    if hizli:
        adlar.append(_adc_ad(request["speed_column"]))
    if len(set(adlar)) != len(adlar):
        raise ValueError("ayni sutun")
    yerler = [sutun_yeri(sutunlar, ad) for ad in adlar]
    yeni_adlar = ["air_density"] + (["speed_normalized"] if hizli else [])
    for ad in yeni_adlar:
        yeni_sutun(sutunlar, ad)

    yeni = []
    for satir in satirlar:
        mutlak = _adc_kesir(satir[yerler[0]]) + _ADC_KELVIN
        if mutlak <= 0:
            raise ValueError("mutlak sicaklik pozitif degil")
        basinc = _adc_kesir(satir[yerler[1]])
        if basinc <= 0:
            raise ValueError("basinc pozitif degil")
        rho = basinc * 100 / (_ADC_R * mutlak)
        ek = [_adc_yaz(_adc_birim(rho, basamak), basamak)]
        if hizli:
            hiz = _adc_kesir(satir[yerler[2]])
            if hiz < 0:
                raise ValueError("negatif hiz")
            ek.append(_adc_yaz(_adc_kup_kok_birim(hiz ** 3 * rho / rho0, basamak), basamak))
        yeni.append(satir + ek)
    return {"table": {"columns": sutunlar + yeni_adlar, "rows": yeni}}
