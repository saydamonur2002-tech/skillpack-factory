import re as _re_sure
from datetime import date as _date_sure

_SURE_TARIH_DESENI = _re_sure.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_SURE_MIKTAR_DESENI = _re_sure.compile(r"[1-9][0-9]*")
_SURE_BIRIMLER = ("gun", "hafta", "ay", "yil")
_SURE_EN_BUYUK = _date_sure(9999, 12, 31).toordinal()
_SURE_ALANLAR = ("table", "start_column", "amount_column", "unit_column", "holidays", "judicial_recess",
                 "deadline_column", "extension_column")


def _sure_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_SURE_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _sure_ad(deger):
    """Boş olmayan, en az bir boşluk dışı karakterli ad; kırpılmaz."""
    if not isinstance(deger, str) or not deger or deger.isspace():
        raise ValueError("sutun adi")
    return deger


def _sure_tarih(metin):
    """YYYY-MM-DD → gün sırası (proleptik Gregoryen, 0001-01-01 = 1); desen önce, sonra takvim."""
    if not isinstance(metin, str) or not _SURE_TARIH_DESENI.fullmatch(metin):
        raise ValueError("tarih degil")
    return _date_sure(int(metin[0:4]), int(metin[5:7]), int(metin[8:10])).toordinal()  # yıl 0, olmayan gün → ValueError


def _sure_miktar(metin):
    if not _SURE_MIKTAR_DESENI.fullmatch(metin):
        raise ValueError("miktar degil")
    if len(metin) > 7:  # 8 ve daha çok haneli miktar her birimde 9999-12-31'i aşar
        raise ValueError("aralik disi")
    return int(metin)


def _sure_ay_son_gunu(yil, ay):
    if ay == 12:
        return 31
    return (_date_sure(yil, ay + 1, 1) - _date_sure(yil, ay, 1)).days


def _sure_ay_ekle(baslangic, ay_sayisi):
    """S'den bir kerede ay ekler; hedef ayda gün yoksa ayın son günü. Yıl 9999'u aşarsa ValueError."""
    gun = _date_sure.fromordinal(baslangic)
    toplam = gun.year * 12 + (gun.month - 1) + ay_sayisi
    yil, ay = toplam // 12, toplam % 12 + 1
    if yil > 9999:
        raise ValueError("aralik disi")
    return _date_sure(yil, ay, min(gun.day, _sure_ay_son_gunu(yil, ay))).toordinal()


def _sure_ham(baslangic, miktar, birim):
    if birim == "gun":
        sonuc = baslangic + miktar
    elif birim == "hafta":
        sonuc = baslangic + 7 * miktar
    elif birim == "ay":
        sonuc = _sure_ay_ekle(baslangic, miktar)
    else:
        sonuc = _sure_ay_ekle(baslangic, 12 * miktar)
    if sonuc > _SURE_EN_BUYUK:
        raise ValueError("aralik disi")
    return sonuc


def _sure_adli_tatil(ham):
    yil = _date_sure.fromordinal(ham).year
    if _date_sure(yil, 7, 20).toordinal() <= ham <= _date_sure(yil, 8, 31).toordinal():
        return _date_sure(yil, 9, 7).toordinal()
    return ham


def perform(request):
    _sure_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    b_yer = sutun_yeri(sutunlar, _sure_ad(request["start_column"]))
    m_yer = sutun_yeri(sutunlar, _sure_ad(request["amount_column"]))
    u_yer = sutun_yeri(sutunlar, _sure_ad(request["unit_column"]))
    if len({b_yer, m_yer, u_yer}) != 3:
        raise ValueError("girdi sutunlari ayni")
    son_adi, uzatma_adi = _sure_ad(request["deadline_column"]), _sure_ad(request["extension_column"])
    yeni_sutun(sutunlar, son_adi)
    yeni_sutun(sutunlar, uzatma_adi)
    if son_adi == uzatma_adi:
        raise ValueError("cikti adlari ayni")

    tatil_listesi = request["holidays"]
    if not isinstance(tatil_listesi, list):
        raise ValueError("holidays dizi degil")
    tatiller = set()
    for metin in tatil_listesi:
        if not isinstance(metin, str):
            raise ValueError("tatil dizgi degil")
        if metin in tatiller:
            raise ValueError("yinelenen tatil")
        _sure_tarih(metin)
        tatiller.add(metin)
    tatil_gunleri = {_sure_tarih(metin) for metin in tatiller}
    adli = request["judicial_recess"]
    if not isinstance(adli, bool):
        raise ValueError("judicial_recess boolean degil")

    yeni = []
    for satir in satirlar:
        baslangic = _sure_tarih(satir[b_yer])
        miktar = _sure_miktar(satir[m_yer])
        birim = satir[u_yer]
        if birim not in _SURE_BIRIMLER:
            raise ValueError("birim degil")
        ham = _sure_ham(baslangic, miktar, birim)
        son = _sure_adli_tatil(ham) if adli else ham
        while (son - 1) % 7 >= 5 or son in tatil_gunleri:  # 0001-01-01 pazartesi; 5 cumartesi, 6 pazar
            son += 1
            if son > _SURE_EN_BUYUK:
                raise ValueError("aralik disi")
        yeni.append(satir + [_date_sure.fromordinal(son).isoformat(), str(son - ham)])
    return {"table": {"columns": sutunlar + [son_adi, uzatma_adi], "rows": yeni}}
