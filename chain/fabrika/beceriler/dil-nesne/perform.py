# dil-nesne: tümcenin nesnesini ve öznesini verir (Heidegger vektörü).
_DN_KURAL = [
    'Tümcenşn hitap ettigi nesneyi bilirler.',
    'Özne-nesne ilişkisini belirtir',
]


def _dn_denetle(request):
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


def _dn_kucuk(s):
    return s.replace("I", "ı").replace("İ", "i").lower()


def _dn_kavram(s):
    return "/".join(sorted({_dn_kucuk(a["kok"]) for a in s["adaylar"]}))

_DN_KISI = ("1s", "2s", "3s", "1p", "2p", "3p")


def perform(request):
    bilinen = _dn_denetle(request)
    nesne = [{"sozcuk": s["soz"], "kavram": _dn_kavram(s)} for s in bilinen
             if any("acc" in a["ekler"] for a in s["adaylar"])]
    yalin = [{"sozcuk": s["soz"], "kavram": _dn_kavram(s)} for s in bilinen
             if any(a["tur"].split(":")[0] in ("N", "Prn") and not a["ekler"] for a in s["adaylar"])]
    ozne = []
    for s in bilinen:
        kisiler = {next((e for e in a["ekler"] if e in _DN_KISI), None) if a["tur"].split(":")[0] == "V" else None
                   for a in s["adaylar"]}
        if len(kisiler) == 1 and None not in kisiler:
            ozne.append({"sozcuk": s["soz"], "kisi": kisiler.pop()})
    if not (nesne or yalin or ozne):
        return {"durum": "bilmiyorum", "neden": "nesne-yok", "kural": _DN_KURAL}
    return {"durum": "kesin", "kural": _DN_KURAL, "nesne": nesne, "ozne": ozne, "yalin": yalin}
