import re as _re_brm
from datetime import date as _date_brm

_BRM_TARIH_DESENI = _re_brm.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
_BRM_GIRDI_ALANLARI = ("bank_id_column", "bank_date_column", "bank_amount_column",
                       "book_id_column", "book_date_column", "book_amount_column")
_BRM_CIKTI_ALANLARI = ("out_status_column", "out_bank_id_column", "out_book_id_column", "out_bank_date_column",
                       "out_book_date_column", "out_amount_column", "out_day_gap_column")
_BRM_ALANLAR = ("bank", "book", "max_day_gap") + _BRM_GIRDI_ALANLARI + _BRM_CIKTI_ALANLARI


def _brm_tablo_bicimi(tablo):
    """Ortak tablo biçimi: tam olarak columns/rows, her ad ve hücre JSON dizgisi."""
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _brm_metin_ad(deger):
    if not isinstance(deger, str) or not deger or deger.isspace():
        raise ValueError("sutun adi")
    return deger


def _brm_gun(metin):
    """YYYY-MM-DD → proleptik Gregoryen gün sırası; yıl 0001–9999, olmayan gün ValueError."""
    if not _BRM_TARIH_DESENI.fullmatch(metin):
        raise ValueError("tarih degil")
    return _date_brm(int(metin[0:4]), int(metin[5:7]), int(metin[8:10])).toordinal()


def _brm_tutar_yaz(deger):
    """Decimal → en kısa metin: sondaki kesir sıfırları ve boş nokta atılır, -0 yazılmaz."""
    metin = ondalik_yaz(deger)
    if "." in metin:
        metin = metin.rstrip("0").rstrip(".")
    return "0" if metin in ("-0", "") else metin


def _brm_kalemler(tablo, kimlik_adi, tarih_adi, tutar_adi):
    """[(kimlik, tarih metni, gün sırası, tutar Decimal)]; kurala uymayan tek hücre ValueError."""
    sutunlar, satirlar = tablo_ac(tablo)
    adlar = (kimlik_adi, tarih_adi, tutar_adi)
    if any(not isinstance(ad, str) for ad in adlar) or len(set(adlar)) != 3:
        raise ValueError("girdi sutun adlari")
    k_yer, t_yer, m_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)
    kalemler, gorulen = [], set()
    for satir in satirlar:
        kimlik = satir[k_yer]
        if not kimlik or kimlik.isspace() or kimlik in gorulen:
            raise ValueError("gecersiz kimlik")
        gorulen.add(kimlik)
        kalemler.append((kimlik, satir[t_yer], _brm_gun(satir[t_yer]), ondalik(satir[m_yer])))
    return kalemler


def perform(request):
    if not isinstance(request, dict) or set(request) != set(_BRM_ALANLAR):
        raise ValueError("istek alanlari")
    _brm_tablo_bicimi(request["bank"])
    _brm_tablo_bicimi(request["book"])
    aralik = request["max_day_gap"]
    if isinstance(aralik, bool) or not isinstance(aralik, int) or not 0 <= aralik <= 31:
        raise ValueError("max_day_gap")
    cikti_adlari = [_brm_metin_ad(request[alan]) for alan in _BRM_CIKTI_ALANLARI]
    if len(set(cikti_adlari)) != len(cikti_adlari):
        raise ValueError("cikti adlari ayni")
    banka = _brm_kalemler(request["bank"], request["bank_id_column"], request["bank_date_column"],
                          request["bank_amount_column"])
    defter = _brm_kalemler(request["book"], request["book_id_column"], request["book_date_column"],
                           request["book_amount_column"])

    tutara_gore = {}  # Decimal sayısal eşitlikle anahtarlanır (100 = 100.00, -0 = 0); listeler defter sırasında
    for sira, kalem in enumerate(defter):
        tutara_gore.setdefault(kalem[3], []).append(sira)
    eslesmis = [False] * len(defter)

    yeni = []
    for kimlik, tarih, gun, tutar in banka:
        secilen, en_iyi = None, None
        for sira in tutara_gore.get(tutar, ()):
            if eslesmis[sira]:
                continue
            fark = abs(defter[sira][2] - gun)
            if fark <= aralik and (en_iyi is None or fark < en_iyi):  # eşitlikte önce gelen kalır
                secilen, en_iyi = sira, fark
        if secilen is None:
            yeni.append(["bankada_acik", kimlik, "", tarih, "", _brm_tutar_yaz(tutar), ""])
        else:
            eslesmis[secilen] = True
            d_kimlik, d_tarih, d_gun, _ = defter[secilen]
            yeni.append(["eslesti", kimlik, d_kimlik, tarih, d_tarih, _brm_tutar_yaz(tutar), str(d_gun - gun)])
    for sira, (d_kimlik, d_tarih, _, d_tutar) in enumerate(defter):
        if not eslesmis[sira]:
            yeni.append(["defterde_acik", "", d_kimlik, "", d_tarih, _brm_tutar_yaz(d_tutar), ""])
    return {"table": {"columns": cikti_adlari, "rows": yeni}}
