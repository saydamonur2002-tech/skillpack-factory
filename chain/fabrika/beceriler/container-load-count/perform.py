from fractions import Fraction as _CLC_Kesir

_CLC_ZORUNLU = ("table", "container_length_column", "container_width_column", "pallet_length_column",
                "pallet_width_column")
_CLC_SECIMLI = ("stack_column",)
_CLC_CIKISLAR = ("layout", "lengthwise_count", "crosswise_count", "floor_count", "pallet_count")
_CLC_TARAMA_SINIRI = 1000


def _clc_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(_CLC_ZORUNLU) <= set(request) <= set(_CLC_ZORUNLU + _CLC_SECIMLI):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _clc_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _clc_pozitif(deger):
    if deger <= 0:
        raise ValueError("pozitif degil")
    return deger


def _clc_yaz(sayi):
    """Negatif olmayan tam sayı → ondalıksız metin; 32 tam basamağı aşarsa ValueError."""
    if sayi < 0 or sayi >= 10 ** 32:
        raise ValueError("aralik disi")
    return str(sayi)


def perform(request):
    _clc_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    for ad in _CLC_CIKISLAR:  # yeni yazılacak sütunlar tabloda yoktur (satır olmasa da)
        yeni_sutun(sutunlar, ad)
    istif_var = "stack_column" in request
    adlar = [_clc_ad(request[alan]) for alan in _CLC_ZORUNLU[1:]]
    if istif_var:
        adlar.append(_clc_ad(request["stack_column"]))
    if len(set(adlar)) != len(adlar):
        raise ValueError("sutun adlari ayni")
    yerler = [sutun_yeri(sutunlar, ad) for ad in adlar]

    yeni = []
    for satir in satirlar:
        CL, CW, pL, pW = [_clc_pozitif(_CLC_Kesir(ondalik(satir[yer]))) for yer in yerler[:4]]
        if istif_var:
            S = _CLC_Kesir(ondalik(satir[yerler[4]]))
            if S.denominator != 1 or S < 1:
                raise ValueError("istif kati tam sayi >= 1 degil")
            S = int(S)
        else:
            S = 1
        K = int(CL // pL)
        if K > _CLC_TARAMA_SINIRI:
            raise ValueError("tarama siniri asildi")
        a = int(CW // pW)
        b = int(CW // pL)
        secilen_k, taban = 0, None
        for k in range(K + 1):
            aday = k * a + int((CL - k * pL) // pW) * b
            if taban is None or aday >= taban:  # eşitlikte en büyük k
                secilen_k, taban = k, aday
        boyuna = secilen_k * a
        enine = taban - boyuna
        if taban == 0:
            duzen = "none"
        elif enine == 0:
            duzen = "lengthwise"
        elif boyuna == 0:
            duzen = "crosswise"
        else:
            duzen = "mixed"
        yeni.append(satir + [duzen] + [_clc_yaz(n) for n in (boyuna, enine, taban, taban * S)])
    return {"table": {"columns": sutunlar + list(_CLC_CIKISLAR), "rows": yeni}}
