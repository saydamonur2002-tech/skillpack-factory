_PVR_ALANLAR = ("table", "count_column", "weight_column", "temperature_column", "k_min", "k_temp", "t_base",
                "decimals")
_PVR_CIKTI_ADI = "ventilation_m3h"
_PVR_US = Decimal("0.75")
_PVR_SIFIR = Decimal(0)
_PVR_SINIR = Decimal(60)


def _pvr_baglam():
    """Sözleşmenin K bağlamı; her çağrıda taze (bayraklar çağrılar arasında taşınmasın)."""
    return Context(prec=50, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999,
                   traps=[InvalidOperation, DivisionByZero, Overflow])


def _pvr_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_PVR_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _pvr_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _pvr_aralikta(deger):
    if not -_PVR_SINIR <= deger <= _PVR_SINIR:
        raise ValueError("sicaklik aralik disi")
    return deger


def _pvr_debi(k, n, w, t, k_min, k_temp, t_base):
    """Sözleşmenin 1–9. adımları, yazılan sıra ve işlenen sırasıyla; sonuç Q50."""
    ln_w = k.ln(w)                                    # 1
    x = k.multiply(_PVR_US, ln_w)                     # 2
    m = k.exp(x)                                      # 3  W^0.75
    d = k.subtract(t, t_base)                         # 4
    d_arti = _PVR_SIFIR if d < 0 else d               # 5  max(0, T − T_base)
    c1 = k.multiply(k_temp, d_arti)                   # 6
    c = k.add(k_min, c1)                              # 7
    q1 = k.multiply(n, m)                             # 8
    return k.multiply(q1, c)                          # 9


def perform(request):
    _pvr_istek_denetle(request)
    k_min, k_temp = ondalik(request["k_min"]), ondalik(request["k_temp"])
    if k_min < 0 or k_temp < 0:
        raise ValueError("negatif katsayi")
    t_base = _pvr_aralikta(ondalik(request["t_base"]))
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz basamak")
    sutunlar, satirlar = tablo_ac(request["table"])
    yeni_sutun(sutunlar, _PVR_CIKTI_ADI)
    adlar = [_pvr_ad(request[alan]) for alan in ("count_column", "weight_column", "temperature_column")]
    if len(set(adlar)) != 3:
        raise ValueError("ayni sutun iki parametrede")
    n_yer, w_yer, t_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)

    k = _pvr_baglam()
    yeni = []
    for satir in satirlar:
        n = ondalik(satir[n_yer])
        if n < 0 or n != n.to_integral_value():
            raise ValueError("adet negatif ya da tam degil")
        w = ondalik(satir[w_yer])
        if w <= 0:
            raise ValueError("agirlik pozitif degil")
        t = _pvr_aralikta(ondalik(satir[t_yer]))
        try:
            q50 = _pvr_debi(k, n, w, t, k_min, k_temp, t_base)
            metin = ondalik_yaz(yuvarla(q50, basamak, "half_up"))
        except (InvalidOperation, DivisionByZero, Overflow):
            raise ValueError("aralik disi") from None
        yeni.append(satir + [metin])
    return {"table": {"columns": sutunlar + [_PVR_CIKTI_ADI], "rows": yeni}}
