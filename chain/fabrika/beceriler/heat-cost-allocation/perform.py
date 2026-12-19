from fractions import Fraction as _HCA_Fraction

_HCA_ALANLAR = ("table", "weight_column", "reading_column", "amount", "common_ratio", "decimals")
_HCA_CIKIS_ADLARI = ("common_cost", "consumption_cost", "total_cost")


def _hca_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_HCA_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _hca_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _hca_yaz(birim, basamak):
    """Birim sayısı (tam sayı ≥ 0) → tam `basamak` kesir basamaklı metin; baştaki sıfır ve -0 yazılmaz."""
    if birim < 0:
        raise ValueError("negatif pay")
    if basamak == 0:
        metin = str(birim)
    else:
        olcek = 10 ** basamak
        metin = f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def _hca_dagit(birim_sayisi, degerler):
    """En büyük kalan (Hamilton): tam birimler; eşit kalanda tablo sırası; sıfır değer hiç ek birim almaz."""
    toplam = sum(degerler, _HCA_Fraction(0))
    if toplam <= 0:
        raise ValueError("toplam sifir")
    tabanlar, kalanlar = [], []
    for deger in degerler:
        kota = birim_sayisi * deger / toplam
        taban = kota.numerator // kota.denominator
        tabanlar.append(taban)
        kalanlar.append(kota - taban)
    artan = birim_sayisi - sum(tabanlar)
    if not 0 <= artan < len(degerler):
        raise ValueError("artan birim aralik disi")  # matematiksel olarak olmaz; güvence
    sira = sorted(range(len(degerler)), key=lambda i: (-kalanlar[i], i))  # azalan kalan, eşitte tablo sırası
    for i in sira[:artan]:
        if degerler[i] == 0:
            raise ValueError("sifir degere ek birim")  # kalanı 0 olan satır seçilemez; güvence
        tabanlar[i] += 1
    return tabanlar


def _hca_negatif_olmayan(metin):
    deger = _HCA_Fraction(ondalik(metin))  # metin değilse ya da desene uymazsa ValueError
    if deger < 0:
        raise ValueError("negatif deger")
    return deger


def perform(request):
    _hca_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    olcek = 10 ** basamak
    tutar = _hca_negatif_olmayan(request["amount"])
    birim_toplam = tutar * olcek
    if birim_toplam.denominator != 1:
        raise ValueError("tutar decimals birimine uymuyor")
    birim_toplam = birim_toplam.numerator
    oran = _hca_negatif_olmayan(request["common_ratio"])
    if oran > 1:
        raise ValueError("ortak oran 1'den buyuk")

    sutunlar, satirlar = tablo_ac(request["table"])
    for sabit in _HCA_CIKIS_ADLARI:  # yeni yazılacak sütunlar tabloda yoktur (satır olmasa da)
        yeni_sutun(sutunlar, sabit)
    agirlik_adi = _hca_ad(request["weight_column"])
    okuma_adi = _hca_ad(request["reading_column"])
    if agirlik_adi == okuma_adi:
        raise ValueError("agirlik ve okuma sutunu ayni")
    a_yer = sutun_yeri(sutunlar, agirlik_adi)
    o_yer = sutun_yeri(sutunlar, okuma_adi)
    if not satirlar:
        raise ValueError("satirsiz tablo")

    agirliklar = [_hca_negatif_olmayan(satir[a_yer]) for satir in satirlar]
    okumalar = [_hca_negatif_olmayan(satir[o_yer]) for satir in satirlar]
    if sum(agirliklar, _HCA_Fraction(0)) <= 0:
        raise ValueError("toplam agirlik sifir")
    if sum(okumalar, _HCA_Fraction(0)) <= 0:
        raise ValueError("toplam okuma sifir")

    ham_ortak = tutar * oran * olcek  # ≥ 0; tam yarıda yukarı (half_up)
    birim_ortak = (ham_ortak + _HCA_Fraction(1, 2)).__floor__()
    birim_tuketim = birim_toplam - birim_ortak
    if not 0 <= birim_ortak <= birim_toplam:
        raise ValueError("ortak kisim aralik disi")  # 0 ≤ r ≤ 1 iken olmaz; güvence

    ortak = _hca_dagit(birim_ortak, agirliklar)
    tuketim = _hca_dagit(birim_tuketim, okumalar)
    yeni = [satir + [_hca_yaz(ortak[i], basamak), _hca_yaz(tuketim[i], basamak),
                     _hca_yaz(ortak[i] + tuketim[i], basamak)]
            for i, satir in enumerate(satirlar)]
    return {"table": {"columns": sutunlar + list(_HCA_CIKIS_ADLARI), "rows": yeni}}
