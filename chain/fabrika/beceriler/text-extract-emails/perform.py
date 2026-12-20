import re as _tee_re

# Sözleşme: A = [A-Za-z0-9!#$%&'*+/=?^_`{|}~-]; harf duyarlı, bayraksız (yalnız ASCII sınıflar).
_TEE_A = r"[A-Za-z0-9!#$%&'*+/=?^_`{|}~-]"
_TEE_DESEN = _tee_re.compile(
    r"(?<![A-Za-z0-9!#$%&'*+/=?^_`{|}~.-])" + _TEE_A + r"+(?:\." + _TEE_A + r"+)*@"
    r"(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?\.)+[A-Za-z]{2,63}(?![A-Za-z0-9-])(?!\.[A-Za-z0-9])")
_TEE_YEREL_SINIR = 64
_TEE_TOPLAM_SINIR = 254


def _tee_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != {"text"}:
        raise ValueError("istek alanlari")
    if not isinstance(request["text"], str):
        raise ValueError("text metin degil")


def perform(request):
    _tee_istek_denetle(request)
    satirlar = []
    for eslesme in _TEE_DESEN.finditer(request["text"]):
        adres = eslesme.group(0)
        if adres.index("@") > _TEE_YEREL_SINIR or len(adres) > _TEE_TOPLAM_SINIR:
            continue
        satirlar.append([adres, str(eslesme.start())])
    return {"table": {"columns": ["email", "start"], "rows": satirlar}}
