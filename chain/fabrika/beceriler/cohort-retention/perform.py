import re as _re_kr
from fractions import Fraction as _Fraction_kr

_KR_DONEM_DESENI = _re_kr.compile(r"[0-9]{4}-(?:0[1-9]|1[0-2])")
_KR_CIKIS_ADLARI = ["cohort", "period_index", "cohort_size", "active_customers", "retention"]
_KR_SATIR_SINIRI = 10000


def _kr_istek_denetle(request, alanlar):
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


def _kr_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _kr_ay(metin):
    """YYYY-MM → ay sırası i = YYYY × 12 + (MM − 1); desen ve yıl 0001–9999 denetlenir."""
    if not isinstance(metin, str) or not _KR_DONEM_DESENI.fullmatch(metin):
        raise ValueError("donem degil")
    yil = int(metin[0:4])
    if yil < 1:
        raise ValueError("yil 0000")
    return yil * 12 + int(metin[5:7]) - 1


def _kr_ay_yaz(sira):
    return f"{sira // 12:04d}-{sira % 12 + 1:02d}"


def _kr_oran_yaz(oran, basamak):
    """Kesin oran (0–1) → `basamak` kesir basamağı, tam yarıda yukarı; basamak 0 ise nokta yok."""
    olcek = 10 ** basamak
    birim = (oran * olcek + _Fraction_kr(1, 2)).__floor__()
    if basamak == 0:
        return str(birim)
    return f"{birim // olcek}.{birim % olcek:0{basamak}d}"


def perform(request):
    _kr_istek_denetle(request, ("table", "customer_column", "period_column", "decimals"))
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    sutunlar, satirlar = tablo_ac(request["table"])
    musteri_adi, donem_adi = _kr_ad(request["customer_column"]), _kr_ad(request["period_column"])
    if musteri_adi == donem_adi:
        raise ValueError("ayni sutun")
    m_yer = sutun_yeri(sutunlar, musteri_adi)
    d_yer = sutun_yeri(sutunlar, donem_adi)

    aylar = {}  # müşteri → görüldüğü ay sıraları kümesi
    for satir in satirlar:
        musteri = satir[m_yer]
        if musteri == "" or musteri.isspace():
            raise ValueError("bos musteri")
        aylar.setdefault(musteri, set()).add(_kr_ay(satir[d_yer]))
    if not aylar:
        return {"table": {"columns": list(_KR_CIKIS_ADLARI), "rows": []}}

    son = max(max(kume) for kume in aylar.values())
    boyut, etkin = {}, {}  # kohort → S(c); (kohort, ay) → etkin müşteri sayısı
    for kume in aylar.values():
        kohort = min(kume)
        boyut[kohort] = boyut.get(kohort, 0) + 1
        for ay in kume:
            etkin[(kohort, ay)] = etkin.get((kohort, ay), 0) + 1
    kohortlar = sorted(boyut)
    if sum(son - kohort + 1 for kohort in kohortlar) > _KR_SATIR_SINIRI:
        raise ValueError("cikti satir siniri")

    yeni = []
    for kohort in kohortlar:
        s = boyut[kohort]
        for k in range(son - kohort + 1):
            a = etkin.get((kohort, kohort + k), 0)
            yeni.append([_kr_ay_yaz(kohort), str(k), str(s), str(a), _kr_oran_yaz(_Fraction_kr(a, s), basamak)])
    return {"table": {"columns": list(_KR_CIKIS_ADLARI), "rows": yeni}}
