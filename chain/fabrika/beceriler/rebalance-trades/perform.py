from fractions import Fraction as _RbKesir

_RB_ALANLAR = ("table", "asset_column", "value_column", "weight_column", "contribution",
               "target_value_column", "trade_column", "side_column", "decimals")


def _rb_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_RB_ALANLAR):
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


def _rb_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _rb_kesir(metin):
    return _RbKesir(ondalik(metin))


def _rb_yuvarla(deger, basamak):
    """Kesin değer → `basamak` kesir basamağına half_up (tam yarıda sıfırdan uzağa); tamsayı birim döner."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + _RbKesir(1, 2)).__floor__()
    return -birim if deger < 0 else birim


def _rb_yaz(birim, basamak):
    """Tamsayı birim → tam `basamak` kesir basamaklı metin; -0 yazılmaz; desene sığmazsa ValueError."""
    isaret = "-" if birim < 0 else ""
    mutlak = abs(birim)
    if basamak == 0:
        metin = f"{isaret}{mutlak}"
    else:
        olcek = 10 ** basamak
        metin = f"{isaret}{mutlak // olcek}.{mutlak % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _rb_istek_denetle(request)
    basamak = request["decimals"]
    katki = _rb_kesir(request["contribution"])
    sutunlar, satirlar = tablo_ac(request["table"])

    girdi_adlari = [_rb_ad(request[a]) for a in ("asset_column", "value_column", "weight_column")]
    if len(set(girdi_adlari)) != 3:
        raise ValueError("girdi sutunlari ayni")
    v_yer, d_yer, w_yer = (sutun_yeri(sutunlar, ad) for ad in girdi_adlari)

    yeni_adlar = [_rb_ad(request[a]) for a in ("target_value_column", "trade_column", "side_column")]
    if len(set(yeni_adlar)) != 3:
        raise ValueError("yeni sutunlar ayni")
    for ad in yeni_adlar:
        yeni_sutun(sutunlar, ad)

    if not satirlar:
        raise ValueError("satirsiz tablo")

    kimlikler = set()
    degerler, agirliklar = [], []
    for satir in satirlar:
        kimlik = satir[v_yer]
        if kimlik == "" or kimlik in kimlikler:
            raise ValueError("gecersiz ya da yinelenen kimlik")
        kimlikler.add(kimlik)
        deger = _rb_kesir(satir[d_yer])
        if deger < 0:
            raise ValueError("eksi mevcut deger")
        agirlik = _rb_kesir(satir[w_yer])
        if not 0 <= agirlik <= 1:
            raise ValueError("agirlik aralik disi")
        degerler.append(deger)
        agirliklar.append(agirlik)

    if sum(agirliklar, _RbKesir(0)) != 1:
        raise ValueError("agirlik toplami 1 degil")
    toplam = sum(degerler, _RbKesir(0)) + katki
    if toplam <= 0:
        raise ValueError("toplam deger sifir ya da eksi")

    yeni = []
    for satir, deger, agirlik in zip(satirlar, degerler, agirliklar):
        hedef = agirlik * toplam
        islem_birim = _rb_yuvarla(hedef - deger, basamak)
        yon = "al" if islem_birim > 0 else ("sat" if islem_birim < 0 else "tut")
        yeni.append(satir + [_rb_yaz(_rb_yuvarla(hedef, basamak), basamak), _rb_yaz(islem_birim, basamak), yon])
    return {"table": {"columns": sutunlar + yeni_adlar, "rows": yeni}}
