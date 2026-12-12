from fractions import Fraction as _FfeKesir

_FFE_SONUC_ADLARI = ("force_n", "force_kn")


def _ffe_istek_denetle(request, alanlar):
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


def _ffe_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _ffe_kaynak(deger):
    """{"column": ad} → ("column", ad); {"constant": metin} → ("constant", Fraction); başka biçim ValueError."""
    if not isinstance(deger, dict) or len(deger) != 1:
        raise ValueError("kaynak tam olarak bir alan icermeli")
    if "column" in deger:
        return "column", _ffe_ad(deger["column"])
    if "constant" in deger:
        return "constant", _FfeKesir(ondalik(deger["constant"]))
    raise ValueError("bilinmeyen kaynak alani")


def _ffe_pozitif(deger):
    if deger <= 0:
        raise ValueError("pozitif olmali")
    return deger


def _ffe_yaz(deger, basamak):
    """Kesin değer (> 0) → `basamak` kesir basamağına half_up; her zaman tam o kadar basamak, 32 tam basamak sınırı."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _FfeKesir(1, 2)).__floor__()
    if basamak:
        metin = f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    else:
        metin = str(birim)
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _ffe_istek_denetle(request, ("table", "area_column", "flow_stress", "shape_factor", "decimals"))
    sutunlar, satirlar = tablo_ac(request["table"])
    for sabit in _FFE_SONUC_ADLARI:
        yeni_sutun(sutunlar, sabit)

    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")

    alan_adi = _ffe_ad(request["area_column"])
    kaynaklar = {"flow": _ffe_kaynak(request["flow_stress"]), "shape": _ffe_kaynak(request["shape_factor"])}
    adlar = [alan_adi] + [deger for tur, deger in kaynaklar.values() if tur == "column"]
    if len(set(adlar)) != len(adlar):
        raise ValueError("ayni sutun birden cok kez")

    alan_yer = sutun_yeri(sutunlar, alan_adi)
    okuyucular = {}  # anahtar → (sütun yeri ya da None, denetlenmiş sabit)
    for anahtar, (tur, deger) in kaynaklar.items():
        if tur == "column":
            okuyucular[anahtar] = (sutun_yeri(sutunlar, deger), None)
        else:
            okuyucular[anahtar] = (None, _ffe_pozitif(deger))

    def oku(satir, anahtar):
        yer, sabit = okuyucular[anahtar]
        if yer is None:
            return sabit
        return _ffe_pozitif(_FfeKesir(ondalik(satir[yer])))

    yeni = []
    for satir in satirlar:
        alan = _ffe_pozitif(_FfeKesir(ondalik(satir[alan_yer])))
        kuvvet = oku(satir, "shape") * oku(satir, "flow") * alan
        yeni.append(satir + [_ffe_yaz(kuvvet, basamak), _ffe_yaz(kuvvet / 1000, basamak)])
    return {"table": {"columns": sutunlar + list(_FFE_SONUC_ADLARI), "rows": yeni}}
