from fractions import Fraction as _LSS_Fraction

_LSS_ALANLAR = ("table", "variables", "constant_column", "decimals", "rounding")


def _lss_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_LSS_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _lss_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _lss_yuvarla(deger, basamak, kural):
    """Kesin kesirden tek yuvarlama; tam `basamak` kesir basamağı, -0 yok, tam kısım ≤ 32 basamak."""
    olcekli = abs(deger) * 10 ** basamak
    tam, kalan = divmod(olcekli.numerator, olcekli.denominator)
    iki_kalan = 2 * kalan
    if iki_kalan > olcekli.denominator or (iki_kalan == olcekli.denominator and
                                           (kural == "half_up" or tam % 2 == 1)):
        tam += 1
    rakamlar = str(tam).rjust(basamak + 1, "0")
    tam_kisim = rakamlar[:len(rakamlar) - basamak]
    if len(tam_kisim) > 32:
        raise ValueError("32 tam basamak asildi")
    metin = tam_kisim + ("." + rakamlar[len(rakamlar) - basamak:] if basamak else "")
    return ("-" + metin) if deger < 0 and tam != 0 else metin


def _lss_coz(matris, n):
    """Kesin Gauss yok etmesi (seçimsiz: ilk sıfır olmayan pivot). (durum, çözüm ya da None)."""
    satir_no = 0
    for sutun in range(n):
        pivot = next((r for r in range(satir_no, n) if matris[r][sutun] != 0), None)
        if pivot is None:
            continue
        matris[satir_no], matris[pivot] = matris[pivot], matris[satir_no]
        p = matris[satir_no][sutun]
        matris[satir_no] = [h / p for h in matris[satir_no]]
        for r in range(n):
            if r != satir_no and matris[r][sutun] != 0:
                k = matris[r][sutun]
                matris[r] = [a - k * b for a, b in zip(matris[r], matris[satir_no])]
        satir_no += 1
    for r in range(satir_no, n):
        if matris[r][n] != 0:  # 0 = sabit ≠ 0: çelişki
            return "none", None
    if satir_no < n:
        return "infinite", None
    return "unique", [matris[r][n] for r in range(n)]


def perform(request):
    _lss_istek_denetle(request)
    basamak, kural = request["decimals"], request["rounding"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    if not isinstance(kural, str) or kural not in KURALLAR:
        raise ValueError("gecersiz rounding")
    degiskenler = request["variables"]
    if not isinstance(degiskenler, list) or not 1 <= len(degiskenler) <= 10:
        raise ValueError("gecersiz variables")
    degiskenler = [_lss_ad(ad) for ad in degiskenler]
    if len(set(degiskenler)) != len(degiskenler):
        raise ValueError("yinelenen degisken")
    sabit_adi = _lss_ad(request["constant_column"])
    if sabit_adi in degiskenler:
        raise ValueError("sabit sutun degiskenlerde")
    sutunlar, satirlar = tablo_ac(request["table"])
    yerler = [sutun_yeri(sutunlar, ad) for ad in degiskenler]
    sabit_yer = sutun_yeri(sutunlar, sabit_adi)
    n = len(degiskenler)
    if len(satirlar) != n:
        raise ValueError("kare olmayan sistem")
    matris = [[_LSS_Fraction(ondalik(satir[y])) for y in yerler] + [_LSS_Fraction(ondalik(satir[sabit_yer]))]
              for satir in satirlar]
    durum, cozum = _lss_coz(matris, n)
    satirlar_cikti = [] if cozum is None else [
        [ad, _lss_yuvarla(deger, basamak, kural)] for ad, deger in zip(degiskenler, cozum)]
    return {"status": durum, "table": {"columns": ["variable", "value"], "rows": satirlar_cikti}}
