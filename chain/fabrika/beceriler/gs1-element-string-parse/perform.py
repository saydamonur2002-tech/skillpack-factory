_GS1_ALANLAR = ("table", "code_column", "separator", "century",
                "gtin_column", "expiry_column", "batch_column", "serial_column")
_GS1_RAKAMLAR = "0123456789"
_GS1_KUME = frozenset("0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
                      "!\"%&'()*+,-./:;<=>?_")  # 82 karakterlik değişken alan kümesi
_GS1_SIMGE = "]d2"


def _gs1_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_GS1_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _gs1_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _gs1_rakam_mi(metin):
    """Yalnız ASCII 0–9 (Unicode rakamları sayılmaz)."""
    return all(k in _GS1_RAKAMLAR for k in metin)


def _gs1_kontrol_hanesi(ilk13):
    """GS1 mod-10: en sağdaki haneden sola ağırlık 3, 1, 3, 1, …"""
    toplam = 0
    for i, k in enumerate(reversed(ilk13)):
        toplam += int(k) * (3 if i % 2 == 0 else 1)
    return (10 - toplam % 10) % 10


def _gs1_ay_gunu(yil, ay):
    """Proleptik Gregoryen; tam sayı aritmetiği (0000 artık yıldır)."""
    if ay == 2:
        return 29 if (yil % 400 == 0 or (yil % 4 == 0 and yil % 100 != 0)) else 28
    return 30 if ay in (4, 6, 9, 11) else 31


def _gs1_tarih(alti, yuzyil):
    yil = yuzyil * 100 + int(alti[0:2])
    ay, gun = int(alti[2:4]), int(alti[4:6])
    if not 1 <= ay <= 12:
        raise ValueError("gecersiz ay")
    son = _gs1_ay_gunu(yil, ay)
    if gun == 0:
        gun = son
    elif not 1 <= gun <= son:
        raise ValueError("gecersiz gun")
    return f"{yil:04d}-{ay:02d}-{gun:02d}"


def _gs1_ayristir(hucre, ayirici, yuzyil):
    """Ham içerik → (gtin, skt, parti, seri); kurala uymayan her durumda ValueError."""
    metin = hucre[len(_GS1_SIMGE):] if hucre.startswith(_GS1_SIMGE) else hucre
    if metin == "":
        raise ValueError("bos icerik")
    n, ay_uz = len(metin), len(ayirici)
    degerler = {}
    p = 0
    while p < n:
        ai = metin[p:p + 2]
        if ai not in ("01", "17", "10", "21"):
            raise ValueError("bilinmeyen tanimlayici")
        if ai in degerler:
            raise ValueError("yinelenen tanimlayici")
        p += 2
        if ai in ("01", "17"):
            uzunluk = 14 if ai == "01" else 6
            parca = metin[p:p + uzunluk]
            if len(parca) != uzunluk or not _gs1_rakam_mi(parca):
                raise ValueError("sabit alan bicimi")
            if ai == "01":
                if int(parca[13]) != _gs1_kontrol_hanesi(parca[:13]):
                    raise ValueError("kontrol hanesi")
                degerler[ai] = parca
            else:
                degerler[ai] = _gs1_tarih(parca, yuzyil)
            p += uzunluk
            if metin.startswith(ayirici, p):  # isteğe bağlı ayırıcı, bir kez
                p += ay_uz
                if p == n:
                    raise ValueError("sonda ayirici")
        else:
            bit = metin.find(ayirici, p)
            son = n if bit < 0 else bit
            deger = metin[p:son]
            if not 1 <= len(deger) <= 20 or any(k not in _GS1_KUME for k in deger):
                raise ValueError("degisken alan")
            degerler[ai] = deger
            p = son
            if bit >= 0:
                p += ay_uz
                if p == n:
                    raise ValueError("sonda ayirici")
    return [degerler.get(ai, "") for ai in ("01", "17", "10", "21")]


def perform(request):
    _gs1_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    ayirici, yuzyil = request["separator"], request["century"]
    if not isinstance(ayirici, str) or not 1 <= len(ayirici) <= 4 or any(k in _GS1_RAKAMLAR for k in ayirici):
        raise ValueError("gecersiz ayirici")
    if not isinstance(yuzyil, str) or len(yuzyil) != 2 or not _gs1_rakam_mi(yuzyil):
        raise ValueError("gecersiz yuzyil")
    kod_yer = sutun_yeri(sutunlar, _gs1_ad(request["code_column"]))
    yeniler = [_gs1_ad(request[a]) for a in ("gtin_column", "expiry_column", "batch_column", "serial_column")]
    if len(set(yeniler)) != len(yeniler):
        raise ValueError("yeni sutun adlari ayni")
    for ad in yeniler:
        yeni_sutun(sutunlar, ad)
    yy = int(yuzyil)
    yeni = [satir + _gs1_ayristir(satir[kod_yer], ayirici, yy) for satir in satirlar]
    return {"table": {"columns": sutunlar + yeniler, "rows": yeni}}
