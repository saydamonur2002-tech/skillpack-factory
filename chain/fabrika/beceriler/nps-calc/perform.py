from fractions import Fraction

_NPS_PUANLAR = {str(puan): puan for puan in range(11)}  # yalnız "0" … "10" birebir
_NPS_ALANLAR = ("table", "score_column", "decimals", "count_column", "promoter_column", "passive_column",
                "detractor_column", "nps_column")


def _nps_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not set(_NPS_ALANLAR) <= set(request) <= set(_NPS_ALANLAR) | {"group_column"}:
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


def _nps_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _nps_yaz(deger, basamak):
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


def perform(request):
    _nps_istek_denetle(request)
    basamak = request["decimals"]
    cikis = [_nps_ad(request[alan]) for alan in ("count_column", "promoter_column", "passive_column",
                                                  "detractor_column", "nps_column")]
    if len(set(cikis)) != len(cikis):
        raise ValueError("cikis adlari ayni")
    grup_adi = _nps_ad(request["group_column"]) if "group_column" in request else None
    if grup_adi is not None and grup_adi in cikis:
        raise ValueError("grup sutunu cikis adiyla ayni")
    sutunlar, satirlar = tablo_ac(request["table"])
    puan_adi = _nps_ad(request["score_column"])
    p_yer = sutun_yeri(sutunlar, puan_adi)
    g_yer = None
    if grup_adi is not None:
        if grup_adi == puan_adi:
            raise ValueError("puan ve grup ayni sutun")
        g_yer = sutun_yeri(sutunlar, grup_adi)

    gruplar = {}  # grup → [yanıt, destekçi, pasif, kötüleyen]; dict ekleme sırası = ilk görülme sırası
    for satir in satirlar:
        puan = _NPS_PUANLAR.get(satir[p_yer])
        if puan is None:
            raise ValueError("gecersiz puan")
        if g_yer is None:
            anahtar = None
        else:
            anahtar = satir[g_yer]
            if anahtar == "":
                raise ValueError("bos grup")
        grup = gruplar.setdefault(anahtar, [0, 0, 0, 0])
        grup[0] += 1
        grup[1 if puan >= 9 else 2 if puan >= 7 else 3] += 1

    yeni = []
    for anahtar, (c, d, a, k) in gruplar.items():
        degerler = [str(c)] + [_nps_yaz(Fraction(100 * sayi, c), basamak) for sayi in (d, a, k, d - k)]
        yeni.append(([anahtar] if g_yer is not None else []) + degerler)
    return {"table": {"columns": ([grup_adi] if grup_adi is not None else []) + cikis, "rows": yeni}}
