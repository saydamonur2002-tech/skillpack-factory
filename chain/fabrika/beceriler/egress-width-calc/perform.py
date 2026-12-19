_EGR_ALANLAR = ("table", "occupant_load_column", "width_per_person_mm", "min_width_mm")
_EGR_CIKTI = ("computed_width_mm", "egress_width_mm")


def _egr_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_EGR_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _egr_yaz(deger):
    """En kısa ondalık biçim: sondaki kesir sıfırları ve boş nokta atılır; -0 yazılmaz; 32/8 basamak sınırı."""
    return ondalik_yaz(BAGLAM.normalize(deger))


def perform(request):
    _egr_istek_denetle(request)
    katsayi = ondalik(request["width_per_person_mm"])  # satır olmasa da doğrulanır
    if katsayi <= 0:
        raise ValueError("katsayi pozitif degil")
    en_kucuk = ondalik(request["min_width_mm"])
    if en_kucuk < 0:
        raise ValueError("negatif en kucuk genislik")
    yuk_adi = request["occupant_load_column"]
    if not isinstance(yuk_adi, str) or not yuk_adi:
        raise ValueError("sutun adi")
    sutunlar, satirlar = tablo_ac(request["table"])
    for ad in _EGR_CIKTI:
        yeni_sutun(sutunlar, ad)
    y_yer = sutun_yeri(sutunlar, yuk_adi)

    yeni = []
    for satir in satirlar:
        yuk = ondalik(satir[y_yer])
        if yuk < 0 or yuk != yuk.to_integral_value(context=BAGLAM):
            raise ValueError("yuk negatif ya da tam sayi degil")
        hesap = BAGLAM.multiply(yuk, katsayi)  # en çok 40+40 basamak, 100 basamaklı bağlamda kesin
        hesap_metni = _egr_yaz(hesap)  # 32 tam basamak sınırı burada denetlenir
        cikis = hesap if hesap >= en_kucuk else en_kucuk
        yeni.append(satir + [hesap_metni, _egr_yaz(cikis)])
    return {"table": {"columns": sutunlar + list(_EGR_CIKTI), "rows": yeni}}
