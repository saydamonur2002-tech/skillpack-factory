# ---------------------------------------------------------------- işlev
# Kullanıcı (19 Ara, onaylı liste 17): "Tümcelere bölme: metni tümcelerine ayırır."
# KURAL: . ! ? … sonrası boşluk ve büyük harf / rakam / tırnak geliyorsa ya da metin
# bitiyorsa bölünür. Hafızadaki kısaltmalarda (dr., prof., vb. ...), tek harf+nokta (A.)
# ile ondalık sayılarda (3.5: noktadan sonra boşluk yok) bölünmez.
# SEÇİM (benim): art arda bitiş işaretleri (?!, ...) tek bitiştir; hemen arkasındaki kapanış
# tırnağı/ayracı tümceye katılır. Kısaltma denetimi yalnız tek "." ile biten sözcükte yapılır,
# sözcük o dilin küçük harf kuralıyla küçültülüp hafızanın kısaltmalar listesinde aranır;
# yalnız tek harf+nokta dizisinden oluşan sözcük (A., A.B.D.) de kısaltma sayılır.
# Tümceler baştaki/sondaki boşluklardan arındırılır. Boşluktan başka bir şey yoksa bilmiyorum.

BITIS = ".!?…"
KAPANIS = "\"'”’»)]"
ACILIS = "\"'“‘«„("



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


def _kisaltma_mi(metin, i, dil, kisaltmalar):
    """metin[i] tek '.'; önündeki sözcük kısaltma mı?"""
    bas = i
    while bas > 0 and not metin[bas - 1].isspace():
        bas -= 1
    sozcuk = metin[bas:i + 1].lstrip(ACILIS)
    kucuk = tr_kucuk(sozcuk) if dil == "tr" else sozcuk.lower()
    if kucuk in kisaltmalar:
        return True
    return re.fullmatch(r"(?:[^\W\d_]\.)+", sozcuk) is not None


def bol(metin, dil, kisaltmalar):
    tumceler, bas, i, n = [], 0, 0, len(metin)
    while i < n:
        if metin[i] not in BITIS:
            i += 1
            continue
        j = i
        while j < n and metin[j] in BITIS:
            j += 1
        while j < n and metin[j] in KAPANIS:
            j += 1
        k = j
        while k < n and metin[k].isspace():
            k += 1
        sinir = False
        if k == n:
            sinir = True
        elif k > j:
            c = metin[k]
            sinir = c.isupper() or c.isdigit() or c in ACILIS
        if sinir and metin[i:j].rstrip(KAPANIS) == "." and _kisaltma_mi(metin, i, dil, kisaltmalar):
            sinir = False
        if sinir:
            tumceler.append(metin[bas:j].strip())
            bas = j
        i = j
    kalan = metin[bas:].strip()
    if kalan:
        tumceler.append(kalan)
    return [t for t in tumceler if t]


def islev_cagri(girdi):
    h = _hafiza(girdi["dil"])
    dil = girdi["dil"]
    tumceler = bol(girdi["metin"], dil, set(h["kisaltmalar"][dil]))
    if not tumceler:
        return {"durum": "bilmiyorum", "neden": "bos-metin"}
    return {"durum": "kesin", "tumceler": tumceler}
