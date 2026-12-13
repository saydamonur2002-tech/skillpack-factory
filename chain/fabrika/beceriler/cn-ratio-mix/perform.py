from fractions import Fraction as _CnKesir

_CN_SABIT_ADLAR = ("wet_mass_kg", "moisture_pct", "cn_ratio")
_CN_SAYISAL = ("mass_column", "moisture_column", "carbon_column", "nitrogen_column")


def _cn_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    zorunlu = {"table", "decimals"} | set(_CN_SAYISAL)
    if not isinstance(request, dict) or not zorunlu <= set(request) <= zorunlu | {"mix_column"}:
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _cn_ad(deger):
    if not isinstance(deger, str) or not deger:
        raise ValueError("sutun adi")
    return deger


def _cn_yaz(deger, basamak):
    """Kesin değer (≥ 0) → `basamak` kesir basamağı, tam yarıda sıfırdan uzağa; 0 basamakta nokta yok."""
    olcek = 10 ** basamak
    birim = (deger * olcek + _CnKesir(1, 2)).__floor__()
    metin = f"{birim // olcek}.{birim % olcek:0{basamak}d}" if basamak else str(birim)
    if not ONDALIK_DESENI.fullmatch(metin):  # tam kısım 32 basamağı aşarsa
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _cn_istek_denetle(request)
    basamak = request["decimals"]
    if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
        raise ValueError("decimals")
    sutunlar, satirlar = tablo_ac(request["table"])
    adlar = [_cn_ad(request[alan]) for alan in _CN_SAYISAL]
    karisim_adi = None
    if "mix_column" in request:
        karisim_adi = _cn_ad(request["mix_column"])
        if karisim_adi in _CN_SABIT_ADLAR:
            raise ValueError("karisim sutunu sabit adla ayni")
        adlar.append(karisim_adi)
    if len(set(adlar)) != len(adlar):
        raise ValueError("ayni sutun iki alanda")
    m_yer, w_yer, c_yer, n_yer = (sutun_yeri(sutunlar, ad) for ad in adlar[:4])
    x_yer = sutun_yeri(sutunlar, karisim_adi) if karisim_adi is not None else None

    karisimlar = {}  # kimlik → [Σm, Σ(m·w), Σ(d·C), Σ(d·N)]; ilk görünüş sırası korunur
    for satir in satirlar:
        m = _CnKesir(ondalik(satir[m_yer]))
        w = _CnKesir(ondalik(satir[w_yer]))
        c = _CnKesir(ondalik(satir[c_yer]))
        n = _CnKesir(ondalik(satir[n_yer]))
        if m < 0 or not 0 <= w < 100 or not 0 <= c <= 100 or not 0 < n <= 100:
            raise ValueError("deger aralik disi")
        d = m * (1 - w / 100)
        toplam = karisimlar.setdefault(satir[x_yer] if x_yer is not None else None,
                                       [_CnKesir(0), _CnKesir(0), _CnKesir(0), _CnKesir(0)])
        toplam[0] += m
        toplam[1] += m * w
        toplam[2] += d * c
        toplam[3] += d * n

    yeni = []
    for kimlik, (sm, smw, sdc, sdn) in karisimlar.items():
        if sm == 0:
            raise ValueError("kutle toplami sifir")
        hucreler = [_cn_yaz(sm, basamak), _cn_yaz(smw / sm, basamak), _cn_yaz(sdc / sdn, basamak)]
        yeni.append(([kimlik] if karisim_adi is not None else []) + hucreler)
    sonuc_sutunlar = ([karisim_adi] if karisim_adi is not None else []) + list(_CN_SABIT_ADLAR)
    return {"table": {"columns": sonuc_sutunlar, "rows": yeni}}
