from decimal import Decimal as _RC_Decimal

_RC_ALANLAR = ("table", "bands_column", "ohms_column", "tolerance_column", "tempco_column")
_RC_RAKAM = {"black": 0, "brown": 1, "red": 2, "orange": 3, "yellow": 4, "green": 5, "blue": 6, "violet": 7,
             "grey": 8, "gray": 8, "white": 9}
_RC_CARPAN = dict({renk: _RC_Decimal(10) ** rakam for renk, rakam in _RC_RAKAM.items()},
                  gold=_RC_Decimal("0.1"), silver=_RC_Decimal("0.01"))
_RC_TOLERANS = {"brown": "1", "red": "2", "orange": "0.05", "yellow": "0.02", "green": "0.5", "blue": "0.25",
                "violet": "0.1", "grey": "0.01", "gray": "0.01", "gold": "5", "silver": "10", "none": "20"}
_RC_SICAKLIK = {"black": "250", "brown": "100", "red": "50", "orange": "15", "yellow": "25", "green": "20",
                "blue": "10", "violet": "5", "grey": "1", "gray": "1"}


def _rc_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_RC_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _rc_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _rc_kisa(deger):
    """Kesin Decimal → en kısa ondalık metin (sondaki kesir sıfırları ve boş nokta atılır)."""
    return ondalik_yaz(deger.normalize(context=BAGLAM))


def _rc_coz(hucre):
    """Bant metni → (ohm, tolerans, sıcaklık katsayısı); kurala uymayan kod ValueError."""
    if not isinstance(hucre, str):
        raise ValueError("bant metni degil")
    bantlar = hucre.split("-")
    if len(bantlar) not in (4, 5, 6):
        raise ValueError("bant sayisi")
    hane = 2 if len(bantlar) == 4 else 3
    rakamlar = bantlar[:hane]
    carpan, tolerans = bantlar[hane], bantlar[hane + 1]
    if any(renk not in _RC_RAKAM for renk in rakamlar) or rakamlar[0] == "black":
        raise ValueError("rakam bandi")
    if carpan not in _RC_CARPAN:
        raise ValueError("carpan bandi")
    if tolerans not in _RC_TOLERANS:
        raise ValueError("tolerans bandi")
    sicaklik = ""
    if len(bantlar) == 6:
        if bantlar[5] not in _RC_SICAKLIK:
            raise ValueError("sicaklik katsayisi bandi")
        sicaklik = _RC_SICAKLIK[bantlar[5]]
    anlamli = 0
    for renk in rakamlar:
        anlamli = anlamli * 10 + _RC_RAKAM[renk]
    ohm = BAGLAM.multiply(_RC_Decimal(anlamli), _RC_CARPAN[carpan])
    return _rc_kisa(ohm), _RC_TOLERANS[tolerans], sicaklik


def perform(request):
    _rc_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    b_yer = sutun_yeri(sutunlar, _rc_ad(request["bands_column"]))
    cikis = [_rc_ad(request[alan]) for alan in ("ohms_column", "tolerance_column", "tempco_column")]
    if len(set(cikis)) != len(cikis):
        raise ValueError("cikti adlari ayni")
    for ad in cikis:
        yeni_sutun(sutunlar, ad)
    yeni = [satir + list(_rc_coz(satir[b_yer])) for satir in satirlar]
    return {"table": {"columns": sutunlar + cikis, "rows": yeni}}
