"""ses-turu: bir ünlünün Kökses Teorisi'ndeki türünü verir: sabit ya da uyumlu.

Girdi : {"ses": tek harf}
Sonuç : {"durum": "tamam", "tur": "sabit" | "uyumlu", "soz": kitabın sözü, "sayfa": n}
        {"durum": "bilmiyorum"}
Kural : (kitap, s. 112-113) sabit sesler a ve e'dir; uyumlu sesler "a, e ve o, ö'nün dışında kalan" ünlülerdir
        (ı, i, u, ü). Kitap o ve ö'yü iki kümenin de dışında tutar ve onlara tür vermez: "bilmiyorum". Ünsüzler
        ve düzeltme imli ünlüler için de "bilmiyorum". Büyük harf küçüğüyle aynı sestir.
"""
import json
from pathlib import Path

_VERI = Path(__file__).resolve().parent.parent.parent / "veri" / "kokses-okuma.json"
_D = {}


def perform(request):
    if not isinstance(request, dict) or set(request) != {"ses"} or not isinstance(request["ses"], str) \
            or len(request["ses"]) != 1:
        raise ValueError("ses")
    if not _D:
        _D.update(json.loads(_VERI.read_text(encoding="utf-8"))["sesler"])
    s = request["ses"].replace("I", "ı").replace("İ", "i").lower()
    for tur, kayit in _D.items():
        if s in kayit["harfler"]:
            return {"durum": "tamam", "tur": tur, "soz": kayit["soz"], "sayfa": kayit["sayfa"]}
    return {"durum": "bilmiyorum"}
