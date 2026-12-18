from fractions import Fraction as _CsKesir

_CS_SUTUNLAR = ["chi_square", "df", "min_expected", "decision"]
_CS_ZORUNLU = ("table", "row_column", "column_column", "critical_value", "decimals", "significant_label",
               "not_significant_label")
_CS_SECIMLI = ("weight_column",)


def _cs_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not all(isinstance(k, str) for k in request):
        raise ValueError("istek alanlari")
    if not set(_CS_ZORUNLU) <= set(request) <= set(_CS_ZORUNLU) | set(_CS_SECIMLI):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _cs_metin(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("bos ya da metin degil")
    return deger


def _cs_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _CsKesir(1, 2)).__floor__()
    metin = str(birim) if basamak == 0 else f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _cs_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    satir_adi = _cs_metin(request["row_column"])
    sutun_adi = _cs_metin(request["column_column"])
    agirlik_adi = _cs_metin(request["weight_column"]) if "weight_column" in request else None
    adlar = [satir_adi, sutun_adi] + ([agirlik_adi] if agirlik_adi is not None else [])
    if len(set(adlar)) != len(adlar):
        raise ValueError("ayni sutun adi")
    r_yer = sutun_yeri(sutunlar, satir_adi)
    c_yer = sutun_yeri(sutunlar, sutun_adi)
    a_yer = sutun_yeri(sutunlar, agirlik_adi) if agirlik_adi is not None else None

    kritik = _CsKesir(ondalik(request["critical_value"]))
    if kritik <= 0:
        raise ValueError("kritik deger pozitif degil")
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    anlamli = _cs_metin(request["significant_label"])
    anlamsiz = _cs_metin(request["not_significant_label"])
    if anlamli == anlamsiz:
        raise ValueError("etiketler ayni")

    gozlenen, satir_top, sutun_top = {}, {}, {}
    for satir in satirlar:
        i, j = satir[r_yer], satir[c_yer]
        if i == "" or j == "":
            raise ValueError("bos kategori")
        if a_yer is None:
            agirlik = 1
        else:
            agirlik = _CsKesir(ondalik(satir[a_yer]))
            if agirlik < 0 or agirlik.denominator != 1:
                raise ValueError("agirlik negatif ya da tam degil")
            agirlik = agirlik.numerator
        gozlenen[(i, j)] = gozlenen.get((i, j), 0) + agirlik
        satir_top[i] = satir_top.get(i, 0) + agirlik
        sutun_top[j] = sutun_top.get(j, 0) + agirlik
    if len(satir_top) < 2 or len(sutun_top) < 2:
        raise ValueError("en az iki kategori gerekli")
    if any(t == 0 for t in satir_top.values()) or any(t == 0 for t in sutun_top.values()):
        raise ValueError("toplami sifir kategori")

    genel = sum(satir_top.values())
    ki_kare, en_kucuk = _CsKesir(0), None
    for i, r_i in satir_top.items():
        for j, c_j in sutun_top.items():
            beklenen = _CsKesir(r_i * c_j, genel)
            fark = gozlenen.get((i, j), 0) - beklenen
            ki_kare += fark * fark / beklenen
            if en_kucuk is None or beklenen < en_kucuk:
                en_kucuk = beklenen
    sd = (len(satir_top) - 1) * (len(sutun_top) - 1)
    karar = anlamli if ki_kare >= kritik else anlamsiz
    return {"table": {"columns": list(_CS_SUTUNLAR),
                      "rows": [[_cs_yaz(ki_kare, basamak), str(sd), _cs_yaz(en_kucuk, basamak), karar]]}}
