# ---------------------------------------------------------------- işlev
# Usta (20 Ara 14:43): "metin olusturucu diye bir skilpqck yapalım./metin düzeltici falan."
# Kopya: skillpack-dil-yazim-denetimi 0.2.0 (sözlük, küçültme, abece, Levenshtein satırları değiştirilmeden alındı).
# KOD (Claude'un yazdığı, ustanın kuralı değil): metin boşluklarla sözcüklere ayrılır; her sözcüğün başındaki ve
#   sonundaki noktalama ayrılır. Sözlükte olmayan bir sözcüğün uzaklığı 1 olan tek bir sözlük sözcüğü varsa o sözcük
#   onunla değiştirilir; aday yoksa ya da birden çoksa sözcük olduğu gibi kalır. Boşluklar ve noktalama korunur.

ABECE = {"tr": "abcçdefgğhıijklmnoöprsştuüvyz", "en": "abcdefghijklmnopqrstuvwxyz"}
SINIR_METIN = 4000
_NOKTALAMA = ".,;:!?…\"'()[]«»"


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
    dil, metin = girdi["dil"], girdi["metin"]
    if not metin.strip():
        return {"durum": "bilmiyorum", "neden": "metin-bos", "metin": metin, "duzeltmeler": []}
    hafiza = _kume_oku(dil)
    sozluk = [s for s in hafiza["sozcukler"][dil] if " " not in s]
    kume = set(sozluk)
    parcalar, duzeltmeler = re.split(r"(\s+)", metin), []
    for i, p in enumerate(parcalar):
        if not p or p.isspace():
            continue
        bas = len(p) - len(p.lstrip(_NOKTALAMA))
        son = len(p.rstrip(_NOKTALAMA))
        govde = p[bas:son]
        if not govde:
            continue
        kucuk = kucult(govde, dil)
        if kucuk in kume:
            continue
        adaylar = [s for s in sozluk if levenshtein(kucuk, s) == 1]
        if len(adaylar) != 1:
            continue
        parcalar[i] = p[:bas] + adaylar[0] + p[son:]
        duzeltmeler.append({"sozcuk": govde, "yerine": adaylar[0]})
    yeni = "".join(parcalar)
    if len(yeni) > SINIR_METIN:
        return {"durum": "bilmiyorum", "neden": "metin-uzun", "metin": metin, "duzeltmeler": []}
    return {"durum": "kesin", "metin": yeni, "duzeltmeler": duzeltmeler}
