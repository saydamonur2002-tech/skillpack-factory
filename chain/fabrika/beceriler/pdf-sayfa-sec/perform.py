import base64 as _pss_base64
import io as _pss_io
import logging as _pss_logging
import warnings as _pss_warnings

import pypdf as _pss_pypdf

# pypdf uyarılarını logging ile verir; işleyici yoksa Python bunları stderr'e yazar. Çıktı akışları yalnız
# sarmalayıcıya ait olsun diye pypdf kaydedicisi susturulur; okuma ve yazma davranışı değişmez.
_pss_kaydedici = _pss_logging.getLogger("pypdf")
_pss_kaydedici.addHandler(_pss_logging.NullHandler())
_pss_kaydedici.propagate = False


def _pss_b64_coz(metin):
    """Kanonik standart Base64 (RFC 4648 §4, dolgulu, boşluksuz) metnini baytlara çevirir."""
    if not isinstance(metin, str):
        raise ValueError("base64 metin degil")
    try:
        veri = _pss_base64.b64decode(metin, validate=True)
    except (ValueError, TypeError):
        raise ValueError("gecersiz base64") from None
    if _pss_base64.b64encode(veri).decode("ascii") != metin:
        raise ValueError("kanonik olmayan base64")
    return veri


def _pss_tamsayi_mi(deger):
    """JSON tam sayısı: int, bool değil."""
    return isinstance(deger, int) and not isinstance(deger, bool)


def _pss_okuyucu(veri):
    """%PDF- imzalı baytları strict=False ile açar; şifreli ya da sayfasız belge geçersizdir.
    Çağıran, pypdf istisnalarını çeviren blok içinde çağırır."""
    if not veri.startswith(b"%PDF-"):
        raise ValueError("pdf imzasi yok")
    okuyucu = _pss_pypdf.PdfReader(_pss_io.BytesIO(veri), strict=False)
    if okuyucu.is_encrypted:
        raise ValueError("sifreli pdf")
    if len(okuyucu.pages) == 0:
        raise ValueError("sayfa yok")
    return okuyucu


def _pss_yaz(yazici):
    akis = _pss_io.BytesIO()
    yazici.write(akis)
    return _pss_base64.b64encode(akis.getvalue()).decode("ascii")


def _pss_sayfa_listesi(sayfalar, farkli):
    """1–1000 öğeli JSON tam sayı dizisi; farkli doğruysa yineleme yasak. Üst sınır okumadan sonra denetlenir."""
    if not isinstance(sayfalar, list) or not 1 <= len(sayfalar) <= 1000:
        raise ValueError("pages dizisi")
    for n in sayfalar:
        if not _pss_tamsayi_mi(n) or n < 1:
            raise ValueError("sayfa numarasi")
    if farkli and len(set(sayfalar)) != len(sayfalar):
        raise ValueError("yinelenen sayfa")
    return sayfalar


def _pss_sayfa_sinir(sayfalar, sayi):
    for n in sayfalar:
        if n > sayi:
            raise ValueError("sayfa sayisindan buyuk")


def _pss_isle(veri, sayfalar):
    try:
        with _pss_warnings.catch_warnings():
            _pss_warnings.simplefilter("ignore")
            okuyucu = _pss_okuyucu(veri)
            _pss_sayfa_sinir(sayfalar, len(okuyucu.pages))
            yazici = _pss_pypdf.PdfWriter()
            for n in sayfalar:
                yazici.add_page(okuyucu.pages[n - 1])
            return _pss_yaz(yazici)
    except ValueError:
        raise
    except Exception:
        raise ValueError("pdf islenemedi") from None


def perform(request):
    if not isinstance(request, dict) or set(request) != {"pdf_base64", "pages"}:
        raise ValueError("istek alanlari")
    veri = _pss_b64_coz(request["pdf_base64"])
    sayfalar = _pss_sayfa_listesi(request["pages"], farkli=False)
    return {"pdf_base64": _pss_isle(veri, sayfalar)}
