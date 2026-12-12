from fractions import Fraction as _PLC_Kesir

_PLC_ALANLAR = ("table", "pallet_length_column", "pallet_width_column", "pallet_height_column", "max_height_column",
                "max_weight_column", "carton_length_column", "carton_width_column", "carton_height_column",
                "carton_weight_column")
_PLC_CIKISLAR = ("orientation", "cartons_per_layer", "layers", "count_by_height", "count_by_weight", "carton_count",
                 "binding_limit")


def _plc_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_PLC_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _plc_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _plc_pozitif(deger):
    if deger <= 0:
        raise ValueError("pozitif degil")
    return deger


def _plc_yaz(sayi):
    """Negatif olmayan tam sayı → ondalıksız metin; 32 tam basamağı aşarsa ValueError."""
    if sayi < 0 or sayi >= 10 ** 32:
        raise ValueError("aralik disi")
    return str(sayi)


def perform(request):
    _plc_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    for ad in _PLC_CIKISLAR:  # yeni yazılacak sütunlar tabloda yoktur (satır olmasa da)
        yeni_sutun(sutunlar, ad)
    adlar = [_plc_ad(request[alan]) for alan in _PLC_ALANLAR[1:]]
    if len(set(adlar)) != len(adlar):
        raise ValueError("sutun adlari ayni")
    yerler = [sutun_yeri(sutunlar, ad) for ad in adlar]

    yeni = []
    for satir in satirlar:
        L, W, P, Hmaks, Gmaks, l, w, h, g = [_PLC_Kesir(ondalik(satir[yer])) for yer in yerler]
        for deger in (L, W, l, w, h, g, Gmaks):
            _plc_pozitif(deger)
        if P < 0 or Hmaks < P:
            raise ValueError("yukseklik kosulu")
        duz = (L // l) * (W // w)
        donuk = (L // w) * (W // l)
        yon = "rotated" if donuk > duz else "flat"
        kat_basi = max(duz, donuk)
        kat = (Hmaks - P) // h
        yukseklikle = kat_basi * kat
        agirlikla = Gmaks // g
        sonuc = min(yukseklikle, agirlikla)
        if yukseklikle < agirlikla:
            bag = "height"
        elif agirlikla < yukseklikle:
            bag = "weight"
        else:
            bag = "equal"
        yeni.append(satir + [yon] + [_plc_yaz(int(n)) for n in (kat_basi, kat, yukseklikle, agirlikla, sonuc)]
                    + [bag])
    return {"table": {"columns": sutunlar + list(_PLC_CIKISLAR), "rows": yeni}}
