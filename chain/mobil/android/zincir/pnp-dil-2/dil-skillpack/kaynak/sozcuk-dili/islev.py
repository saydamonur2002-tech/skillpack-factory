# ---------------------------------------------------------------- işlev
# Onur (19 Ara 10:53): "eşlestirme iki ayrı dili anlayabilir mi yazımda"; 11:08 (37. paket önerisine): "ekleyelim=>testi yapalım."
# KURAL: metin sözcüklere ayrılır (harf olmayan her karakter ayırır; kesmeden sonraki ek atılır: İstanbul'a -> istanbul'a -> istanbul).
# Her sözcük her dil kümesinde (assets/diller/<dil>.json) ayrı ayrı aranır: kümenin sozcukler ve durak_sozcukler bölümü.
# Sözcük o dilin küçük harf kuralıyla küçültülür (tr/az: I -> ı, İ -> i). Bulunduğu her küme sözcüğün dilidir.
# Kümeler birbirini okumaz; sözcük birden çok kümede varsa hepsi verilir (seçim yapılmaz).
# SEÇİM (benim): kümeler _sira.json sırasıyla; boşluksuz yazılan diller (zh, ja, th) için yalnız sözcüğün tamamı aranır.
# Hiçbir sözcük hiçbir kümede yoksa bilmiyorum.
import unicodedata



# Hafıza dil başına ayrı kümedir: assets/diller/<dil>.json; asallar her kümede 2'den başlar.
# Kümeler birbirinin asalını okumaz; kümeler arası köprü yalnız etiket adıdır.
def _kume_oku(dil):
    return json.loads((KOK / "assets" / "diller" / (dil + ".json")).read_text("utf-8"))


def _kume_listesi():
    return json.loads((KOK / "assets" / "diller" / "_sira.json").read_text("utf-8"))


def _kumeleri_yan_yana(diller):
    """Birden çok dil kümesini okur; dil anahtarlı bölümleri yan yana koyar. Asallar (ozellikler) birleştirilmez."""
    h = {"sozcukler": {}, "durak_sozcukler": {}, "kisaltmalar": {}, "tanimlar": {}, "etiketler": {},
         "en_fiil_bicimleri": {}}
    for d in diller:
        k = _kume_oku(d)
        for b in ("sozcukler", "durak_sozcukler", "kisaltmalar", "en_fiil_bicimleri"):
            h[b].update(k.get(b, {}))
        h["etiketler"].update(k["etiketler"])
        for e, t in k.get("tanimlar", {}).items():
            h["tanimlar"].setdefault(e, {}).update(t)
    return h

def kucuk(dil, s):
    if dil in ("tr", "az"):
        s = s.replace("I", "ı").replace("İ", "i")
    return s.lower()


def harf_mi(c):
    return unicodedata.category(c)[0] in "LM"


def sozcukler(metin):
    parca, simdi = [], []
    for c in metin:
        if harf_mi(c):
            simdi.append(c)
        elif c in "'’" and simdi:
            simdi.append("\x00")        # kesme: sonrası ek, atılacak
        elif simdi:
            parca.append("".join(simdi))
            simdi = []
    if simdi:
        parca.append("".join(simdi))
    return [p.split("\x00")[0] for p in parca if p.split("\x00")[0]]


def islev_cagri(girdi):
    metin = unicodedata.normalize("NFC", girdi["metin"])
    diller = _kume_listesi()
    kumeler = {d: _kume_oku(d) for d in diller}
    ogeler, sayim, bilinmeyen = [], {}, []
    for s in sozcukler(metin):
        bulunan = []
        for d in diller:
            k = kumeler[d]
            w = kucuk(d, s)
            etiket = k["sozcukler"].get(d, {}).get(w)
            if etiket is not None:
                bulunan.append({"dil": d, "etiket": etiket})
            elif w in k.get("durak_sozcukler", {}).get(d, []):
                bulunan.append({"dil": d, "etiket": None})
        ogeler.append({"sozcuk": s, "kumeler": bulunan})
        if not bulunan:
            bilinmeyen.append(s)
        for b in bulunan:
            sayim[b["dil"]] = sayim.get(b["dil"], 0) + 1
    if not ogeler or len(bilinmeyen) == len(ogeler):
        return {"durum": "bilmiyorum", "neden": "hicbir-kumede-yok", "ogeler": ogeler, "bilinmeyen": bilinmeyen}
    return {"durum": "kesin", "ogeler": ogeler, "bilinmeyen": bilinmeyen,
            "dil_sayilari": [{"dil": d, "sozcuk": sayim[d]} for d in diller if d in sayim]}
