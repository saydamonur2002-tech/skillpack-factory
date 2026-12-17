import re as _re_rfm
from datetime import date as _date_rfm

_RFM_TARIH_DESENI = _re_rfm.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_RFM_ALANLAR = ("table", "customer_column", "date_column", "amount_column", "as_of", "r_edges", "f_edges",
                "m_edges", "decimals")
_RFM_CIKIS = ["customer", "recency_days", "frequency", "monetary", "r_score", "f_score", "m_score", "rfm"]


def _rfm_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_RFM_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _rfm_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _rfm_gun(metin):
    """YYYY-MM-DD → proleptik Gregoryen gün sırası (yıl 0001–9999); desen önce denetlenir."""
    if not isinstance(metin, str) or not _RFM_TARIH_DESENI.fullmatch(metin):
        raise ValueError("tarih degil")
    return _date_rfm(int(metin[0:4]), int(metin[5:7]), int(metin[8:10])).toordinal()  # yıl 0, olmayan gün → ValueError


def _rfm_esikler(liste):
    """1–8 öğeli, ondalık metin, sayısal değerce kesin artan eşik listesi → Decimal listesi."""
    if not isinstance(liste, list) or not 1 <= len(liste) <= 8:
        raise ValueError("esik listesi")
    degerler = [ondalik(oge) for oge in liste]
    if any(not onceki < sonraki for onceki, sonraki in zip(degerler, degerler[1:])):
        raise ValueError("esikler kesin artan degil")
    return degerler


def perform(request):
    _rfm_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    m_adi = _rfm_ad(request["customer_column"])
    t_adi = _rfm_ad(request["date_column"])
    a_adi = _rfm_ad(request["amount_column"])
    if len({m_adi, t_adi, a_adi}) != 3:
        raise ValueError("ayni sutun")
    m_yer = sutun_yeri(sutunlar, m_adi)
    t_yer = sutun_yeri(sutunlar, t_adi)
    a_yer = sutun_yeri(sutunlar, a_adi)
    referans = _rfm_gun(request["as_of"])
    r_esik = _rfm_esikler(request["r_edges"])
    f_esik = _rfm_esikler(request["f_edges"])
    m_esik = _rfm_esikler(request["m_edges"])
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")

    musteriler = {}  # müşteri → [en geç gün sırası, satır sayısı, kesin tutar toplamı]
    for satir in satirlar:
        musteri = satir[m_yer]
        if musteri == "" or musteri.isspace():
            raise ValueError("bos musteri")
        gun = _rfm_gun(satir[t_yer])
        if gun > referans:
            raise ValueError("tarih as_of'tan sonra")
        tutar = ondalik(satir[a_yer])
        if tutar < 0:
            raise ValueError("eksi tutar")
        kayit = musteriler.get(musteri)
        if kayit is None:
            musteriler[musteri] = [gun, 1, BAGLAM.add(Decimal(0), tutar)]
        else:
            kayit[0] = max(kayit[0], gun)
            kayit[1] += 1
            kayit[2] = BAGLAM.add(kayit[2], tutar)

    yeni = []
    for musteri in sorted(musteriler):  # kod noktası sözlük sırası
        en_gec, sayi, toplam = musteriler[musteri]
        yenilik = referans - en_gec
        parasal = ondalik_yaz(yuvarla(toplam, basamak, "half_up"))  # 32 tam basamağı aşarsa ValueError
        r_puan = 1 + sum(1 for esik in r_esik if yenilik <= esik)
        f_puan = 1 + sum(1 for esik in f_esik if sayi >= esik)
        m_puan = 1 + sum(1 for esik in m_esik if toplam >= esik)  # yuvarlanmamış kesin toplamla
        yeni.append([musteri, str(yenilik), str(sayi), parasal, str(r_puan), str(f_puan), str(m_puan),
                     "%d%d%d" % (r_puan, f_puan, m_puan)])
    return {"table": {"columns": list(_RFM_CIKIS), "rows": yeni}}
