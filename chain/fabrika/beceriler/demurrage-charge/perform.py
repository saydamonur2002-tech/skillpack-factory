from fractions import Fraction as _DcKesir

_DC_ZORUNLU = ("table", "id_column", "days_column", "tiers", "chargeable_column", "charge_column", "decimals")
_DC_SERBEST = ("free_days", "free_days_column")


def _dc_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict):
        raise ValueError("istek nesne degil")
    anahtarlar = set(request)
    if not set(_DC_ZORUNLU) <= anahtarlar <= set(_DC_ZORUNLU) | set(_DC_SERBEST):
        raise ValueError("istek alanlari")
    if len(anahtarlar & set(_DC_SERBEST)) != 1:
        raise ValueError("free_days ile free_days_column'dan tam olarak biri olmali")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _dc_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _dc_negatif_olmayan(metin):
    """Ondalık metin ve ≥ 0 → kesin Fraction (`-0` sıfırdır)."""
    deger = _DcKesir(ondalik(metin))
    if deger < 0:
        raise ValueError("negatif deger")
    return deger


def _dc_kademeler(tiers):
    """[(üst sınır ya da None, ücret), ...]; sınırlar > 0 ve kesin artan, yalnız son sınır None."""
    if not isinstance(tiers, list) or not 1 <= len(tiers) <= 10:
        raise ValueError("tiers 1-10 oge")
    kademeler, onceki = [], _DcKesir(0)
    for sira, oge in enumerate(tiers):
        if not isinstance(oge, dict) or set(oge) != {"up_to", "rate"}:
            raise ValueError("kademe alanlari")
        son = sira == len(tiers) - 1
        if son:
            if oge["up_to"] is not None:
                raise ValueError("son kademe sinirsiz olmali")
            sinir = None
        else:
            if oge["up_to"] is None:
                raise ValueError("ara kademe sinirsiz olamaz")
            sinir = _DcKesir(ondalik(oge["up_to"]))
            if sinir <= onceki:  # ilk sınır için > 0, sonrakiler için kesin artan
                raise ValueError("up_to kesin artan ve > 0 olmali")
            onceki = sinir
        kademeler.append((sinir, _dc_negatif_olmayan(oge["rate"])))
    return kademeler


def _dc_bedel(ucretli, kademeler):
    """Blok tarifesi: her kademe [önceki sınır, sınır] aralığındaki ücretli günlere kendi ücretini uygular."""
    toplam, alt = _DcKesir(0), _DcKesir(0)
    for sinir, ucret in kademeler:
        ust = ucretli if sinir is None else min(ucretli, sinir)
        if ust <= alt:
            break
        toplam += ucret * (ust - alt)
        alt = ust
    return toplam


def _dc_en_kisa(deger):
    """Kesin değer (≥ 0, en çok 8 kesir basamağı) → sondaki sıfırları atılmış ondalık metin."""
    olcek = 10 ** 8
    birim = deger * olcek
    if birim.denominator != 1:
        raise ValueError("8 kesir basamagini asiyor")
    tam, kesir = divmod(birim.numerator, olcek)
    metin = str(tam) if kesir == 0 else f"{tam}.{kesir:08d}".rstrip("0")
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def _dc_yuvarla_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _DcKesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    metin = str(tam) if basamak == 0 else f"{tam}.{kesir:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _dc_istek_denetle(request)
    kademeler = _dc_kademeler(request["tiers"])
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    sabit_serbest = _dc_negatif_olmayan(request["free_days"]) if "free_days" in request else None

    sutunlar, satirlar = tablo_ac(request["table"])
    girdi_adlari = [_dc_ad(request["id_column"]), _dc_ad(request["days_column"])]
    if "free_days_column" in request:
        girdi_adlari.append(_dc_ad(request["free_days_column"]))
    if len(set(girdi_adlari)) != len(girdi_adlari):
        raise ValueError("girdi sutunlari ayni")
    yerler = [sutun_yeri(sutunlar, ad) for ad in girdi_adlari]
    u_adi, b_adi = _dc_ad(request["chargeable_column"]), _dc_ad(request["charge_column"])
    yeni_sutun(sutunlar, u_adi)
    yeni_sutun(sutunlar, b_adi)
    if u_adi == b_adi:
        raise ValueError("cikti adlari ayni")

    yeni = []
    for satir in satirlar:
        if satir[yerler[0]] == "":
            raise ValueError("bos kimlik")
        kullanilan = _dc_negatif_olmayan(satir[yerler[1]])
        serbest = sabit_serbest if sabit_serbest is not None else _dc_negatif_olmayan(satir[yerler[2]])
        ucretli = max(_DcKesir(0), kullanilan - serbest)
        yeni.append(satir + [_dc_en_kisa(ucretli), _dc_yuvarla_yaz(_dc_bedel(ucretli, kademeler), basamak)])
    return {"table": {"columns": sutunlar + [u_adi, b_adi], "rows": yeni}}
