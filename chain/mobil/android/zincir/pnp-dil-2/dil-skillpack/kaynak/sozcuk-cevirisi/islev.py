# ---------------------------------------------------------------- işlev
# Kullanıcı (19 Ara, onaylı liste 14): "Sözcük çevirisi: bir sözcüğün 50 dildeki karşılığını sözlükten verir."
# KURAL (Leibniz hafızası): anlam = etiket. Kaynak dildeki sözcüğün etiketi bulunur; her hedef
# dilde aynı etiketi taşıyan sözcükler karşılıktır. Hafıza dil başına sözcük -> tek etiket
# tuttuğundan kaynak_dil verilince belirsizlik yoktur.
# SEÇİM (benim): hedef_diller yoksa hafızanın 50 dilinin hepsi (_diller sırası, kaynak dil dahil).
# hedef_diller'de yinelenen dil girdi hatasıdır. Karşılığı olmayan diller eksik_diller'de,
# hedef sırasıyla. Her dilin sözcükleri kod noktası sırasıyla. Sözcük kaynak dilde yoksa bilmiyorum.
# Girdi: baş/son boşluk atılır, NFC, kaynak dilin küçük harf kuralı (tr/az: I -> ı, İ -> i).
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
    kaynak = girdi["kaynak_dil"]
    h = hafiza(kaynak)                      # kaynak dilin kümesi: etiket ve Leibniz sayısı ondan
    hedefler = girdi.get("hedef_diller", _kume_listesi())
    if len(set(hedefler)) != len(hedefler):
        raise GirdiHatasi("hedef_diller yinelenen dil içeriyor")
    soz = kucuk(kaynak, unicodedata.normalize("NFC", girdi["sozcuk"]).strip())
    etiket = h["sozcukler"].get(kaynak, {}).get(soz)
    if etiket is None:
        return {"durum": "bilmiyorum", "neden": "sozlukte-yok"}
    karsiliklar, eksik = {}, []
    for d in hedefler:
        hk = hafiza(d)                      # hedef dilin kendi kümesi; köprü etiket adı
        sozler = sorted(s for s, e in hk["sozcukler"].get(d, {}).items() if e == etiket)
        if sozler:
            karsiliklar[d] = sozler
        else:
            eksik.append(d)
    return {"durum": "kesin", "etiket": etiket, "leibniz": leibniz(h, etiket),
            "karsiliklar": karsiliklar, "eksik_diller": eksik}
