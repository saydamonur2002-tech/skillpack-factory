"""Dil arayüzünün adımı: kok-bulma. Bu satırdan ve aşağıdaki içe aktarma satırlarından sonrası
origin/claude/android-tarifname-apk dalındaki chain/mobil/android/zincir/pnp-dil-2/dil-skillpack/kaynak/kok-bulma/islev.py
dosyasının bayt bayt kopyasıdır (23 Ara 2026). KOK: betiğin dil kümesini okuduğu klasör (sunucu/assets/diller).
Arayüz bu betiğin cozumle, ad_zincirleri, fiil_zincirleri işlevlerini Türkçe kümelerin kökleriyle kullanır (leibniz.py)."""
import json
import re
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent.parent / "sunucu"

# ---------------------------------------------------------------- işlev
# Kullanıcı (19 Ara, onaylı liste 7): "Kök bulma: ekleri ayırıp kökü verir."
# KURAL (tr): sözcüğün sonundan başlayarak ad çekim eklerini (çoğul -lAr; iyelik; hâl
# -(y)I, -(y)A, -DA, -DAn, -(n)In, -(y)lA) ve fiil eklerini (olumsuzluk -mA; zaman -(I)yor,
# -DI, -mIş, -(y)AcAk, geniş -Ar/-Ir/-r, -mAlI; kişi; mastar -mAk) ayırarak aday kökler
# üretir; yumuşama (kitab-ı -> kitap) ve daralma (anlı-yor -> anla) geri alınır. Aday kök
# hafızadaki tr sözcüklerinde (fiiller mastarsız gövde: gitmek -> git, yemek -> ye) varsa
# kesin. Birden çok kök çıkarsa en uzun kök. Hiçbiri hafızada yoksa bilmiyorum.
# KURAL (en): -s, -es, -ies -> y, -ed, -ing ayrılır; hafızadaki en_fiil_bicimleri (went -> go).
# Kök hafızadaki en sözcüklerinde yoksa bilmiyorum.
# SEÇİM (benim): her ayırma, ortak ek tablosuyla yeniden kurulup sözcüğe eşitse geçerlidir.
# Aynı kökle birden çok ayırma varsa en çok ek ayrılan, eşitlikte tablo sırasında önce gelen
# verilir. Kesme işaretli sözcükte (Ankara'da) kök kesmeden önceki kısımdır, yumuşama yok.
# en: -ed/-ing ayrılınca düşen e geri konur (loved -> love), ikizleşen ünsüz teklenir
# (stopped -> stop); -ied -> y. Sonra ek ayırma, en son düzensiz biçim denenir.

# ---------------------------------------------------------------- ortak Türkçe ek tablosu
# Bu blok kok-bulma, ek-cozumleme, ad-cekimi, fiil-cekimi, tumce-turu, olumsuzluk ve
# zaman-bulma paketlerinde harfi harfine aynıdır; paketler birbirini içe aktarmaz.
# Büyük harfler arkasesbirimdir: A = a/e (büyük ünlü uyumu), I = ı/i/u/ü (dört yönlü i),
# D = d/t (sert ünsüzden sonra t). (y), (n), (s) kaynaştırma ünsüzü: yalnız ünlüden sonra.
# (I) bağlantı ünlüsü: yalnız ünsüzden sonra.
# Yumuşama: ünlüyle başlayan ekten önce p->b, ç->c, t->d, k->ğ (nk->ng);
#   ad kökünde yalnız çok heceliyse (genelleme), fiil gövdesinde FIIL_YUMUSAR ve ET_BILESIK
#   listesinde, ekte (-AcAk) her zaman k->ğ.
TR_UNLU = "aeıioöuü"
TR_KALIN = "aıou"
TR_SERT = "çfhkpsşt"
TR_HARF = set("abcçdefgğhıijklmnoöprsştuüvyz")
TR_DAR = {"a": "ı", "ı": "ı", "e": "i", "i": "i", "o": "u", "u": "u", "ö": "ü", "ü": "ü"}
TR_YUMUSA = {"p": "b", "ç": "c", "t": "d", "k": "ğ"}
TR_SERTLES = {"b": "p", "c": "ç", "d": "t", "ğ": "k"}

