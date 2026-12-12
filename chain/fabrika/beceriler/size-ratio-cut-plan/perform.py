from fractions import Fraction as _srcp_Kesir

_SRCP_SABIT_ADLAR = ("cut_quantity", "excess_quantity", "total_plies", "lay_count", "last_lay_plies")


def _srcp_istek_denetle(request, alanlar):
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


def _srcp_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _srcp_dogal(metin):
    """Ondalık metin → tam sayı değerli, ≥ 0 int (`120.0` = 120, `-0` = 0)."""
    deger = _srcp_Kesir(ondalik(metin))
    if deger.denominator != 1 or deger < 0:
        raise ValueError("dogal sayi degil")
    return deger.numerator


def _srcp_yaz(sayi):
    metin = str(sayi)
    if not ONDALIK_DESENI.fullmatch(metin):  # 32 tam basamak sınırı
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _srcp_istek_denetle(request, ("table", "size_column", "quantity_column", "ratio_column", "max_plies"))
    azami = request["max_plies"]
    if isinstance(azami, bool) or not isinstance(azami, int) or azami < 1:
        raise ValueError("max_plies")
    sutunlar, satirlar = tablo_ac(request["table"])
    for sabit in _SRCP_SABIT_ADLAR:  # yeni yazılacak sütunlar tabloda yoktur (satır olmasa da)
        yeni_sutun(sutunlar, sabit)
    adlar = [_srcp_ad(request[alan]) for alan in ("size_column", "quantity_column", "ratio_column")]
    if len(set(adlar)) != len(adlar):
        raise ValueError("sutun adlari ayni")
    b_yer, s_yer, o_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)

    gorulen, bedenler = set(), []
    for satir in satirlar:
        beden = satir[b_yer]
        if not beden or beden.isspace():
            raise ValueError("bos beden")
        if beden in gorulen:
            raise ValueError("yinelenen beden")
        gorulen.add(beden)
        siparis, oran = _srcp_dogal(satir[s_yer]), _srcp_dogal(satir[o_yer])
        if siparis > 0 and oran == 0:
            raise ValueError("siparisli bedenin orani sifir")
        bedenler.append((siparis, oran))

    kat = max([-(-siparis // oran) for siparis, oran in bedenler if oran > 0], default=0)
    pastal = -(-kat // azami)
    son = kat - (pastal - 1) * azami if pastal > 0 else 0
    plan = [_srcp_yaz(kat), _srcp_yaz(pastal), _srcp_yaz(son)]
    yeni = []
    for satir, (siparis, oran) in zip(satirlar, bedenler):
        kesilen = oran * kat
        yeni.append(satir + [_srcp_yaz(kesilen), _srcp_yaz(kesilen - siparis)] + plan)
    return {"table": {"columns": sutunlar + list(_SRCP_SABIT_ADLAR), "rows": yeni}}
