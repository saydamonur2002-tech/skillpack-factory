from fractions import Fraction as _FfKesir

_FF_ALANLAR = ("table", "count_column", "weight_column", "temperature_column", "feeding_table", "decimals")
_FF_CIKTI_ADLARI = ("biomass_kg", "feeding_rate", "feed_kg_day")
_FF_BANT_ADLARI = ("weight_min", "weight_max", "temp_min", "temp_max", "rate")
_FF_SINIR = 10 ** 32


def _ff_tablo_bicimi(tablo):
    """Ortak tablo biçimi (şemanın da denetlediği); perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")
    return tablo_ac(tablo)


def _ff_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _ff_kesir(metin):
    return _FfKesir(ondalik(metin))


def _ff_yaz(deger, basamak):
    """Kesin değer (≥ 0) → tam `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; tam kısım < 10^32."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _FfKesir(1, 2)).__floor__()
    tam, kesir = divmod(birim, olcek)
    if tam >= _FF_SINIR:
        raise ValueError("32 tam basamak asildi")
    return str(tam) if basamak == 0 else f"{tam}.{kesir:0{basamak}d}"


def _ff_bantlar(oran_tablosu):
    sutunlar, satirlar = _ff_tablo_bicimi(oran_tablosu)
    yerler = [sutun_yeri(sutunlar, ad) for ad in _FF_BANT_ADLARI]
    bantlar = []
    for satir in satirlar:
        w_alt, w_ust, t_alt, t_ust, oran = (_ff_kesir(satir[yer]) for yer in yerler)
        if not 0 <= w_alt < w_ust:
            raise ValueError("agirlik bandi")
        if not t_alt < t_ust:
            raise ValueError("sicaklik bandi")
        if not 0 <= oran <= 100:
            raise ValueError("oran aralik disi")
        bantlar.append((w_alt, w_ust, t_alt, t_ust, oran, satir[yerler[4]]))
    for i, a in enumerate(bantlar):  # çakışma: ana tablodan bağımsız, bütün çiftler
        for b in bantlar[i + 1:]:
            if a[0] < b[1] and b[0] < a[1] and a[2] < b[3] and b[2] < a[3]:
                raise ValueError("cakisan bantlar")
    return bantlar


def perform(request):
    if not isinstance(request, dict) or set(request) != set(_FF_ALANLAR):
        raise ValueError("istek alanlari")
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    sutunlar, satirlar = _ff_tablo_bicimi(request["table"])
    adlar = [_ff_ad(request[alan]) for alan in ("count_column", "weight_column", "temperature_column")]
    if len(set(adlar)) != 3:
        raise ValueError("ayni sutun iki parametrede")
    n_yer, w_yer, t_yer = (sutun_yeri(sutunlar, ad) for ad in adlar)
    for ad in _FF_CIKTI_ADLARI:
        yeni_sutun(sutunlar, ad)
    bantlar = _ff_bantlar(request["feeding_table"])

    yeni = []
    for satir in satirlar:
        adet = _ff_kesir(satir[n_yer])
        if adet.denominator != 1 or adet < 0:
            raise ValueError("balik sayisi")
        agirlik = _ff_kesir(satir[w_yer])
        if agirlik <= 0:
            raise ValueError("agirlik")
        sicaklik = _ff_kesir(satir[t_yer])
        eslesen = [bant for bant in bantlar
                   if bant[0] <= agirlik < bant[1] and bant[2] <= sicaklik < bant[3]]
        if len(eslesen) != 1:
            raise ValueError("eslesen bant yok")
        _, _, _, _, oran, oran_metni = eslesen[0]
        biyokutle = adet * agirlik / 1000
        yem = biyokutle * oran / 100
        yeni.append(satir + [_ff_yaz(biyokutle, basamak), oran_metni, _ff_yaz(yem, basamak)])
    return {"table": {"columns": sutunlar + list(_FF_CIKTI_ADLARI), "rows": yeni}}
