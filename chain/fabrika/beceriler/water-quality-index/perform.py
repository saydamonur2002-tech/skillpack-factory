from fractions import Fraction as _WQ_Kesir

_WQ_ZORUNLU = {"table", "parameters", "output_column", "decimals"}
_WQ_PARAMETRE_ALANLARI = {"column", "standard", "ideal", "weight"}
_WQ_SINIF_ALANLARI = {"column", "upper_bounds", "labels"}


def _wq_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not _WQ_ZORUNLU <= set(request) <= _WQ_ZORUNLU | {"classes"}:
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    return basamak


def _wq_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _wq_kesir(metin):
    return _WQ_Kesir(ondalik(metin))


def _wq_yaz(deger, basamak):
    """Kesin Fraction → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; -0 yazılmaz; desen dışı ValueError."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + _WQ_Kesir(1, 2)).__floor__()
    isaret = "-" if deger < 0 and birim != 0 else ""
    metin = isaret + str(birim // olcek)
    if basamak:
        metin += f".{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def _wq_parametreler(liste, sutunlar):
    """[(sütun yeri, ideal, |standart − ideal|, ağırlık), ...] parametre sırasıyla."""
    if not isinstance(liste, list) or not liste:
        raise ValueError("parametre listesi")
    gorulen, sonuc = [], []
    for parametre in liste:
        if not isinstance(parametre, dict) or set(parametre) != _WQ_PARAMETRE_ALANLARI:
            raise ValueError("parametre alanlari")
        ad = _wq_ad(parametre["column"])
        if ad in gorulen:
            raise ValueError("parametre sutunu tekrar")
        gorulen.append(ad)
        standart, ideal, agirlik = (_wq_kesir(parametre[alan]) for alan in ("standard", "ideal", "weight"))
        if standart <= 0 or agirlik <= 0 or standart == ideal:
            raise ValueError("parametre degeri")
        sonuc.append((sutun_yeri(sutunlar, ad), ideal, abs(standart - ideal), agirlik))
    return sonuc


def _wq_siniflar(siniflar, sutunlar, cikti_adi):
    """(sınıf sütun adı, [üst sınır Fraction, ...], [etiket, ...])."""
    if not isinstance(siniflar, dict) or set(siniflar) != _WQ_SINIF_ALANLARI:
        raise ValueError("sinif alanlari")
    ad = _wq_ad(siniflar["column"])
    yeni_sutun(sutunlar, ad)
    if ad == cikti_adi:
        raise ValueError("sinif sutunu cikti ile ayni")
    sinirlar, etiketler = siniflar["upper_bounds"], siniflar["labels"]
    if not isinstance(sinirlar, list) or not sinirlar:
        raise ValueError("ust sinirlar")
    sinirlar = [_wq_kesir(sinir) for sinir in sinirlar]
    if any(onceki >= sonraki for onceki, sonraki in zip(sinirlar, sinirlar[1:])):
        raise ValueError("ust sinirlar kesin artan degil")
    if not isinstance(etiketler, list) or len(etiketler) != len(sinirlar) + 1:
        raise ValueError("etiket sayisi")
    if not all(isinstance(e, str) and e for e in etiketler) or len(set(etiketler)) != len(etiketler):
        raise ValueError("etiketler")
    return ad, sinirlar, list(etiketler)


def _wq_sinif(deger, sinirlar, etiketler):
    for sinir, etiket in zip(sinirlar, etiketler):
        if deger <= sinir:
            return etiket
    return etiketler[-1]


def perform(request):
    basamak = _wq_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    parametreler = _wq_parametreler(request["parameters"], sutunlar)
    cikti_adi = _wq_ad(request["output_column"])
    yeni_sutun(sutunlar, cikti_adi)
    siniflar = _wq_siniflar(request["classes"], sutunlar, cikti_adi) if "classes" in request else None
    agirlik_toplami = sum(agirlik for _, _, _, agirlik in parametreler)

    yeni = []
    for satir in satirlar:
        toplam = _WQ_Kesir(0)
        for yer, ideal, aralik, agirlik in parametreler:
            toplam += agirlik * 100 * abs(_wq_kesir(satir[yer]) - ideal) / aralik
        metin = _wq_yaz(toplam / agirlik_toplami, basamak)
        ek = [metin]
        if siniflar is not None:
            ek.append(_wq_sinif(_wq_kesir(metin), siniflar[1], siniflar[2]))
        yeni.append(satir + ek)
    ekler = [cikti_adi] + ([siniflar[0]] if siniflar is not None else [])
    return {"table": {"columns": sutunlar + ekler, "rows": yeni}}