EK_TABLOSU = {
    # ad çekimi (sıra: cogul, iyelik, hal)
    "cogul": "lAr",
    "iyelik_1t": "(I)m", "iyelik_2t": "(I)n", "iyelik_3t": "(s)I",
    "iyelik_1c": "(I)mIz", "iyelik_2c": "(I)nIz", "iyelik_3c": "lArI",
    "belirtme": "(y)I", "yonelme": "(y)A", "bulunma": "DA", "ayrilma": "DAn",
    "tamlayan": "(n)In", "vasita": "(y)lA",
    # fiil çekimi (sıra: olumsuz, zaman, kişi)
    "olumsuz": "mA", "mastar": "mAk",
    "simdiki": "(I)yor", "gecmis": "DI", "ogrenilen_gecmis": "mIş",
    "gelecek": "(y)AcAk", "gereklilik": "mAlI",
    "genis": "Ar / Ir / r (aşağıdaki kural)",
    "emir_2c": "(y)In", "emir_2c_kibar": "(y)InIz",
}
# Kişi ekleri: I. tip (zamir kökenli; -yor, -AcAk, geniş, -mIş, -mAlI sonrası),
# II. tip (iyelik kökenli; -DI sonrası). 3. tekil eksizdir ("").
KISI_I = {"kisi_1t": "(y)Im", "kisi_2t": "sIn", "kisi_3t": "", "kisi_1c": "(y)Iz",
          "kisi_2c": "sInIz", "kisi_3c": "lAr"}
KISI_II = {"kisi_1t": "m", "kisi_2t": "n", "kisi_3t": "", "kisi_1c": "k",
           "kisi_2c": "nIz", "kisi_3c": "lAr"}
# 3. kişi iyelikten sonra hâl eki n kaynaştırmasıyla gelir (evi-n-de).
IYELIK_3_SONRASI = {"belirtme": "nI", "yonelme": "nA", "bulunma": "nDA", "ayrilma": "nDAn"}
IYELIKLER = ["iyelik_1t", "iyelik_2t", "iyelik_3t", "iyelik_1c", "iyelik_2c", "iyelik_3c"]
HALLER = ["belirtme", "yonelme", "bulunma", "ayrilma", "tamlayan", "vasita"]
KISILER = ["kisi_1t", "kisi_2t", "kisi_3t", "kisi_1c", "kisi_2c", "kisi_3c"]
ZAMANLAR = ["simdiki", "gecmis", "gelecek", "genis", "ogrenilen_gecmis", "gereklilik"]
# Geniş zaman: ünlüyle biten gövde -r; tek heceli -Ar, şu 13 gövde -Ir; çok heceli -Ir.
GENIS_IR_TEK_HECE = {"al", "bil", "bul", "dur", "gel", "gör", "kal", "ol", "öl", "san",
                     "var", "ver", "vur"}
# Fiilde yumuşama yalnız bunlarda (git->gid-iyor); "et" ile kurulan bileşikler de "et" gibi.
FIIL_YUMUSAR = {"git", "tat", "güt", "dit", "et"}
ET_BILESIK = {"kaydet", "kaybet", "seyret", "affet", "reddet", "hallet", "hisset",
              "emret", "sabret", "zannet", "terket"}
# Ünlüyle biten bu iki ad her kaynaştırmada y alır (su-y-u, su-y-un, su-y-um).
Y_KAYNASTIR = {"su", "ne"}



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

def tr_kucuk(s):
    return s.replace("I", "ı").replace("İ", "i").lower()


def son_unlu(s):
    for c in reversed(s):
        if c in TR_UNLU:
            return c
    return None


def hece_sayisi(s):
    return sum(1 for c in s if c in TR_UNLU)


def _son_sozcuk(s):
    return s.split(" ")[-1]


def _yumusat(parca, turler, yumusama):
    p, t = parca[-1], turler[-1]
    if not p or p[-1] not in TR_YUMUSA:
        return
    if t == "ek":
        if p[-1] == "k":
            parca[-1] = p[:-1] + "ğ"
        return
    if not yumusama:
        return
    if t == "ad":
        if hece_sayisi(p) < 2:
            return
        parca[-1] = p[:-1] + ("g" if p.endswith("nk") else TR_YUMUSA[p[-1]])
    elif t == "fiil":
        son = _son_sozcuk(p)
        if son in FIIL_YUMUSAR or son in ET_BILESIK:
            parca[-1] = p[:-1] + "d"


def _gercekle(govde, baglam):
    """Arkasesbirimleri (A, I, D) önceki dizeye göre gerçekler."""
    cikti = ""
    for ch in govde:
        ctx = baglam + cikti
        if ch == "A":
            cikti += "a" if son_unlu(ctx) in TR_KALIN else "e"
        elif ch == "I":
            cikti += TR_DAR[son_unlu(ctx)]
        elif ch == "D":
            cikti += "t" if ctx[-1] in TR_SERT else "d"
        else:
            cikti += ch
    return cikti


