# ---------------------------------------------------------------- işlev
# Kullanıcı (19 Ara, onaylı liste 34): "Duygu yönü: sözlükteki olumlu ve olumsuz sözcükleri sayıp metnin yönünü söyler."
# KURAL (Leibniz hafızası): metin sözcüklere ayrılır, o dilin küçük harf kuralıyla küçültülür.
# Hafızadaki sözcükle (çok sözcüklü girdiler dahil, soldan en uzun) TAM eşleşen sözcüğün etiketi
# duygu_olumlu taşıyorsa olumlu, duygu_olumsuz taşıyorsa olumsuz sayılır.
# Olumsuzlama: tr'de duygu sözcüğünden hemen sonraki sözcük "değil", en'de hemen önceki sözcük
# not / never / no ise yön çevrilir.
# Yön: olumlu > olumsuz ise olumlu, olumlu < olumsuz ise olumsuz, eşitse notr.
# SEÇİM (benim): yalnız tam eşleşme; tr'de çekimli biçimler (mutluyum, sevdim) sayılmaz, çünkü
# kök + ek kuralı hafızada yok ve tahmin yapmam. tr'de kesmeden sonraki ek, en'de sondaki 's
# atılır. konum = sözcüğün metindeki başlangıç karakter sırası (0'dan). Hiç duygu sözcüğü
# yoksa bilmiyorum.
import unicodedata

SOZCUK = re.compile(r"[^\W\d_]+(?:['’][^\W\d_]+)*")
EN_OLUMSUZ = ("not", "never", "no")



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
    dil, metin = girdi["dil"], girdi["metin"]
    sozluk = h["sozcukler"][dil]
    enuzun = max(len(s.split(" ")) for s in sozluk)
    t = [(unicodedata.normalize("NFC", kucuk(dil, taban(dil, m.group()))), m.start())
         for m in SOZCUK.finditer(metin)]
    olumlu = olumsuz = 0
    isaretler = []
    i = 0
    while i < len(t):
        for n in range(min(enuzun, len(t) - i), 0, -1):
            aday = " ".join(s for s, _ in t[i:i + n])
            if aday in sozluk:
                break
        else:
            i += 1
            continue
        etiket = sozluk[aday]
        oz = h["etiketler"][etiket]
        yon = "olumlu" if "duygu_olumlu" in oz else "olumsuz" if "duygu_olumsuz" in oz else None
        if yon:
            if dil == "tr":
                cevir = i + n < len(t) and t[i + n][0] == "değil"
            else:
                cevir = i > 0 and t[i - 1][0] in EN_OLUMSUZ
            if cevir:
                yon = "olumsuz" if yon == "olumlu" else "olumlu"
            if yon == "olumlu":
                olumlu += 1
            else:
                olumsuz += 1
            isaretler.append({"sozcuk": aday, "konum": t[i][1], "etiket": etiket,
                              "leibniz": leibniz(h, etiket), "yon": yon, "olumsuzlandi": cevir})
        i += n
    if not isaretler:
        return {"durum": "bilmiyorum", "neden": "duygu-sozcugu-yok"}
    genel = "olumlu" if olumlu > olumsuz else "olumsuz" if olumsuz > olumlu else "notr"
    return {"durum": "kesin", "olumlu": olumlu, "olumsuz": olumsuz, "yon": genel, "isaretler": isaretler}
