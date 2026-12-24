"""kokses-okuma: bir değinge ve köksesin Kökses Teorisi kitabındaki okumasını verir.

Girdi : {"deginge": tek ünsüz ya da "", "kokses": iki harf (ünlü + ünsüz)}
Sonuç : {"deginge": okuma | {"durum": "yok"} | {"durum": "bilmiyorum"}, "kokses": okuma | {"durum": "bilmiyorum"}}
        okuma = {"durum": "tamam", "soz": kitabın sözü, "sayfa": n, ...}
Kural : okuma veri/kokses-okuma.json dosyasındaki kayıttır: kitabın kendi sözü ve sayfası. Kitabın okuma yazmadığı
        değinge (t, d, m, p, v, z, h, f, l ...) ve kökses için okuma üretilmez: "bilmiyorum". Değinge yoksa ("")
        "yok". Kitap r için "değinge olarak bulunmaz" der; r verilirse bu söz döner (durum "deginge-degil").
        Bu okumalar yazarın yorumudur; beceri onları yalnız aktarır, doğrulamaz ve birleştirip yeni anlam kurmaz.
"""
import json
from pathlib import Path

_VERI = Path(__file__).resolve().parent.parent.parent / "veri" / "kokses-okuma.json"
_D = {}


def perform(request):
    if not isinstance(request, dict) or set(request) != {"deginge", "kokses"} \
            or not isinstance(request["deginge"], str) or len(request["deginge"]) > 1 \
            or not isinstance(request["kokses"], str) or len(request["kokses"]) != 2:
        raise ValueError("istek")
    if not _D:
        _D.update(json.loads(_VERI.read_text(encoding="utf-8")))
    d, k = request["deginge"], request["kokses"]
    if not d:
        deginge = {"durum": "yok"}
    elif d in _D["degingeler"]:
        deginge = dict(_D["degingeler"][d], durum="tamam")
    elif d in _D["deginge_olmayan"]:
        deginge = dict(_D["deginge_olmayan"][d], durum="deginge-degil")
    else:
        deginge = {"durum": "bilmiyorum"}
    kokses = dict(_D["koksesler"][k], durum="tamam") if k in _D["koksesler"] else {"durum": "bilmiyorum"}
    return {"deginge": deginge, "kokses": kokses}
