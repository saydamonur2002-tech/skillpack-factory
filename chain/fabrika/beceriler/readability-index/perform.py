from fractions import Fraction

_RI_SESLI = frozenset("aeıioöuüâîûAEIİOÖUÜÂÎÛ")
_RI_HARF = frozenset("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
                     "çğıöşüÇĞİÖŞÜâîûÂÎÛ")
_RI_RAKAM = frozenset("0123456789")
_RI_KELIME_KARAKTERI = _RI_HARF | _RI_RAKAM
_RI_AYIRICI = frozenset(" \t\n\r\u00a0")
_RI_CUMLE_SONU = frozenset(".!?\u2026")
_RI_YENI_ADLAR = ("syllables", "words", "sentences", "atesman_score")
_RI_SABIT_A = Fraction(198825, 1000)
_RI_SABIT_B = Fraction(40175, 1000)
_RI_SABIT_C = Fraction(261, 100)


def _ri_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != {"table", "text_column", "decimals"}:
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    if not isinstance(request["text_column"], str) or not request["text_column"]:
        raise ValueError("sutun adi")


def _ri_birlesik_var(metin):
    return any(0x300 <= ord(k) <= 0x36F for k in metin)


def _ri_say(metin):
    """(hece, kelime, cümle); kapalı karakter kümeleriyle, soldan sağa tek tarama."""
    hece = sum(1 for k in metin if k in _RI_SESLI)
    kelime = 0
    parca_kelime = False  # içinde bulunulan ayırıcısız parçada harf/rakam görüldü mü
    cumle = 0
    cumle_acik = False  # son cümle sınırından beri harf/rakam görüldü mü
    for k in metin:
        if k in _RI_AYIRICI:
            if parca_kelime:
                kelime += 1
            parca_kelime = False
        elif k in _RI_KELIME_KARAKTERI:
            parca_kelime = True
            cumle_acik = True
        if k in _RI_CUMLE_SONU and cumle_acik:
            cumle += 1
            cumle_acik = False
    if parca_kelime:
        kelime += 1
    if cumle_acik:
        cumle += 1
    return hece, kelime, cumle


def _ri_tam_yaz(sayi):
    metin = str(sayi)
    if len(metin) > 32:
        raise ValueError("aralik disi")
    return metin


def _ri_puan_yaz(deger, basamak):
    """Kesin kesir → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; -0 yazılmaz; 32 tam basamak sınırı."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + Fraction(1, 2)).__floor__()
    isaret = "-" if deger < 0 and birim != 0 else ""
    tam, kesir = divmod(birim, olcek)
    if len(str(tam)) > 32:
        raise ValueError("aralik disi")
    return f"{isaret}{tam}.{kesir:0{basamak}d}" if basamak else f"{isaret}{tam}"


def perform(request):
    _ri_istek_denetle(request)
    basamak = request["decimals"]
    sutunlar, satirlar = tablo_ac(request["table"])
    for ad in _RI_YENI_ADLAR:  # yeni yazılacak sütunlar tabloda yoktur (satır olmasa da)
        yeni_sutun(sutunlar, ad)
    m_yer = sutun_yeri(sutunlar, request["text_column"])
    if any(_ri_birlesik_var(satir[m_yer]) for satir in satirlar):
        raise ValueError("birlesik isaret")

    yeni = []
    for satir in satirlar:
        hece, kelime, cumle = _ri_say(satir[m_yer])
        if kelime == 0:
            puan = ""
        else:
            puan = _ri_puan_yaz(_RI_SABIT_A - _RI_SABIT_B * Fraction(hece, kelime)
                                - _RI_SABIT_C * Fraction(kelime, cumle), basamak)
        yeni.append(satir + [_ri_tam_yaz(hece), _ri_tam_yaz(kelime), _ri_tam_yaz(cumle), puan])
    return {"table": {"columns": sutunlar + list(_RI_YENI_ADLAR), "rows": yeni}}
