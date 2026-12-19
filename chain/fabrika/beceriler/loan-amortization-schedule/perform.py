from fractions import Fraction as _LA_Kesir

_LA_ALANLAR = ("table", "loan_id_column", "principal_column", "rate_column", "periods_column", "decimals")
_LA_SABIT_ADLAR = ("period", "payment", "interest", "principal_paid", "balance")
_LA_EN_COK_SATIR = 6000
_LA_EN_COK_VADE = 600
_LA_KIMLIK_UZUNLUGU = 64


def _la_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_LA_ALANLAR):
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
        raise ValueError("decimals")


def _la_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _la_kesir(metin):
    return _LA_Kesir(ondalik(metin))


def _la_yuvarla(deger, olcek):
    """Kesin değer (≥ 0) → 10^-d biriminde tam sayı; tam yarıda sıfırdan uzağa (half_up)."""
    if deger < 0:
        raise ValueError("negatif yuvarlama")
    return (deger * olcek + _LA_Kesir(1, 2)).__floor__()


def _la_yaz(birim, basamak, olcek):
    """10^-d birimindeki tam sayı (≥ 0) → tam `basamak` kesir basamaklı metin; 32 tam basamak sınırı."""
    if birim < 0:
        raise ValueError("negatif cikis")
    tam, kesir = divmod(birim, olcek)
    if tam >= 10 ** 32:
        raise ValueError("32 tam basamak asildi")
    if basamak == 0:
        return str(tam)
    return f"{tam}.{kesir:0{basamak}d}"


def _la_plan(kimlik, anapara, oran, vade, basamak, olcek):
    """Bir kredinin satırları; anapara 10^-d biriminde tam sayı, oran Fraction, vade int."""
    if oran == 0:
        taksit = _la_yuvarla(_LA_Kesir(anapara, olcek) / vade, olcek)
    else:
        kuvvet = (1 + oran) ** vade
        taksit = _la_yuvarla(_LA_Kesir(anapara, olcek) * oran * kuvvet / (kuvvet - 1), olcek)
    satirlar = []
    kalan = anapara
    for donem in range(1, vade + 1):
        faiz = 0 if oran == 0 else _la_yuvarla(_LA_Kesir(kalan, olcek) * oran, olcek)
        if donem < vade:
            odeme = taksit
            pay = taksit - faiz
            kalan = kalan - pay
            if kalan < 0:
                raise ValueError("negatif kalan")
        else:
            pay = kalan
            odeme = faiz + kalan
            kalan = 0
        satirlar.append([kimlik, str(donem), _la_yaz(odeme, basamak, olcek), _la_yaz(faiz, basamak, olcek),
                         _la_yaz(pay, basamak, olcek), _la_yaz(kalan, basamak, olcek)])
    return satirlar


def perform(request):
    _la_istek_denetle(request)
    basamak = request["decimals"]
    olcek = 10 ** basamak
    sutunlar, satirlar = tablo_ac(request["table"])
    kimlik_adi = _la_ad(request["loan_id_column"])
    adlar = [kimlik_adi, _la_ad(request["principal_column"]), _la_ad(request["rate_column"]),
             _la_ad(request["periods_column"])]
    if len(set(adlar)) != len(adlar):
        raise ValueError("ayni sutun adi")
    if kimlik_adi in _LA_SABIT_ADLAR:
        raise ValueError("kimlik sutunu sabit adla cakisiyor")
    k_yer, p_yer, i_yer, n_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)

    krediler = []
    gorulen = set()
    toplam = 0
    for satir in satirlar:
        kimlik = satir[k_yer]
        if not kimlik or len(kimlik) > _LA_KIMLIK_UZUNLUGU:
            raise ValueError("kimlik")
        if kimlik in gorulen:
            raise ValueError("yinelenen kimlik")
        gorulen.add(kimlik)
        anapara = _la_kesir(satir[p_yer])
        if anapara <= 0:
            raise ValueError("anapara pozitif degil")
        olcekli = anapara * olcek
        if olcekli.denominator != 1:
            raise ValueError("anapara basamak fazlasi")
        oran = _la_kesir(satir[i_yer])
        if not 0 <= oran <= 1:
            raise ValueError("oran aralik disi")
        vade = _la_kesir(satir[n_yer])
        if vade.denominator != 1 or not 1 <= vade <= _LA_EN_COK_VADE:
            raise ValueError("vade")
        toplam += int(vade)
        if toplam > _LA_EN_COK_SATIR:
            raise ValueError("toplam satir siniri")
        krediler.append((kimlik, int(olcekli), oran, int(vade)))

    yeni = []
    for kimlik, anapara, oran, vade in krediler:
        yeni.extend(_la_plan(kimlik, anapara, oran, vade, basamak, olcek))
    return {"table": {"columns": [kimlik_adi] + list(_LA_SABIT_ADLAR), "rows": yeni}}
