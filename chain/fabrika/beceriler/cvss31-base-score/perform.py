from fractions import Fraction as _CvKesir

_CV_ONEK = "CVSS:3.1/"
_CV_DEGERLER = {
    "AV": ("N", "A", "L", "P"),
    "AC": ("L", "H"),
    "PR": ("N", "L", "H"),
    "UI": ("N", "R"),
    "S": ("U", "C"),
    "C": ("H", "L", "N"),
    "I": ("H", "L", "N"),
    "A": ("H", "L", "N"),
}
_CV_AV = {"N": 85, "A": 62, "L": 55, "P": 20}
_CV_AC = {"L": 77, "H": 44}
_CV_PR = {"U": {"N": 85, "L": 62, "H": 27}, "C": {"N": 85, "L": 68, "H": 50}}
_CV_UI = {"N": 85, "R": 62}
_CV_CIA = {"H": 56, "L": 22, "N": 0}
_CV_ALANLAR = ("table", "vector_column", "score_column", "severity_column")


def _cv_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_CV_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _cv_ad(deger):
    """Boş olmayan, en az bir boşluk dışı karakter içeren dizgi; kırpılmaz."""
    if not isinstance(deger, str) or not deger or deger.isspace():
        raise ValueError("sutun adi")
    return deger


def _cv_coz(metin):
    """Vektör hücresi → {ad: değer}; dilbilgisine uymayan her hücre ValueError."""
    if not isinstance(metin, str) or not metin.startswith(_CV_ONEK):
        raise ValueError("vektor oneki")
    metrikler = {}
    parcalar = metin[len(_CV_ONEK):].split("/")
    if len(parcalar) != len(_CV_DEGERLER):
        raise ValueError("vektor parca sayisi")
    for parca in parcalar:
        ad_deger = parca.split(":")
        if len(ad_deger) != 2:
            raise ValueError("vektor parcasi")
        ad, deger = ad_deger
        if ad not in _CV_DEGERLER or deger not in _CV_DEGERLER[ad]:
            raise ValueError("vektor metrigi")
        if ad in metrikler:
            raise ValueError("yinelenen metrik")
        metrikler[ad] = deger
    if len(metrikler) != len(_CV_DEGERLER):
        raise ValueError("eksik metrik")
    return metrikler


def _cv_onda(m):
    """Taban skor, onda bir birimiyle tamsayı (0..100); kesin kesir, Roundup Ek A yöntemi."""
    yuzde = _CvKesir(1, 100)
    c, i, a = (_CV_CIA[m[k]] * yuzde for k in ("C", "I", "A"))
    iss = 1 - (1 - c) * (1 - i) * (1 - a)
    kapsam = m["S"]
    if kapsam == "U":
        etki = _CvKesir(642, 100) * iss
    else:
        etki = _CvKesir(752, 100) * (iss - _CvKesir(29, 1000)) - _CvKesir(325, 100) * (iss - _CvKesir(2, 100)) ** 15
    if etki <= 0:
        return 0
    istismar = (_CvKesir(822, 100) * (_CV_AV[m["AV"]] * yuzde) * (_CV_AC[m["AC"]] * yuzde)
                * (_CV_PR[kapsam][m["PR"]] * yuzde) * (_CV_UI[m["UI"]] * yuzde))
    toplam = etki + istismar
    if kapsam == "C":
        toplam = _CvKesir(108, 100) * toplam
    return _cv_roundup(min(toplam, _CvKesir(10)))


def _cv_roundup(x):
    """Ek A tamsayı yöntemi, kesin kesir: x ≥ 0 → onda bir birimiyle tamsayı."""
    y = x * 100000
    n = y.__floor__()
    if y - n >= _CvKesir(1, 2):  # tam yarıda yukarı (half_up)
        n += 1
    if n % 10000 == 0:
        return n // 10000
    return n // 10000 + 1


def _cv_duzey(onda):
    if onda == 0:
        return "None"
    if onda <= 39:
        return "Low"
    if onda <= 69:
        return "Medium"
    if onda <= 89:
        return "High"
    return "Critical"


def perform(request):
    _cv_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    v_yer = sutun_yeri(sutunlar, _cv_ad(request["vector_column"]))
    skor_adi, duzey_adi = _cv_ad(request["score_column"]), _cv_ad(request["severity_column"])
    yeni_sutun(sutunlar, skor_adi)
    yeni_sutun(sutunlar, duzey_adi)
    if skor_adi == duzey_adi:
        raise ValueError("skor ve duzey sutunu ayni")
    yeni = []
    for satir in satirlar:
        onda = _cv_onda(_cv_coz(satir[v_yer]))
        if not 0 <= onda <= 100:
            raise ValueError("skor aralik disi")
        skor = f"{onda // 10}.{onda % 10}"
        if not ONDALIK_DESENI.fullmatch(skor):
            raise ValueError("aralik disi")
        yeni.append(satir + [skor, _cv_duzey(onda)])
    return {"table": {"columns": sutunlar + [skor_adi, duzey_adi], "rows": yeni}}
