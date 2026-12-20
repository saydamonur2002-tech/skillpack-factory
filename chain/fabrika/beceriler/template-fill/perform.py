import re as _tf_re

_TF_AD = _tf_re.compile(r"[A-Za-z_][A-Za-z0-9_]*")
_TF_YER_TUTUCU = _tf_re.compile(r"\{\{ *([A-Za-z_][A-Za-z0-9_]*) *\}\}")


def _tf_istek_denetle(request):
    if not isinstance(request, dict) or set(request) != {"template", "values", "missing"}:
        raise ValueError("istek alanlari")
    if not isinstance(request["template"], str):
        raise ValueError("template metin degil")
    degerler = request["values"]
    if not isinstance(degerler, dict):
        raise ValueError("values nesne degil")
    for ad, deger in degerler.items():
        if not isinstance(ad, str) or not _TF_AD.fullmatch(ad):
            raise ValueError("gecersiz ad")
        if not isinstance(deger, str):
            raise ValueError("deger metin degil")
    if not isinstance(request["missing"], str) or request["missing"] not in ("error", "empty", "keep"):
        raise ValueError("gecersiz missing")


def perform(request):
    _tf_istek_denetle(request)
    degerler, kip = request["values"], request["missing"]
    eksik = set()

    def _tf_degistir(eslesme):
        ad = eslesme.group(1)
        if ad in degerler:
            return degerler[ad]
        eksik.add(ad)
        return "" if kip == "empty" else eslesme.group(0)

    metin = _TF_YER_TUTUCU.sub(_tf_degistir, request["template"])
    if eksik and kip == "error":
        raise ValueError("degeri olmayan ad")
    return {"text": metin, "missing": sorted(eksik)}
