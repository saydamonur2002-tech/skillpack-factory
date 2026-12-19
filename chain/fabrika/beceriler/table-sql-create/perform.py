import re as _tsq_re

_TSQ_ALANLAR = {"table", "table_name"}
_TSQ_AD_EN_AZ = 1
_TSQ_AD_EN_COK = 128
_TSQ_SATIR_EN_COK = 1000
_TSQ_TAMSAYI = _tsq_re.compile(r"-?[0-9]{1,18}")
_TSQ_GERCEL = _tsq_re.compile(r"-?[0-9]{1,18}(\.[0-9]{1,18})?")


def _tsq_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != _TSQ_ALANLAR:
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")
    if len(tablo["rows"]) > _TSQ_SATIR_EN_COK:
        raise ValueError("satir sayisi")
    ad = request["table_name"]
    if not isinstance(ad, str) or not _TSQ_AD_EN_AZ <= len(ad) <= _TSQ_AD_EN_COK or "\x00" in ad:
        raise ValueError("table_name")


def _tsq_tur(satirlar, j):
    dolu = [satir[j] for satir in satirlar if satir[j] != ""]
    if not dolu:
        return "TEXT"
    if all(_TSQ_TAMSAYI.fullmatch(h) for h in dolu):
        return "INTEGER"
    if all(_TSQ_GERCEL.fullmatch(h) for h in dolu):
        return "REAL"
    return "TEXT"


def _tsq_ad(ad):
    return '"' + ad.replace('"', '""') + '"'


def _tsq_deger(hucre, tur):
    if hucre == "":
        return "NULL"
    if tur == "TEXT":
        return "'" + hucre.replace("'", "''") + "'"
    return hucre


def perform(request):
    _tsq_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    turler = [_tsq_tur(satirlar, j) for j in range(len(sutunlar))]
    tablo_adi = _tsq_ad(request["table_name"])
    adlar = [_tsq_ad(ad) for ad in sutunlar]
    parca = ["CREATE TABLE " + tablo_adi + " (" +
             ", ".join(a + " " + t for a, t in zip(adlar, turler)) + ");\n"]
    bas = "INSERT INTO " + tablo_adi + " (" + ", ".join(adlar) + ") VALUES ("
    for satir in satirlar:
        parca.append(bas + ", ".join(_tsq_deger(h, t) for h, t in zip(satir, turler)) + ");\n")
    return {"sql": "".join(parca)}
