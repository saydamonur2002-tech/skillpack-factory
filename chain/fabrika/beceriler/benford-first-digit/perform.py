from fractions import Fraction

_BF_ALANLAR = ("table", "amount_column", "digit_column", "observed_count_column", "observed_share_column",
               "expected_share_column", "difference_column", "count_total_column", "zero_count_column", "decimals")
_BF_CIKTI_ALANLARI = ("digit_column", "observed_count_column", "observed_share_column", "expected_share_column",
                      "difference_column", "count_total_column", "zero_count_column")


def _bf_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_BF_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _bf_cikti_adi(deger):
    if not isinstance(deger, str) or not deger or deger.isspace():
        raise ValueError("cikti sutun adi")
    return deger


def _bf_ilk_hane(metin):
    """Ondalık metnin ilk anlamlı hanesi (1–9); sayısal değeri sıfırsa 0."""
    ondalik(metin)  # desen denetimi
    for karakter in metin:
        if karakter in "123456789":
            return int(karakter)
    return 0


def _bf_yaz(deger, basamak):
    """Kesin Fraction → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; -0 yazılmaz."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + Fraction(1, 2)).__floor__()
    isaret = "-" if deger < 0 and birim != 0 else ""
    if basamak == 0:
        return f"{isaret}{birim}"
    return f"{isaret}{birim // olcek}.{birim % olcek:0{basamak}d}"


def perform(request):
    _bf_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("gecersiz decimals")
    adlar = [_bf_cikti_adi(request[alan]) for alan in _BF_CIKTI_ALANLARI]
    if len(set(adlar)) != len(adlar):
        raise ValueError("cikti adlari ayni")
    tutar_adi = request["amount_column"]
    if not isinstance(tutar_adi, str):
        raise ValueError("tutar sutun adi")
    sutunlar, satirlar = tablo_ac(request["table"])
    t_yer = sutun_yeri(sutunlar, tutar_adi)

    adetler = [0] * 10  # indis 0: sıfır satırlar
    for satir in satirlar:
        adetler[_bf_ilk_hane(satir[t_yer])] += 1
    sifir = adetler[0]
    toplam = sum(adetler[1:])
    if toplam == 0:
        raise ValueError("sayilan satir yok")

    baglam = Context(prec=50, rounding=ROUND_HALF_EVEN)
    yeni = []
    for hane in range(1, 10):
        gozlenen = Fraction(adetler[hane], toplam)
        beklenen = Fraction(baglam.log10(baglam.divide(Decimal(hane + 1), Decimal(hane))))
        yeni.append([str(hane), str(adetler[hane]), _bf_yaz(gozlenen, basamak), _bf_yaz(beklenen, basamak),
                     _bf_yaz(gozlenen - beklenen, basamak), str(toplam), str(sifir)])
    return {"table": {"columns": adlar, "rows": yeni}}
