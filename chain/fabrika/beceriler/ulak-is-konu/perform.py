# ulak-is-konu: komutun işini ve konusunu seçer (eşleştirici arayüzün, Ulak'ın seçimi).
_UIK_SORU_ISI = "anlat"


def perform(request):
    if not isinstance(request, dict) or set(request) != {"sozler", "ozne"} or not isinstance(request["sozler"], list) \
            or not isinstance(request["ozne"], list) or not all(isinstance(o, str) and o for o in request["ozne"]):
        raise ValueError("istek")
    sozler = request["sozler"]
    for s in sozler:
        if not isinstance(s, dict) or set(s) != {"soz", "adaylar"} or not isinstance(s["soz"], str) or not s["soz"] \
                or not isinstance(s["adaylar"], list):
            raise ValueError("soz")
        for a in s["adaylar"]:
            if not isinstance(a, dict) or set(a) != {"kok", "tur", "ekler"} or not isinstance(a["kok"], str) or not a["kok"] \
                    or not isinstance(a["tur"], str) or not a["tur"] or not isinstance(a["ekler"], list) \
                    or not all(isinstance(e, str) and e for e in a["ekler"]):
                raise ValueError("aday")
    bilmiyorum = lambda neden: {"durum": "bilmiyorum", "neden": neden}
    if not sozler:
        return bilmiyorum("soz-yok")
    if not all(s["adaylar"] for s in sozler):
        return bilmiyorum("taninmayan-soz")
    is_sozleri = [s for s in sozler if s["soz"] in request["ozne"]]
    if is_sozleri:
        kokler = [sorted({a["kok"] for a in s["adaylar"]}) for s in is_sozleri]
        konu = [s["soz"] for s in sozler if s["soz"] not in request["ozne"]]
        if not konu:
            return bilmiyorum("konu-yok")
        if not all(len(k) == 1 for k in kokler):
            return bilmiyorum("is-koku-belirsiz")
        return {"durum": "tamam", "is": [k[0] for k in kokler], "konu": konu, "soru": False}
    soru = lambda a: "qst" in a["tur"].split(":")
    soru_sozleri = [s["soz"] for n, s in enumerate(sozler) if all(soru(a) for a in s["adaylar"]) or (
        n == len(sozler) - 1 and any(soru(a) for a in s["adaylar"]))]
    if not soru_sozleri:
        return bilmiyorum("is-yok")
    konu = [s["soz"] for s in sozler if s["soz"] not in soru_sozleri]
    if not konu:
        return bilmiyorum("konu-yok")
    return {"durum": "tamam", "is": [_UIK_SORU_ISI], "konu": konu, "soru": True}
