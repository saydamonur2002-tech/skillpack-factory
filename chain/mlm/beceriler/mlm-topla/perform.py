"""mlm-topla (ana işlem, toparlama): adımların doldurduğu yerleri kalıpta birleştirir, metin çıktısını verir.

Girdi : {"kalip": metin, "yerler": {yer adı: metin}}
Sonuç : {"metin": metin}
Kural : kalıpta yer "{ad}" biçimindedir (ad: A-Z a-z 0-9 _ -). Kalıptaki her yerin değeri verilmiş olmalıdır;
        eksik yer, eşi olmayan "{" ya da "}" geçersiz girdidir. Değer olduğu gibi konur; kalıbın sözü değişmez.
        Kalıpta geçmeyen yer değeri kullanılmaz.
"""
import re

_YER = re.compile(r"\{([A-Za-z0-9_-]+)\}")


def perform(request):
    if not isinstance(request, dict) or set(request) != {"kalip", "yerler"}:
        raise ValueError("istek alanlari")
    kalip, yerler = request["kalip"], request["yerler"]
    if not isinstance(kalip, str) or not kalip or not isinstance(yerler, dict) \
            or not all(isinstance(a, str) and isinstance(v, str) for a, v in yerler.items()):
        raise ValueError("kalip")
    parcalar, son = [], 0
    for m in _YER.finditer(kalip):
        duz = kalip[son:m.start()]
        if "{" in duz or "}" in duz or m.group(1) not in yerler:
            raise ValueError("yer")
        parcalar += [duz, yerler[m.group(1)]]
        son = m.end()
    if "{" in kalip[son:] or "}" in kalip[son:]:
        raise ValueError("yer")
    return {"metin": "".join(parcalar) + kalip[son:]}
