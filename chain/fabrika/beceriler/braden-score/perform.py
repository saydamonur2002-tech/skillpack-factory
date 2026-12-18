_BRADEN_UST_ALANLAR = ("table", "item_columns", "total_column", "level_column")
_BRADEN_PUANLAR = {  # alt ölçek anahtarı → izinli puan metinleri (tek rakam)
    "sensory_perception": ("1", "2", "3", "4"),
    "moisture": ("1", "2", "3", "4"),
    "activity": ("1", "2", "3", "4"),
    "mobility": ("1", "2", "3", "4"),
    "nutrition": ("1", "2", "3", "4"),
    "friction_shear": ("1", "2", "3"),
}
_BRADEN_SIRA = ("sensory_perception", "moisture", "activity", "mobility", "nutrition", "friction_shear")
_BRADEN_DUZEYLER = ((9, "very_high"), (12, "high"), (14, "moderate"), (18, "mild"), (23, "none"))


def _braden_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_BRADEN_UST_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")
    maddeler = request["item_columns"]
    if not isinstance(maddeler, dict) or set(maddeler) != set(_BRADEN_SIRA):
        raise ValueError("item_columns anahtarlari")


def _braden_ad(deger):
    """İstekteki ad: metin, boş değil, yalnız boşluk değil; kırpma ya da normalleştirme yok."""
    if not isinstance(deger, str) or not deger or deger.isspace():
        raise ValueError("gecersiz ad")
    return deger


def _braden_duzey(toplam):
    for ust, etiket in _BRADEN_DUZEYLER:
        if toplam <= ust:
            return etiket
    raise ValueError("toplam aralik disi")


def perform(request):
    _braden_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    madde_adlari = [_braden_ad(request["item_columns"][anahtar]) for anahtar in _BRADEN_SIRA]
    if len(set(madde_adlari)) != len(madde_adlari):
        raise ValueError("iki madde ayni sutun")
    yerler = [(sutun_yeri(sutunlar, ad), _BRADEN_PUANLAR[anahtar]) for anahtar, ad in zip(_BRADEN_SIRA, madde_adlari)]
    toplam_adi, duzey_adi = _braden_ad(request["total_column"]), _braden_ad(request["level_column"])
    yeni_sutun(sutunlar, toplam_adi)
    yeni_sutun(sutunlar, duzey_adi)
    if toplam_adi == duzey_adi:
        raise ValueError("yeni adlar ayni")

    yeni = []
    for satir in satirlar:
        toplam = 0
        for yer, izinli in yerler:
            hucre = satir[yer]
            if hucre not in izinli:
                raise ValueError("gecersiz puan")
            toplam += int(hucre)
        yeni.append(satir + [str(toplam), _braden_duzey(toplam)])
    return {"table": {"columns": sutunlar + [toplam_adi, duzey_adi], "rows": yeni}}
