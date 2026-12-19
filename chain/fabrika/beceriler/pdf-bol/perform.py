import base64 as _pbl_base64
import io as _pbl_io
import logging as _pbl_logging
import warnings as _pbl_warnings

import pypdf as _pbl_pypdf

# pypdf uyarılarını logging ile verir; işleyici yoksa Python bunları stderr'e yazar. Çıktı akışları yalnız
# sarmalayıcıya ait olsun diye pypdf kaydedicisi susturulur; okuma ve yazma davranışı değişmez.
_pbl_kaydedici = _pbl_logging.getLogger("pypdf")
_pbl_kaydedici.addHandler(_pbl_logging.NullHandler())
_pbl_kaydedici.propagate = False


def _pbl_b64_coz(metin):
    """Kanonik standart Base64 (RFC 4648 §4, dolgulu, boşluksuz) metnini baytlara çevirir."""
    if not isinstance(metin, str):
        raise ValueError("base64 metin degil")
    try:
        veri = _pbl_base64.b64decode(metin, validate=True)
    except (ValueError, TypeError):
        raise ValueError("gecersiz base64") from None
    if _pbl_base64.b64encode(veri).decode("ascii") != metin:
        raise ValueError("kanonik olmayan base64")
    return veri


def _pbl_tamsayi_mi(deger):
    """JSON tam sayısı: int, bool değil."""
    return isinstance(deger, int) and not isinstance(deger, bool)


def _pbl_okuyucu(veri):
    """%PDF- imzalı baytları strict=False ile açar; şifreli ya da sayfasız belge geçersizdir.
    Çağıran, pypdf istisnalarını çeviren blok içinde çağırır."""
    if not veri.startswith(b"%PDF-"):
        raise ValueError("pdf imzasi yok")
    okuyucu = _pbl_pypdf.PdfReader(_pbl_io.BytesIO(veri), strict=False)
    if okuyucu.is_encrypted:
        raise ValueError("sifreli pdf")
    if len(okuyucu.pages) == 0:
        raise ValueError("sayfa yok")
    return okuyucu


def _pbl_yaz(yazici):
    akis = _pbl_io.BytesIO()
    yazici.write(akis)
    return _pbl_base64.b64encode(akis.getvalue()).decode("ascii")


def _pbl_araliklar(araliklar):
    """1–100 öğeli dizi; her öğe iki JSON tam sayılı dizi, 1 ≤ ilk ≤ son. Üst sınır okumadan sonra denetlenir."""
    if not isinstance(araliklar, list) or not 1 <= len(araliklar) <= 100:
        raise ValueError("ranges dizisi")
    for aralik in araliklar:
        if not isinstance(aralik, list) or len(aralik) != 2:
            raise ValueError("aralik bicimi")
        ilk, son = aralik
        if not _pbl_tamsayi_mi(ilk) or not _pbl_tamsayi_mi(son):
            raise ValueError("aralik degeri")
        if not 1 <= ilk <= son:
            raise ValueError("aralik sirasi")
    return araliklar


def _pbl_isle(veri, araliklar):
    try:
        with _pbl_warnings.catch_warnings():
            _pbl_warnings.simplefilter("ignore")
            okuyucu = _pbl_okuyucu(veri)
            sayi = len(okuyucu.pages)
            for _ilk, son in araliklar:
                if son > sayi:
                    raise ValueError("sayfa sayisindan buyuk")
            ciktilar = []
            for ilk, son in araliklar:
                yazici = _pbl_pypdf.PdfWriter()
                for sira in range(ilk - 1, son):
                    yazici.add_page(okuyucu.pages[sira])
                ciktilar.append(_pbl_yaz(yazici))
            return ciktilar
    except ValueError:
        raise
    except Exception:
        raise ValueError("pdf islenemedi") from None


def perform(request):
    if not isinstance(request, dict) or set(request) != {"pdf_base64", "ranges"}:
        raise ValueError("istek alanlari")
    veri = _pbl_b64_coz(request["pdf_base64"])
    araliklar = _pbl_araliklar(request["ranges"])
    return {"pdfs": _pbl_isle(veri, araliklar)}
