_SCC_SABIT_ADLAR = ("item_a", "class_a", "item_b", "class_b", "segregation")
_SCC_KISITSIZ = ("2.3C", "2.3D", "6.1", "8S", "9", "none")
_SCC_TABLO_KODLARI = ("2.1", "2.2", "2.3A", "2.3B", "3", "4.1", "4.2", "4.3", "5.1", "5.2", "6.1A", "7", "8L")
_SCC_KODLAR = _SCC_TABLO_KODLARI + _SCC_KISITSIZ
# 49 CFR §177.848(d), Sınıf 1 çıkarılmış; sırasız çiftler (sözleşmedeki denetim listesi, ızgarayla aynı).
_SCC_X = (("2.1", "2.3A"), ("2.3A", "3"), ("2.3A", "4.1"), ("2.3A", "4.2"), ("2.3A", "4.3"), ("2.3A", "5.1"),
          ("2.3A", "5.2"), ("2.3A", "8L"), ("3", "6.1A"), ("4.1", "6.1A"), ("4.2", "6.1A"), ("4.2", "8L"),
          ("4.3", "6.1A"), ("5.1", "6.1A"), ("5.2", "6.1A"), ("6.1A", "8L"))
_SCC_O = (("2.1", "2.3B"), ("2.1", "6.1A"), ("2.1", "7"), ("2.3B", "3"), ("2.3B", "4.1"), ("2.3B", "4.2"),
          ("2.3B", "4.3"), ("2.3B", "5.1"), ("2.3B", "5.2"), ("2.3B", "8L"), ("3", "5.1"), ("4.1", "8L"),
          ("4.3", "8L"), ("5.1", "8L"), ("5.2", "8L"))


def _scc_izgara():
    izgara = {}
    for isaret, ciftler in (("X", _SCC_X), ("O", _SCC_O)):
        for a, b in ciftler:
            izgara[(a, b)] = isaret
            izgara[(b, a)] = isaret
    return izgara


_SCC_IZGARA = _scc_izgara()


def _scc_istek_denetle(request, alanlar):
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


def _scc_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def perform(request):
    _scc_istek_denetle(request, ("table", "zone_column", "item_column", "class_column"))
    bolge_adi = _scc_ad(request["zone_column"])
    madde_adi = _scc_ad(request["item_column"])
    sinif_adi = _scc_ad(request["class_column"])
    if len({bolge_adi, madde_adi, sinif_adi}) != 3:
        raise ValueError("sutun adlari ayni")
    if bolge_adi in _SCC_SABIT_ADLAR:
        raise ValueError("bolge sutunu sabit adla ayni")
    sutunlar, satirlar = tablo_ac(request["table"])
    b_yer = sutun_yeri(sutunlar, bolge_adi)
    m_yer = sutun_yeri(sutunlar, madde_adi)
    s_yer = sutun_yeri(sutunlar, sinif_adi)

    bolgeler = {}  # bölge → [(madde, sınıf), ...] tablo sırasıyla; bölgeler ilk görülme sırasıyla
    for satir in satirlar:
        bolge, madde, sinif = satir[b_yer], satir[m_yer], satir[s_yer]
        if bolge == "" or madde == "":
            raise ValueError("bos bolge ya da madde")
        if sinif not in _SCC_KODLAR:
            raise ValueError("bilinmeyen sinif kodu")
        bolgeler.setdefault(bolge, []).append((madde, sinif))

    yeni = []
    for bolge, kayitlar in bolgeler.items():
        for i in range(len(kayitlar)):
            madde_a, sinif_a = kayitlar[i]
            for j in range(i + 1, len(kayitlar)):
                madde_b, sinif_b = kayitlar[j]
                isaret = _SCC_IZGARA.get((sinif_a, sinif_b))
                if isaret is not None:
                    yeni.append([bolge, madde_a, sinif_a, madde_b, sinif_b, isaret])
    return {"table": {"columns": [bolge_adi] + list(_SCC_SABIT_ADLAR), "rows": yeni}}
