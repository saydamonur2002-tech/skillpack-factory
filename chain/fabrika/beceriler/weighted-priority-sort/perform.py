import re as _wps_re
from decimal import Context as _WpsBaglam, Decimal as _WpsOndalik, Inexact as _WpsKesinOlmayan, \
    InvalidOperation as _WpsGecersizIslem, Overflow as _WpsTasma, Rounded as _WpsYuvarlandi

_WPS_ONDALIK_DESENI = _wps_re.compile(r"-?[0-9]{1,15}(?:\.[0-9]{1,8})?")
# En büyük çarpım 30 tam + 16 kesir basamağı, 20 terimli toplam en çok 48 anlamlı basamak; 100 basamak bol gelir.
# Inexact/Rounded tuzakları hesap kesin değilse işlemi durdurur (bu girdi sınırlarında olmaz).
_WPS_BAGLAM = _WpsBaglam(prec=100, Emin=-999999, Emax=999999,
                         traps=[_WpsGecersizIslem, _WpsTasma, _WpsKesinOlmayan, _WpsYuvarlandi])


def _wps_ondalik(metin):
    if not isinstance(metin, str) or not _WPS_ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("ondalik degil")
    return _WpsOndalik(metin)


def _wps_ad(deger):
    if not isinstance(deger, str) or not 1 <= len(deger) <= 100:
        raise ValueError("ad uzunlugu")
    return deger


def _wps_yaz(deger):
    """Kesin değer; kesirli kısmın sondaki sıfırları ve gereksiz nokta atılır, sıfır `0` (eksi sıfır yok)."""
    if deger.is_zero():
        return "0"
    metin = format(deger, "f")
    if "." in metin:
        metin = metin.rstrip("0").rstrip(".")
    return metin


def _wps_istek_denetle(request):
    """Şemanın da denetlediği biçim ve alanlar arası koşullar; perform doğrudan çağrıldığında da ValueError versin diye."""
    if not isinstance(request, dict) or set(request) != {"items", "weights"}:
        raise ValueError("istek alanlari")
    agirliklar = request["weights"]
    if not isinstance(agirliklar, dict) or not 1 <= len(agirliklar) <= 20:
        raise ValueError("weights")
    agirlik = {_wps_ad(olcut): _wps_ondalik(deger) for olcut, deger in agirliklar.items()}
    ogeler = request["items"]
    if not isinstance(ogeler, list) or not 1 <= len(ogeler) <= 1000:
        raise ValueError("items")
    gorulen = set()
    acik = []
    for oge in ogeler:
        if not isinstance(oge, dict) or set(oge) != {"id", "scores"}:
            raise ValueError("oge alanlari")
        kimlik = _wps_ad(oge["id"])
        if kimlik in gorulen:
            raise ValueError("yinelenen id")
        gorulen.add(kimlik)
        puanlar = oge["scores"]
        if not isinstance(puanlar, dict) or set(puanlar) != set(agirlik):
            raise ValueError("olcutler")
        acik.append((kimlik, {olcut: _wps_ondalik(deger) for olcut, deger in puanlar.items()}))
    return agirlik, acik


def perform(request):
    agirlik, ogeler = _wps_istek_denetle(request)
    olcutler = sorted(agirlik)
    toplamlar = []
    for kimlik, puan in ogeler:
        toplam = _WpsOndalik(0)
        for olcut in olcutler:
            toplam = _WPS_BAGLAM.add(toplam, _WPS_BAGLAM.multiply(agirlik[olcut], puan[olcut]))
        toplamlar.append((kimlik, toplam))
    # Büyükten küçüğe; sorted kararlı olduğundan eşitlikte items sırası korunur.
    sirali = sorted(range(len(toplamlar)), key=lambda i: toplamlar[i][1], reverse=True)
    sonuc = []
    for i in sirali:
        kimlik, toplam = toplamlar[i]
        sonuc.append({"id": kimlik, "total": _wps_yaz(toplam),
                      "rank": 1 + sum(1 for _, diger in toplamlar if diger > toplam)})
    return {"ranking": sonuc}
