from fractions import Fraction as _RgKesir
from math import isqrt as _rg_isqrt

_RG_ALANLAR = ("table", "score_column", "t_column", "grade_column", "decimals", "grade_bands", "fallback_label")


def _rg_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_RG_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _rg_ad(deger):
    """İstekteki ad ya da etiket: metin, boş değil, yalnız boşluk değil; birebir kullanılır."""
    if not isinstance(deger, str) or not deger or deger.isspace():
        raise ValueError("ad ya da etiket")
    return deger


def _rg_yarim_yukari(q):
    """√q'nün tam yarıda yukarı yuvarlanmışı (q ≥ 0, kesin kesir): (2N − 1)² ≤ 4q olan en büyük N, yoksa 0."""
    return (_rg_isqrt((4 * q).__floor__()) + 1) // 2


def _rg_yarim_asagi(q):
    """√q'nün tam yarıda aşağı yuvarlanmışı (q ≥ 0, kesin kesir): (2M + 1)² ≥ 4q olan en küçük M ≥ 0."""
    c = (4 * q).__ceil__()
    r = 0 if c == 0 else _rg_isqrt(c - 1) + 1
    tek = r if r % 2 else r + 1
    return (tek - 1) // 2


def _rg_yaz(birim, basamak):
    """birim × 10^−basamak → tam `basamak` kesir basamağı; negatif sıfır yazılmaz."""
    isaret = "-" if birim < 0 else ""
    mutlak = -birim if birim < 0 else birim
    if basamak == 0:
        return f"{isaret}{mutlak}"
    olcek = 10 ** basamak
    return f"{isaret}{mutlak // olcek}.{mutlak % olcek:0{basamak}d}"


def _rg_bantta_mi(u, d, varyans):
    """t ≤ kesin T ⇔ u ≤ 10d / s (u = t − 50, d = x − m, s = √varyans); kesin kesir karşılaştırması."""
    if d >= 0:
        return True if u <= 0 else u * u * varyans <= 100 * d * d
    return False if u >= 0 else u * u * varyans >= 100 * d * d


def perform(request):
    _rg_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    puan_adi = _rg_ad(request["score_column"])
    t_adi = _rg_ad(request["t_column"])
    harf_adi = _rg_ad(request["grade_column"])
    puan_yer = sutun_yeri(sutunlar, puan_adi)
    yeni_sutun(sutunlar, t_adi)
    yeni_sutun(sutunlar, harf_adi)
    if t_adi == harf_adi:
        raise ValueError("t ve harf sutunu ayni")

    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")

    bantlar = request["grade_bands"]
    if not isinstance(bantlar, list) or not 1 <= len(bantlar) <= 12:
        raise ValueError("bant dizisi")
    etiketler, sinirlar = [], []
    for bant in bantlar:
        if not isinstance(bant, dict) or set(bant) != {"label", "min_t"}:
            raise ValueError("bant alanlari")
        etiket = _rg_ad(bant["label"])
        if etiket in etiketler:
            raise ValueError("yinelenen etiket")
        sinir = _RgKesir(ondalik(bant["min_t"]))
        if sinirlar and not sinir < sinirlar[-1]:
            raise ValueError("min_t kesin azalan degil")
        etiketler.append(etiket)
        sinirlar.append(sinir)
    yedek = _rg_ad(request["fallback_label"])
    if yedek in etiketler:
        raise ValueError("yedek etiket bir bantla ayni")

    puanlar = [_RgKesir(ondalik(satir[puan_yer])) for satir in satirlar]
    yeni_sutunlar = sutunlar + [t_adi, harf_adi]
    n = len(puanlar)
    if n == 0:
        return {"table": {"columns": yeni_sutunlar, "rows": []}}
    ortalama = sum(puanlar, _RgKesir(0)) / n
    varyans = sum(((x - ortalama) ** 2 for x in puanlar), _RgKesir(0)) / n
    if varyans == 0:
        raise ValueError("varyans sifir")

    merkez = 50 * 10 ** basamak
    olcek = _RgKesir(10 ** (2 * basamak + 2)) / varyans
    farklar = [sinir - 50 for sinir in sinirlar]
    yeni = []
    for satir, x in zip(satirlar, puanlar):
        d = x - ortalama
        q = olcek * d * d  # |T × 10^k − C| = √q
        if d >= 0:
            birim = merkez + _rg_yarim_yukari(q)
        elif q <= merkez * merkez:
            birim = merkez - _rg_yarim_asagi(q)
        else:
            birim = merkez - _rg_yarim_yukari(q)
        harf = yedek
        for etiket, u in zip(etiketler, farklar):
            if _rg_bantta_mi(u, d, varyans):
                harf = etiket
                break
        yeni.append(satir + [_rg_yaz(birim, basamak), harf])
    return {"table": {"columns": yeni_sutunlar, "rows": yeni}}
