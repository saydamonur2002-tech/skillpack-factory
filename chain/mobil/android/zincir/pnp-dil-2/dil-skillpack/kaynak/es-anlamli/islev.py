# ---------------------------------------------------------------- işlev
# Kullanıcı (19 Ara, onaylı liste 12): "Eş anlamlı: Leibniz sözlüğünde aynı etiketi taşıyan sözcükleri verir."
# KURAL (Leibniz hafızası): anlam = etiket. Aynı dilde aynı etiketi taşıyan sözcükler eş anlamlıdır.
# Etiketin Leibniz sayısı, özelliklerinin asallarının çarpımıdır.
# SEÇİM (benim): sözcüğün başı/sonundaki boşluk atılır, NFC'ye çevrilir, o dilin küçük harf
# kuralıyla küçültülür (tr/az: I -> ı, İ -> i). Sözcük hafızada yoksa tahmin yok: bilmiyorum.
# Eşler kod noktası sırasıyla verilir; sözcüğün kendisi listede yer almaz.
import unicodedata



# Onur (19 Ara 10:35, 10:53): "basit küme mimarisi => yani dili ayrı kümelere koy", "bölelim".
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

def hafiza(dil):
    return _kume_oku(dil)


def kucuk(dil, s):
    if dil in ("tr", "az"):
        s = s.replace("I", "ı").replace("İ", "i")
    return s.lower()


def leibniz(h, etiket):
    n = 1
    for oz in h["etiketler"][etiket]:
        n *= h["ozellikler"][oz]
    return n


def islev_cagri(girdi):
    h = hafiza(girdi["dil"])
    dil = girdi["dil"]
    soz = kucuk(dil, unicodedata.normalize("NFC", girdi["sozcuk"]).strip())
    sozluk = h["sozcukler"].get(dil, {})
    etiket = sozluk.get(soz)
    if etiket is None:
        return {"durum": "bilmiyorum", "neden": "sozlukte-yok"}
    esler = sorted(s for s, e in sozluk.items() if e == etiket and s != soz)
    return {"durum": "kesin", "etiket": etiket, "leibniz": leibniz(h, etiket), "es_anlamlilar": esler}
