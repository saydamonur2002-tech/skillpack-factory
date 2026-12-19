from fractions import Fraction as _TwrKesir

_TWR_ALANLAR = ("table", "period_column", "begin_column", "end_column", "flow_column",
                "period_return_column", "cumulative_return_column", "decimals")


def _twr_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_TWR_ALANLAR):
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


def _twr_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _twr_kesir(metin):
    """Ondalık metin → kesin kesir; desen tablo.py'deki ONDALIK_DESENI."""
    if not isinstance(metin, str) or not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("ondalik degil")
    return _TwrKesir(metin)


def _twr_yaz(deger, basamak):
    """Kesin kesir → half_up (sıfırdan uzağa) ile tam `basamak` kesir basamaklı metin; -0 yazılmaz."""
    olcekli = deger * 10 ** basamak
    mutlak = abs(olcekli)
    tam = (mutlak.numerator * 2 + mutlak.denominator) // (mutlak.denominator * 2)  # floor(|x| + 1/2)
    isaret = "-" if olcekli < 0 and tam != 0 else ""
    rakamlar = str(tam)
    if basamak:
        rakamlar = rakamlar.rjust(basamak + 1, "0")
        metin = isaret + rakamlar[:-basamak] + "." + rakamlar[-basamak:]
    else:
        metin = isaret + rakamlar
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _twr_istek_denetle(request)
    basamak = request["decimals"]
    sutunlar, satirlar = tablo_ac(request["table"])
    girdi_adlari = [_twr_ad(request[alan]) for alan in
                    ("period_column", "begin_column", "end_column", "flow_column")]
    if len(set(girdi_adlari)) != len(girdi_adlari):
        raise ValueError("girdi sutunlari ayni")
    d_yer, b_yer, e_yer, a_yer = (sutun_yeri(sutunlar, ad) for ad in girdi_adlari)
    r_adi = _twr_ad(request["period_return_column"])
    c_adi = _twr_ad(request["cumulative_return_column"])
    yeni_sutun(sutunlar, r_adi)
    yeni_sutun(sutunlar, c_adi)
    if r_adi == c_adi:
        raise ValueError("cikti adlari ayni")

    gorulen = set()  # yalnız üyelik denetimi; yineleme sırasına dayanılmaz
    carpan = _TwrKesir(1)
    yeni = []
    for satir in satirlar:
        kimlik = satir[d_yer]
        if kimlik == "" or kimlik in gorulen:
            raise ValueError("donem kimligi bos ya da yinelenen")
        gorulen.add(kimlik)
        bas, son, akis = _twr_kesir(satir[b_yer]), _twr_kesir(satir[e_yer]), _twr_kesir(satir[a_yer])
        if bas < 0 or son < 0:
            raise ValueError("deger eksi")
        taban = bas + akis
        if taban <= 0:
            raise ValueError("B + A sifir ya da eksi")
        oran = son / taban  # 1 + r
        carpan *= oran
        yeni.append(satir + [_twr_yaz(oran - 1, basamak), _twr_yaz(carpan - 1, basamak)])
    return {"table": {"columns": sutunlar + [r_adi, c_adi], "rows": yeni}}
