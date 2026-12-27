# ulak-sec: hafızadan gelen bir tümceyi konu için alır mı (eşleştirici arayüzün, Ulak'ın seçimi).
_US_KAPANIS = "\"'”’»)]"


def perform(request):
    if not isinstance(request, dict) or set(request) != {"tumce", "konu", "nesne", "yalin", "baglam"} \
            or not isinstance(request["tumce"], str) or not isinstance(request["konu"], str) or not request["konu"]:
        raise ValueError("istek")
    for alan in ("nesne", "yalin"):
        if not isinstance(request[alan], list) or not all(
                isinstance(x, dict) and set(x) == {"sozcuk", "kavram"} and isinstance(x["sozcuk"], str)
                and isinstance(x["kavram"], str) for x in request[alan]):
            raise ValueError(alan)
    if not isinstance(request["baglam"], list) or not all(
            isinstance(b, dict) and set(b) == {"sozcuk", "gramer"} and isinstance(b["sozcuk"], str)
            and isinstance(b["gramer"], list) and b["gramer"] and all(isinstance(g, str) and g for g in b["gramer"])
            for b in request["baglam"]):
        raise ValueError("baglam")
    if request["konu"] not in [x["kavram"] for x in request["nesne"] + request["yalin"]]:
        return {"alir": False, "yonerge": "Heidegger"}
    if request["tumce"].rstrip().rstrip(_US_KAPANIS).endswith("?"):
        return {"alir": False, "yonerge": "Weisgerber"}
    for b in request["baglam"]:
        if all(g.split()[0].split(":")[0] == "Q" or "imp" in g.split() or "opt" in g.split() for g in b["gramer"]):
            return {"alir": False, "yonerge": "Weisgerber"}
    return {"alir": True, "yonerge": None}
