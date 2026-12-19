from fractions import Fraction as _MbpKesir

_MBP_ALANLAR = ("table", "transaction_column", "item_column", "min_count", "decimals")
_MBP_SUTUNLAR = ["item_a", "item_b", "pair_count", "support", "confidence_a_b", "confidence_b_a", "lift"]
_MBP_UST_SINIR = 10000


def _mbp_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != set(_MBP_ALANLAR):
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _mbp_tam(deger, alt, ust=None):
    """JSON tam sayı yazımı (json_coz int verir; bool ve float geçersiz), alt ≤ deger ≤ ust."""
    if isinstance(deger, bool) or not isinstance(deger, int) or deger < alt or (ust is not None and deger > ust):
        raise ValueError("tam sayi degil ya da aralik disi")
    return deger


def _mbp_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _mbp_hucre(metin):
    if metin == "" or metin.isspace():
        raise ValueError("bos ya da yalniz bosluklu hucre")
    return metin


def _mbp_yaz(deger, basamak):
    """Kesin değer (≥ 0) → ⌊x·10^b + 1/2⌋ / 10^b, tam `basamak` kesir basamağı; b = 0 ise nokta yok."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _MbpKesir(1, 2)).__floor__()
    metin = f"{birim // olcek}.{birim % olcek:0{basamak}d}" if basamak else str(birim)
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _mbp_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    fis_adi, urun_adi = _mbp_ad(request["transaction_column"]), _mbp_ad(request["item_column"])
    if fis_adi == urun_adi:
        raise ValueError("ayni sutun")
    f_yer = sutun_yeri(sutunlar, fis_adi)
    u_yer = sutun_yeri(sutunlar, urun_adi)
    esik = _mbp_tam(request["min_count"], 1)
    basamak = _mbp_tam(request["decimals"], 0, 8)

    fisler = {}  # fiş → farklı ürünler kümesi
    for satir in satirlar:
        fisler.setdefault(_mbp_hucre(satir[f_yer]), set()).add(_mbp_hucre(satir[u_yer]))
    toplam = len(fisler)

    tekil, ciftler = {}, {}
    for urunler in fisler.values():
        sirali = sorted(urunler)  # kod noktası sırası; küme yineleme sırasına güvenilmez
        for i, a in enumerate(sirali):
            tekil[a] = tekil.get(a, 0) + 1
            for b in sirali[i + 1:]:
                ciftler[(a, b)] = ciftler.get((a, b), 0) + 1

    secilen = [(a, b, n) for (a, b), n in ciftler.items() if n >= esik]
    if len(secilen) > _MBP_UST_SINIR:
        raise ValueError("cift sayisi siniri asildi")
    secilen.sort(key=lambda c: (-c[2], c[0], c[1]))

    yeni = []
    for a, b, n in secilen:
        n_a, n_b = tekil[a], tekil[b]
        yeni.append([a, b, str(n),
                     _mbp_yaz(_MbpKesir(n, toplam), basamak),
                     _mbp_yaz(_MbpKesir(n, n_a), basamak),
                     _mbp_yaz(_MbpKesir(n, n_b), basamak),
                     _mbp_yaz(_MbpKesir(n * toplam, n_a * n_b), basamak)])
    return {"table": {"columns": list(_MBP_SUTUNLAR), "rows": yeni}}
