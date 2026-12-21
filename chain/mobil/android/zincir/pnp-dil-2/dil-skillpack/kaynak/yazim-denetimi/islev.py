# ---------------------------------------------------------------- işlev
# Kullanıcı (19 Ara, onaylı liste 5): "Yazım denetimi: sözlükte olmayan bir sözcük için sözlükteki en yakın sözcüğü önerir."
# KURAL: sözlük = hafızanın (assets/diller/<dil>.json (dil başına ayrı küme), sozcukler[dil]) o dildeki tek sözcüklü
#   girdileri. Sözcük sözlükteyse sozlukte true. Değilse Levenshtein uzaklığı (ekleme, silme,
#   değiştirme; her biri 1) en küçük olan sözlük sözcükleri, en çok 2 tane, eşitlikte o dilin
#   abece sırasıyla önerilir. En küçük uzaklık 2'yi aşarsa bilmiyorum.
# SEÇİM (benim): girdi o dilin küçük harf kuralıyla küçültülür (tr: I -> ı, İ -> i; en: Unicode).
#   Abece sırası: tr a b c ç d e f g ğ h ı i j k l m n o ö p r s ş t u ü v y z; en a-z; abecede
#   olmayan harf abecenin sonuna, kod noktası sırasıyla konur (yalnız eşitliği çözmek için).

ABECE = {"tr": "abcçdefgğhıijklmnoöprsştuüvyz", "en": "abcdefghijklmnopqrstuvwxyz"}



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

def kucult(s, dil):
    if dil == "tr":
        s = s.replace("I", "ı").replace("İ", "i")
    return s.lower()


def abece_anahtari(s, dil):
    abece = ABECE[dil]
    return tuple(abece.index(c) if c in abece else len(abece) + ord(c) for c in s)


def levenshtein(a, b):
    onceki = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        simdi = [i]
        for j, cb in enumerate(b, 1):
            simdi.append(min(onceki[j] + 1, simdi[j - 1] + 1, onceki[j - 1] + (ca != cb)))
        onceki = simdi
    return onceki[-1]


def islev_cagri(girdi):
    dil = girdi["dil"]
    hafiza = _kume_oku(dil)
    sozluk = [s for s in hafiza["sozcukler"][dil] if " " not in s]
    sozcuk = kucult(girdi["sozcuk"], dil)
    if sozcuk in sozluk:
        return {"durum": "kesin", "sozlukte": True}
    uzakliklar = [(levenshtein(sozcuk, s), s) for s in sozluk]
    en_kucuk = min(u for u, _ in uzakliklar)
    if en_kucuk > 2:
        return {"durum": "bilmiyorum", "neden": "yakin-sozcuk-yok", "sozlukte": False}
    adaylar = sorted((s for u, s in uzakliklar if u == en_kucuk), key=lambda s: abece_anahtari(s, dil))
    return {"durum": "kesin", "sozlukte": False, "oneriler": adaylar[:2], "uzaklik": en_kucuk}
