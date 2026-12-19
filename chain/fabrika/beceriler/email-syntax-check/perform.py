import re as _esc_re

# Sözleşme: A = [A-Za-z0-9!#$%&'*+/=?^_`{|}~-]; bayraksız, yalnız ASCII sınıflar; hep fullmatch.
_ESC_A = r"[A-Za-z0-9!#$%&'*+/=?^_`{|}~-]"
_ESC_YEREL = _esc_re.compile(_ESC_A + r"+(?:\." + _ESC_A + r"+)*")
_ESC_ETIKET = _esc_re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?")
_ESC_TLD = _esc_re.compile(r"[A-Za-z]{2,63}")
_ESC_GIRDI_EN_COK = 1000
_ESC_TOPLAM_SINIR = 254
_ESC_YEREL_SINIR = 64


def _esc_istek_denetle(request):
    """Şemanın da denetlediği koşullar; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != {"email"}:
        raise ValueError("istek alanlari")
    if not isinstance(request["email"], str) or len(request["email"]) > _ESC_GIRDI_EN_COK:
        raise ValueError("email")


def _esc_neden(adres):
    """Denetim sırasıyla ilk tutmayan kuralın kodu; hepsi tutarsa ok."""
    if adres == "":
        return "empty"
    sayi = adres.count("@")
    if sayi == 0:
        return "no_at"
    if sayi > 1:
        return "multiple_at"
    yerel, alan = adres.split("@")
    if len(adres) > _ESC_TOPLAM_SINIR:
        return "too_long"
    if yerel == "":
        return "local_empty"
    if len(yerel) > _ESC_YEREL_SINIR:
        return "local_too_long"
    if not _ESC_YEREL.fullmatch(yerel):
        return "local_invalid"
    if alan == "":
        return "domain_empty"
    etiketler = alan.split(".")
    if len(etiketler) < 2 or any(not _ESC_ETIKET.fullmatch(e) for e in etiketler):
        return "domain_invalid"
    if not _ESC_TLD.fullmatch(etiketler[-1]):
        return "tld_invalid"
    return "ok"


def perform(request):
    _esc_istek_denetle(request)
    neden = _esc_neden(request["email"])
    return {"valid": neden == "ok", "reason": neden}
