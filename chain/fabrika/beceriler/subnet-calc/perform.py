import re as _re_ag

_AG_SEKIZLI = r"(0|[1-9][0-9]{0,2})"
_AG_CIDR_DESENI = _re_ag.compile(r"\.".join([_AG_SEKIZLI] * 4) + r"/(0|[1-9][0-9]?)")
_AG_CIKIS = ("network", "broadcast", "netmask", "first_host", "last_host", "host_count")


def _ag_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != {"table", "cidr_column"}:
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _ag_cidr(metin):
    """a.b.c.d/n → (32 bitlik adres, önek); dilbilgisi tam eşleşmeyle, değer aralıkları sonra denetlenir."""
    eslesme = _AG_CIDR_DESENI.fullmatch(metin) if isinstance(metin, str) else None
    if eslesme is None:
        raise ValueError("cidr degil")
    sekizliler = [int(g) for g in eslesme.groups()[:4]]
    onek = int(eslesme.group(5))
    if any(s > 255 for s in sekizliler) or onek > 32:
        raise ValueError("cidr araligi disi")
    adres = 0
    for s in sekizliler:
        adres = adres * 256 + s
    return adres, onek


def _ag_yaz(x):
    return ".".join(str((x >> kayma) % 256) for kayma in (24, 16, 8, 0))


def _ag_hesap(adres, onek):
    blok = 2 ** (32 - onek)
    maske = 2 ** 32 - blok
    ag = adres & maske
    son = ag + blok - 1
    if onek <= 30:
        yayin, ilk, sonuncu, konak = _ag_yaz(son), ag + 1, son - 1, blok - 2
    elif onek == 31:
        yayin, ilk, sonuncu, konak = "", ag, son, 2
    else:
        yayin, ilk, sonuncu, konak = "", ag, ag, 1
    return [_ag_yaz(ag), yayin, _ag_yaz(maske), _ag_yaz(ilk), _ag_yaz(sonuncu), str(konak)]


def perform(request):
    _ag_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    ad = request["cidr_column"]
    if not isinstance(ad, str) or not ad or ad.isspace():
        raise ValueError("cidr_column")
    yer = sutun_yeri(sutunlar, ad)
    for cikis in _AG_CIKIS:
        yeni_sutun(sutunlar, cikis)
    yeni = [satir + _ag_hesap(*_ag_cidr(satir[yer])) for satir in satirlar]
    return {"table": {"columns": sutunlar + list(_AG_CIKIS), "rows": yeni}}
