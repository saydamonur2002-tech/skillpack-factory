from fractions import Fraction as _CbamKesir

_CBAM_SABIT_ADLAR = ("see_direct", "see_indirect", "see_total")
_CBAM_ONCUL_ALANLARI = ("mass_column", "see_direct_column", "see_indirect_column")
_CBAM_EN_COK_ONCUL = 20


def _cbam_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    zorunlu = {"table", "direct_column", "indirect_column", "production_column", "decimals"}
    if not isinstance(request, dict) or not zorunlu <= set(request) <= zorunlu | {"precursors"}:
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


def _cbam_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _cbam_onculler(request):
    """precursors → [(kütle adı, doğrudan SEE adı, dolaylı SEE adı), ...]; yoksa boş liste."""
    onculler = request.get("precursors", [])
    if not isinstance(onculler, list) or len(onculler) > _CBAM_EN_COK_ONCUL:
        raise ValueError("precursors")
    sonuc = []
    for oge in onculler:
        if not isinstance(oge, dict) or set(oge) != set(_CBAM_ONCUL_ALANLARI):
            raise ValueError("oncul alanlari")
        sonuc.append(tuple(_cbam_ad(oge[alan]) for alan in _CBAM_ONCUL_ALANLARI))
    return sonuc


def _cbam_sayi(metin, sifir_olabilir=True):
    """Ondalık metin → kesin kesir; negatif her zaman, sıfır istenmezse sıfır da geçersiz."""
    deger = _CbamKesir(ondalik(metin))
    if deger < 0 or (not sifir_olabilir and deger == 0):
        raise ValueError("aralik disi deger")
    return deger


def _cbam_yaz(deger, basamak):
    """Kesin değer (≥ 0) → tam `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; 0 basamakta nokta yok."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _CbamKesir(1, 2)).__floor__()
    if basamak == 0:
        metin = str(birim)
    else:
        metin = f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):  # tam kısım 32 basamağı aşarsa
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _cbam_istek_denetle(request)
    basamak = request["decimals"]
    onculler = _cbam_onculler(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    for sabit in _CBAM_SABIT_ADLAR:  # yeni yazılacak sütunlar tabloda yoktur (satır olmasa da)
        yeni_sutun(sutunlar, sabit)
    adlar = [_cbam_ad(request["direct_column"]), _cbam_ad(request["indirect_column"]),
             _cbam_ad(request["production_column"])]
    for uclu in onculler:
        adlar.extend(uclu)
    if len(set(adlar)) != len(adlar):
        raise ValueError("ayni sutun birden cok kez")
    yerler = [sutun_yeri(sutunlar, ad) for ad in adlar]
    d_yer, i_yer, al_yer = yerler[0], yerler[1], yerler[2]
    oncul_yerleri = [tuple(yerler[3 + 3 * n: 6 + 3 * n]) for n in range(len(onculler))]

    yeni = []
    for satir in satirlar:
        dogrudan = _cbam_sayi(satir[d_yer])
        dolayli = _cbam_sayi(satir[i_yer])
        uretim = _cbam_sayi(satir[al_yer], sifir_olabilir=False)
        for m_yer, sd_yer, si_yer in oncul_yerleri:
            kutle = _cbam_sayi(satir[m_yer])
            dogrudan += kutle * _cbam_sayi(satir[sd_yer])
            dolayli += kutle * _cbam_sayi(satir[si_yer])
        see_d = dogrudan / uretim
        see_i = dolayli / uretim
        yeni.append(satir + [_cbam_yaz(see_d, basamak), _cbam_yaz(see_i, basamak), _cbam_yaz(see_d + see_i, basamak)])
    return {"table": {"columns": sutunlar + list(_CBAM_SABIT_ADLAR), "rows": yeni}}
