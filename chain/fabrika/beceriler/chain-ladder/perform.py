import re as _re_cl
from fractions import Fraction as _Kesir_cl

_CL_GELISIM_DESENI = _re_cl.compile(r"[1-9][0-9]?")
_CL_ALANLAR = ("table", "origin_column", "dev_column", "value_column", "tail_factor", "latest_dev_column",
               "latest_column", "cdf_column", "ultimate_column", "reserve_column", "decimals", "factor_decimals")
_CL_SINIR = 10 ** 32


def _cl_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_CL_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _cl_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _cl_tam(deger, alt, ust):
    if isinstance(deger, bool) or not isinstance(deger, int) or not alt <= deger <= ust:
        raise ValueError("gecersiz basamak")
    return deger


def _cl_kesir(metin):
    """Ondalık metin → kesin kesir (ortak desen, ondalik() ile)."""
    return _Kesir_cl(ondalik(metin))


def _cl_yaz(deger, basamak):
    """Kesin kesri tek adımda half_up (sıfırdan uzağa) yuvarlar ve tam `basamak` kesir basamağıyla yazar."""
    olcek = 10 ** basamak
    mutlak = abs(deger) * olcek
    tam = (mutlak.numerator * 2 + mutlak.denominator) // (mutlak.denominator * 2)  # floor(|x| + 1/2)
    if tam // olcek >= _CL_SINIR:
        raise ValueError("sonuc 32 basamagi asiyor")
    isaret = "-" if deger < 0 and tam != 0 else ""
    if basamak == 0:
        return isaret + str(tam)
    return isaret + str(tam // olcek) + "." + str(tam % olcek).zfill(basamak)


def perform(request):
    _cl_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    koken_adi = _cl_ad(request["origin_column"])
    gelisim_adi = _cl_ad(request["dev_column"])
    tutar_adi = _cl_ad(request["value_column"])
    cikis_adlari = [koken_adi] + [_cl_ad(request[alan]) for alan in (
        "latest_dev_column", "latest_column", "cdf_column", "ultimate_column", "reserve_column")]
    if len({koken_adi, gelisim_adi, tutar_adi}) != 3:
        raise ValueError("girdi sutunlari ayni")
    if len(set(cikis_adlari)) != 6:
        raise ValueError("cikis sutunlari ayni")
    if not isinstance(request["tail_factor"], str):
        raise ValueError("kuyruk metin degil")
    kuyruk = _cl_kesir(request["tail_factor"])
    if kuyruk < 1:
        raise ValueError("kuyruk 1'den kucuk")
    basamak = _cl_tam(request["decimals"], 0, 8)
    f_basamak = _cl_tam(request["factor_decimals"], 1, 10)
    k_yer = sutun_yeri(sutunlar, koken_adi)
    g_yer = sutun_yeri(sutunlar, gelisim_adi)
    t_yer = sutun_yeri(sutunlar, tutar_adi)

    sira, ucgen = [], {}  # köken ilk görünme sırası; köken → {gelişim: kümülatif tutar}
    for satir in satirlar:
        koken, gelisim_metni, tutar_metni = satir[k_yer], satir[g_yer], satir[t_yer]
        if koken == "":
            raise ValueError("bos koken")
        if not _CL_GELISIM_DESENI.fullmatch(gelisim_metni) or int(gelisim_metni) > 50:
            raise ValueError("gecersiz gelisim")
        tutar = _cl_kesir(tutar_metni)
        if tutar < 0:
            raise ValueError("negatif tutar")
        if koken not in ucgen:
            ucgen[koken] = {}
            sira.append(koken)
        gelisim = int(gelisim_metni)
        if gelisim in ucgen[koken]:
            raise ValueError("yinelenen anahtar")
        ucgen[koken][gelisim] = tutar

    son = {}
    for koken in sira:
        m = len(ucgen[koken])
        if max(ucgen[koken]) != m:  # anahtarlar benzersiz ve ≥ 1: {1..m} ancak en büyüğü m ise
            raise ValueError("bosluklu gelisim dizisi")
        son[koken] = m
    n = max(son.values()) if son else 1

    faktor = {}
    for k in range(1, n):
        ulasan = [koken for koken in sira if son[koken] >= k + 1]
        pay = sum((ucgen[koken][k + 1] for koken in ulasan), _Kesir_cl(0))
        payda = sum((ucgen[koken][k] for koken in ulasan), _Kesir_cl(0))
        if payda == 0:
            raise ValueError("payda sifir")
        faktor[k] = pay / payda

    yeni = []
    for koken in sira:
        m = son[koken]
        cdf = kuyruk
        for k in range(m, n):
            cdf *= faktor[k]
        son_tutar = ucgen[koken][m]
        nihai = son_tutar * cdf
        yeni.append([koken, str(m), _cl_yaz(son_tutar, basamak), _cl_yaz(cdf, f_basamak),
                     _cl_yaz(nihai, basamak), _cl_yaz(nihai - son_tutar, basamak)])
    return {"table": {"columns": cikis_adlari, "rows": yeni}}
