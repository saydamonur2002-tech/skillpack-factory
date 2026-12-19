from fractions import Fraction

_KAS_ZORUNLU = ("table", "current_column", "ampacity_table", "size_output_column", "ampacity_output_column",
                "decimals")
_KAS_SECIMLI = ("factor_columns",)


def _kas_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(_KAS_ZORUNLU) <= set(request) <= set(_KAS_ZORUNLU + _KAS_SECIMLI):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _kas_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _kas_pozitif(metin):
    """Ondalık metin, kesin değer > 0 (`0`, `-0`, eksi geçersiz)."""
    deger = ondalik(metin)
    if deger <= 0:
        raise ValueError("pozitif degil")
    return deger


def _kas_tasima_tablosu(liste):
    """[(kesit Decimal, It Fraction), ...]; kesit ve It dizideki sırayla kesin artan olmalı."""
    if not isinstance(liste, list) or not liste:
        raise ValueError("tasima tablosu")
    sonuc = []
    for oge in liste:
        if not isinstance(oge, dict) or set(oge) != {"size", "ampacity"}:
            raise ValueError("tasima tablosu ogesi")
        kesit, akim = _kas_pozitif(oge["size"]), _kas_pozitif(oge["ampacity"])
        if sonuc and (kesit <= sonuc[-1][0] or akim <= sonuc[-1][1]):
            raise ValueError("tasima tablosu kesin artan degil")
        sonuc.append((kesit, Fraction(akim)))
    return sonuc


def _kas_kesit_yaz(kesit):
    """Yuvarlamasız en kısa biçim: sondaki kesir sıfırları ve boş kalan nokta atılır."""
    return format(kesit.normalize(context=BAGLAM), "f")


def _kas_iz_yaz(deger, basamak):
    """Kesin değer (> 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + Fraction(1, 2)).__floor__()
    metin = str(birim // olcek) if basamak == 0 else f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _kas_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    akim_adi = _kas_ad(request["current_column"])
    i_yer = sutun_yeri(sutunlar, akim_adi)
    if "factor_columns" in request:
        katsayi_adlari = request["factor_columns"]
        if not isinstance(katsayi_adlari, list) or not katsayi_adlari:
            raise ValueError("katsayi sutunlari")
        katsayi_adlari = [_kas_ad(ad) for ad in katsayi_adlari]
        if len(set(katsayi_adlari)) != len(katsayi_adlari) or akim_adi in katsayi_adlari:
            raise ValueError("katsayi sutunlari farkli degil")
    else:
        katsayi_adlari = []
    k_yerler = [sutun_yeri(sutunlar, ad) for ad in katsayi_adlari]
    kesit_adi = _kas_ad(request["size_output_column"])
    iz_adi = _kas_ad(request["ampacity_output_column"])
    yeni_sutun(sutunlar, kesit_adi)
    yeni_sutun(sutunlar, iz_adi)
    if kesit_adi == iz_adi:
        raise ValueError("cikti adlari ayni")
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")
    tasima = _kas_tasima_tablosu(request["ampacity_table"])

    yeni = []
    for satir in satirlar:
        ib = ondalik(satir[i_yer])
        if ib < 0:
            raise ValueError("eksi akim")
        ib = Fraction(ib)
        k = Fraction(1)
        for yer in k_yerler:
            k *= Fraction(_kas_pozitif(satir[yer]))
        cikti = ["", ""]
        for kesit, it in tasima:
            iz = it * k
            if iz >= ib:
                cikti = [_kas_kesit_yaz(kesit), _kas_iz_yaz(iz, basamak)]
                break
        yeni.append(satir + cikti)
    return {"table": {"columns": sutunlar + [kesit_adi, iz_adi], "rows": yeni}}
