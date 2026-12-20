import base64 as _pfd_base64
import io as _pfd_io
import logging as _pfd_logging
import warnings as _pfd_warnings

import pypdf as _pfd_pypdf

# pypdf uyarılarını logging ile verir; işleyici yoksa Python bunları stderr'e yazar. Çıktı akışları yalnız
# sarmalayıcıya ait olsun diye pypdf kaydedicisi susturulur; okuma ve yazma davranışı değişmez.
_pfd_kaydedici = _pfd_logging.getLogger("pypdf")
_pfd_kaydedici.addHandler(_pfd_logging.NullHandler())
_pfd_kaydedici.propagate = False


def _pfd_b64_coz(metin):
    """Kanonik standart Base64 (RFC 4648 §4, dolgulu, boşluksuz) metnini baytlara çevirir."""
    if not isinstance(metin, str):
        raise ValueError("base64 metin degil")
    try:
        veri = _pfd_base64.b64decode(metin, validate=True)
    except (ValueError, TypeError):
        raise ValueError("gecersiz base64") from None
    if _pfd_base64.b64encode(veri).decode("ascii") != metin:
        raise ValueError("kanonik olmayan base64")
    return veri


def _pfd_tamsayi_mi(deger):
    """JSON tam sayısı: int, bool değil."""
    return isinstance(deger, int) and not isinstance(deger, bool)


def _pfd_okuyucu(veri):
    """%PDF- imzalı baytları strict=False ile açar; şifreli ya da sayfasız belge geçersizdir.
    Çağıran, pypdf istisnalarını çeviren blok içinde çağırır."""
    if not veri.startswith(b"%PDF-"):
        raise ValueError("pdf imzasi yok")
    okuyucu = _pfd_pypdf.PdfReader(_pfd_io.BytesIO(veri), strict=False)
    if okuyucu.is_encrypted:
        raise ValueError("sifreli pdf")
    if len(okuyucu.pages) == 0:
        raise ValueError("sayfa yok")
    return okuyucu


def _pfd_yaz(yazici):
    akis = _pfd_io.BytesIO()
    yazici.write(akis)
    return _pfd_base64.b64encode(akis.getvalue()).decode("ascii")


def _pfd_alanlar(alanlar):
    """1–200 anahtarlı nesne; her değer 0–1000 karakterlik metin. Adların belgede olması okumadan sonra denetlenir."""
    if not isinstance(alanlar, dict) or not 1 <= len(alanlar) <= 200:
        raise ValueError("fields nesnesi")
    for ad, deger in alanlar.items():
        if not isinstance(ad, str):
            raise ValueError("alan adi")
        if not isinstance(deger, str) or len(deger) > 1000:
            raise ValueError("alan degeri")
    return alanlar


def _pfd_isle(veri, alanlar):
    try:
        with _pfd_warnings.catch_warnings():
            _pfd_warnings.simplefilter("ignore")
            okuyucu = _pfd_okuyucu(veri)
            belge_alanlari = okuyucu.get_fields()
            if not belge_alanlari:
                raise ValueError("form yok")
            for ad in alanlar:
                if ad not in belge_alanlari:
                    raise ValueError("belgede olmayan alan")
                if belge_alanlari[ad].get("/FT") != "/Tx":
                    raise ValueError("metin alani degil")
            yazici = _pfd_pypdf.PdfWriter(clone_from=okuyucu)
            yazici.update_page_form_field_values(None, dict(alanlar), auto_regenerate=False)
            return _pfd_yaz(yazici)
    except ValueError:
        raise
    except Exception:
        raise ValueError("pdf islenemedi") from None


def perform(request):
    if not isinstance(request, dict) or set(request) != {"pdf_base64", "fields"}:
        raise ValueError("istek alanlari")
    veri = _pfd_b64_coz(request["pdf_base64"])
    alanlar = _pfd_alanlar(request["fields"])
    return {"pdf_base64": _pfd_isle(veri, alanlar)}
