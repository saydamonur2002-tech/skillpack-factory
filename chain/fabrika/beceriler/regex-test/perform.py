import re as _rxt_re
import warnings as _rxt_warnings

_RXT_BAYRAKLAR = {"ignorecase": _rxt_re.IGNORECASE, "multiline": _rxt_re.MULTILINE, "dotall": _rxt_re.DOTALL}
_RXT_EN_COK = 1000


def _rxt_istek_denetle(request):
    """Şemanın da denetlediği biçim koşulları; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != {"pattern", "text", "flags"}:
        raise ValueError("istek alanlari")
    desen = request["pattern"]
    if not isinstance(desen, str) or not 1 <= len(desen) <= 1000:
        raise ValueError("pattern")
    if not isinstance(request["text"], str):
        raise ValueError("text")
    bayraklar = request["flags"]
    if not isinstance(bayraklar, dict) or set(bayraklar) != set(_RXT_BAYRAKLAR):
        raise ValueError("flags alanlari")
    if any(not isinstance(bayraklar[ad], bool) for ad in _RXT_BAYRAKLAR):
        raise ValueError("flags turu")


def perform(request):
    _rxt_istek_denetle(request)
    bayrak = 0
    for ad, deger in _RXT_BAYRAKLAR.items():
        if request["flags"][ad]:
            bayrak |= deger
    with _rxt_warnings.catch_warnings():
        # Derleme uyarıları (FutureWarning vb.) stderr'e desen parçası yazmasın.
        _rxt_warnings.simplefilter("ignore")
        try:
            derli = _rxt_re.compile(request["pattern"], bayrak)
        except Exception:  # noqa: BLE001 - re.error, OverflowError, RecursionError: hepsi derlenemeyen desen
            raise ValueError("derlenemeyen desen") from None
    eslesmeler = []
    kesildi = False
    for eslesme in derli.finditer(request["text"]):
        if len(eslesmeler) == _RXT_EN_COK:
            kesildi = True
            break
        eslesmeler.append({"match": eslesme.group(0), "start": eslesme.start(), "end": eslesme.end(),
                           "groups": list(eslesme.groups())})
    return {"matches": eslesmeler, "truncated": kesildi}
