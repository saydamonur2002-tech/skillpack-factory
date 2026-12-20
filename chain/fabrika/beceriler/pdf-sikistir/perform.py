import base64 as _psk_base64
import io as _psk_io
import logging as _psk_logging
import warnings as _psk_warnings

import pypdf as _psk_pypdf

# pypdf uyarılarını logging ile verir; işleyici yoksa Python bunları stderr'e yazar. Çıktı akışları yalnız
# sarmalayıcıya ait olsun diye pypdf kaydedicisi susturulur; okuma ve yazma davranışı değişmez.
_psk_kaydedici = _psk_logging.getLogger("pypdf")
_psk_kaydedici.addHandler(_psk_logging.NullHandler())
_psk_kaydedici.propagate = False


def _psk_b64_coz(metin):
    """Kanonik standart Base64 (RFC 4648 §4, dolgulu, boşluksuz) metnini baytlara çevirir."""
    if not isinstance(metin, str):
        raise ValueError("base64 metin degil")
    try:
        veri = _psk_base64.b64decode(metin, validate=True)
    except (ValueError, TypeError):
        raise ValueError("gecersiz base64") from None
    if _psk_base64.b64encode(veri).decode("ascii") != metin:
        raise ValueError("kanonik olmayan base64")
    return veri


def _psk_tamsayi_mi(deger):
    """JSON tam sayısı: int, bool değil."""
    return isinstance(deger, int) and not isinstance(deger, bool)


def _psk_okuyucu(veri):
    """%PDF- imzalı baytları strict=False ile açar; şifreli ya da sayfasız belge geçersizdir.
    Çağıran, pypdf istisnalarını çeviren blok içinde çağırır."""
    if not veri.startswith(b"%PDF-"):
        raise ValueError("pdf imzasi yok")
    okuyucu = _psk_pypdf.PdfReader(_psk_io.BytesIO(veri), strict=False)
    if okuyucu.is_encrypted:
        raise ValueError("sifreli pdf")
    if len(okuyucu.pages) == 0:
        raise ValueError("sayfa yok")
    return okuyucu


def _psk_yaz(yazici):
    akis = _psk_io.BytesIO()
    yazici.write(akis)
    return _psk_base64.b64encode(akis.getvalue()).decode("ascii")


def _psk_isle(veri):
    try:
        with _psk_warnings.catch_warnings():
            _psk_warnings.simplefilter("ignore")
            okuyucu = _psk_okuyucu(veri)
            yazici = _psk_pypdf.PdfWriter()
            for sayfa in okuyucu.pages:
                yazici.add_page(sayfa)
            # Yalnız yinelenen nesne birleştirme ve başvurulmayan nesne atma; akış sıkıştırma yok (sözleşme).
            yazici.compress_identical_objects(remove_duplicates=True, remove_unreferenced=True)
            return _psk_yaz(yazici)
    except ValueError:
        raise
    except Exception:
        raise ValueError("pdf islenemedi") from None


def perform(request):
    if not isinstance(request, dict) or set(request) != {"pdf_base64"}:
        raise ValueError("istek alanlari")
    veri = _psk_b64_coz(request["pdf_base64"])
    return {"pdf_base64": _psk_isle(veri)}
