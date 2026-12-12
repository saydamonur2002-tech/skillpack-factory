from fractions import Fraction

_NQ_SABIT_ADLAR = ("count", "mean", "tne", "t1_count", "t2_count", "result")


def _istek_denetle(request, alanlar):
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


def _ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _tne(qn):
    """76/211/EEC Ek I TNE (gram), kesin Fraction; yüzdeli değer bir üst 0.1 g'a yukarı yuvarlanır."""
    if qn <= 50:
        oran = Fraction(9, 100)
    elif qn <= 100:
        return Fraction(9, 2)
    elif qn <= 200:
        oran = Fraction(45, 1000)
    elif qn <= 300:
        return Fraction(9)
    elif qn <= 500:
        oran = Fraction(3, 100)
    elif qn <= 1000:
        return Fraction(15)
    else:
        oran = Fraction(15, 1000)
    return Fraction(-((-qn * oran * 10).__floor__()), 10)  # tavan(·×10)/10


def _yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + Fraction(1, 2)).__floor__()
    metin = f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _istek_denetle(request, ("table", "group_column", "weight_column", "nominal"))
    qn = Fraction(ondalik(request["nominal"]))
    if not 5 <= qn <= 10000:
        raise ValueError("nominal aralik disi")
    sutunlar, satirlar = tablo_ac(request["table"])
    for sabit in _NQ_SABIT_ADLAR:  # yeni yazılacak sütunlar tabloda yoktur (satır olmasa da)
        yeni_sutun(sutunlar, sabit)
    grup_adi = _ad(request["group_column"])
    if grup_adi in _NQ_SABIT_ADLAR:
        raise ValueError("grup sutunu sabit adla ayni")
    g_yer = sutun_yeri(sutunlar, grup_adi)
    a_yer = sutun_yeri(sutunlar, _ad(request["weight_column"]))
    tne = _tne(qn)
    sinir1, sinir2 = qn - tne, qn - 2 * tne

    gruplar = {}  # grup → [sayı, toplam, t1, t2]
    for satir in satirlar:
        agirlik = Fraction(ondalik(satir[a_yer]))
        if agirlik < 0:
            raise ValueError("negatif agirlik")
        grup = gruplar.setdefault(satir[g_yer], [0, Fraction(0), 0, 0])
        grup[0] += 1
        grup[1] += agirlik
        grup[2] += agirlik < sinir1
        grup[3] += agirlik < sinir2

    yeni = []
    for ad, (sayi, toplam, t1, t2) in gruplar.items():
        ortalama = toplam / sayi
        gecer = ortalama >= qn and t2 == 0 and t1 <= (sayi * Fraction(25, 1000)).__floor__()
        yeni.append([ad, str(sayi), _yaz(ortalama, 2), _yaz(tne, 1), str(t1), str(t2), "pass" if gecer else "fail"])
    return {"table": {"columns": [grup_adi] + list(_NQ_SABIT_ADLAR), "rows": yeni}}
