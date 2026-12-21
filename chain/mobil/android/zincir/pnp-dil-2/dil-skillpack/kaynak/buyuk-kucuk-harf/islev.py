# ---------------------------------------------------------------- işlev
# Kullanıcı (19 Ara, onaylı liste 4): "Büyük ve küçük harf: harfi o dilin kuralıyla çevirir (Türkçedeki i ve İ gibi)."
# KURAL: tr ve az: i <-> İ, ı <-> I (noktalı ve noktasız i ayrı harflerdir); kalan harfler Unicode
#   kuralıyla. Öteki diller: Python'un Unicode büyük/küçük harf kuralı (str.upper, str.lower;
#   ör. ß -> SS, Yunan sözcük sonu Σ -> ς).
# SEÇİM (benim): dil hafızadaki 50 dilden biri olmalı (assets/diller/<dil>.json (dil başına ayrı küme), _diller);
#   değilse INVALID_INPUT. "baslik": sözcük = boşlukla ayrılan parça; her parçanın ilk harfi
#   (Unicode L sınıfı) büyük (tr/az için Türkçe kural, ötekiler için Unicode başlık harfi),
#   kalanı küçük; ilk harften önceki harf dışı karakterler ve boşluklar aynen kalır.
#   Metinde büyük/küçük ayrımı olan hiçbir karakter yoksa bilmiyorum.
import unicodedata

TURK_KURALI = {"tr", "az"}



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

def diller():
    return set(_kume_listesi())


def buyut(s, dil):
    if dil in TURK_KURALI:
        s = s.replace("i", "İ").replace("ı", "I")
    return s.upper()


def kucult(s, dil):
    if dil in TURK_KURALI:
        s = s.replace("I", "ı").replace("İ", "i")
    return s.lower()


def ilk_buyuk(c, dil):
    if dil in TURK_KURALI:
        return buyut(c, dil)
    return c.title()


def baslik(s, dil):
    parcalar = re.split(r"(\s+)", s)
    sonuc = []
    for p in parcalar:
        if not p or p.isspace():
            sonuc.append(p)
            continue
        yer = next((i for i, c in enumerate(p) if unicodedata.category(c).startswith("L")), None)
        if yer is None:
            sonuc.append(kucult(p, dil))
            continue
        sonuc.append(p[:yer] + ilk_buyuk(p[yer], dil) + kucult(p[yer + 1:], dil))
    return "".join(sonuc)


def islev_cagri(girdi):
    dil = girdi["dil"]
    if dil not in diller():
        raise GirdiHatasi("dil hafızadaki 50 dilden biri değil")
    metin = girdi["metin"]
    if not any(c.upper() != c or c.lower() != c for c in metin):
        return {"durum": "bilmiyorum", "neden": "harf-ayrimi-yok"}
    yon = girdi["yon"]
    if yon == "buyuk":
        cikti = buyut(metin, dil)
    elif yon == "kucuk":
        cikti = kucult(metin, dil)
    else:
        cikti = baslik(metin, dil)
    return {"durum": "kesin", "metin": cikti}