def _ekle(parca, turler, sablon, yumusama):
    onceki = "".join(parca)
    if sablon == "":
        parca.append("")
        turler.append("ek")
        return
    if sablon == "(I)yor":
        son = onceki[-1]
        if son in "ae":                       # daralma: anla -> anlı-yor, ye -> yi-yor
            v = son_unlu(onceki[:-1])
            parca[-1] = parca[-1][:-1] + (TR_DAR[v] if v else TR_DAR[son])
            ek = "yor"
        elif son in TR_UNLU:
            ek = "yor"
        else:
            ek = TR_DAR[son_unlu(onceki)] + "yor"
            _yumusat(parca, turler, yumusama)
        parca.append(ek)
        turler.append("ek")
        return
    tampon, govde = None, sablon
    if sablon.startswith("("):
        tampon, govde = sablon[1], sablon[3:]
    unlu_son = onceki[-1] in TR_UNLU
    kok_y = len(parca) == 1 and turler[0] == "ad" and parca[0] in Y_KAYNASTIR
    bas = ""
    if tampon == "I":
        bas = ("yI" if kok_y else "") if unlu_son else "I"
    elif tampon:
        bas = ("y" if kok_y else tampon) if unlu_son else ""
    govde = bas + govde
    if len(parca) == 1 and turler[0] == "fiil" and parca[0] in ("ye", "de") and govde.startswith("y"):
        parca[0] = parca[0][0] + "i"          # ye-y-ecek -> yi-yecek
    ek = _gercekle(govde, "".join(parca))
    if ek and ek[0] in TR_UNLU:
        _yumusat(parca, turler, yumusama)
    parca.append(ek)
    turler.append("ek")


def _ek_sablonu(ad, adlar, i, parca):
    onceki = adlar[i - 1] if i > 0 else None
    if ad in KISI_I:
        if onceki not in ZAMANLAR:
            return None
        if onceki == "gecmis":
            return KISI_II[ad]
        if onceki == "genis" and i >= 2 and adlar[i - 2] == "olumsuz" and ad == "kisi_1t":
            return "m"                        # gel-me-m
        return KISI_I[ad]
    if ad == "genis":
        if onceki == "olumsuz":               # gel-me-z; 1t ve 1c'de eksiz (gel-me-m, gel-me-yiz)
            sonraki = adlar[i + 1] if i + 1 < len(adlar) else None
            return "" if sonraki in ("kisi_1t", "kisi_1c") else "z"
        if onceki is not None:
            return None
        g = _son_sozcuk(parca[0])
        if g[-1] in TR_UNLU:
            return "r"
        if g in ET_BILESIK:
            return "Ar"
        if hece_sayisi(g) == 1:
            return "Ir" if g in GENIS_IR_TEK_HECE else "Ar"
        return "Ir"
    if ad in IYELIK_3_SONRASI and onceki in ("iyelik_3t", "iyelik_3c"):
        return IYELIK_3_SONRASI[ad]
    if ad == "iyelik_3c" and onceki == "cogul":
        return "I"                            # ev-ler + lArI -> ev-ler-i
    return EK_TABLOSU.get(ad)


def zincir_uret(kok, tur, adlar, yumusama=True):
    """Kök (ad kökü ya da fiil gövdesi) + ek adları -> [kök yüzeyi, ek yüzeyleri...]."""
    if son_unlu(kok) is None:
        return None
    parca, turler = [kok], [tur]
    for i, ad in enumerate(adlar):
        sablon = _ek_sablonu(ad, adlar, i, parca)
        if sablon is None:
            return None
        _ekle(parca, turler, sablon, yumusama)
    return parca


def ad_zincirleri():
    z = []
    for c in ([], ["cogul"]):
        for iy in [None] + IYELIKLER:
            for h in [None] + HALLER:
                z.append(c + ([iy] if iy else []) + ([h] if h else []))
    return z


def fiil_zincirleri(zamanlar, yalin=True, mastar=True, emir=False):
    z = [[]] if yalin else []
    if mastar:
        z += [["mastar"], ["olumsuz", "mastar"]]
    if emir:
        z += [["olumsuz"], ["emir_2c"], ["emir_2c_kibar"]]
    for o in ([], ["olumsuz"]):
        for zm in zamanlar:
            for k in KISILER:
                z.append(o + [zm, k])
    return z


def geri_al(on):
    """Sondan ayırmada aday kök: önek, yumuşamanın ve daralmanın geri alınmış biçimleri."""
    adaylar = [on]
    if on[-1] in TR_SERTLES:
        adaylar.append(on[:-1] + TR_SERTLES[on[-1]])
    if on.endswith("ng"):
        adaylar.append(on[:-1] + "k")
    if on[-1] in "ıiuü":
        adaylar += [on[:-1] + "a", on[:-1] + "e"]
    return adaylar


