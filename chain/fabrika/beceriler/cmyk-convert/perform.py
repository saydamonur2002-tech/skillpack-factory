import re as _re_cmyk
from fractions import Fraction as _Kesir_cmyk

_CMYK_BICIM_GENISLIK = {"rgb": 3, "cmyk": 4, "hex": 1}
_CMYK_HEX_DESENI = _re_cmyk.compile(r"#[0-9A-Fa-f]{6}")
_CMYK_YARIM = _Kesir_cmyk(1, 2)
_CMYK_ALANLAR = ("table", "source", "target", "source_columns", "output_columns")


def _cmyk_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or not all(isinstance(anahtar, str) for anahtar in request):
        raise ValueError("istek alanlari")
    hedef = request.get("target")
    beklenen = set(_CMYK_ALANLAR) | ({"decimals"} if hedef == "cmyk" else set())
    if set(request) != beklenen:
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")


def _cmyk_bicim(deger):
    if not isinstance(deger, str) or deger not in _CMYK_BICIM_GENISLIK:
        raise ValueError("bicim")
    return deger


def _cmyk_adlar(deger, genislik):
    if not isinstance(deger, list) or len(deger) != genislik:
        raise ValueError("sutun listesi")
    for ad in deger:
        if not isinstance(ad, str) or not ad or ad.isspace():
            raise ValueError("sutun adi")
    if len(set(deger)) != len(deger):
        raise ValueError("yinelenen sutun adi")
    return deger


def _cmyk_tamsayi_yuvarla(deger):
    """Negatif olmayan kesin değer → tam sayı, tam yarıda yukarı (half_up)."""
    return (deger + _CMYK_YARIM).__floor__()



def _cmyk_rgb_oku(hucreler):
    sonuc = []
    for metin in hucreler:
        deger = ondalik(metin)
        if deger != deger.to_integral_value(context=BAGLAM) or not 0 <= deger <= 255:
            raise ValueError("rgb degeri")
        sonuc.append(int(deger))
    return sonuc


def _cmyk_cmyk_oku(hucreler):
    sonuc = []
    for metin in hucreler:
        deger = ondalik(metin)
        if not 0 <= deger <= 100:
            raise ValueError("cmyk degeri")
        sonuc.append(_Kesir_cmyk(deger) / 100)
    return sonuc


def _cmyk_hex_oku(hucreler):
    metin = hucreler[0]
    if not isinstance(metin, str) or not _CMYK_HEX_DESENI.fullmatch(metin):
        raise ValueError("hex degeri")
    return [int(metin[1:3], 16), int(metin[3:5], 16), int(metin[5:7], 16)]


def _cmyk_rgbden_cmyk(rgb):
    """Tam sayı RGB → kesin oranlar (C, M, Y, K), 0..1."""
    r, g, b = (_Kesir_cmyk(v, 255) for v in rgb)
    k = 1 - max(r, g, b)
    if k == 1:
        return [_Kesir_cmyk(0), _Kesir_cmyk(0), _Kesir_cmyk(0), _Kesir_cmyk(1)]
    return [(1 - r - k) / (1 - k), (1 - g - k) / (1 - k), (1 - b - k) / (1 - k), k]


def _cmyk_cmykden_rgb(oranlar):
    c, m, y, k = oranlar
    return [_cmyk_tamsayi_yuvarla(255 * (1 - v) * (1 - k)) for v in (c, m, y)]


def _cmyk_yuzde_yaz(oran, basamak):
    """Oran → yüzde, `basamak` kesir basamağına half_up; her zaman tam `basamak` basamak, -0 yok."""
    olcek = 10 ** basamak
    birim = _cmyk_tamsayi_yuvarla(oran * 100 * olcek)
    metin = str(birim) if basamak == 0 else f"{birim // olcek}.{birim % olcek:0{basamak}d}"
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def perform(request):
    _cmyk_istek_denetle(request)
    kaynak, hedef = _cmyk_bicim(request["source"]), _cmyk_bicim(request["target"])
    if kaynak == hedef:
        raise ValueError("ayni bicim")
    basamak = None
    if hedef == "cmyk":
        basamak = request["decimals"]
        if isinstance(basamak, bool) or not isinstance(basamak, int) or not 0 <= basamak <= 8:
            raise ValueError("decimals")
    kaynak_adlar = _cmyk_adlar(request["source_columns"], _CMYK_BICIM_GENISLIK[kaynak])
    cikis_adlar = _cmyk_adlar(request["output_columns"], _CMYK_BICIM_GENISLIK[hedef])
    sutunlar, satirlar = tablo_ac(request["table"])
    yerler = [sutun_yeri(sutunlar, ad) for ad in kaynak_adlar]
    for ad in cikis_adlar:
        yeni_sutun(sutunlar, ad)

    yeni = []
    for satir in satirlar:
        hucreler = [satir[yer] for yer in yerler]
        if kaynak == "rgb":
            rgb, oranlar = _cmyk_rgb_oku(hucreler), None
        elif kaynak == "hex":
            rgb, oranlar = _cmyk_hex_oku(hucreler), None
        else:
            rgb, oranlar = None, _cmyk_cmyk_oku(hucreler)
        if hedef == "cmyk":
            ek = [_cmyk_yuzde_yaz(v, basamak) for v in _cmyk_rgbden_cmyk(rgb)]
        else:
            if rgb is None:
                rgb = _cmyk_cmykden_rgb(oranlar)
            if hedef == "rgb":
                ek = [str(v) for v in rgb]
            else:
                ek = ["#" + "".join(f"{v:02X}" for v in rgb)]
        yeni.append(satir + ek)
    return {"table": {"columns": sutunlar + list(cikis_adlar), "rows": yeni}}
