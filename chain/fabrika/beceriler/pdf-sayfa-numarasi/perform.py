import base64 as _psn_base64
import io as _psn_io
import logging as _psn_logging
import warnings as _psn_warnings
from decimal import (ROUND_HALF_EVEN as _psn_ROUND_HALF_EVEN, Context as _psn_Context, Decimal as _psn_Decimal,
                     DivisionByZero as _psn_DivisionByZero, InvalidOperation as _psn_InvalidOperation,
                     Overflow as _psn_Overflow)

import pypdf as _psn_pypdf
from pypdf.generic import (DecodedStreamObject as _psn_DecodedStreamObject, DictionaryObject as _psn_DictionaryObject,
                           NameObject as _psn_NameObject)

# pypdf uyarılarını logging ile verir; işleyici yoksa Python bunları stderr'e yazar. Çıktı akışları yalnız
# sarmalayıcıya ait olsun diye pypdf kaydedicisi susturulur; okuma ve yazma davranışı değişmez.
_psn_kaydedici = _psn_logging.getLogger("pypdf")
_psn_kaydedici.addHandler(_psn_logging.NullHandler())
_psn_kaydedici.propagate = False


def _psn_b64_coz(metin):
    """Kanonik standart Base64 (RFC 4648 §4, dolgulu, boşluksuz) metnini baytlara çevirir."""
    if not isinstance(metin, str):
        raise ValueError("base64 metin degil")
    try:
        veri = _psn_base64.b64decode(metin, validate=True)
    except (ValueError, TypeError):
        raise ValueError("gecersiz base64") from None
    if _psn_base64.b64encode(veri).decode("ascii") != metin:
        raise ValueError("kanonik olmayan base64")
    return veri


def _psn_tamsayi_mi(deger):
    """JSON tam sayısı: int, bool değil."""
    return isinstance(deger, int) and not isinstance(deger, bool)


def _psn_okuyucu(veri):
    """%PDF- imzalı baytları strict=False ile açar; şifreli ya da sayfasız belge geçersizdir.
    Çağıran, pypdf istisnalarını çeviren blok içinde çağırır."""
    if not veri.startswith(b"%PDF-"):
        raise ValueError("pdf imzasi yok")
    okuyucu = _psn_pypdf.PdfReader(_psn_io.BytesIO(veri), strict=False)
    if okuyucu.is_encrypted:
        raise ValueError("sifreli pdf")
    if len(okuyucu.pages) == 0:
        raise ValueError("sayfa yok")
    return okuyucu


def _psn_yaz(yazici):
    akis = _psn_io.BytesIO()
    yazici.write(akis)
    return _psn_base64.b64encode(akis.getvalue()).decode("ascii")


# Kesin ondalık hesap: geniş duyarlık, yuvarlama yalnız açıkça istenen yerde (3 kesir basamağı, ROUND_HALF_EVEN).
_psn_BAGLAM = _psn_Context(prec=100, rounding=_psn_ROUND_HALF_EVEN, Emin=-999999, Emax=999999,
                           traps=[_psn_InvalidOperation, _psn_DivisionByZero, _psn_Overflow])
_psn_BIN = _psn_Decimal(1000)
_psn_RAKAM_GENISLIGI = _psn_Decimal(556)
_psn_IKI = _psn_Decimal(2)
_psn_UC_BASAMAK = _psn_Decimal("0.001")
_psn_KONUMLAR = ("bottom-left", "bottom-center", "bottom-right")


def _psn_sayi_yaz(deger):
    """3 kesir basamağına ROUND_HALF_EVEN; sondaki sıfırlar ve gereksiz nokta atılır; üs yok; -0 yazılmaz."""
    if not deger.is_finite():
        raise ValueError("sonlu olmayan sayi")
    yuvarlak = deger.quantize(_psn_UC_BASAMAK, rounding=_psn_ROUND_HALF_EVEN, context=_psn_BAGLAM)
    metin = format(yuvarlak, "f")
    if "." in metin:
        metin = metin.rstrip("0").rstrip(".")
    if metin == "-0":
        metin = "0"
    return metin


