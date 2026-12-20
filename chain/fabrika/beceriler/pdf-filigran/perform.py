import base64 as _pfg_base64
import io as _pfg_io
import logging as _pfg_logging
import warnings as _pfg_warnings

import pypdf as _pfg_pypdf

# pypdf uyarılarını logging ile verir; işleyici yoksa Python bunları stderr'e yazar. Çıktı akışları yalnız
# sarmalayıcıya ait olsun diye pypdf kaydedicisi susturulur; okuma ve yazma davranışı değişmez.
_pfg_kaydedici = _pfg_logging.getLogger("pypdf")
_pfg_kaydedici.addHandler(_pfg_logging.NullHandler())
_pfg_kaydedici.propagate = False


def _pfg_b64_coz(metin):
    """Kanonik standart Base64 (RFC 4648 §4, dolgulu, boşluksuz) metnini baytlara çevirir."""
    if not isinstance(metin, str):
        raise ValueError("base64 metin degil")
    try:
        veri = _pfg_base64.b64decode(metin, validate=True)
    except (ValueError, TypeError):
        raise ValueError("gecersiz base64") from None
    if _pfg_base64.b64encode(veri).decode("ascii") != metin:
        raise ValueError("kanonik olmayan base64")
    return veri


def _pfg_tamsayi_mi(deger):
    """JSON tam sayısı: int, bool değil."""
    return isinstance(deger, int) and not isinstance(deger, bool)


def _pfg_okuyucu(veri):
    """%PDF- imzalı baytları strict=False ile açar; şifreli ya da sayfasız belge geçersizdir.
    Çağıran, pypdf istisnalarını çeviren blok içinde çağırır."""
    if not veri.startswith(b"%PDF-"):
        raise ValueError("pdf imzasi yok")
    okuyucu = _pfg_pypdf.PdfReader(_pfg_io.BytesIO(veri), strict=False)
    if okuyucu.is_encrypted:
        raise ValueError("sifreli pdf")
    if len(okuyucu.pages) == 0:
        raise ValueError("sayfa yok")
    return okuyucu


def _pfg_yaz(yazici):
    akis = _pfg_io.BytesIO()
    yazici.write(akis)
    return _pfg_base64.b64encode(akis.getvalue()).decode("ascii")


def _pfg_sayfa_listesi(sayfalar):
    """1–1000 öğeli, birbirinden farklı JSON tam sayı dizisi. Üst sınır okumadan sonra denetlenir."""
    if not isinstance(sayfalar, list) or not 1 <= len(sayfalar) <= 1000:
        raise ValueError("pages dizisi")
    for n in sayfalar:
        if not _pfg_tamsayi_mi(n) or n < 1:
            raise ValueError("sayfa numarasi")
    if len(set(sayfalar)) != len(sayfalar):
        raise ValueError("yinelenen sayfa")
    return sayfalar


def _pfg_isle(veri, damga_veri, ustte, sayfalar):
    try:
        with _pfg_warnings.catch_warnings():
            _pfg_warnings.simplefilter("ignore")
            okuyucu = _pfg_okuyucu(veri)
            damga_okuyucusu = _pfg_okuyucu(damga_veri)
            if len(damga_okuyucusu.pages) != 1:
                raise ValueError("damga tek sayfa degil")
            sayi = len(okuyucu.pages)
            if sayfalar is None:
                secili = set(range(1, sayi + 1))
            else:
                for n in sayfalar:
                    if n > sayi:
                        raise ValueError("sayfa sayisindan buyuk")
                secili = set(sayfalar)
            yazici = _pfg_pypdf.PdfWriter()
            for sira, sayfa in enumerate(okuyucu.pages, start=1):
                if sira in secili:
                    sayfa.merge_page(damga_okuyucusu.pages[0], expand=False, over=ustte)
                yazici.add_page(sayfa)
            return _pfg_yaz(yazici)
    except ValueError:
        raise
    except Exception:
        raise ValueError("pdf islenemedi") from None


def perform(request):
    if not isinstance(request, dict) or set(request) != {"pdf_base64", "stamp_pdf_base64", "layer", "pages"}:
        raise ValueError("istek alanlari")
    veri = _pfg_b64_coz(request["pdf_base64"])
    damga_veri = _pfg_b64_coz(request["stamp_pdf_base64"])
    katman = request["layer"]
    if not isinstance(katman, str) or katman not in ("over", "under"):
        raise ValueError("layer")
    sayfalar = request["pages"]
    if sayfalar is not None:
        sayfalar = _pfg_sayfa_listesi(sayfalar)
    return {"pdf_base64": _pfg_isle(veri, damga_veri, katman == "over", sayfalar)}
