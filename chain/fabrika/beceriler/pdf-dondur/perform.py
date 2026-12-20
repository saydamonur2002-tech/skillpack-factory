import base64 as _pdn_base64
import io as _pdn_io
import logging as _pdn_logging
import warnings as _pdn_warnings

import pypdf as _pdn_pypdf

# pypdf uyarılarını logging ile verir; işleyici yoksa Python bunları stderr'e yazar. Çıktı akışları yalnız
# sarmalayıcıya ait olsun diye pypdf kaydedicisi susturulur; okuma ve yazma davranışı değişmez.
_pdn_kaydedici = _pdn_logging.getLogger("pypdf")
_pdn_kaydedici.addHandler(_pdn_logging.NullHandler())
_pdn_kaydedici.propagate = False


def _pdn_b64_coz(metin):
    """Kanonik standart Base64 (RFC 4648 §4, dolgulu, boşluksuz) metnini baytlara çevirir."""
    if not isinstance(metin, str):
        raise ValueError("base64 metin degil")
    try:
        veri = _pdn_base64.b64decode(metin, validate=True)
    except (ValueError, TypeError):
        raise ValueError("gecersiz base64") from None
    if _pdn_base64.b64encode(veri).decode("ascii") != metin:
        raise ValueError("kanonik olmayan base64")
    return veri


def _pdn_tamsayi_mi(deger):
    """JSON tam sayısı: int, bool değil."""
    return isinstance(deger, int) and not isinstance(deger, bool)


def _pdn_okuyucu(veri):
    """%PDF- imzalı baytları strict=False ile açar; şifreli ya da sayfasız belge geçersizdir.
    Çağıran, pypdf istisnalarını çeviren blok içinde çağırır."""
    if not veri.startswith(b"%PDF-"):
        raise ValueError("pdf imzasi yok")
    okuyucu = _pdn_pypdf.PdfReader(_pdn_io.BytesIO(veri), strict=False)
    if okuyucu.is_encrypted:
        raise ValueError("sifreli pdf")
    if len(okuyucu.pages) == 0:
        raise ValueError("sayfa yok")
    return okuyucu


def _pdn_yaz(yazici):
    akis = _pdn_io.BytesIO()
    yazici.write(akis)
    return _pdn_base64.b64encode(akis.getvalue()).decode("ascii")


def _pdn_sayfa_listesi(sayfalar, farkli):
    """1–1000 öğeli JSON tam sayı dizisi; farkli doğruysa yineleme yasak. Üst sınır okumadan sonra denetlenir."""
    if not isinstance(sayfalar, list) or not 1 <= len(sayfalar) <= 1000:
        raise ValueError("pages dizisi")
    for n in sayfalar:
        if not _pdn_tamsayi_mi(n) or n < 1:
            raise ValueError("sayfa numarasi")
    if farkli and len(set(sayfalar)) != len(sayfalar):
        raise ValueError("yinelenen sayfa")
    return sayfalar


def _pdn_sayfa_sinir(sayfalar, sayi):
    for n in sayfalar:
        if n > sayi:
            raise ValueError("sayfa sayisindan buyuk")


def _pdn_isle(veri, aci, sayfalar):
    try:
        with _pdn_warnings.catch_warnings():
            _pdn_warnings.simplefilter("ignore")
            okuyucu = _pdn_okuyucu(veri)
            sayi = len(okuyucu.pages)
            if sayfalar is None:
                secili = set(range(1, sayi + 1))
            else:
                _pdn_sayfa_sinir(sayfalar, sayi)
                secili = set(sayfalar)
            yazici = _pdn_pypdf.PdfWriter()
            for sira, sayfa in enumerate(okuyucu.pages, start=1):
                if sira in secili:
                    sayfa.rotate(aci)
                yazici.add_page(sayfa)
            return _pdn_yaz(yazici)
    except ValueError:
        raise
    except Exception:
        raise ValueError("pdf islenemedi") from None


def perform(request):
    if not isinstance(request, dict) or set(request) != {"pdf_base64", "angle", "pages"}:
        raise ValueError("istek alanlari")
    veri = _pdn_b64_coz(request["pdf_base64"])
    aci = request["angle"]
    if not _pdn_tamsayi_mi(aci) or aci not in (90, 180, 270):
        raise ValueError("angle")
    sayfalar = request["pages"]
    if sayfalar is not None:
        sayfalar = _pdn_sayfa_listesi(sayfalar, farkli=True)
    return {"pdf_base64": _pdn_isle(veri, aci, sayfalar)}
