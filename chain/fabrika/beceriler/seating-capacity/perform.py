from fractions import Fraction as _SC_Kesir

_SC_ZORUNLU = ("table", "area_column", "layout_column", "norms", "net_area_column", "norm_column",
               "capacity_column")
_SC_SECIMLI = ("unusable_column",)


def _sc_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(_SC_ZORUNLU) <= set(request) <= set(_SC_ZORUNLU) | set(_SC_SECIMLI):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _sc_metin(deger):
    """Boş olmayan, yalnız boşluktan oluşmayan metin (sütun adı ya da norm anahtarı)."""
    if not isinstance(deger, str) or not deger or deger.isspace():
        raise ValueError("ad gecersiz")
    return deger


def _sc_kisa(deger):
    """Decimal → en kısa ondalık metin (sondaki kesir sıfırları ve boş nokta atılır; -0 yazılmaz)."""
    return ondalik_yaz(deger.normalize(context=BAGLAM))


def perform(request):
    _sc_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])

    alan_adi = _sc_metin(request["area_column"])
    duzen_adi = _sc_metin(request["layout_column"])
    girdi_adlari = [alan_adi, duzen_adi]
    if "unusable_column" in request:
        girdi_adlari.append(_sc_metin(request["unusable_column"]))
    if len(set(girdi_adlari)) != len(girdi_adlari):
        raise ValueError("girdi sutunlari ayni")
    yerler = [sutun_yeri(sutunlar, ad) for ad in girdi_adlari]
    a_yer, d_yer = yerler[0], yerler[1]
    k_yer = yerler[2] if len(yerler) == 3 else None

    cikti_adlari = [_sc_metin(request[alan]) for alan in ("net_area_column", "norm_column", "capacity_column")]
    if len(set(cikti_adlari)) != 3:
        raise ValueError("cikti adlari ayni")
    for ad in cikti_adlari:
        yeni_sutun(sutunlar, ad)

    normlar = request["norms"]
    if not isinstance(normlar, dict) or not normlar:
        raise ValueError("norms bos ya da nesne degil")
    norm_tablosu = {}  # düzen tipi → (Fraction, yazım)
    for anahtar, deger in normlar.items():
        _sc_metin(anahtar)
        norm = ondalik(deger)
        if norm <= 0:
            raise ValueError("norm pozitif degil")
        norm_tablosu[anahtar] = (_SC_Kesir(norm), _sc_kisa(norm))

    yeni = []
    for satir in satirlar:
        alan = ondalik(satir[a_yer])
        if alan <= 0:
            raise ValueError("alan pozitif degil")
        if k_yer is None or satir[k_yer] == "":
            kullanilamaz = None
        else:
            kullanilamaz = ondalik(satir[k_yer])
            if kullanilamaz < 0:
                raise ValueError("kullanilamaz alan negatif")
        net = alan if kullanilamaz is None else BAGLAM.subtract(alan, kullanilamaz)
        if net <= 0:
            raise ValueError("net alan pozitif degil")
        duzen = satir[d_yer]
        if duzen not in norm_tablosu:
            raise ValueError("bilinmeyen duzen tipi")
        norm_kesir, norm_metin = norm_tablosu[duzen]
        kapasite = (_SC_Kesir(net) / norm_kesir).__floor__()
        kapasite_metin = str(kapasite)
        if len(kapasite_metin) > 32:
            raise ValueError("kapasite aralik disi")
        yeni.append(satir + [_sc_kisa(net), norm_metin, kapasite_metin])
    return {"table": {"columns": sutunlar + cikti_adlari, "rows": yeni}}
