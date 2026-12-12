from fractions import Fraction as _MRP_Kesir

_MRP_ALANLAR = ("table", "item_column", "period_column", "gross_column", "receipts_column", "on_hand_column",
                "safety_stock_column", "lot_size_column")
_MRP_SABIT_ADLAR = ("net_requirement", "planned_order", "ending_on_hand")


def _mrp_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_MRP_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _mrp_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _mrp_sayi(metin):
    return _MRP_Kesir(ondalik(metin))


def _mrp_yaz(deger):
    """Kesin değer → en kısa ondalık metin (sondaki kesir sıfırları ve boş nokta atılır, -0 yok)."""
    olcekli = deger * 10 ** 8
    if olcekli.denominator != 1:
        raise ValueError("8 kesir basamagini asiyor")
    birim = int(olcekli)
    isaret = "-" if birim < 0 else ""
    tam, kesir = divmod(abs(birim), 10 ** 8)
    kesir_metni = f"{kesir:08d}".rstrip("0")
    metin = isaret + str(tam) + ("." + kesir_metni if kesir_metni else "")
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _mrp_istek_denetle(request)
    adlar = [_mrp_ad(request[alan]) for alan in _MRP_ALANLAR[1:]]
    if len(set(adlar)) != len(adlar):
        raise ValueError("sutun adlari ayni")
    sutunlar, satirlar = tablo_ac(request["table"])
    for sabit in _MRP_SABIT_ADLAR:
        yeni_sutun(sutunlar, sabit)
    p_yer, d_yer, b_yer, a_yer, e_yer, m_yer, l_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)

    parcalar = {}  # parça → [son dönem, stok, (eldeki, emniyet, parti)]
    yeni = []
    for satir in satirlar:
        donem = _mrp_sayi(satir[d_yer])
        if donem.denominator != 1 or donem < 0:
            raise ValueError("donem negatif olmayan tam sayi degil")
        brut, acik = _mrp_sayi(satir[b_yer]), _mrp_sayi(satir[a_yer])
        eldeki, emniyet, parti = _mrp_sayi(satir[e_yer]), _mrp_sayi(satir[m_yer]), _mrp_sayi(satir[l_yer])
        if brut < 0 or acik < 0 or eldeki < 0 or emniyet < 0:
            raise ValueError("negatif miktar")
        if parti <= 0:
            raise ValueError("parti pozitif degil")
        parca = parcalar.get(satir[p_yer])
        if parca is None:
            parca = parcalar[satir[p_yer]] = [None, eldeki, (eldeki, emniyet, parti)]
        else:
            if parca[2] != (eldeki, emniyet, parti):
                raise ValueError("parca parametresi tutarsiz")
            if donem <= parca[0]:
                raise ValueError("donem kesin artan degil")
        parca[0] = donem
        kalan = parca[1] + acik - brut
        net = max(_MRP_Kesir(0), emniyet - kalan)
        planli = _MRP_Kesir(0) if net == 0 else (-((-net / parti).__floor__())) * parti  # ⌈net/parti⌉ × parti
        parca[1] = kalan + planli
        yeni.append(satir + [_mrp_yaz(net), _mrp_yaz(planli), _mrp_yaz(parca[1])])
    return {"table": {"columns": sutunlar + list(_MRP_SABIT_ADLAR), "rows": yeni}}
