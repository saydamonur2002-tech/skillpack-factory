from fractions import Fraction as _Fraction_eb

_EB_ALANLAR = ("table", "traffic_column", "target_column", "decimals", "channels_column", "blocking_column")
_EB_UST_KANAL = 2000
_EB_UST_TRAFIK = _Fraction_eb(1000)


def _eb_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_EB_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _eb_ad(deger):
    """Boş olmayan, en az bir boşluk dışı karakter içeren ad; kırpılmaz."""
    if not isinstance(deger, str) or not deger or deger.isspace():
        raise ValueError("sutun adi")
    return deger


def _eb_kesir(metin):
    """Ondalık metin → kesin kesir (desen tablo.ondalik ile denetlenir)."""
    return _Fraction_eb(ondalik(metin))


def _eb_kanal(trafik, hedef):
    """B(N) ≤ hedef olan en küçük N ≥ 1 ve B(N) kesin değeri.

    A = p/q, hedef = r/s. I(n) = X(n) / p^n ile X(0) = 1, X(n) = p^n + n·q·X(n−1) (tam sayılar);
    koşul I(N) ≥ 1/hedef ⇔ X(N)·r ≥ s·p^N; B(N) = p^N / X(N).
    """
    p, q = trafik.numerator, trafik.denominator
    r, s = hedef.numerator, hedef.denominator
    x, kuvvet = 1, 1
    for n in range(1, _EB_UST_KANAL + 1):
        kuvvet *= p
        x = kuvvet + n * q * x
        if x * r >= s * kuvvet:
            return n, _Fraction_eb(kuvvet, x)
    raise ValueError("kanal ust siniri asildi")


def _eb_yuvarla_yaz(deger, basamak):
    """Pozitif kesri basamak kesir basamağına half_up ile yuvarlayıp tam basamakla yazar."""
    olcek = 10 ** basamak
    bolum, kalan = divmod(deger.numerator * olcek, deger.denominator)
    if 2 * kalan >= deger.denominator:
        bolum += 1
    if basamak == 0:
        return str(bolum)
    tam, kesir = divmod(bolum, olcek)
    return "%d.%0*d" % (tam, basamak, kesir)


def perform(request):
    _eb_istek_denetle(request)
    trafik_adi, hedef_adi = _eb_ad(request["traffic_column"]), _eb_ad(request["target_column"])
    kanal_adi, bloklama_adi = _eb_ad(request["channels_column"]), _eb_ad(request["blocking_column"])
    if trafik_adi == hedef_adi:
        raise ValueError("girdi sutunlari ayni")
    if kanal_adi == bloklama_adi:
        raise ValueError("cikti sutunlari ayni")
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")
    sutunlar, satirlar = tablo_ac(request["table"])
    a_yer = sutun_yeri(sutunlar, trafik_adi)
    t_yer = sutun_yeri(sutunlar, hedef_adi)
    yeni_sutun(sutunlar, kanal_adi)
    yeni_sutun(sutunlar, bloklama_adi)
    yeni = []
    for satir in satirlar:
        trafik, hedef = _eb_kesir(satir[a_yer]), _eb_kesir(satir[t_yer])
        if not 0 < trafik <= _EB_UST_TRAFIK:
            raise ValueError("trafik aralik disi")
        if not 0 < hedef < 1:
            raise ValueError("hedef aralik disi")
        kanal, bloklama = _eb_kanal(trafik, hedef)
        yeni.append(satir + [str(kanal), _eb_yuvarla_yaz(bloklama, basamak)])
    return {"table": {"columns": sutunlar + [kanal_adi, bloklama_adi], "rows": yeni}}
