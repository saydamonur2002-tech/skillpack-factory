import base64 as _pon_base64
import io as _pon_io
import logging as _pon_logging
import warnings as _pon_warnings

import pypdf as _pon_pypdf

# pypdf uyarılarını logging ile verir; işleyici yoksa Python bunları stderr'e yazar. Çıktı akışları yalnız
# sarmalayıcıya ait olsun diye pypdf kaydedicisi susturulur; okuma ve yazma davranışı değişmez.
_pon_kaydedici = _pon_logging.getLogger("pypdf")
_pon_kaydedici.addHandler(_pon_logging.NullHandler())
_pon_kaydedici.propagate = False


def _pon_b64_coz(metin):
    """Kanonik standart Base64 (RFC 4648 §4, dolgulu, boşluksuz) metnini baytlara çevirir."""
    if not isinstance(metin, str):
        raise ValueError("base64 metin degil")
    try:
        veri = _pon_base64.b64decode(metin, validate=True)
    except (ValueError, TypeError):
        raise ValueError("gecersiz base64") from None
    if _pon_base64.b64encode(veri).decode("ascii") != metin:
        raise ValueError("kanonik olmayan base64")
    return veri


def _pon_tamsayi_mi(deger):
    """JSON tam sayısı: int, bool değil."""
    return isinstance(deger, int) and not isinstance(deger, bool)


def _pon_okuyucu(veri):
    """%PDF- imzalı baytları strict=False ile açar; şifreli ya da sayfasız belge geçersizdir.
    Çağıran, pypdf istisnalarını çeviren blok içinde çağırır."""
    if not veri.startswith(b"%PDF-"):
        raise ValueError("pdf imzasi yok")
    okuyucu = _pon_pypdf.PdfReader(_pon_io.BytesIO(veri), strict=False)
    if okuyucu.is_encrypted:
        raise ValueError("sifreli pdf")
    if len(okuyucu.pages) == 0:
        raise ValueError("sayfa yok")
    return okuyucu


def _pon_yaz(yazici):
    akis = _pon_io.BytesIO()
    yazici.write(akis)
    return _pon_base64.b64encode(akis.getvalue()).decode("ascii")


def _pon_isle(veri):
    try:
        with _pon_warnings.catch_warnings():
            _pon_warnings.simplefilter("ignore")
            okuyucu = _pon_okuyucu(veri)
            yazici = _pon_pypdf.PdfWriter()
            for sayfa in okuyucu.pages:
                yazici.add_page(sayfa)
            return _pon_yaz(yazici)
    except ValueError:
        raise
    except Exception:
        raise ValueError("pdf islenemedi") from None


def perform(request):
    if not isinstance(request, dict) or set(request) != {"pdf_base64"}:
        raise ValueError("istek alanlari")
    veri = _pon_b64_coz(request["pdf_base64"])
    return {"pdf_base64": _pon_isle(veri)}
