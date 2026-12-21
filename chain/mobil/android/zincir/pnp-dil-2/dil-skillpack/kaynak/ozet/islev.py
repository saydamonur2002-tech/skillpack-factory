# ---------------------------------------------------------------- işlev
# Kullanıcı (19 Ara, onaylı liste 33): "Özet: metinden en çok anahtar sözcük taşıyan tümceleri seçer, yeni tümce yazmaz."
# KURAL (çıkarımsal özet):
# 1. Tümcelere bölme: . ! ? karakterlerinden (ardışıklar tek sınır, ör. "?!") sonra boşluk ya da
#    metin sonu gelirse tümce biter. Tek "." hafızadaki kisaltmalar[dil] listesinden bir kısaltmanın
#    (ör. "Dr.", "örn.") noktasıysa bölünmez. Son sınırdan sonra kalan metin de bir tümcedir.
# 2. Sözcükler: harf dizileri (sözcük içindeki kesme sözcükte kalır; tr'de kesmeden sonraki ek,
#    en'de sondaki 's atılır), o dilin küçük harf kuralıyla küçültülür (tr: I -> ı, İ -> i),
#    durak_sozcukler[dil] atılır. Sıklık tüm metin üzerinden sayılır.
# 3. Tümce puanı = tümcedeki her (durak olmayan) sözcük geçişinin metin sıklıkları toplamı.
# 4. En yüksek puanlı tumce_sayisi tümce seçilir (eşitse erken olan); metindeki sırasıyla, metni
#    değiştirmeden verilir. Tümce sayısı istenenden azsa hepsi.
# SEÇİM (benim): tümcenin başındaki/sonundaki boşluk atılır, içi değiştirilmez. Seçilen tümcelerde
# hafızada bulunan sözcüklerin etiket ve Leibniz sayısı da verilir (ilk geçiş sırası, yinelenmeden).
# Tümce yoksa ya da içerikli sözcük yoksa bilmiyorum.
import unicodedata

SOZCUK = re.compile(r"[^\W\d_]+(?:['’][^\W\d_]+)*")
ACILIS = "\"'“”‘’«»([{"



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


def tumcelere_bol(dil, metin, kisalt):
    tumceler, bas, i, n = [], 0, 0, len(metin)
    while i < n:
        if metin[i] not in ".!?":
            i += 1
            continue
        j = i
        while j + 1 < n and metin[j + 1] in ".!?":
            j += 1
        if j + 1 == n or metin[j + 1].isspace():
            kisaltma = False
            if j == i and metin[i] == ".":
                k = i
                while k > bas and not metin[k - 1].isspace():
                    k -= 1
                kisaltma = kucuk(dil, metin[k:i + 1].lstrip(ACILIS)) in kisalt
            if not kisaltma:
                t = metin[bas:j + 1].strip()
                if t:
                    tumceler.append(t)
                bas = j + 1
        i = j + 1
    t = metin[bas:].strip()
    if t:
        tumceler.append(t)
    return tumceler


def sozcukler(dil, tumce, durak):
    cikti = []
    for m in SOZCUK.finditer(tumce):
        s = unicodedata.normalize("NFC", kucuk(dil, taban(dil, m.group())))
        if s not in durak:
            cikti.append(s)
    return cikti


def islev_cagri(girdi):
    h = hafiza(girdi["dil"])
    dil, metin, istenen = girdi["dil"], girdi["metin"], girdi["tumce_sayisi"]
    durak = set(h["durak_sozcukler"][dil])
    sozluk = h["sozcukler"][dil]
    tumceler = tumcelere_bol(dil, metin, set(h["kisaltmalar"][dil]))
    if not tumceler:
        return {"durum": "bilmiyorum", "neden": "tumce-yok"}
    parcalar = [sozcukler(dil, t, durak) for t in tumceler]
    siklik = {}
    for p in parcalar:
        for s in p:
            siklik[s] = siklik.get(s, 0) + 1
    if not siklik:
        return {"durum": "bilmiyorum", "neden": "icerikli-sozcuk-yok"}
    puan = [sum(siklik[s] for s in p) for p in parcalar]
    secilen = sorted(sorted(range(len(tumceler)), key=lambda i: (-puan[i], i))[:istenen])
    kavramlar, gorulen = [], set()
    for i in secilen:
        for s in parcalar[i]:
            if s in sozluk and s not in gorulen:
                gorulen.add(s)
                kavramlar.append({"sozcuk": s, "etiket": sozluk[s], "leibniz": leibniz(h, sozluk[s])})
    return {"durum": "kesin", "toplam_tumce": len(tumceler),
            "tumceler": [{"sira": i + 1, "tumce": tumceler[i], "puan": puan[i]} for i in secilen],
            "kavramlar": kavramlar}
