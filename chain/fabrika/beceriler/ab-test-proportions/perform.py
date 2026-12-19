from fractions import Fraction
from math import isqrt as _abp_isqrt

_ABP_ALANLAR = ("table", "group_column", "trials_column", "conversions_column", "control_group",
                "treatment_group", "critical_value", "decimals", "significant_label", "not_significant_label")
_ABP_CIKIS = ("p_control", "p_treatment", "difference", "z", "ci_lower", "ci_upper", "decision")


def _abp_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_ABP_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _abp_metin(deger):
    """Boş olmayan metin; kırpma yok (yalnız boşluktan oluşan metin geçerlidir)."""
    if not isinstance(deger, str) or not deger:
        raise ValueError("bos ya da metin degil")
    return deger


def _abp_tam(metin):
    """Ondalık metin, tam sayı değerli ve ≥ 0 → int."""
    deger = Fraction(ondalik(metin))
    if deger.denominator != 1 or deger < 0:
        raise ValueError("tam sayi degil ya da negatif")
    return deger.numerator


def _abp_isaret(deger):
    return (deger > 0) - (deger < 0)


def _abp_yaz(isaret, birim, basamak):
    """isaret·birim·10^-basamak → tam `basamak` kesir basamaklı metin; -0 yazılmaz; 32 tam basamak sınırı."""
    olcek = 10 ** basamak
    govde = str(birim // olcek) if basamak == 0 else f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    metin = ("-" if isaret < 0 and birim != 0 else "") + govde
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def _abp_kesir_yaz(deger, basamak):
    """Kesin kesir → half_up (tam yarıda sıfırdan uzağa)."""
    birim = (abs(deger) * 10 ** basamak + Fraction(1, 2)).__floor__()
    return _abp_yaz(_abp_isaret(deger), birim, basamak)


def _abp_z_yaz(fark, varyans, basamak):
    """z = D/√V, V > 0; |z|·F half_up = ⌊(isqrt(⌊4·X·F²⌋) + 1)/2⌋, X = D²/V."""
    olcek = 10 ** basamak
    y = (4 * fark * fark / varyans * olcek * olcek).__floor__()
    return _abp_yaz(_abp_isaret(fark), (_abp_isqrt(y) + 1) // 2, basamak)


def _abp_sinir_yaz(fark, q, s, basamak):
    """x = D + s·√Q (Q ≥ 0, s = ±1) → half_up ile kesin yuvarlanmış metin."""
    d2 = fark * fark
    if d2 > q:
        sigma = _abp_isaret(fark)
    elif d2 < q:
        sigma = s
    elif fark != 0 and _abp_isaret(fark) == s:
        sigma = _abp_isaret(fark)
    else:
        return _abp_yaz(1, 0, basamak)  # x = 0
    olcek = 10 ** basamak
    e, t = sigma * fark, sigma * s
    aq = e * olcek + Fraction(1, 2)
    a, payda = aq.numerator, aq.denominator
    tt = q * olcek * olcek * payda * payda
    if t == 1:
        birim = (a + _abp_isqrt(tt.__floor__())) // payda
    else:
        k = tt.__ceil__()
        r = 0 if k == 0 else _abp_isqrt(k - 1) + 1
        birim = (a - r) // payda
    if birim < 0:
        raise ValueError("beklenmeyen negatif mutlak deger")
    return _abp_yaz(sigma, birim, basamak)


def perform(request):
    _abp_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [_abp_metin(request[alan]) for alan in ("group_column", "trials_column", "conversions_column")]
    if len(set(adlar)) != 3:
        raise ValueError("sutun adlari ayni")
    g_yer, n_yer, x_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)
    kontrol, deney = _abp_metin(request["control_group"]), _abp_metin(request["treatment_group"])
    if kontrol == deney:
        raise ValueError("gruplar ayni")
    anlamli, anlamsiz = _abp_metin(request["significant_label"]), _abp_metin(request["not_significant_label"])
    if anlamli == anlamsiz:
        raise ValueError("etiketler ayni")
    kritik = Fraction(ondalik(request["critical_value"]))
    if kritik <= 0:
        raise ValueError("kritik deger pozitif degil")
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")

    gruplar = {}  # grup adı → (n, x); bütün satırlar denetlenir
    for satir in satirlar:
        grup = _abp_metin(satir[g_yer])
        if grup in gruplar:
            raise ValueError("yinelenen grup")
        n, x = _abp_tam(satir[n_yer]), _abp_tam(satir[x_yer])
        if n == 0 or x > n:
            raise ValueError("deneme ya da donusum gecersiz")
        gruplar[grup] = (n, x)
    if kontrol not in gruplar or deney not in gruplar:
        raise ValueError("grup bulunamadi")

    (n1, x1), (n2, x2) = gruplar[kontrol], gruplar[deney]
    p1, p2 = Fraction(x1, n1), Fraction(x2, n2)
    fark = p2 - p1
    birlesik = Fraction(x1 + x2, n1 + n2)
    if birlesik == 0 or birlesik == 1:
        raise ValueError("varyans sifir")
    varyans = birlesik * (1 - birlesik) * (Fraction(1, n1) + Fraction(1, n2))
    w = p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2
    q = kritik * kritik * w
    karar = anlamli if fark * fark >= kritik * kritik * varyans else anlamsiz
    satir = [_abp_kesir_yaz(p1, basamak), _abp_kesir_yaz(p2, basamak), _abp_kesir_yaz(fark, basamak),
             _abp_z_yaz(fark, varyans, basamak), _abp_sinir_yaz(fark, q, -1, basamak),
             _abp_sinir_yaz(fark, q, 1, basamak), karar]
    return {"table": {"columns": list(_ABP_CIKIS), "rows": [satir]}}
