import re as _sc_re
from datetime import date as _sc_tarih

_SC_ZAMAN_DESENI = _sc_re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}")
_SC_SABIT_ADLAR = ("job_a", "job_b", "overlap_start", "overlap_end", "overlap_minutes")


def _sc_istek_denetle(request, alanlar):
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


def _sc_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _sc_dakika(metin):
    """YYYY-MM-DD HH:MM → mutlak dakika (proleptik Gregoryen, yıl 0001–9999); desen önce denetlenir."""
    if not isinstance(metin, str) or not _SC_ZAMAN_DESENI.fullmatch(metin):
        raise ValueError("zaman degil")
    gun = _sc_tarih(int(metin[0:4]), int(metin[5:7]), int(metin[8:10]))  # yıl 0 ya da olmayan gün → ValueError
    saat, dakika = int(metin[11:13]), int(metin[14:16])
    if saat > 23 or dakika > 59:
        raise ValueError("saat ya da dakika disi")
    return gun.toordinal() * 1440 + saat * 60 + dakika


def perform(request):
    _sc_istek_denetle(request, ("table", "resource_column", "job_column", "start_column", "end_column"))
    kaynak_adi = _sc_ad(request["resource_column"])
    adlar = [kaynak_adi, _sc_ad(request["job_column"]), _sc_ad(request["start_column"]),
             _sc_ad(request["end_column"])]
    if len(set(adlar)) != 4:
        raise ValueError("sutun adlari ayni")
    if kaynak_adi in _SC_SABIT_ADLAR:
        raise ValueError("kaynak sutunu sabit adla ayni")
    sutunlar, satirlar = tablo_ac(request["table"])
    k_yer, i_yer, b_yer, s_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)

    isler = []  # (kaynak, iş, başlangıç dk, bitiş dk, başlangıç metni, bitiş metni)
    gorulen_is = set()
    gruplar = {}  # kaynak → satır sıra numaraları (tablo sırasıyla)
    for satir in satirlar:
        kaynak, is_kimligi = satir[k_yer], satir[i_yer]
        if kaynak == "" or is_kimligi == "":
            raise ValueError("bos hucre")
        if is_kimligi in gorulen_is:
            raise ValueError("yinelenen is")
        gorulen_is.add(is_kimligi)
        bas, bit = _sc_dakika(satir[b_yer]), _sc_dakika(satir[s_yer])
        if not bas < bit:
            raise ValueError("baslangic bitisten once degil")
        gruplar.setdefault(kaynak, []).append(len(isler))
        isler.append((kaynak, is_kimligi, bas, bit, satir[b_yer], satir[s_yer]))

    ciftler = []
    for sira in gruplar.values():
        for x, i in enumerate(sira):
            a = isler[i]
            for j in sira[x + 1:]:
                b = isler[j]
                if a[2] < b[3] and b[2] < a[3]:
                    ciftler.append((i, j))
    ciftler.sort()

    yeni = []
    for i, j in ciftler:
        a, b = isler[i], isler[j]
        bas_dk, bas_metin = (a[2], a[4]) if a[2] >= b[2] else (b[2], b[4])
        bit_dk, bit_metin = (a[3], a[5]) if a[3] <= b[3] else (b[3], b[5])
        yeni.append([a[0], a[1], b[1], bas_metin, bit_metin, str(bit_dk - bas_dk)])
    return {"table": {"columns": [kaynak_adi] + list(_SC_SABIT_ADLAR), "rows": yeni}}
