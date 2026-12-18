_VIN_ALANLAR = ("table", "vin_column", "status_column", "check_column", "model_year_column")
_VIN_KARAKTERLER = frozenset("0123456789ABCDEFGHJKLMNPRSTUVWXYZ")  # I, O, Q yok; yalnız ASCII
_VIN_HARF_DEGERI = {
    "A": 1, "B": 2, "C": 3, "D": 4, "E": 5, "F": 6, "G": 7, "H": 8,
    "J": 1, "K": 2, "L": 3, "M": 4, "N": 5, "P": 7, "R": 9,
    "S": 2, "T": 3, "U": 4, "V": 5, "W": 6, "X": 7, "Y": 8, "Z": 9,
}
_VIN_AGIRLIKLAR = (8, 7, 6, 5, 4, 3, 2, 10, 0, 9, 8, 7, 6, 5, 4, 3, 2)
_VIN_YIL_KODLARI = "ABCDEFGHJKLMNPRSTVWXY123456789"  # sıra k = 0..29
_VIN_RAKAMLAR = "0123456789"


def _vin_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_VIN_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")
    for alan in _VIN_ALANLAR[1:]:
        if not isinstance(request[alan], str) or not request[alan]:
            raise ValueError("sutun adi")


def _vin_degerlendir(vin):
    """(status, check, model_year) — 49 CFR 565.15; biçim hatası girdiyi geçersiz yapmaz, işarettir."""
    if len(vin) != 17 or any(k not in _VIN_KARAKTERLER for k in vin):
        return "format", "", ""
    toplam = 0
    for karakter, agirlik in zip(vin, _VIN_AGIRLIKLAR):
        deger = _VIN_RAKAMLAR.index(karakter) if karakter in _VIN_RAKAMLAR else _VIN_HARF_DEGERI[karakter]
        toplam += deger * agirlik
    kalan = toplam % 11
    hane = "X" if kalan == 10 else _VIN_RAKAMLAR[kalan]
    durum = "ok" if vin[8] == hane else "check"
    kod = vin[9]
    if kod in _VIN_YIL_KODLARI:
        k = _VIN_YIL_KODLARI.index(kod)
        yil = str((1980 if vin[6] in _VIN_RAKAMLAR else 2010) + k)
    else:  # U, Z, 0
        yil = ""
    return durum, hane, yil


def perform(request):
    _vin_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    v_yer = sutun_yeri(sutunlar, request["vin_column"])
    yeniler = [request["status_column"], request["check_column"], request["model_year_column"]]
    if len(set(yeniler)) != len(yeniler):
        raise ValueError("yeni sutun adlari ayni")
    for ad in yeniler:
        yeni_sutun(sutunlar, ad)
    yeni = [satir + list(_vin_degerlendir(satir[v_yer])) for satir in satirlar]
    return {"table": {"columns": sutunlar + yeniler, "rows": yeni}}
