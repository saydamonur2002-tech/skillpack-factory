from fractions import Fraction as _AbKesir

_AB_ALANLAR = ("table", "ph_column", "pco2_column", "hco3_column", "chronicity_column", "acute_label",
               "chronic_label", "class_column", "expected_low_column", "expected_high_column",
               "compensation_column", "decimals")
# Normal aralıklar (iki uç dahil): (alt, üst)
_AB_PH = (_AbKesir(735, 100), _AbKesir(745, 100))
_AB_PCO2 = (_AbKesir(35), _AbKesir(45))
_AB_HCO3 = (_AbKesir(22), _AbKesir(26))
_AB_SOLUNUMSAL = ("respiratory_acidosis", "respiratory_alkalosis")


def _ab_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_AB_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _ab_metin(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("bos ya da metin olmayan alan")
    return deger


def _ab_farkli(adlar):
    if len(set(adlar)) != len(adlar):
        raise ValueError("adlar birbirinden farkli degil")


def _ab_pozitif(metin):
    deger = _AbKesir(ondalik(metin))
    if deger <= 0:
        raise ValueError("pozitif degil")
    return deger


def _ab_seviye(deger, aralik):
    """-1 düşük, 0 normal, 1 yüksek."""
    if deger < aralik[0]:
        return -1
    if deger > aralik[1]:
        return 1
    return 0


def _ab_sinif(ph, pco2, hco3):
    p, c, h = _ab_seviye(ph, _AB_PH), _ab_seviye(pco2, _AB_PCO2), _ab_seviye(hco3, _AB_HCO3)
    if p < 0:
        if c > 0 and h < 0:
            return "mixed_or_undetermined"
        if c > 0:
            return "respiratory_acidosis"
        if h < 0:
            return "metabolic_acidosis"
        return "mixed_or_undetermined"
    if p > 0:
        if c < 0 and h > 0:
            return "mixed_or_undetermined"
        if c < 0:
            return "respiratory_alkalosis"
        if h > 0:
            return "metabolic_alkalosis"
        return "mixed_or_undetermined"
    if c == 0 and h == 0:
        return "normal"
    return "mixed_or_undetermined"


def _ab_yaz(deger, basamak):
    """Kesin değer (> 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _AbKesir(1, 2)).__floor__()
    metin = str(birim // olcek) if basamak == 0 else f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _ab_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 4:
        raise ValueError("gecersiz decimals")
    akut, kronik = _ab_metin(request["acute_label"]), _ab_metin(request["chronic_label"])
    if akut == kronik:
        raise ValueError("etiketler ayni")
    sutunlar, satirlar = tablo_ac(request["table"])
    girdi_adlari = [_ab_metin(request[alan]) for alan in
                    ("ph_column", "pco2_column", "hco3_column", "chronicity_column")]
    _ab_farkli(girdi_adlari)
    ph_yer, pco2_yer, hco3_yer, kr_yer = (sutun_yeri(sutunlar, ad) for ad in girdi_adlari)
    cikti_adlari = [_ab_metin(request[alan]) for alan in
                    ("class_column", "expected_low_column", "expected_high_column", "compensation_column")]
    _ab_farkli(cikti_adlari)
    for ad in cikti_adlari:
        yeni_sutun(sutunlar, ad)

    yeni = []
    for satir in satirlar:
        ph, pco2, hco3 = (_ab_pozitif(satir[yer]) for yer in (ph_yer, pco2_yer, hco3_yer))
        sinif = _ab_sinif(ph, pco2, hco3)
        if sinif == "metabolic_acidosis":
            merkez, olculen = _AbKesir(3, 2) * hco3 + 8, pco2
        elif sinif == "metabolic_alkalosis":
            merkez, olculen = 40 + _AbKesir(7, 10) * (hco3 - 24), pco2
        elif sinif in _AB_SOLUNUMSAL:
            hucre = satir[kr_yer]
            if hucre == akut:
                k = 1 if sinif == "respiratory_acidosis" else 2
            elif hucre == kronik:
                k = _AbKesir(7, 2) if sinif == "respiratory_acidosis" else 5
            else:
                raise ValueError("kroniklik etiketi")
            if sinif == "respiratory_acidosis":
                merkez = 24 + k * (pco2 - 40) / 10
            else:
                merkez = 24 - k * (40 - pco2) / 10
            olculen = hco3
        else:
            yeni.append(satir + [sinif, "", "", ""])
            continue
        alt, ust = merkez - 2, merkez + 2
        if olculen < alt:
            yer = "below_expected"
        elif olculen > ust:
            yer = "above_expected"
        else:
            yer = "expected"
        yeni.append(satir + [sinif, _ab_yaz(alt, basamak), _ab_yaz(ust, basamak), yer])
    return {"table": {"columns": sutunlar + cikti_adlari, "rows": yeni}}
