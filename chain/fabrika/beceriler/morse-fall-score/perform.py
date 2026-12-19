_MFS_ALANLAR = ("table", "item_columns", "total_column", "level_column", "moderate_from", "high_from")
_MFS_PUANLAR = {  # madde anahtarı → izinli puan metni → puan (baştaki sıfırsız ondalık yazım)
    "history_of_falling": {"0": 0, "25": 25},
    "secondary_diagnosis": {"0": 0, "15": 15},
    "ambulatory_aid": {"0": 0, "15": 15, "30": 30},
    "iv_access": {"0": 0, "20": 20},
    "gait": {"0": 0, "10": 10, "20": 20},
    "mental_status": {"0": 0, "15": 15},
}
_MFS_MADDELER = ("history_of_falling", "secondary_diagnosis", "ambulatory_aid", "iv_access", "gait",
                 "mental_status")


def _mfs_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_MFS_ALANLAR):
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
    if not isinstance(maddeler, dict) or set(maddeler) != set(_MFS_MADDELER):
        raise ValueError("item_columns anahtarlari")


def _mfs_ad(deger):
    """İstekteki ad: metin, boş değil, yalnız boşluk değil; kırpma yapılmaz."""
    if not isinstance(deger, str) or not deger or deger.isspace():
        raise ValueError("sutun adi")
    return deger


def _mfs_esik(deger):
    """JSON tam sayısı; mantıksal değer ve kayan nokta geçersiz."""
    if type(deger) is not int:
        raise ValueError("esik tam sayi degil")
    return deger


def perform(request):
    _mfs_istek_denetle(request)
    orta, yuksek = _mfs_esik(request["moderate_from"]), _mfs_esik(request["high_from"])
    if not 0 < orta < yuksek <= 125:
        raise ValueError("esik kurali")
    sutunlar, satirlar = tablo_ac(request["table"])
    yerler = []  # (sütun yeri, izinli puanlar), _MFS_MADDELER sırasıyla
    for madde in _MFS_MADDELER:
        yerler.append((sutun_yeri(sutunlar, _mfs_ad(request["item_columns"][madde])), _MFS_PUANLAR[madde]))
    if len({yer for yer, _ in yerler}) != len(yerler):
        raise ValueError("iki madde ayni sutun")
    toplam_adi, duzey_adi = _mfs_ad(request["total_column"]), _mfs_ad(request["level_column"])
    yeni_sutun(sutunlar, toplam_adi)
    yeni_sutun(sutunlar, duzey_adi)
    if toplam_adi == duzey_adi:
        raise ValueError("cikti adlari ayni")

    yeni = []
    for satir in satirlar:
        toplam = 0
        for yer, izinli in yerler:
            hucre = satir[yer]
            if hucre not in izinli:
                raise ValueError("izinli puan degil")
            toplam += izinli[hucre]
        duzey = "low" if toplam < orta else ("moderate" if toplam < yuksek else "high")
        yeni.append(satir + [str(toplam), duzey])
    return {"table": {"columns": sutunlar + [toplam_adi, duzey_adi], "rows": yeni}}
