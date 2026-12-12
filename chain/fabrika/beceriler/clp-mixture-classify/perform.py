_CLP_SABIT_ADLAR = ("sum_skin_corr_1", "sum_skin_irrit_2", "weighted_sum", "classification", "hazard_statement")
_CLP_SINIF_AT1 = ("Skin Corr. 1", "Skin Corr. 1A", "Skin Corr. 1B", "Skin Corr. 1C")
_CLP_SINIF_T2 = "Skin Irrit. 2"
_CLP_SINIFLAR = _CLP_SINIF_AT1 + (_CLP_SINIF_T2, "")


def _clp_istek_denetle(request, alanlar):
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


def _clp_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _clp_yaz(deger):
    """Kesin Decimal → en kısa metin: sondaki kesir sıfırları ve boş nokta atılır, -0 yazılmaz, üs yok."""
    if deger.is_zero():
        return "0"
    metin = format(deger, "f")
    if "." in metin:
        metin = metin.rstrip("0").rstrip(".")
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _clp_istek_denetle(request, ("table", "mixture_column", "concentration_column", "class_column", "apply_cutoff"))
    kesme = request["apply_cutoff"]
    if not isinstance(kesme, bool):
        raise ValueError("apply_cutoff mantiksal degil")
    karisim_adi = _clp_ad(request["mixture_column"])
    derisim_adi = _clp_ad(request["concentration_column"])
    sinif_adi = _clp_ad(request["class_column"])
    if len({karisim_adi, derisim_adi, sinif_adi}) != 3:
        raise ValueError("sutun adlari ayni")
    if karisim_adi in _CLP_SABIT_ADLAR:
        raise ValueError("karisim sutunu sabit adla ayni")
    sutunlar, satirlar = tablo_ac(request["table"])
    k_yer = sutun_yeri(sutunlar, karisim_adi)
    d_yer = sutun_yeri(sutunlar, derisim_adi)
    s_yer = sutun_yeri(sutunlar, sinif_adi)

    sifir, yuz, bir = Decimal(0), Decimal(100), Decimal(1)
    gruplar = {}  # karışım → [bütün satırların toplamı, S1, S2]; sıra ilk görülme sırası
    for satir in satirlar:
        karisim, sinif = satir[k_yer], satir[s_yer]
        if karisim == "":
            raise ValueError("bos karisim")
        if sinif not in _CLP_SINIFLAR:
            raise ValueError("bilinmeyen sinif")
        derisim = ondalik(satir[d_yer])
        if not sifir <= derisim <= yuz:
            raise ValueError("derisim aralik disi")
        grup = gruplar.setdefault(karisim, [sifir, sifir, sifir])
        grup[0] = BAGLAM.add(grup[0], derisim)
        if kesme and derisim < bir:
            continue
        if sinif in _CLP_SINIF_AT1:
            grup[1] = BAGLAM.add(grup[1], derisim)
        elif sinif == _CLP_SINIF_T2:
            grup[2] = BAGLAM.add(grup[2], derisim)

    yeni = []
    for karisim, (toplam, s1, s2) in gruplar.items():
        if toplam > yuz:
            raise ValueError("karisim toplami 100'u asiyor")
        w = BAGLAM.add(BAGLAM.multiply(Decimal(10), s1), s2)
        if s1 >= 5:
            sonuc, ifade = "Skin Corr. 1", "H314"
        elif w >= 10:
            sonuc, ifade = "Skin Irrit. 2", "H315"
        else:
            sonuc, ifade = "not classified", "-"
        yeni.append([karisim, _clp_yaz(s1), _clp_yaz(s2), _clp_yaz(w), sonuc, ifade])
    return {"table": {"columns": [karisim_adi] + list(_CLP_SABIT_ADLAR), "rows": yeni}}
