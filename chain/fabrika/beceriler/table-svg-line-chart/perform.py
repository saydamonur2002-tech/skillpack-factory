import re as _svgl_re
from fractions import Fraction as _SvglKesir

_SVGL_DEGER_DESENI = _svgl_re.compile(r"-?[0-9]{1,15}(\.[0-9]{1,8})?")
_SVGL_ALANLAR = {"table", "label_column", "value_column", "title", "width", "height"}


def _svgl_tam_sayi(deger, en_az, en_cok):
    if isinstance(deger, bool) or not isinstance(deger, int) or not en_az <= deger <= en_cok:
        raise ValueError("tam sayi alani")
    return deger


def _svgl_istek_denetle(request):
    if not isinstance(request, dict) or set(request) != _SVGL_ALANLAR:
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
    _svgl_tam_sayi(request["width"], 200, 2000)
    _svgl_tam_sayi(request["height"], 150, 2000)


def _svgl_sayi(deger):
    """Kesin değer → ⌊x·100 + ½⌋ / 100; sondaki sıfırlar ve gereksiz nokta atılır, -0 yazılmaz."""
    kaydir = _SvglKesir(deger) * 100 + _SvglKesir(1, 2)
    n = kaydir.numerator // kaydir.denominator
    if n == 0:
        return "0"
    isaret = "-" if n < 0 else ""
    tam, kesir = divmod(abs(n), 100)
    if kesir == 0:
        return f"{isaret}{tam}"
    return f"{isaret}{tam}.{kesir:02d}".rstrip("0")


def _svgl_kacis(metin):
    return metin.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def perform(request):
    _svgl_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    etiket_yeri = sutun_yeri(sutunlar, request["label_column"])
    deger_yeri = sutun_yeri(sutunlar, request["value_column"])
    degerler = []
    for satir in satirlar:
        hucre = satir[deger_yeri]
        if not _SVGL_DEGER_DESENI.fullmatch(hucre):
            raise ValueError("deger ondalik degil")
        degerler.append(_SvglKesir(hucre))
    w, h_ = request["width"], request["height"]
    sol, ust = 60, 40
    pw, ph = w - 80, h_ - 90
    n = len(satirlar)
    mn, mx = min(degerler), max(degerler)
    noktalar = []
    for i, v in enumerate(degerler):
        x = sol + _SvglKesir(pw, 2) if n == 1 else sol + _SvglKesir(i * pw, n - 1)
        y = ust + _SvglKesir(ph, 2) if mx == mn else ust + ph - ph * (v - mn) / (mx - mn)
        noktalar.append((_svgl_sayi(x), _svgl_sayi(y)))
    sy = _svgl_sayi
    cizgi = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{sy(w)}" height="{sy(h_)}" viewBox="0 0 {sy(w)} {sy(h_)}">',
             f'<rect x="0" y="0" width="{sy(w)}" height="{sy(h_)}" fill="#ffffff"/>']
    if request["title"]:
        cizgi.append(f'<text x="{sy(_SvglKesir(w, 2))}" y="24" text-anchor="middle" font-family="sans-serif" '
                     f'font-size="16">{_svgl_kacis(request["title"])}</text>')
    cizgi.append(f'<line x1="{sy(sol)}" y1="{sy(ust + ph)}" x2="{sy(sol + pw)}" y2="{sy(ust + ph)}" '
                 f'stroke="#333333" stroke-width="1"/>')
    cizgi.append('<polyline points="' + " ".join(f"{x},{y}" for x, y in noktalar) +
                 '" fill="none" stroke="#4c78a8" stroke-width="2"/>')
    for (x, y), satir in zip(noktalar, satirlar):
        cizgi.append(f'<circle cx="{x}" cy="{y}" r="3" fill="#4c78a8"/>')
        cizgi.append(f'<text x="{x}" y="{sy(h_ - 30)}" text-anchor="middle" font-family="sans-serif" '
                     f'font-size="12">{_svgl_kacis(satir[etiket_yeri])}</text>')
    cizgi.append("</svg>")
    return {"svg": "".join(c + "\n" for c in cizgi)}
