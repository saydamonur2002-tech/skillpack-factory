# ---------------------------------------------------------------- işlev
# Kullanıcı (19 Ara, onaylı liste 13): "Zıt anlamlı: sözlükte karşıt etiketi taşıyan sözcüğü verir."
# KURAL (Leibniz hafızası): karşıt kavram = özellik kümesi aynı, yalnız kutup_arti <-> kutup_eksi
# (varsa duygu_olumlu <-> duygu_olumsuz da) yer değiştirmiş kavram. Leibniz dilinde:
#   leibniz(karşıt) = leibniz(k) / asal(kutup_arti) * asal(kutup_eksi)   (ya da tersi)
#   duygu özelliği varsa aynısı duygu_olumlu / duygu_olumsuz için.
# Karşıt kavram, Leibniz sayısı bu hedefe eşit olan kavramdır (asal çarpanlara ayrılış tek
# olduğundan özellik kümesi aynıdır).
# SEÇİM (benim): kutup özelliği yoksa ya da karşıt kavram hafızada yoksa bilmiyorum. Hedef sayıyı
# birden çok kavram taşıyorsa (aynı özellik kümesi) bilmiyorum (karsit-belirsiz). Karşıt kavram
# var ama o dilde sözcüğü yoksa bilmiyorum (dilde-karsilik-yok), karşıt etiket yine verilir.
# Girdi: baş/son boşluk atılır, NFC, o dilin küçük harf kuralı (tr/az: I -> ı, İ -> i).
import unicodedata

KARSIT_CIFTLER = (("kutup_arti", "kutup_eksi"), ("duygu_olumlu", "duygu_olumsuz"))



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
    oz = h["etiketler"][etiket]
    asal = h["ozellikler"]
    sayi = leibniz(h, etiket)
    sonuc = {"etiket": etiket, "leibniz": sayi}
    if "kutup_arti" not in oz and "kutup_eksi" not in oz:
        return dict(sonuc, durum="bilmiyorum", neden="kutup-yok")
    hedef = sayi
    for a, b in KARSIT_CIFTLER:
        # 0.2.0: karşı kutbun özelliği bu dilin kümesinde yoksa o kümede karşıt kavram olamaz.
        if (a in oz and b not in asal) or (b in oz and a not in asal):
            return dict(sonuc, durum="bilmiyorum", neden="karsit-yok")
        if a in oz:
            hedef = hedef // asal[a] * asal[b]
        elif b in oz:
            hedef = hedef // asal[b] * asal[a]
    adaylar = sorted(e for e in h["etiketler"] if leibniz(h, e) == hedef)
    if not adaylar:
        return dict(sonuc, durum="bilmiyorum", neden="karsit-yok", karsit_leibniz=hedef)
    if len(adaylar) > 1:
        return dict(sonuc, durum="bilmiyorum", neden="karsit-belirsiz", karsit_leibniz=hedef,
                    karsit_adaylari=adaylar)
    karsit = adaylar[0]
    sonuc.update(karsit_etiket=karsit, karsit_leibniz=hedef)
    sozler = sorted(s for s, e in sozluk.items() if e == karsit)
    if not sozler:
        return dict(sonuc, durum="bilmiyorum", neden="dilde-karsilik-yok")
    return dict(sonuc, durum="kesin", karsit_sozcukler=sozler)
