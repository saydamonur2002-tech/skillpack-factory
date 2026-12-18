import re as _dep_re
from fractions import Fraction

_DEP_ALANLAR = ("table", "asset_column", "cost_column", "salvage_column", "life_column", "method_column",
                "db_factor", "decimals")
_DEP_CIKIS = ["asset", "year", "opening", "depreciation", "accumulated", "closing"]
_DEP_OMUR_DESENI = _dep_re.compile(r"[1-9][0-9]{0,2}")
_DEP_BOSLUKLAR = frozenset(" \t\n\r")
_DEP_AZAMI_SATIR = 10000
_DEP_TAM_SINIRI = 10 ** 32


def _dep_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_DEP_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _dep_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _dep_kesir(metin):
    """Ondalık metin → kesin Fraction (desen tablo.ondalik ile denetlenir; -0 sıfırdır)."""
    return Fraction(ondalik(metin))


def _dep_yukari(deger, basamak):
    """half_up: `basamak` kesir basamağına, tam yarıda sıfırdan uzağa; kesin Fraction döner."""
    olcek = 10 ** basamak
    if deger < 0:
        return -_dep_yukari(-deger, basamak)
    return Fraction((deger * olcek + Fraction(1, 2)).__floor__(), olcek)


def _dep_yaz(deger, basamak):
    """Yazılmış (basamağa oturmuş) kesin değer → tam `basamak` kesir basamaklı metin; -0 yok, 32 tam basamak sınırı."""
    olcek = 10 ** basamak
    birim = deger * olcek
    if birim.denominator != 1:
        raise ValueError("basamaga oturmamis deger")
    birim = birim.numerator
    isaret = "-" if birim < 0 else ""
    birim = abs(birim)
    tam, kesir = divmod(birim, olcek)
    if tam >= _DEP_TAM_SINIRI:
        raise ValueError("32 tam basamak asildi")
    return f"{isaret}{tam}.{kesir:0{basamak}d}" if basamak else f"{isaret}{tam}"


def perform(request):
    _dep_istek_denetle(request)
    adlar = [_dep_ad(request[alan]) for alan in _DEP_ALANLAR[1:6]]
    if len(set(adlar)) != len(adlar):
        raise ValueError("sutun adlari ayni")

    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    carpan = _dep_kesir(request["db_factor"])
    if not 1 <= carpan <= 3:
        raise ValueError("db_factor aralik disi")

    sutunlar, satirlar = tablo_ac(request["table"])
    k_yer, c_yer, s_yer, l_yer, y_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)

    varliklar, gorulen, toplam_yil = [], set(), 0
    for satir in satirlar:
        kimlik = satir[k_yer]
        if kimlik == "" or all(h in _DEP_BOSLUKLAR for h in kimlik):
            raise ValueError("bos kimlik")
        if kimlik in gorulen:
            raise ValueError("yinelenen kimlik")
        gorulen.add(kimlik)
        maliyet = _dep_kesir(satir[c_yer])
        if not maliyet > 0:
            raise ValueError("maliyet pozitif degil")
        hurda = _dep_kesir(satir[s_yer])
        if not 0 <= hurda <= maliyet:
            raise ValueError("hurda aralik disi")
        omur_metni = satir[l_yer]
        if not _DEP_OMUR_DESENI.fullmatch(omur_metni):
            raise ValueError("omur deseni")
        omur = int(omur_metni)
        if not 1 <= omur <= 100:
            raise ValueError("omur aralik disi")
        yontem = satir[y_yer]
        if yontem not in ("SL", "DB"):
            raise ValueError("bilinmeyen yontem")
        toplam_yil += omur
        if toplam_yil > _DEP_AZAMI_SATIR:
            raise ValueError("cikis satiri siniri")
        varliklar.append((kimlik, maliyet, hurda, omur, yontem))

    yeni = []
    for kimlik, maliyet, hurda, omur, yontem in varliklar:
        c_w, s_w = _dep_yukari(maliyet, basamak), _dep_yukari(hurda, basamak)
        _dep_yaz(c_w, basamak)  # en büyük yazılan değer C_w; sınırı aşarsa bütün girdi geçersiz
        sl_ham = (c_w - s_w) / omur
        acilis, birikmis = c_w, Fraction(0)
        for yil in range(1, omur + 1):
            if yil < omur:
                ham = sl_ham if yontem == "SL" else acilis * carpan / omur
                pay = min(_dep_yukari(ham, basamak), acilis - s_w)
            else:
                pay = acilis - s_w
            kapanis = acilis - pay
            birikmis += pay
            yeni.append([kimlik, str(yil), _dep_yaz(acilis, basamak), _dep_yaz(pay, basamak),
                         _dep_yaz(birikmis, basamak), _dep_yaz(kapanis, basamak)])
            acilis = kapanis
    return {"table": {"columns": list(_DEP_CIKIS), "rows": yeni}}
