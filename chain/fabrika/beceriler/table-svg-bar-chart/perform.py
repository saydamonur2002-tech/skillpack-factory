import re as _svgb_re
from fractions import Fraction as _SvgbKesir

_SVGB_DEGER_DESENI = _svgb_re.compile(r"-?[0-9]{1,15}(\.[0-9]{1,8})?")
_SVGB_ALANLAR = {"table", "label_column", "value_column", "title", "width", "height"}


def _svgb_tam_sayi(deger, en_az, en_cok):
    if isinstance(deger, bool) or not isinstance(deger, int) or not en_az <= deger <= en_cok:
        raise ValueError("tam sayi alani")
    return deger


def _svgb_istek_denetle(request):
    if not isinstance(request, dict) or set(request) != _SVGB_ALANLAR:
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")
    if not 1 <= len(tablo["rows"]) <= 200:
        raise ValueError("satir sayisi")
    for alan in ("label_column", "value_column"):
        if not isinstance(request[alan], str):
            raise ValueError("sutun adi")
    if request["label_column"] == request["value_column"]:
        raise ValueError("ayni sutun")
    baslik = request["title"]
    if not isinstance(baslik, str) or len(baslik) > 200:
        raise ValueError("title")
    _svgb_tam_sayi(request["width"], 200, 2000)
    _svgb_tam_sayi(request["height"], 150, 2000)


def _svgb_sayi(deger):
    """Kesin değer → ⌊x·100 + ½⌋ / 100; sondaki sıfırlar ve gereksiz nokta atılır, -0 yazılmaz."""
    kaydir = _SvgbKesir(deger) * 100 + _SvgbKesir(1, 2)
    n = kaydir.numerator // kaydir.denominator
    if n == 0:
        return "0"
    isaret = "-" if n < 0 else ""
    tam, kesir = divmod(abs(n), 100)
    if kesir == 0:
        return f"{isaret}{tam}"
    return f"{isaret}{tam}.{kesir:02d}".rstrip("0")


def _svgb_kacis(metin):
    return metin.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def perform(request):
    _svgb_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    etiket_yeri = sutun_yeri(sutunlar, request["label_column"])
    deger_yeri = sutun_yeri(sutunlar, request["value_column"])
    degerler = []
    for satir in satirlar:
        hucre = satir[deger_yeri]
        if not _SVGB_DEGER_DESENI.fullmatch(hucre):
            raise ValueError("deger ondalik degil")
        deger = _SvgbKesir(hucre)
        if deger < 0:
            raise ValueError("eksi deger")
        degerler.append(deger)
    w, h_ = request["width"], request["height"]
    sol, ust = 60, 40
    pw, ph = w - 80, h_ - 90
    s = _SvgbKesir(pw, len(satirlar))
    m = max(degerler)
    sy = _svgb_sayi
    cizgi = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{sy(w)}" height="{sy(h_)}" viewBox="0 0 {sy(w)} {sy(h_)}">',
             f'<rect x="0" y="0" width="{sy(w)}" height="{sy(h_)}" fill="#ffffff"/>']
    if request["title"]:
        cizgi.append(f'<text x="{sy(_SvgbKesir(w, 2))}" y="24" text-anchor="middle" font-family="sans-serif" '
                     f'font-size="16">{_svgb_kacis(request["title"])}</text>')
    cizgi.append(f'<line x1="{sy(sol)}" y1="{sy(ust + ph)}" x2="{sy(sol + pw)}" y2="{sy(ust + ph)}" '
                 f'stroke="#333333" stroke-width="1"/>')
    for i, satir in enumerate(satirlar):
        v = degerler[i]
        bw = s * _SvgbKesir(4, 5)
        x = sol + i * s + s / 10
        yuk = _SvgbKesir(0) if m == 0 else ph * v / m
        y = ust + ph - yuk
        cizgi.append(f'<rect x="{sy(x)}" y="{sy(y)}" width="{sy(bw)}" height="{sy(yuk)}" fill="#4c78a8"/>')
        cizgi.append(f'<text x="{sy(sol + i * s + s / 2)}" y="{sy(h_ - 30)}" text-anchor="middle" '
                     f'font-family="sans-serif" font-size="12">{_svgb_kacis(satir[etiket_yeri])}</text>')
    cizgi.append("</svg>")
    return {"svg": "".join(c + "\n" for c in cizgi)}
