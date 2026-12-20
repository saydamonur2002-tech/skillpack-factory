import json as _json

ETIKET = {"K": "K: kesin (güvenilir kaynak)", "Z": "Z: zannî", "B": "B: bilinmiyor",
          "sayilmaz": "Gündelik sohbet, doğruluk sayılmaz"}
GEREK = {"sohbet_balonu": ("metin",), "kart": ("baslik", "metin"), "tablo": ("baslik", "satirlar")}


def perform(request):
    try:
        sablonlar = _json.loads(request["sablonlar"])
    except ValueError:
        raise ValueError("sablonlar JSON degil")
    ad = request["sablon"]
    if not isinstance(sablonlar, dict) or not isinstance(sablonlar.get(ad), dict):
        raise ValueError("sablon yok")
    for alan in ("baslik", "metin", "satirlar"):
        if (request[alan] is None) == (alan in GEREK[ad]):
            raise ValueError(alan + " bu sablona uymuyor")
    div = {"type": ad, "guven_etiketi": ETIKET[request["guven"]]}
    if request["baslik"] is not None:
        div["baslik"] = request["baslik"]
    if request["metin"] is not None:
        div["metin"] = request["metin"]
    if request["satirlar"] is not None:
        div["satirlar"] = [{"type": "tablo_satiri", "satir": s} for s in request["satirlar"]]
    return {"templates": sablonlar, "card": {"log_id": "cevap", "states": [{"state_id": 0, "div": div}]}}
