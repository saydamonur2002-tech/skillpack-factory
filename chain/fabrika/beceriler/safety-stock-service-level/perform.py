_SS_ALANLAR = ("table", "std_column", "lead_time_column", "z_column", "output_column", "decimals")
# Sözleşmenin 50 basamaklı K bağlamı (karekök ve son çarpım); tablo.py'nin adları kullanılır.
_SS_K = Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999,
                traps=[InvalidOperation, DivisionByZero, Overflow])


def _ss_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_SS_ALANLAR):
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
    return basamak


def _ss_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _ss_eksi_degil(metin):
    deger = ondalik(metin)
    if deger < 0:  # -0 sıfırdır, geçer
        raise ValueError("eksi deger")
    return deger


def _ss_hesap(sigma, sure, z, basamak):
    """Sözleşmenin bağlayıcı hesap yolu: r = K.sqrt(L), a = z·σ kesin, SS50 = K.multiply(a, r), half_up."""
    try:
        kok = _SS_K.sqrt(sure)
        carpim = BAGLAM.multiply(z, sigma)  # en çok 80 anlamlı basamak; 100 basamakta kesin
        ss50 = _SS_K.multiply(carpim, kok)
        sonuc = yuvarla(ss50, basamak, "half_up")
    except ArithmeticError as hata:  # InvalidOperation, Overflow, DivisionByZero → INVALID_INPUT
        raise ValueError("hesap hatasi") from hata
    return ondalik_yaz(sonuc)  # -0 yazılmaz; 32 tam basamağı aşarsa ValueError


def perform(request):
    basamak = _ss_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    s_yer = sutun_yeri(sutunlar, _ss_ad(request["std_column"]))
    l_yer = sutun_yeri(sutunlar, _ss_ad(request["lead_time_column"]))
    z_yer = sutun_yeri(sutunlar, _ss_ad(request["z_column"]))
    if len({s_yer, l_yer, z_yer}) != 3:
        raise ValueError("ayni sutun iki parametrede")
    cikti_adi = _ss_ad(request["output_column"])
    yeni_sutun(sutunlar, cikti_adi)
    yeni = []
    for satir in satirlar:
        sigma = _ss_eksi_degil(satir[s_yer])
        sure = _ss_eksi_degil(satir[l_yer])
        z = _ss_eksi_degil(satir[z_yer])
        yeni.append(satir + [_ss_hesap(sigma, sure, z, basamak)])
    return {"table": {"columns": sutunlar + [cikti_adi], "rows": yeni}}
