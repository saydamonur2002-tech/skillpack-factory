# ---------------------------------------------------------------- işlev
# Kullanıcı (19 Ara, onaylı liste 32): "Anahtar sözcükler: metinde en sık geçen içerikli sözcükleri verir."
# KURAL: metin sözcüklere ayrılır (harf dizileri; noktalama ve rakamlar sözcük değildir), o dilin
# küçük harf kuralıyla küçültülür (tr: I -> ı, İ -> i), hafızanın durak_sozcukler[dil] listesindekiler
# atılır. Kalan (içerikli) sözcükler sıklığa göre büyükten küçüğe, eşitse metinde ilk geçiş sırasına
# göre dizilir; ilk `sayi` tanesi verilir.
# SEÇİM (benim): sözcük içindeki kesme işareti sözcükte kalır; tr'de kesmeden sonraki ek atılır
# (İstanbul'a -> istanbul), en'de sondaki 's / ’s atılır. Sözcük hafızada varsa etiketi ve Leibniz
# sayısı da verilir. İçerikli sözcük yoksa bilmiyorum.
import unicodedata

SOZCUK = re.compile(r"[^\W\d_]+(?:['’][^\W\d_]+)*")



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


def islev_cagri(girdi):
    h = hafiza(girdi["dil"])
    dil, metin, sayi = girdi["dil"], girdi["metin"], girdi["sayi"]
    durak = set(h["durak_sozcukler"][dil])
    sozluk = h["sozcukler"][dil]
    siklik, ilk = {}, {}
    for m in SOZCUK.finditer(metin):
        s = unicodedata.normalize("NFC", kucuk(dil, taban(dil, m.group())))
        if s in durak:
            continue
        if s not in siklik:
            siklik[s] = 0
            ilk[s] = len(ilk)
        siklik[s] += 1
    if not siklik:
        return {"durum": "bilmiyorum", "neden": "icerikli-sozcuk-yok"}
    sirali = sorted(siklik, key=lambda s: (-siklik[s], ilk[s]))[:sayi]
    cikti = []
    for s in sirali:
        oge = {"sozcuk": s, "siklik": siklik[s]}
        if s in sozluk:
            oge["etiket"] = sozluk[s]
            oge["leibniz"] = leibniz(h, sozluk[s])
        cikti.append(oge)
    return {"durum": "kesin", "anahtar_sozcukler": cikti}
