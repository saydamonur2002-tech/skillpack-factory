from fractions import Fraction as _CpwKesir


def _cpw_istek_denetle(request, zorunlu, secimli=()):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(zorunlu) <= set(request) <= set(zorunlu) | set(secimli):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _cpw_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _cpw_kaynak(deger):
    """{"column": ad} → ("column", ad); {"constant": metin} → ("constant", Fraction); başka biçim ValueError."""
    if not isinstance(deger, dict) or len(deger) != 1:
        raise ValueError("kaynak tam olarak bir alan icermeli")
    if "column" in deger:
        return "column", _cpw_ad(deger["column"])
    if "constant" in deger:
        return "constant", _CpwKesir(ondalik(deger["constant"]))
    raise ValueError("bilinmeyen kaynak alani")


def _cpw_agirlik(deger):
    if deger <= 0:
        raise ValueError("agirlik > 0 olmali")
    return deger


def _cpw_verim(deger):
    if not 0 < deger <= 100:
        raise ValueError("verim 0 < Y <= 100 olmali")
    return deger


def _cpw_kayip(deger):
    if not 0 <= deger < 100:
        raise ValueError("ergitme kaybi 0 <= L < 100 olmali")
    return deger


def _cpw_yaz(deger, basamak):
    """Kesin değer (>= 0) → `basamak` kesir basamağına half_up; her zaman tam o kadar basamak, 32 tam basamak sınırı."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _CpwKesir(1, 2)).__floor__()
    if basamak:
        metin = f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    else:
        metin = str(birim)
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _cpw_istek_denetle(request, ("table", "weight_column", "yield", "decimals"), ("melt_loss",))
    sutunlar, satirlar = tablo_ac(request["table"])
    kayip_var = "melt_loss" in request
    sonuc_adlari = ["pour_kg", "feeder_gating_kg"] + (["melt_kg"] if kayip_var else [])
    for sabit in sonuc_adlari:
        yeni_sutun(sutunlar, sabit)

    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")

    agirlik_adi = _cpw_ad(request["weight_column"])
    kaynaklar = {"yield": (_cpw_kaynak(request["yield"]), _cpw_verim)}
    if kayip_var:
        kaynaklar["melt_loss"] = (_cpw_kaynak(request["melt_loss"]), _cpw_kayip)
    adlar = [agirlik_adi] + [deger for (tur, deger), _ in kaynaklar.values() if tur == "column"]
    if len(set(adlar)) != len(adlar):
        raise ValueError("ayni sutun birden cok kez")

    agirlik_yer = sutun_yeri(sutunlar, agirlik_adi)
    okuyucular = {}  # anahtar → (sütun yeri ya da None, denetlenmiş sabit, denetçi)
    for anahtar, ((tur, deger), denetci) in kaynaklar.items():
        if tur == "column":
            okuyucular[anahtar] = (sutun_yeri(sutunlar, deger), None, denetci)
        else:
            okuyucular[anahtar] = (None, denetci(deger), denetci)

    def oku(satir, anahtar):
        yer, sabit, denetci = okuyucular[anahtar]
        if yer is None:
            return sabit
        return denetci(_CpwKesir(ondalik(satir[yer])))

    yeni = []
    for satir in satirlar:
        agirlik = _cpw_agirlik(_CpwKesir(ondalik(satir[agirlik_yer])))
        verim = oku(satir, "yield")
        dokulen = agirlik * 100 / verim
        ek = [_cpw_yaz(dokulen, basamak), _cpw_yaz(dokulen - agirlik, basamak)]
        if kayip_var:
            kayip = oku(satir, "melt_loss")
            ek.append(_cpw_yaz(dokulen * 100 / (100 - kayip), basamak))
        yeni.append(satir + ek)
    return {"table": {"columns": sutunlar + sonuc_adlari, "rows": yeni}}
