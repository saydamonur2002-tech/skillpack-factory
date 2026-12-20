import base64 as _pbr_base64
import io as _pbr_io
import logging as _pbr_logging
import warnings as _pbr_warnings

import pypdf as _pbr_pypdf

# pypdf uyarılarını logging ile verir; işleyici yoksa Python bunları stderr'e yazar. Çıktı akışları yalnız
# sarmalayıcıya ait olsun diye pypdf kaydedicisi susturulur; okuma ve yazma davranışı değişmez.
_pbr_kaydedici = _pbr_logging.getLogger("pypdf")
_pbr_kaydedici.addHandler(_pbr_logging.NullHandler())
_pbr_kaydedici.propagate = False


def _pbr_b64_coz(metin):
    """Kanonik standart Base64 (RFC 4648 §4, dolgulu, boşluksuz) metnini baytlara çevirir."""
    if not isinstance(metin, str):
        raise ValueError("base64 metin degil")
    try:
        veri = _pbr_base64.b64decode(metin, validate=True)
    except (ValueError, TypeError):
        raise ValueError("gecersiz base64") from None
    if _pbr_base64.b64encode(veri).decode("ascii") != metin:
        raise ValueError("kanonik olmayan base64")
    return veri


def _pbr_tamsayi_mi(deger):
    """JSON tam sayısı: int, bool değil."""
    return isinstance(deger, int) and not isinstance(deger, bool)


def _pbr_okuyucu(veri):
    """%PDF- imzalı baytları strict=False ile açar; şifreli ya da sayfasız belge geçersizdir.
    Çağıran, pypdf istisnalarını çeviren blok içinde çağırır."""
    if not veri.startswith(b"%PDF-"):
        raise ValueError("pdf imzasi yok")
    okuyucu = _pbr_pypdf.PdfReader(_pbr_io.BytesIO(veri), strict=False)
    if okuyucu.is_encrypted:
        raise ValueError("sifreli pdf")
    if len(okuyucu.pages) == 0:
        raise ValueError("sayfa yok")
    return okuyucu


def _pbr_yaz(yazici):
    akis = _pbr_io.BytesIO()
    yazici.write(akis)
    return _pbr_base64.b64encode(akis.getvalue()).decode("ascii")


def _pbr_isle(belgeler):
    try:
        with _pbr_warnings.catch_warnings():
            _pbr_warnings.simplefilter("ignore")
            okuyucular = [_pbr_okuyucu(veri) for veri in belgeler]
            yazici = _pbr_pypdf.PdfWriter()
            for okuyucu in okuyucular:
                for sayfa in okuyucu.pages:
                    yazici.add_page(sayfa)
            return _pbr_yaz(yazici)
    except ValueError:
        raise
    except Exception:
        raise ValueError("pdf islenemedi") from None


def perform(request):
    if not isinstance(request, dict) or set(request) != {"pdfs"}:
        raise ValueError("istek alanlari")
    pdfler = request["pdfs"]
    if not isinstance(pdfler, list) or not 2 <= len(pdfler) <= 20:
        raise ValueError("pdfs dizisi")
    belgeler = [_pbr_b64_coz(metin) for metin in pdfler]
    return {"pdf_base64": _pbr_isle(belgeler)}
