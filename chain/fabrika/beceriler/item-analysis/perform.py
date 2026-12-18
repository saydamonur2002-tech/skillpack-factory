from fractions import Fraction

_IA_ALANLAR = ("table", "item_columns", "decimals", "item_column", "difficulty_column", "discrimination_column")


def _ia_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_IA_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _ia_ad(deger):
    """İstekteki ad: metin, boş değil, yalnız boşluk değil; kırpma yapılmaz."""
    if not isinstance(deger, str) or not deger or deger.isspace():
        raise ValueError("ad")
    return deger


def _ia_yaz(deger, basamak):
    """Kesin Fraction → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; -0 yazılmaz."""
    olcek = 10 ** basamak
    mutlak = abs(deger) * olcek
    birim = (mutlak + Fraction(1, 2)).__floor__()
    isaret = "-" if deger < 0 and birim != 0 else ""
    if basamak == 0:
        metin = f"{isaret}{birim}"
    else:
        metin = f"{isaret}{birim // olcek}.{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _ia_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])

    maddeler = request["item_columns"]
    if not isinstance(maddeler, list) or not maddeler:
        raise ValueError("item_columns")
    maddeler = [_ia_ad(ad) for ad in maddeler]
    if len(set(maddeler)) != len(maddeler):
        raise ValueError("yinelenen madde")
    yerler = [sutun_yeri(sutunlar, ad) for ad in maddeler]

    cikis = [_ia_ad(request[alan]) for alan in ("item_column", "difficulty_column", "discrimination_column")]
    if len(set(cikis)) != 3:
        raise ValueError("cikis adlari ayni")

    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("decimals")

    n = len(satirlar)
    if n < 2:
        raise ValueError("satir sayisi")

    puanlar = []  # her satır için seçilen maddelerin 0/1 listesi
    for satir in satirlar:
        puan = []
        for yer in yerler:
            hucre = satir[yer]
            if hucre == "1":
                puan.append(1)
            elif hucre == "0":
                puan.append(0)
            else:
                raise ValueError("madde hucresi")
        puanlar.append(puan)

    g = (Fraction(n * 27, 100) + Fraction(1, 2)).__floor__()  # round_half_up, pozitif
    if not (g >= 1 and 2 * g <= n):
        raise ValueError("grup buyuklugu")
    sira = sorted(range(n), key=lambda i: -sum(puanlar[i]))  # kararlı: eşitlikte girdi sırası
    ust, alt = sira[:g], sira[n - g:]

    yeni = []
    for j, ad in enumerate(maddeler):
        dogru = sum(puan[j] for puan in puanlar)
        u = sum(puanlar[i][j] for i in ust)
        a = sum(puanlar[i][j] for i in alt)
        p = Fraction(dogru, n)
        d = Fraction(u - a, g)
        yeni.append([ad, _ia_yaz(p, basamak), _ia_yaz(d, basamak)])
    return {"table": {"columns": cikis, "rows": yeni}}
