# ---------------------------------------------------------------- işlev
# Kullanıcı (19 Ara, onaylı liste 31): "Özel ad bulma: kişi, yer ve kurum adlarını sözlüğe bakarak seçer."
# KURAL (Leibniz hafızası): metin sözcüklere ayrılır (harf dizileri; sözcük içindeki kesme işareti
# sözcükte kalır). tr'de kesmeden sonraki ek atılır (İstanbul'a -> İstanbul). Sözcük o dilin küçük
# harf kuralıyla küçültülür; hafızada ise ve etiketi ozel_kisi / ozel_yer / ozel_kurum özelliğini
# taşıyorsa adlar listesine girer (tur: kisi / yer / kurum). Büyük harfle başlayıp hafızada olmayan,
# tümce başında olmayan sözcükler bilinmeyen_buyuk_harfli listesine girer; türleri verilmez.
# SEÇİM (benim): tümce başı = metnin ilk sözcüğü ya da önündeki (boşluk ve açılış tırnak/ayraçları
# atılmış) metin . ! ? ile biten sözcük; "." hafızadaki bir kısaltmanın (Dr. vb.) noktasıysa tümce
# başı sayılmaz. Hafızadaki kısaltmanın kendisi (Dr.) sözcük sayılmaz. en'de sondaki 's / ’s
# (iyelik) atılır. konum = sözcüğün metindeki başlangıç karakter sırası (0'dan). Hiç ad yoksa
# kesin + boş liste; metinde hiç sözcük yoksa bilmiyorum.
import unicodedata

SOZCUK = re.compile(r"[^\W\d_]+(?:['’][^\W\d_]+)*")
ACILIS = "\"'“”‘’«»([{"
TURLER = (("ozel_kisi", "kisi"), ("ozel_yer", "yer"), ("ozel_kurum", "kurum"))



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


def taban(dil, tok):
    if dil == "tr":
        return re.split(r"['’]", tok, maxsplit=1)[0]
    if len(tok) > 2 and tok[-2] in "'’" and tok[-1] in "sS":
        return tok[:-2]
    return tok


def tumce_basi(dil, kisalt, metin, bas):
    onceki = metin[:bas].rstrip().rstrip(ACILIS).rstrip()
    if not onceki:
        return True
    if onceki[-1] not in ".!?":
        return False
    if onceki[-1] == ".":
        son = onceki.split()[-1].lstrip(ACILIS)
        if kucuk(dil, son) in kisalt:
            return False
    return True


def islev_cagri(girdi):
    h = hafiza(girdi["dil"])
    dil, metin = girdi["dil"], girdi["metin"]
    sozluk = h["sozcukler"][dil]
    kisalt = set(h["kisaltmalar"][dil])
    eslesme = list(SOZCUK.finditer(metin))
    if not eslesme:
        return {"durum": "bilmiyorum", "neden": "sozcuk-yok"}
    adlar, bilinmeyen = [], []
    for m in eslesme:
        tok, bas = m.group(), m.start()
        if metin[m.end():m.end() + 1] == "." and kucuk(dil, tok + ".") in kisalt:
            continue
        ad = taban(dil, tok)
        etiket = sozluk.get(unicodedata.normalize("NFC", kucuk(dil, ad)))
        if etiket is not None:
            oz = h["etiketler"][etiket]
            tur = next((t for o, t in TURLER if o in oz), None)
            if tur:
                adlar.append({"metin": ad, "etiket": etiket, "tur": tur, "konum": bas,
                              "leibniz": leibniz(h, etiket)})
        elif ad[0].isupper() and not tumce_basi(dil, kisalt, metin, bas):
            bilinmeyen.append({"metin": ad, "konum": bas})
    return {"durum": "kesin", "adlar": adlar, "bilinmeyen_buyuk_harfli": bilinmeyen}
