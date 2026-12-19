from fractions import Fraction

_FIFO_SABIT_ADLAR = ("item", "in_quantity", "out_quantity", "out_cost", "remaining_quantity", "remaining_value")


def _fifo_istek_denetle(request, alanlar):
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


def _fifo_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _fifo_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; her zaman o kadar basamak."""
    if deger < 0:
        raise ValueError("negatif deger")
    olcek = 10 ** basamak
    birim = (deger * olcek + Fraction(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    metin = f"{tam}.{kesir:0{basamak}d}" if basamak else str(tam)
    if not ONDALIK_DESENI.fullmatch(metin):  # tam kısım 32 basamağı aşarsa
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _fifo_istek_denetle(request, ("table", "item_column", "type_column", "quantity_column", "unit_cost_column",
                                  "decimals"))
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("decimals")
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [_fifo_ad(request[alan]) for alan in ("item_column", "type_column", "quantity_column",
                                                   "unit_cost_column")]
    if len(set(adlar)) != len(adlar):
        raise ValueError("ayni sutun adi")
    u_yer, t_yer, m_yer, b_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)

    urunler = {}  # ürün → [kuyruk [[miktar, birim maliyet], ...], giriş, çıkış, çıkış maliyeti]; ilk geçiş sırası
    for satir in satirlar:
        urun, tur, miktar_metni, maliyet_metni = satir[u_yer], satir[t_yer], satir[m_yer], satir[b_yer]
        if urun == "":
            raise ValueError("bos urun")
        miktar = Fraction(ondalik(miktar_metni))
        if miktar <= 0:
            raise ValueError("miktar sifir ya da negatif")
        kayit = urunler.setdefault(urun, [[], Fraction(0), Fraction(0), Fraction(0)])
        if tur == "IN":
            maliyet = Fraction(ondalik(maliyet_metni))
            if maliyet < 0:
                raise ValueError("negatif birim maliyet")
            kayit[0].append([miktar, maliyet])
            kayit[1] += miktar
        elif tur == "OUT":
            if maliyet_metni != "":
                raise ValueError("OUT satirinda birim maliyet")
            kuyruk, kalan = kayit[0], miktar
            if kalan > sum((katman[0] for katman in kuyruk), Fraction(0)):
                raise ValueError("stoktan fazla cikis")
            while kalan > 0:
                katman = kuyruk[0]
                alinan = min(kalan, katman[0])
                kayit[3] += alinan * katman[1]
                katman[0] -= alinan
                kalan -= alinan
                if katman[0] == 0:
                    kuyruk.pop(0)
            kayit[2] += miktar
        else:
            raise ValueError("bilinmeyen tur")

    yeni = []
    for urun, (kuyruk, giris, cikis, cikis_maliyeti) in urunler.items():
        kalan_miktar = sum((katman[0] for katman in kuyruk), Fraction(0))
        kalan_deger = sum((katman[0] * katman[1] for katman in kuyruk), Fraction(0))
        yeni.append([urun] + [_fifo_yaz(d, basamak) for d in (giris, cikis, cikis_maliyeti, kalan_miktar,
                                                                 kalan_deger)])
    return {"table": {"columns": list(_FIFO_SABIT_ADLAR), "rows": yeni}}
