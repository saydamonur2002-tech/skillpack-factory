from fractions import Fraction

_CA_SABIT_ADLAR = ("items", "respondents")


def _ca_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != {"table", "item_columns", "decimals", "output_column"}:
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
        raise ValueError("gecersiz basamak")
    maddeler = request["item_columns"]
    if not isinstance(maddeler, list) or len(maddeler) < 2:
        raise ValueError("madde listesi")


def _ca_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _ca_yaz(deger, basamak):
    """Kesin kesir → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa (negatifte de); -0 yazılmaz."""
    olcek = 10 ** basamak
    birim = (abs(deger) * olcek + Fraction(1, 2)).__floor__()
    isaret = "-" if deger < 0 and birim != 0 else ""
    metin = isaret + str(birim // olcek)
    if basamak:
        metin += "." + f"{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def _ca_kareler(degerler, n):
    """Σ(x − x̄)² = Σx² − (Σx)²/n, kesin."""
    toplam = sum(degerler, Fraction(0))
    return sum((x * x for x in degerler), Fraction(0)) - toplam * toplam / n


def perform(request):
    _ca_istek_denetle(request)
    basamak = request["decimals"]
    cikis_adi = _ca_ad(request["output_column"])
    if cikis_adi in _CA_SABIT_ADLAR:
        raise ValueError("cikis adi sabit adla ayni")
    maddeler = [_ca_ad(ad) for ad in request["item_columns"]]
    if len(set(maddeler)) != len(maddeler):
        raise ValueError("tekrarli madde")
    sutunlar, satirlar = tablo_ac(request["table"])
    yerler = [sutun_yeri(sutunlar, ad) for ad in maddeler]
    k, n = len(yerler), len(satirlar)
    matris = [[Fraction(ondalik(satir[yer])) for yer in yerler] for satir in satirlar]
    if n < 2:
        raise ValueError("en az iki katilimci")

    ss_maddeler = sum((_ca_kareler([satir[j] for satir in matris], n) for j in range(k)), Fraction(0))
    ss_toplam = _ca_kareler([sum(satir, Fraction(0)) for satir in matris], n)
    if ss_toplam == 0:
        raise ValueError("toplam varyans sifir")
    alfa = Fraction(k, k - 1) * (1 - ss_maddeler / ss_toplam)
    return {"table": {"columns": list(_CA_SABIT_ADLAR) + [cikis_adi],
                      "rows": [[str(k), str(n), _ca_yaz(alfa, basamak)]]}}
