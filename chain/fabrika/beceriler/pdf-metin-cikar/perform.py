import base64 as _pmc_base64
import io as _pmc_io
import logging as _pmc_logging
import warnings as _pmc_warnings

import pypdf as _pmc_pypdf

# pypdf uyarılarını logging ile verir; işleyici yoksa Python bunları stderr'e yazar. Çıktı akışları yalnız
# sarmalayıcıya ait olsun diye pypdf kaydedicisi susturulur; okuma ve çıkarma davranışı değişmez.
_pmc_kaydedici = _pmc_logging.getLogger("pypdf")
_pmc_kaydedici.addHandler(_pmc_logging.NullHandler())
_pmc_kaydedici.propagate = False


def _pmc_b64_coz(metin):
    """Kanonik standart Base64 (RFC 4648 §4, dolgulu, boşluksuz) metnini baytlara çevirir."""
    if not isinstance(metin, str):
        raise ValueError("base64 metin degil")
    try:
        veri = _pmc_base64.b64decode(metin, validate=True)
    except (ValueError, TypeError):
        raise ValueError("gecersiz base64") from None
    if _pmc_base64.b64encode(veri).decode("ascii") != metin:
        raise ValueError("kanonik olmayan base64")
    return veri


def _pmc_sayfa_metinleri(veri):
    """PDF baytlarından sayfa sırasıyla metin listesi; pypdf'in her hatası ValueError olur."""
    try:
        with _pmc_warnings.catch_warnings():
            _pmc_warnings.simplefilter("ignore")
            okuyucu = _pmc_pypdf.PdfReader(_pmc_io.BytesIO(veri), strict=False)
            if okuyucu.is_encrypted:
                raise ValueError("sifreli pdf")
            sayfalar = okuyucu.pages
            if len(sayfalar) == 0:
                raise ValueError("sayfa yok")
            metinler = [sayfa.extract_text() for sayfa in sayfalar]
    except ValueError:
        raise
    except Exception:
        raise ValueError("pdf okunamadi") from None
    for metin in metinler:
        if not isinstance(metin, str):
            raise ValueError("metin degil")
        try:
            metin.encode("utf-8")
        except UnicodeEncodeError:
            raise ValueError("utf-8 ile yazilamayan metin") from None
    return metinler


def perform(request):
    if not isinstance(request, dict) or set(request) != {"pdf_base64"}:
        raise ValueError("istek alanlari")
    veri = _pmc_b64_coz(request["pdf_base64"])
    if not veri.startswith(b"%PDF-"):
        raise ValueError("pdf imzasi yok")
    metinler = _pmc_sayfa_metinleri(veri)
    return {"table": {"columns": ["page", "text"],
                      "rows": [[str(sira), metin] for sira, metin in enumerate(metinler, start=1)]}}
