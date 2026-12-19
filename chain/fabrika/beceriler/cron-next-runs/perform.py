import re as _cnr_re

_CNR_OGE = _cnr_re.compile(r"(\*|[0-9]+(?:-[0-9]+)?)(?:/([0-9]+))?")
_CNR_AN = _cnr_re.compile(r"([0-9]{4})-([0-9]{2})-([0-9]{2})T([0-9]{2}):([0-9]{2})")
# (en küçük, en büyük): dakika, saat, ayın günü, ay, haftanın günü (0 ve 7 pazar)
_CNR_ARALIK = ((0, 59), (0, 23), (1, 31), (1, 12), (0, 7))
_CNR_ARAMA_YILI = 400
_CNR_AY_GUNU = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)


def _cnr_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != {"expression", "start", "count"}:
        raise ValueError("istek alanlari")
    if not isinstance(request["expression"], str) or not isinstance(request["start"], str):
        raise ValueError("metin alanlar")
    sayi = request["count"]
    if isinstance(sayi, bool) or not isinstance(sayi, int) or not 1 <= sayi <= 100:
        raise ValueError("count")


def _cnr_artik(yil):
    return yil % 4 == 0 and (yil % 100 != 0 or yil % 400 == 0)


def _cnr_ay_uzunlugu(yil, ay):
    return 29 if ay == 2 and _cnr_artik(yil) else _CNR_AY_GUNU[ay - 1]


def _cnr_haftanin_gunu(yil, ay, gun):
    """Proleptik Gregoryen; 0 pazar … 6 cumartesi (Sakamoto yöntemi)."""
    kayma = (0, 3, 2, 5, 0, 3, 5, 1, 4, 6, 2, 4)
    if ay < 3:
        yil -= 1
    return (yil + yil // 4 - yil // 100 + yil // 400 + kayma[ay - 1] + gun) % 7


def _cnr_alan(metin, en_kucuk, en_buyuk):
    """Bir alanın değer kümesi; sözdizimi ya da aralık kurala uymazsa ValueError."""
    degerler = set()
    for oge in metin.split(","):
        eslesme = _CNR_OGE.fullmatch(oge)
        if eslesme is None:
            raise ValueError("alan sozdizimi")
        govde, adim_metni = eslesme.group(1), eslesme.group(2)
        if govde == "*":
            bas, son = en_kucuk, en_buyuk
        elif "-" in govde:
            a, b = (int(p) for p in govde.split("-"))
            if not (en_kucuk <= a <= en_buyuk and en_kucuk <= b <= en_buyuk) or a > b:
                raise ValueError("aralik")
            bas, son = a, b
        else:
            n = int(govde)
            if not en_kucuk <= n <= en_buyuk:
                raise ValueError("aralik")
            bas, son = n, (en_buyuk if adim_metni is not None else n)
        adim = 1
        if adim_metni is not None:
            adim = int(adim_metni)
            # s ≥ 1 ve "sayılar alan aralığında": adım da alanın en büyük değerini aşamaz.
            if not (1 <= adim and en_kucuk <= adim <= en_buyuk):
                raise ValueError("adim")
        degerler.update(range(bas, son + 1, adim))
    return degerler


def _cnr_ifade(ifade):
    alanlar = ifade.split(" ")
    if len(alanlar) != 5:
        raise ValueError("bes alan")
    kumeler = [_cnr_alan(metin, *_CNR_ARALIK[i]) for i, metin in enumerate(alanlar)]
    haftanin = kumeler[4]
    if 7 in haftanin:
        haftanin = (haftanin - {7}) | {0}
    yildizli = alanlar[2].startswith("*") or alanlar[4].startswith("*")
    return (sorted(kumeler[0]), sorted(kumeler[1]), kumeler[2], sorted(kumeler[3]), haftanin, yildizli)


def _cnr_an(metin):
    eslesme = _CNR_AN.fullmatch(metin)
    if eslesme is None:
        raise ValueError("start bicimi")
    yil, ay, gun, saat, dakika = (int(p) for p in eslesme.groups())
    if not (1 <= yil <= 9999 and 1 <= ay <= 12 and 1 <= gun <= _cnr_ay_uzunlugu(yil, ay)
            and 0 <= saat <= 23 and 0 <= dakika <= 59):
        raise ValueError("start degeri")
    return yil, ay, gun, saat, dakika


def perform(request):
    _cnr_istek_denetle(request)
    dakikalar, saatler, ay_gunleri, aylar, hafta_gunleri, yildizli = _cnr_ifade(request["expression"])
    y0, a0, g0, s0, d0 = _cnr_an(request["start"])
    adet = request["count"]
    son_yil = min(y0 + _CNR_ARAMA_YILI - 1, 9999)
    sonuc = []
    for yil in range(y0, son_yil + 1):
        for ay in aylar:
            if yil == y0 and ay < a0:
                continue
            ilk_gun = g0 if (yil == y0 and ay == a0) else 1
            hg = _cnr_haftanin_gunu(yil, ay, ilk_gun)
            for gun in range(ilk_gun, _cnr_ay_uzunlugu(yil, ay) + 1):
                if yildizli:
                    uyar = gun in ay_gunleri and hg in hafta_gunleri
                else:
                    uyar = gun in ay_gunleri or hg in hafta_gunleri
                hg = (hg + 1) % 7
                if not uyar:
                    continue
                ilk = yil == y0 and ay == a0 and gun == g0
                for saat in saatler:
                    if ilk and saat < s0:
                        continue
                    for dakika in dakikalar:
                        if ilk and saat == s0 and dakika <= d0:
                            continue
                        sonuc.append("%04d-%02d-%02dT%02d:%02d" % (yil, ay, gun, saat, dakika))
                        if len(sonuc) == adet:
                            return {"runs": sonuc}
    return {"runs": sonuc}
