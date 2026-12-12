import re as _re_tts
from datetime import date as _TTS_Gun

_TTS_ALANLAR = ("table", "time_column", "shifts", "shift_column", "shift_day_column")
_TTS_ZAMAN_DESENI = _re_tts.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}(?::[0-9]{2})?")
_TTS_SAAT_DESENI = _re_tts.compile(r"[0-9]{2}:[0-9]{2}")


def _tts_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_TTS_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _tts_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _tts_saat(metin):
    """HH:MM (00:00–23:59) → gün içi dakika."""
    if not isinstance(metin, str) or not _TTS_SAAT_DESENI.fullmatch(metin):
        raise ValueError("saat degil")
    saat, dakika = int(metin[0:2]), int(metin[3:5])
    if saat > 23 or dakika > 59:
        raise ValueError("saat ya da dakika disi")
    return saat * 60 + dakika


def _tts_vardiyalar(liste):
    """[(kod, başlangıç dk, bitiş dk), ...]; örtüşmez ve günün 1440 dakikasını boşluksuz kaplar."""
    if not isinstance(liste, list) or len(liste) < 2:
        raise ValueError("en az iki vardiya")
    vardiyalar, kodlar = [], set()
    kaplama = [0] * 1440
    for vardiya in liste:
        if not isinstance(vardiya, dict) or set(vardiya) != {"code", "start", "end"}:
            raise ValueError("vardiya alanlari")
        kod = vardiya["code"]
        if not isinstance(kod, str) or not kod or kod in kodlar:
            raise ValueError("vardiya kodu")
        kodlar.add(kod)
        bas, bit = _tts_saat(vardiya["start"]), _tts_saat(vardiya["end"])
        if bas == bit:
            raise ValueError("start end'e esit")
        dakika = bas
        while dakika != bit:
            kaplama[dakika] += 1
            dakika = (dakika + 1) % 1440
        vardiyalar.append((kod, bas, bit))
    if any(sayi != 1 for sayi in kaplama):
        raise ValueError("vardiyalar gunu tam kaplamiyor")
    return vardiyalar


def _tts_zaman(metin):
    """Zaman damgası → (gün, gün içi saniye)."""
    if not _TTS_ZAMAN_DESENI.fullmatch(metin):
        raise ValueError("zaman degil")
    gun = _TTS_Gun(int(metin[0:4]), int(metin[5:7]), int(metin[8:10]))  # yıl 0 ya da olmayan gün → ValueError
    saat, dakika = int(metin[11:13]), int(metin[14:16])
    saniye = int(metin[17:19]) if len(metin) == 19 else 0
    if saat > 23 or dakika > 59 or saniye > 59:
        raise ValueError("saat, dakika ya da saniye disi")
    return gun, saat * 3600 + dakika * 60 + saniye


def perform(request):
    _tts_istek_denetle(request)
    vardiyalar = _tts_vardiyalar(request["shifts"])
    sutunlar, satirlar = tablo_ac(request["table"])
    z_yer = sutun_yeri(sutunlar, _tts_ad(request["time_column"]))
    kod_adi, gun_adi = _tts_ad(request["shift_column"]), _tts_ad(request["shift_day_column"])
    yeni_sutun(sutunlar, kod_adi)
    yeni_sutun(sutunlar, gun_adi)
    if kod_adi == gun_adi:
        raise ValueError("cikti adlari ayni")

    yeni = []
    for satir in satirlar:
        gun, saniye = _tts_zaman(satir[z_yer])
        for kod, bas, bit in vardiyalar:
            if bas < bit:
                if bas * 60 <= saniye < bit * 60:
                    vardiya_gunu = gun
                    break
            elif saniye >= bas * 60:
                vardiya_gunu = gun
                break
            elif saniye < bit * 60:  # gece yarısını aşan vardiyanın ertesi gün kısmı
                if gun.toordinal() == 1:
                    raise ValueError("vardiya gunu 0001-01-01 oncesi")
                vardiya_gunu = _TTS_Gun.fromordinal(gun.toordinal() - 1)
                break
        else:
            raise ValueError("vardiya bulunamadi")  # kaplama denetimi sonrası olmaz
        yeni.append(satir + [kod, vardiya_gunu.isoformat()])
    return {"table": {"columns": sutunlar + [kod_adi, gun_adi], "rows": yeni}}
