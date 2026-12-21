# ---------------------------------------------------------------- işlev
# Kullanıcı (19 Ara, onaylı liste 15): "Tanım: sözcüğün sözlükteki tanımını verir."
# KURAL (Leibniz hafızası): sözcük -> etiket (sozcukler[dil]); tanım = tanimlar[etiket][dil];
# özellikler = etiketler[etiket] (hafızadaki sırayla adları); Leibniz = özellik asallarının çarpımı.
# SEÇİM (benim): yalnız tr ve en (hafıza tanımları yalnız bu iki dilde tutar). Sözcük ya da
# tanım hafızada yoksa tahmin yok: bilmiyorum. Girdi: baş/son boşluk atılır, NFC, o dilin
# küçük harf kuralı (tr: I -> ı, İ -> i).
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
    etiket = h["sozcukler"].get(dil, {}).get(soz)
    if etiket is None:
        return {"durum": "bilmiyorum", "neden": "sozlukte-yok"}
    tanim = h["tanimlar"].get(etiket, {}).get(dil)
    if tanim is None:
        return {"durum": "bilmiyorum", "neden": "tanim-yok", "etiket": etiket}
    return {"durum": "kesin", "etiket": etiket, "leibniz": leibniz(h, etiket), "tanim": tanim,
            "ozellikler": list(h["etiketler"][etiket])}
