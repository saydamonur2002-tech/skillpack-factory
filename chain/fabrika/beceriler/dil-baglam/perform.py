# dil-baglam: tümcenin gramer bağlamını verir (Weisgerber vektörü).
_DB_KURAL = [
    'Gramer baglamı kurar.sözün dikte ettigi cevabı değiştirir.',
    'Nesnel bir durum bildirme en tutarlı olandır.',
    'Mantık işlevseldir',
]


def _db_denetle(request):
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


def _db_kucuk(s):
    return s.replace("I", "ı").replace("İ", "i").lower()


def _db_kavram(s):
    return "/".join(sorted({_db_kucuk(a["kok"]) for a in s["adaylar"]}))


def perform(request):
    bilinen = _db_denetle(request)
    if not bilinen:
        return {"durum": "bilmiyorum", "neden": "kavram-yok", "kural": _DB_KURAL}
    baglam = []
    for s in bilinen:
        gramer = []
        for a in s["adaylar"]:
            yazi = " ".join([a["tur"]] + a["ekler"])
            if yazi not in gramer:
                gramer.append(yazi)
        baglam.append({"sozcuk": s["soz"], "gramer": gramer})
    return {"durum": "kesin", "kural": _DB_KURAL, "baglam": baglam}
