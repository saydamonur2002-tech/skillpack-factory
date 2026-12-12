import re as _re_ddd
from datetime import date as _date_ddd

_DDD_TARIH_DESENI = _re_ddd.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")


def _ddd_istek_denetle(request, alanlar):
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


def _ddd_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _ddd_gun(metin):
    """YYYY-MM-DD → gün sırası (proleptik Gregoryen, 0001-01-01–9999-12-31); desen önce denetlenir."""
    if not isinstance(metin, str) or not _DDD_TARIH_DESENI.fullmatch(metin):
        raise ValueError("tarih degil")
    return _date_ddd(int(metin[0:4]), int(metin[5:7]), int(metin[8:10])).toordinal()  # yıl 0 / olmayan gün → ValueError


def _ddd_kaynak(sutunlar, kaynak):
    """(sütun yeri, None) ya da (None, sabit gün sırası); sabit satır olmasa da doğrulanır."""
    if not isinstance(kaynak, dict):
        raise ValueError("kaynak nesne degil")
    if set(kaynak) == {"column"}:
        return sutun_yeri(sutunlar, _ddd_ad(kaynak["column"])), None
    if set(kaynak) == {"constant"}:
        return None, _ddd_gun(kaynak["constant"])
    raise ValueError("kaynak tam olarak bir alan icermeli")


def perform(request):
    _ddd_istek_denetle(request, ("table", "start", "end", "output_column"))
    sutunlar, satirlar = tablo_ac(request["table"])
    bas_yer, bas_sabit = _ddd_kaynak(sutunlar, request["start"])
    bit_yer, bit_sabit = _ddd_kaynak(sutunlar, request["end"])
    cikti_adi = _ddd_ad(request["output_column"])
    yeni_sutun(sutunlar, cikti_adi)
    yeni = []
    for satir in satirlar:
        bas = _ddd_gun(satir[bas_yer]) if bas_yer is not None else bas_sabit
        bit = _ddd_gun(satir[bit_yer]) if bit_yer is not None else bit_sabit
        yeni.append(satir + [str(bit - bas)])  # tam sayı; 0 her zaman "0"
    return {"table": {"columns": sutunlar + [cikti_adi], "rows": yeni}}
