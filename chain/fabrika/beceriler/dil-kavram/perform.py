# dil-kavram: tümcenin kavramlarını verir (Wittgenstein vektörü).
_DK_KURAL = [
    'Basit ve güvenilir tümceler <yazılan epistemeler> dogru ise işlevlidir',
    'Dil gramere uyar.gramer neden-sonuc ilişkisi ile yazılır .',
    'Kavram sadece istenen seyi yansıtır',
]


def _dk_denetle(request):
    if not isinstance(request, dict) or set(request) != {"sozler"} or not isinstance(request["sozler"], list):
        raise ValueError("istek")
    for s in request["sozler"]:
        if not isinstance(s, dict) or set(s) != {"soz", "adaylar"} or not isinstance(s["soz"], str) or not s["soz"] \
                or not isinstance(s["adaylar"], list):
            raise ValueError("soz")
        for a in s["adaylar"]:
            if not isinstance(a, dict) or set(a) != {"kok", "tur", "ekler"} or not isinstance(a["kok"], str) or not a["kok"] \
                    or not isinstance(a["tur"], str) or not a["tur"] or not isinstance(a["ekler"], list) \
                    or not all(isinstance(e, str) and e for e in a["ekler"]):
                raise ValueError("aday")
    return [s for s in request["sozler"] if s["adaylar"]]


def _dk_kucuk(s):
    return s.replace("I", "ı").replace("İ", "i").lower()


def _dk_kavram(s):
    return "/".join(sorted({_dk_kucuk(a["kok"]) for a in s["adaylar"]}))


def perform(request):
    bilinen = _dk_denetle(request)
    if not bilinen:
        return {"durum": "bilmiyorum", "neden": "kavram-yok", "kural": _DK_KURAL}
    return {"durum": "kesin", "kural": _DK_KURAL, "kavramlar": [_dk_kavram(s) for s in bilinen]}