def _psn_konum(sayfa, konum, numara, boyut, kenar):
    """MediaBox'a göre (döndürme yok sayılır) x ve y metinleri."""
    b = _psn_BAGLAM
    kutu = sayfa.mediabox
    sol = _psn_Decimal(str(kutu.left))
    alt = _psn_Decimal(str(kutu.bottom))
    sag = _psn_Decimal(str(kutu.right))
    genislik = b.divide(b.multiply(b.multiply(_psn_Decimal(len(numara)), _psn_RAKAM_GENISLIGI), _psn_Decimal(boyut)),
                        _psn_BIN)
    pay = _psn_Decimal(kenar)
    y = b.add(alt, pay)
    if konum == "bottom-left":
        x = b.add(sol, pay)
    elif konum == "bottom-center":
        x = b.subtract(b.divide(b.add(sol, sag), _psn_IKI), b.divide(genislik, _psn_IKI))
    else:
        x = b.subtract(b.subtract(sag, pay), genislik)
    return _psn_sayi_yaz(x), _psn_sayi_yaz(y)


def _psn_katman(sayfa, boyut, x, y, numara):
    katman = _psn_pypdf.PageObject.create_blank_page(width=sayfa.mediabox.width, height=sayfa.mediabox.height)
    yazi_tipi = _psn_DictionaryObject({
        _psn_NameObject("/Type"): _psn_NameObject("/Font"),
        _psn_NameObject("/Subtype"): _psn_NameObject("/Type1"),
        _psn_NameObject("/BaseFont"): _psn_NameObject("/Helvetica"),
        _psn_NameObject("/Encoding"): _psn_NameObject("/WinAnsiEncoding"),
    })
    katman[_psn_NameObject("/Resources")][_psn_NameObject("/Font")] = _psn_DictionaryObject({
        _psn_NameObject("/SPNum"): yazi_tipi,
    })
    akis = _psn_DecodedStreamObject()
    akis.set_data(f"q BT /SPNum {boyut} Tf {x} {y} Td ({numara}) Tj ET Q".encode("ascii"))
    katman[_psn_NameObject("/Contents")] = akis
    return katman


def _psn_isle(veri, konum, baslangic, boyut, kenar):
    try:
        with _psn_warnings.catch_warnings():
            _psn_warnings.simplefilter("ignore")
            okuyucu = _psn_okuyucu(veri)
            yazici = _psn_pypdf.PdfWriter()
            for i, sayfa in enumerate(okuyucu.pages):
                numara = str(baslangic + i)
                x, y = _psn_konum(sayfa, konum, numara, boyut, kenar)
                sayfa.merge_page(_psn_katman(sayfa, boyut, x, y, numara), expand=False, over=True)
                yazici.add_page(sayfa)
            return _psn_yaz(yazici)
    except ValueError:
        raise
    except Exception:
        raise ValueError("pdf islenemedi") from None


def _psn_aralikta(deger, alt, ust):
    return _psn_tamsayi_mi(deger) and alt <= deger <= ust


def perform(request):
    if not isinstance(request, dict) or set(request) != {"pdf_base64", "position", "start", "font_size", "margin"}:
        raise ValueError("istek alanlari")
    veri = _psn_b64_coz(request["pdf_base64"])
    konum = request["position"]
    if not isinstance(konum, str) or konum not in _psn_KONUMLAR:
        raise ValueError("position")
    if not _psn_aralikta(request["start"], 0, 999999):
        raise ValueError("start")
    if not _psn_aralikta(request["font_size"], 6, 72):
        raise ValueError("font_size")
    if not _psn_aralikta(request["margin"], 0, 200):
        raise ValueError("margin")
    return {"pdf_base64": _psn_isle(veri, konum, request["start"], request["font_size"], request["margin"])}
