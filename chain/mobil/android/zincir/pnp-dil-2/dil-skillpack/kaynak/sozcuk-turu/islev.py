# ---------------------------------------------------------------- işlev
# Kullanıcı (19 Ara, onaylı liste 11): "Sözcük türü: sözcüğün ad mı, fiil mi, sıfat mı olduğunu bulur."
# KURAL: sözcük hafızada varsa etiketinin tur_ad / tur_fiil / tur_sifat özelliğinden kesin
# (kaynak "hafiza"). Yoksa tr ek kuralı: -mak/-mek -> fiil; -lı/-li/-lu/-lü,
# -sız/-siz/-suz/-süz -> sifat; -lık/-lik/-luk/-lük -> ad (kaynak "kural").
# Hiçbiri değilse bilmiyorum.
# SEÇİM (benim): sözcük o dilin küçük harf kuralıyla küçültülüp hafızada aranır (tr: I -> ı,
# İ -> i). en için ek kuralı yok: hafızada yoksa bilmiyorum. Kural yalnız sözcük Türkçe
# harflerden oluşuyor ve ekten önce en az bir ünlü kalıyorsa uygulanır.

TR_UNLU = "aeıioöuü"
TR_HARF = set("abcçdefgğhıijklmnoöprsştuüvyz")
TUR = {"tur_ad": "ad", "tur_fiil": "fiil", "tur_sifat": "sifat"}
TR_KURAL = [  # (sonek, tür)
    ("mak", "fiil"), ("mek", "fiil"),
    ("lık", "ad"), ("lik", "ad"), ("luk", "ad"), ("lük", "ad"),
    ("sız", "sifat"), ("siz", "sifat"), ("suz", "sifat"), ("süz", "sifat"),
    ("lı", "sifat"), ("li", "sifat"), ("lu", "sifat"), ("lü", "sifat"),
]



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

def _hafiza(dil):
    return _kume_oku(dil)


def tr_kucuk(s):
    return s.replace("I", "ı").replace("İ", "i").lower()


def islev_cagri(girdi):
    h = _hafiza(girdi["dil"])
    dil = girdi["dil"]
    w = tr_kucuk(girdi["sozcuk"]) if dil == "tr" else girdi["sozcuk"].lower()
    kavram = h["sozcukler"][dil].get(w)
    if kavram is not None:
        for ozellik in h["etiketler"].get(kavram, []):
            if ozellik in TUR:
                return {"durum": "kesin", "tur": TUR[ozellik], "kaynak": "hafiza"}
    if dil == "tr" and w and all(c in TR_HARF for c in w):
        for sonek, tur in TR_KURAL:
            if w.endswith(sonek) and any(c in TR_UNLU for c in w[:-len(sonek)]):
                return {"durum": "kesin", "tur": tur, "kaynak": "kural"}
    return {"durum": "bilmiyorum", "neden": "hafizada-yok-kural-tutmadi"}