def cozumle(sozcuk, zincirler, kok_suzgec=None, yumusama=True):
    """Sondan başlayarak ek dizisi ayırır: her önekten aday kök üretir, kural tablosuyla
    yeniden kurup sözcüğe eşit olanları verir. zincirler: {"ad": [...], "fiil": [...]}."""
    sonuc = []
    for n in range(len(sozcuk), 0, -1):
        for kok in dict.fromkeys(geri_al(sozcuk[:n])):
            if son_unlu(kok) is None:
                continue
            for tur in ("ad", "fiil"):
                if kok_suzgec is not None and not kok_suzgec(kok, tur):
                    continue
                for z in zincirler.get(tur, []):
                    p = zincir_uret(kok, tur, z, yumusama)
                    if p is not None and "".join(p) == sozcuk:
                        sonuc.append((kok, tur, z, p))
    return sonuc


# ---------------------------------------------------------------- kök bulma
KESME = ("'", "’")


def _hafiza():
    return _kumeleri_yan_yana(("tr", "en"))


def tr_kokler(h):
    """Hafızadaki tr sözcükleri kök olarak: fiil mastarsız gövde, öteki sözcük olduğu gibi."""
    kokler = set()
    for s, kavram in h["sozcukler"]["tr"].items():
        etiket = h["etiketler"].get(kavram, [])
        if "tur_fiil" in etiket and s[-3:] in ("mak", "mek"):
            kokler.add((s[:-3], "fiil"))
        else:
            kokler.add((s, "ad"))
    return kokler


def _sec(cozumler):
    # en uzun kök; sonra en çok ek; sonra tablo sırası (bulunuş sırası)
    sirali = sorted(enumerate(cozumler), key=lambda x: (-len(x[1][0]), -len(x[1][2]), x[0]))
    return sirali[0][1]


def tr_kok(sozcuk, h):
    w = tr_kucuk(sozcuk)
    kokler = tr_kokler(h)
    zincir = {"ad": ad_zincirleri(), "fiil": fiil_zincirleri(ZAMANLAR)}
    kesme = [c for c in w if c in KESME]
    if len(kesme) > 1:
        return {"durum": "bilmiyorum", "neden": "harf-disi"}
    if kesme:
        sol, sag = w.split(kesme[0])
        if not sol or any(c not in TR_HARF for c in sol + sag):
            return {"durum": "bilmiyorum", "neden": "harf-disi"}
        if (sol, "ad") not in kokler:
            return {"durum": "bilmiyorum", "neden": "kok-hafizada-yok"}
        cozum = [c for c in cozumle(sol + sag, {"ad": zincir["ad"]}, lambda k, t: k == sol, False)]
    else:
        if any(c not in TR_HARF for c in w):
            return {"durum": "bilmiyorum", "neden": "harf-disi"}
        if son_unlu(w) is None:
            return {"durum": "bilmiyorum", "neden": "unlu-yok"}
        cozum = cozumle(w, zincir, lambda k, t: (k, t) in kokler)
    if not cozum:
        return {"durum": "bilmiyorum", "neden": "kok-hafizada-yok"}
    kok, _tur, _adlar, parca = _sec(cozum)
    return {"durum": "kesin", "kok": kok, "ekler": [p for p in parca[1:] if p]}


def en_kok(sozcuk, h):
    w = sozcuk.lower()
    if not re.fullmatch(r"[a-z]+", w):
        return {"durum": "bilmiyorum", "neden": "harf-disi"}
    sozluk = h["sozcukler"]["en"]
    bicim = {}
    for b in h["en_fiil_bicimleri"].values():
        for k in ("s", "gecmis", "ortac", "ing"):
            bicim.setdefault(b[k], b["yalin"])
    adaylar = [(w, [])]
    if w.endswith("ies") and len(w) > 3:
        adaylar.append((w[:-3] + "y", ["ies"]))
    if w.endswith("es") and len(w) > 2:
        adaylar.append((w[:-2], ["es"]))
    if w.endswith("s") and len(w) > 1:
        adaylar.append((w[:-1], ["s"]))
    if w.endswith("ied") and len(w) > 3:
        adaylar.append((w[:-3] + "y", ["ed"]))
    for son in ("ed", "ing"):
        if w.endswith(son) and len(w) > len(son):
            g = w[:-len(son)]
            adaylar += [(g, [son]), (g + "e", [son])]
            if len(g) > 1 and g[-1] == g[-2]:
                adaylar.append((g[:-1], [son]))
    if w in bicim:
        adaylar.append((bicim[w], []))
    gecerli = [a for a in adaylar if a[0] in sozluk]
    if not gecerli:
        return {"durum": "bilmiyorum", "neden": "kok-hafizada-yok"}
    kok, ekler = sorted(enumerate(gecerli), key=lambda x: (-len(x[1][0]), x[0]))[0][1]
    return {"durum": "kesin", "kok": kok, "ekler": ekler}


def islev_cagri(girdi):
    h = _hafiza()
    if girdi["dil"] == "tr":
        return tr_kok(girdi["sozcuk"], h)
    return en_kok(girdi["sozcuk"], h)
