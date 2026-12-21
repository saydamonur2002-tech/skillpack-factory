"""skillpack-dil-tumce-donusturme: Bir tümceyi olumsuza, olumluya ya da edilgene çevirir (tr, en); paket çağırmaz.

Skillpack 3.0.0 function paketi. Tek giriş noktası: python -B tool/main.py
stdin: tek JSON nesnesi (en çok 65.536 bayt). stdout: JCS yanıtı ve tek LF.
"""
import json
import math
import re
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
SINIR = 65536
MAKS_TAM = 2 ** 53 - 1
HATALAR = {
    "INPUT_TOO_LARGE": (2, "Girdi boyut sınırını aştı."),
    "INVALID_JSON": (2, "Girdi geçerli JSON değil."),
    "INVALID_INPUT": (2, "Girdi koşulları karşılanmadı."),
    "INTERNAL_ERROR": (3, "İşlev tamamlanamadı."),
}


class GirdiHatasi(Exception):
    """Şemayla ifade edilemeyen, belgelenmiş alan kuralı ihlali."""


# ---------------------------------------------------------------- JCS (RFC 8785)
def jcs(v):
    if v is None:
        return "null"
    if v is True:
        return "true"
    if v is False:
        return "false"
    if isinstance(v, int):
        if abs(v) > MAKS_TAM:
            raise ValueError("tamsayı aralık dışı")
        return str(v)
    if isinstance(v, float):
        return repr(v)
    if isinstance(v, str):
        return json.dumps(v, ensure_ascii=False)
    if isinstance(v, list):
        return "[" + ",".join(jcs(x) for x in v) + "]"
    if isinstance(v, dict):
        anahtarlar = sorted(v, key=lambda k: k.encode("utf-16-be"))
        return "{" + ",".join(json.dumps(k, ensure_ascii=False) + ":" + jcs(v[k]) for k in anahtarlar) + "}"
    raise ValueError("JSON dışı değer")


# ---------------------------------------------------------------- katı ayrıştırma
def _nesne(ciftler):
    d = {}
    for k, v in ciftler:
        if k in d:
            raise ValueError("yinelenen anahtar")
        d[k] = v
    return d


def _sabit(_ad):
    raise ValueError("sonlu olmayan sayı")


def _tam(s):
    n = int(s)
    if abs(n) > MAKS_TAM:
        raise ValueError("tamsayı aralık dışı")
    return n


def _ondalik(s):
    x = float(s)
    if not math.isfinite(x):
        raise ValueError("sonlu olmayan sayı")
    return x


def _unicode(v):
    if isinstance(v, str):
        v.encode("utf-8")
    elif isinstance(v, list):
        for x in v:
            _unicode(x)
    elif isinstance(v, dict):
        for k, x in v.items():
            k.encode("utf-8")
            _unicode(x)


def ayristir(ham):
    if ham.startswith(b"\xef\xbb\xbf"):
        raise ValueError("BOM")
    v = json.loads(ham.decode("utf-8"), object_pairs_hook=_nesne,
                   parse_constant=_sabit, parse_int=_tam, parse_float=_ondalik)
    _unicode(v)
    return v


# ---------------------------------------------------------------- şema alt kümesi
# Paket ve Skill Runner aynı schema/input.schema.json dosyasını kullanır.
def ecma(desen):
    """JSON Schema `pattern` için ECMA-262 anlamı (bayraksız): `$` yalnız dizenin sonunda,
    `\\d` ASCII. Fabrika `.`, `\\s`, `\\S`, `\\b`, `\\B` içeren deseni kabul etmez."""
    parca, i, sinif = [], 0, False
    while i < len(desen):
        c = desen[i]
        if c == "\\":
            parca.append(desen[i:i + 2])
            i += 2
            continue
        if c == "[":
            sinif = True
        elif c == "]":
            sinif = False
        elif c == "$" and not sinif:
            c = r"\Z"
        parca.append(c)
        i += 1
    return re.compile("".join(parca), re.ASCII)


def uygun(s, v):
    t = s.get("type")
    if t == "object":
        if not isinstance(v, dict):
            return False
        ozellik = s.get("properties", {})
        if any(r not in v for r in s.get("required", [])):
            return False
        if not s.get("minProperties", 0) <= len(v) <= s.get("maxProperties", len(v)):
            return False
        ek = s.get("additionalProperties", True)
        for k, x in v.items():
            if "propertyNames" in s and not uygun(s["propertyNames"], k):
                return False
            if k in ozellik:
                if not uygun(ozellik[k], x):
                    return False
            elif ek is False or (isinstance(ek, dict) and not uygun(ek, x)):
                return False
    elif t == "array":
        if not isinstance(v, list):
            return False
        if not s.get("minItems", 0) <= len(v) <= s.get("maxItems", len(v)):
            return False
        if "items" in s and not all(uygun(s["items"], x) for x in v):
            return False
    elif t == "string":
        if not isinstance(v, str):
            return False
        if not s.get("minLength", 0) <= len(v) <= s.get("maxLength", len(v)):
            return False
        if "pattern" in s and not ecma(s["pattern"]).search(v):
            return False
    elif t == "integer":
        if isinstance(v, bool) or not isinstance(v, int):
            return False
        if not s.get("minimum", v) <= v <= s.get("maximum", v):
            return False
    if "enum" in s and not any(type(v) is type(e) and v == e for e in s["enum"]):
        return False
    return True




# ---------------------------------------------------------------- işlev
# Kullanıcı (19 Ara, onaylı liste 23): "Tümce dönüştürme: etken tümceyi edilgene, olumluyu olumsuza çevirir."
# KURAL (tr olumsuz/olumlu): yüklem son sözcüktür. Fiil yükleminde olumsuzluk eki -mA zaman ekinden önce
#   gelir: geldi -> gelmedi, geliyor -> gelmiyor, gelecek -> gelmeyecek, gelir -> gelmez (geniş zamanda
#   1t -mAm, 1ç -mAyIz, öteki kişiler -mAz + kişi eki). Olumlu bunun tersidir (zaman ve kişi korunur).
#   Ad/sıfat yükleminde olumsuzluk "değil"dir: küçük -> küçük değil, küçüktür -> küçük değildir.
# KURAL (tr edilgen): "Özne Nesne-I Fiil-dI." -> "Nesne Fiil-(I)l/(I)n-dI." Özne atılır, nesnenin belirtme
#   eki atılır (yumuşama geri alınır: kitabı -> kitap), fiil gövdesine edilgen eki gelir: ünlüyle biten
#   gövdeye -n (okun-), l ile bitene -In (silin-), ötekine -Il (açıl-, kaydedil-). Sonuç 3. tekil geçmiş.
# KURAL (en olumsuz/olumlu): be/will + not (is not, are not, will not); öteki fiilde do-desteği:
#   -s biçimi -> does not + yalın, geçmiş -> did not + yalın, yalın (I/you/we/they/çoğul) -> do not +
#   yalın. Olumlu tersi (does not V -> V-s, did not V -> V(geçmiş), do not V -> V; kısaltmalar açılır).
# KURAL (en edilgen): "S V(geçmiş) (the) O." -> "The O was V(ortaç) by S." Çoğul nesnede were. Ortaç
#   hafızadaki en_fiil_bicimleri'nden, yoksa -ed. Özne zamirse nesne biçimi (he -> him).
# SEÇİM (benim): hafızada olmayan sözcük varsa bilmiyorum. Zaten olumsuz/olumlu tümce, kalıba uymayan
#   tümce ve biçimi iki türlü okunabilen yüklem (They read: şimdiki mi geçmiş mi) için tahmin yok:
#   bilmiyorum. Tümcenin geri kalanı (boşluk, noktalama) olduğu gibi korunur.
# ---------------------------------------------------------------- hafıza ve Türkçe biçim bilgisi
# (bu paketin kendi kopyası; başka paketten içe aktarılmadı)
_HAFIZA = None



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

def hafiza():
    global _HAFIZA
    if _HAFIZA is None:
        _HAFIZA = _kumeleri_yan_yana(("tr", "en"))
    return _HAFIZA


def etiket(kavram):
    return hafiza()["etiketler"].get(kavram, [])


def ozel_mi(kavram):
    return any(o.startswith("ozel_") for o in etiket(kavram))


TR_UNLU = "aeıioöuü"
TR_KALIN = "aıou"
TR_SERT = "fstkçşhp"
TR_DAR = {"a": "ı", "ı": "ı", "o": "u", "u": "u", "e": "i", "i": "i", "ö": "ü", "ü": "ü"}
TR_ZAMIR = {"ben": "1t", "sen": "2t", "o": "3t", "biz": "1ç", "siz": "2ç", "onlar": "3ç"}
# Zamirlerin durum ekli biçimleri (ben/sen yönelmede bana/sana; o, ek alırken on- olur).
TR_ZAMIR_BICIM = {
    "beni": ("ben", "belirtme"), "bana": ("ben", "yonelme"), "bende": ("ben", "bulunma"),
    "benden": ("ben", "ayrilma"), "benim": ("ben", "ilgi"),
    "seni": ("sen", "belirtme"), "sana": ("sen", "yonelme"), "sende": ("sen", "bulunma"),
    "senden": ("sen", "ayrilma"), "senin": ("sen", "ilgi"),
    "onu": ("o", "belirtme"), "ona": ("o", "yonelme"), "onda": ("o", "bulunma"),
    "ondan": ("o", "ayrilma"), "onun": ("o", "ilgi"),
    "bizi": ("biz", "belirtme"), "bize": ("biz", "yonelme"), "bizde": ("biz", "bulunma"),
    "bizden": ("biz", "ayrilma"), "bizim": ("biz", "ilgi"),
    "sizi": ("siz", "belirtme"), "size": ("siz", "yonelme"), "sizde": ("siz", "bulunma"),
    "sizden": ("siz", "ayrilma"), "sizin": ("siz", "ilgi"),
    "onları": ("onlar", "belirtme"), "onlara": ("onlar", "yonelme"), "onlarda": ("onlar", "bulunma"),
    "onlardan": ("onlar", "ayrilma"), "onların": ("onlar", "ilgi"),
}
KISILER = ("1t", "2t", "3t", "1ç", "2ç", "3ç")
ZAMANLAR = ("gecmis", "simdiki", "gelecek", "genis")
TR_NOKTALAMA = ".,;:!?…\"“”«»()"


def tr_kucuk(s):
    return s.replace("I", "ı").replace("İ", "i").lower()


def tr_buyuk_bas(s):
    if not s:
        return s
    return {"i": "İ", "ı": "I"}.get(s[0], s[0].upper()) + s[1:]


def son_unlu(s):
    for c in reversed(s):
        if c in TR_UNLU:
            return c
    return "e"


def son_harf(s):
    s = s.rstrip("'")
    return s[-1] if s else ""


def uyum(govde, ek):
    """Ek şablonu: A -> a/e, I -> ı/i/u/ü (ünlü uyumu); D -> d/t, C -> c/ç (ünsüz benzeşmesi)."""
    s = govde
    for h in ek:
        if h == "A":
            h = "a" if son_unlu(s) in TR_KALIN else "e"
        elif h == "I":
            h = TR_DAR[son_unlu(s)]
        elif h == "D":
            h = "t" if son_harf(s) in TR_SERT else "d"
        elif h == "C":
            h = "ç" if son_harf(s) in TR_SERT else "c"
        s += h
    return s


def hece(s):
    return sum(1 for c in s if c in TR_UNLU)


# ---- fiil çekimi
# Geniş zamanda -Ir alan tek heceli gövdeler (bilinen 13 gövde); öteki tek heceliler -Ar alır.
GENIS_IR = {"al", "bil", "bul", "dur", "gel", "gör", "kal", "ol", "öl", "san", "var", "ver", "vur"}
# Ünlüyle başlayan ekten önce t -> d olan gövdeler (git, et ve et'le birleşik kaydet).
YUMUSAYAN = {"git": "gid", "et": "ed", "kaydet": "kayded"}
ET_BIRLESIK = {"kaydet"}          # et gibi çekilir (kaydeder)
KISI_DI = {"1t": "m", "2t": "n", "3t": "", "1ç": "k", "2ç": "nIz", "3ç": "lAr"}
KISI_YOR = {"1t": "um", "2t": "sun", "3t": "", "1ç": "uz", "2ç": "sunuz", "3ç": "lar"}
KISI_EK = {"1t": "Im", "2t": "sIn", "3t": "", "1ç": "Iz", "2ç": "sInIz", "3ç": "lAr"}


def parcala(g):
    i = g.rfind(" ")
    return g[:i + 1], g[i + 1:]


def unluyle(g):
    on, son = parcala(g)
    return on + YUMUSAYAN.get(son, son)


def ye_de(g):
    """ye-, de-: y ile başlayan ekten önce yi-, di- olur (yiyor, yiyecek, yiyin)."""
    on, son = parcala(g)
    return on + son[0] + "i" if son in ("ye", "de") else None


def fiil_cekim(g, zaman, olumsuz, kisi):
    if zaman == "gecmis":
        return uyum(g, ("mA" if olumsuz else "") + "DI" + KISI_DI[kisi])
    if zaman == "simdiki":
        if olumsuz:
            kok = uyum(g, "mI")
        elif ye_de(g):
            kok = ye_de(g)
        elif g[-1] in "ae":
            kok = uyum(g[:-1], "I")
        elif g[-1] in TR_UNLU:
            kok = g
        else:
            kok = uyum(unluyle(g), "I")
        return kok + "yor" + KISI_YOR[kisi]
    if zaman == "gelecek":
        if olumsuz:
            kok = uyum(g, "mAyAcAk")
        elif ye_de(g):
            kok = uyum(ye_de(g), "yAcAk")
        elif g[-1] in TR_UNLU:
            kok = uyum(g, "yAcAk")
        else:
            kok = uyum(unluyle(g), "AcAk")
        ek = KISI_EK[kisi]
        if ek.startswith("I"):
            kok = kok[:-1] + "ğ"
        return uyum(kok, ek)
    # geniş zaman
    if olumsuz:
        if kisi == "1t":
            return uyum(g, "mAm")
        if kisi == "1ç":
            return uyum(g, "mAyIz")
        return uyum(g, "mAz" + KISI_EK[kisi])
    on, son = parcala(g)
    if g[-1] in TR_UNLU:
        kok = g + "r"
    elif (hece(son) == 1 and son not in GENIS_IR) or son in ET_BIRLESIK:
        kok = uyum(unluyle(g), "Ar")
    else:
        kok = uyum(unluyle(g), "Ir")
    return uyum(kok, KISI_EK[kisi])


def tr_fiiller():
    """Hafızadaki Türkçe fiiller: (sözcük, kavram, gövde). Gövde = mastar eki -mAk atılmış biçim."""
    H = hafiza()
    for sozcuk, kavram in sorted(H["sozcukler"]["tr"].items()):
        if "tur_fiil" in etiket(kavram) and sozcuk[-3:] in ("mek", "mak"):
            yield sozcuk, kavram, sozcuk[:-3]


# ---- ad çekimi
def ad_bicimleri(w, ozel):
    """Hafızadaki bir adın durum ekli biçimleri: [(biçim, ek, çoğul)]. Özel adda ek kesmeyle ayrılır
    ve yumuşama yazılmaz; çok heceli cins adda sondaki p, ç, k ünlüyle başlayan ekten önce b, c, ğ
    (nk -> ng) olur; t korunur."""
    unlu = w[-1] in TR_UNLU
    ayrac = "'" if ozel else ""
    yum = w
    if not ozel and not unlu and hece(w) >= 2 and w[-1] in "pçk":
        yum = w[:-1] + {"p": "b", "ç": "c", "k": ("g" if w[-2] == "n" else "ğ")}[w[-1]]
    v = (w if unlu else yum) + ayrac            # ünlüyle başlayan ekten önceki biçim
    yalin = w + ayrac
    ty = "y" if unlu else ""
    tn = ("y" if w == "su" else "n") if unlu else ""
    ts = ("y" if w == "su" else "s") if unlu else ""
    out = [(w, "yalin", False), (v + ty + uyum(w, "I")[len(w):], "belirtme", False),
           (v + tn + uyum(w, "In")[len(w):], "ilgi", False),
           (v + ts + uyum(w, "I")[len(w):], "iyelik", False),
           (v + ty + uyum(w, "A")[len(w):], "yonelme", False),
           (uyum(yalin, "DA"), "bulunma", False), (uyum(yalin, "DAn"), "ayrilma", False),
           (uyum(yalin, "DIr"), "dir", False)]
    if not ozel:
        c = uyum(w, "lAr")
        out += [(c, "yalin", True), (uyum(c, "I"), "belirtme", True), (uyum(c, "In"), "ilgi", True),
                (uyum(c, "A"), "yonelme", True), (uyum(c, "DA"), "bulunma", True),
                (uyum(c, "DAn"), "ayrilma", True)]
    return out


_TR_TABLO = None


def tr_tablo():
    """Biçim -> çözümlemeler. Hafızadaki her sözcüğün kuralla üretilen biçimleri."""
    global _TR_TABLO
    if _TR_TABLO is not None:
        return _TR_TABLO
    H = hafiza()
    t = {}

    def ekle(b, c):
        t.setdefault(b, []).append(c)

    for sozcuk, kavram in sorted(H["sozcukler"]["tr"].items()):
        e = etiket(kavram)
        if "tur_ad" in e:
            oz = ozel_mi(kavram)
            for b, ek, cogul in ad_bicimleri(sozcuk, oz):
                ekle(b, {"tur": "ozel" if oz else "ad", "kavram": kavram, "sozcuk": sozcuk,
                         "ek": ek, "cogul": cogul})
        elif "tur_sifat" in e:
            ekle(sozcuk, {"tur": "sifat", "kavram": kavram, "sozcuk": sozcuk, "ek": "yalin"})
            ekle(uyum(sozcuk, "DIr"), {"tur": "sifat", "kavram": kavram, "sozcuk": sozcuk, "ek": "dir"})
    for sozcuk, kavram, g in tr_fiiller():
        for z in ZAMANLAR:
            for ol in (False, True):
                for k in KISILER:
                    ekle(fiil_cekim(g, z, ol, k), {"tur": "fiil", "kavram": kavram, "sozcuk": sozcuk,
                                                  "govde": g, "zaman": z, "olumsuz": ol, "kisi": k})
    for z, k in TR_ZAMIR.items():
        ekle(z, {"tur": "zamir", "kavram": z, "sozcuk": z, "ek": "yalin", "kisi": k})
    for b, (z, ek) in TR_ZAMIR_BICIM.items():
        ekle(b, {"tur": "zamir", "kavram": z, "sozcuk": z, "ek": ek, "kisi": TR_ZAMIR[z]})
    for d in H["durak_sozcukler"]["tr"]:
        ekle(d, {"tur": "durak", "sozcuk": d})
    _TR_TABLO = t
    return t


def tr_coz(metin, ekler=None):
    """Tümceyi sözcüklere ayırır ve her sözcüğü tabloda arar. ekler: pakete özgü ek tablo.
    Döner: [(yazılış, küçük, çözümlemeler)], bilinmeyenler. İki sözcüklü fiil (nefret et-) birleştirilir."""
    tablo = tr_tablo()
    ham = [h.replace("’", "'").strip(TR_NOKTALAMA) for h in metin.split()]
    ham = [h for h in ham if h]
    soz, i = [], 0
    while i < len(ham):
        if i + 1 < len(ham):
            iki = tr_kucuk(ham[i] + " " + ham[i + 1])
            if iki in tablo or (ekler and iki in ekler):
                soz.append((ham[i] + " " + ham[i + 1], iki))
                i += 2
                continue
        soz.append((ham[i], tr_kucuk(ham[i])))
        i += 1
    cikti, bilinmeyen = [], []
    for yaz, kuc in soz:
        c = list(tablo.get(kuc, [])) + list((ekler or {}).get(kuc, []))
        if not c:
            bilinmeyen.append(yaz)
        cikti.append((yaz, kuc, c))
    return cikti, bilinmeyen


def tr_var(coz, **kosul):
    """Çözümlemelerden koşula uyanlar."""
    return [c for c in coz if all(c.get(a) == b if not isinstance(b, tuple) else c.get(a) in b
                                  for a, b in kosul.items())]
# ---------------------------------------------------------------- İngilizce biçim bilgisi
# (bu paketin kendi kopyası; başka paketten içe aktarılmadı)
EN_ZAMIR = {"i": "1t", "you": "2", "he": "3t", "she": "3t", "it": "3t", "we": "1ç", "they": "3ç"}
EN_BE = {"am", "is", "are", "was", "were"}
EN_DET = {"the", "a", "an"}
EN_EDAT = {"to", "in", "on", "at", "for", "with", "by", "of"}
EN_NOKTALAMA = ".,;:!?…\"“”«»()"


def en_s_eki(w):
    if w.endswith(("s", "x", "z", "ch", "sh")):
        return w + "es"
    if w.endswith("y") and len(w) > 1 and w[-2] not in "aeiou":
        return w[:-1] + "ies"
    return w + "s"


def en_formlar(kavram, yalin):
    """Fiil biçimleri: hafızadaki en_fiil_bicimleri (yalın biçim bu sözcükse), yoksa düzenli kural
    (-s, -ed, -ing)."""
    b = hafiza()["en_fiil_bicimleri"].get(kavram)
    if b and b.get("yalin") == yalin:
        return dict(b)
    ged = yalin + "d" if yalin.endswith("e") else yalin + "ed"
    ing = yalin[:-1] + "ing" if yalin.endswith("e") and not yalin.endswith("ee") else yalin + "ing"
    return {"yalin": yalin, "s": en_s_eki(yalin), "gecmis": ged, "ortac": ged, "ing": ing}


_EN_TABLO = None


def en_tablo():
    global _EN_TABLO
    if _EN_TABLO is not None:
        return _EN_TABLO
    H = hafiza()
    t = {}

    def ekle(b, c):
        t.setdefault(b, []).append(c)

    for sozcuk, kavram in sorted(H["sozcukler"]["en"].items()):
        e = etiket(kavram)
        if "tur_fiil" in e:
            for bicim, f in sorted(en_formlar(kavram, sozcuk).items()):
                ekle(f, {"tur": "fiil", "kavram": kavram, "sozcuk": sozcuk, "bicim": bicim})
        elif "tur_ad" in e:
            if ozel_mi(kavram):
                ekle(sozcuk, {"tur": "ozel", "kavram": kavram, "sozcuk": sozcuk, "cogul": False})
            else:
                ekle(sozcuk, {"tur": "ad", "kavram": kavram, "sozcuk": sozcuk, "cogul": False})
                ekle(en_s_eki(sozcuk), {"tur": "ad", "kavram": kavram, "sozcuk": sozcuk, "cogul": True})
        elif "tur_sifat" in e:
            ekle(sozcuk, {"tur": "sifat", "kavram": kavram, "sozcuk": sozcuk})
    for z, k in EN_ZAMIR.items():
        ekle(z, {"tur": "zamir", "kavram": z, "sozcuk": z, "kisi": k})
    for d in H["durak_sozcukler"]["en"]:
        ekle(d, {"tur": "durak", "sozcuk": d})
    _EN_TABLO = t
    return t


def en_coz(metin, ekler=None):
    """Döner: [(yazılış, küçük, çözümlemeler)], bilinmeyenler."""
    tablo = en_tablo()
    cikti, bilinmeyen = [], []
    for h in metin.split():
        yaz = h.replace("’", "'").strip(EN_NOKTALAMA)
        if not yaz:
            continue
        kuc = yaz.lower()
        c = list(tablo.get(kuc, [])) + list((ekler or {}).get(kuc, []))
        if not c:
            bilinmeyen.append(yaz)
        cikti.append((yaz, kuc, c))
    return cikti, bilinmeyen


def en_var(coz, **kosul):
    return [c for c in coz if all(c.get(a) == b if not isinstance(b, tuple) else c.get(a) in b
                                  for a, b in kosul.items())]


def en_obek(parca):
    """Ad öbeği: (the|a|an)? sıfat* (ad|özel ad|zamir). Döner: (öbek sözcükleri, baş çözümlemesi) ya
    da None. Belirleyici atılır."""
    p = list(parca)
    if p and p[0][1] in EN_DET:
        p = p[1:]
    if not p:
        return None
    for _, _, c in p[:-1]:
        if not en_var(c, tur="sifat"):
            return None
    bas = en_var(p[-1][2], tur=("ad", "ozel", "zamir"))
    if not bas:
        return None
    return p, bas[0]


def en_sayi(bas):
    """Öbek başının kişisi: 1t, 2, 3t ya da 3ç."""
    if bas["tur"] == "zamir":
        return bas["kisi"]
    return "3ç" if bas.get("cogul") else "3t"


TR_DEGIL = {"değil": [{"tur": "degil", "ek": "yalin"}], "değildir": [{"tur": "degil", "ek": "dir"}]}
EN_KISALTMA = {"isn't": "is", "aren't": "are", "wasn't": "was", "weren't": "were", "won't": "will",
               "don't": "do", "doesn't": "does", "didn't": "did"}
EN_EK = {w: [{"tur": "yardimci", "sozcuk": w}] for w in ["am", "will", "do", "does", "did"] + sorted(EN_KISALTMA)}
EN_NESNE_ZAMIR = {"i": "me", "you": "you", "he": "him", "she": "her", "it": "it", "we": "us", "they": "them"}


def bilmiyorum(neden, **ek):
    return dict({"durum": "bilmiyorum", "neden": neden}, **ek)


def kesin(tumce):
    return {"durum": "kesin", "tumce": tumce}


def konumlar(metin, soz):
    """Her sözcüğün tümcedeki [baş, son) aralığı (sıra korunarak aranır)."""
    m = metin.replace("’", "'")
    out, pos = [], 0
    for yaz, _, _ in soz:
        parca = yaz.split(" ")
        bas = m.find(parca[0], pos)
        son = bas + len(parca[0])
        for p in parca[1:]:
            son = m.find(p, son) + len(p)
        out.append((bas, son))
        pos = son
    return out


def degistir(metin, soz, i, j, yeni, buyuk):
    """soz[i:j] sözcüklerini yeni dizeyle değiştirir; öteki her şey korunur."""
    k = konumlar(metin, soz)
    bas, son = k[i][0], k[j - 1][1]
    if i == 0 and metin[bas:bas + 1].isupper():
        yeni = buyuk(yeni)
    return metin[:bas] + yeni + metin[son:]


def en_buyuk_bas(s):
    return s[:1].upper() + s[1:]


# ---- Türkçe
def edilgen_govde(g):
    if g[-1] in TR_UNLU:
        return g + "n"
    if g[-1] == "l":
        return uyum(g, "In")
    return uyum(unluyle(g), "Il")


def tr_edilgen(soz):
    if len(soz) != 3:
        return bilmiyorum("kalip-disi")
    o, n, f = soz
    if not (tr_var(o[2], tur="zamir", ek="yalin") or tr_var(o[2], tur=("ad", "ozel"), ek="yalin")):
        return bilmiyorum("kalip-disi")
    nes = tr_var(n[2], tur=("ad", "ozel"), ek="belirtme")
    fi = tr_var(f[2], tur="fiil", zaman="gecmis", olumsuz=False)
    if not nes or not fi:
        return bilmiyorum("kalip-disi")
    govde = sorted({c["govde"] for c in fi})
    kok = sorted({c["sozcuk"] for c in nes})
    if len(govde) > 1 or len(kok) > 1:
        return bilmiyorum("belirsiz")
    ad = n[0].replace("’", "'").split("'")[0] if nes[0]["tur"] == "ozel" else kok[0]
    return kesin(tr_buyuk_bas(ad) + " " + uyum(edilgen_govde(govde[0]), "DI") + ".")


def tr_donustur(tumce, donusum):
    soz, bilinmeyen = tr_coz(tumce, TR_DEGIL)
    if bilinmeyen:
        return bilmiyorum("bilinmeyen-sozcuk", bilinmeyen=bilinmeyen)
    if not soz:
        return bilmiyorum("kalip-disi")
    if donusum == "edilgen":
        return tr_edilgen(soz)
    olumsuz = donusum == "olumsuz"
    n = len(soz)
    son = soz[-1][2]
    fiil = tr_var(son, tur="fiil")
    if fiil:
        uyan = [c for c in fiil if c["olumsuz"] != olumsuz]
        if not uyan:
            return bilmiyorum("zaten-olumsuz" if olumsuz else "zaten-olumlu")
        aday = sorted({fiil_cekim(c["govde"], c["zaman"], olumsuz, c["kisi"]) for c in uyan})
        if len(aday) > 1:
            return bilmiyorum("belirsiz")
        return kesin(degistir(tumce, soz, n - 1, n, aday[0], tr_buyuk_bas))
    degil = tr_var(son, tur="degil")
    if degil:
        if olumsuz:
            return bilmiyorum("zaten-olumsuz")
        onceki = tr_var(soz[-2][2], tur=("ad", "ozel", "sifat"), ek="yalin") if n >= 2 else []
        if not onceki:
            return bilmiyorum("kalip-disi")
        yeni = soz[-2][1] if degil[0]["ek"] == "yalin" else uyum(soz[-2][1], "DIr")
        return kesin(degistir(tumce, soz, n - 2, n, yeni, tr_buyuk_bas))
    ad = tr_var(son, tur=("ad", "ozel", "sifat"), ek=("yalin", "dir"))
    if ad:
        if not olumsuz:
            return bilmiyorum("zaten-olumlu")
        c = ad[0]
        yeni = soz[-1][1] + " değil" if c["ek"] == "yalin" else c["sozcuk"] + " değildir"
        return kesin(degistir(tumce, soz, n - 1, n, yeni, tr_buyuk_bas))
    return bilmiyorum("kalip-disi")


# ---- İngilizce
def en_fiil_okuma(c):
    """Bir sözcüğün fiil çözümlemeleri: (yalın biçimler, biçim kümesi, kavram)."""
    fi = en_var(c, tur="fiil")
    return sorted({(x["kavram"], x["sozcuk"]) for x in fi}), {x["bicim"] for x in fi}


def en_edilgen(soz, vi, ozne):
    yalin, bicim = en_fiil_okuma(soz[vi][2])
    if "gecmis" not in bicim:
        return bilmiyorum("kalip-disi")
    if len(yalin) > 1 or ("yalin" in bicim and en_sayi(ozne[1]) != "3t"):
        return bilmiyorum("belirsiz")
    sonra = soz[vi + 1:]
    nesne = None if sonra and sonra[0][1] in EN_EDAT else en_obek(sonra)
    if not nesne or nesne[1]["tur"] == "zamir":
        return bilmiyorum("kalip-disi")
    kavram, y = yalin[0]
    ortac = en_formlar(kavram, y)["ortac"]
    yardimci = "were" if nesne[1].get("cogul") else "was"
    n_metin = en_buyuk_bas(" ".join(s[0] for s in sonra))
    if ozne[1]["tur"] == "zamir":
        o_metin = EN_NESNE_ZAMIR[soz[vi - 1][1]]
    else:
        o = [s[0] for s in soz[:vi]]
        if soz[0][1] in EN_DET:
            o[0] = o[0].lower()
        o_metin = " ".join(o)
    return kesin(f"{n_metin} {yardimci} {ortac} by {o_metin}.")


def en_donustur(tumce, donusum):
    soz, bilinmeyen = en_coz(tumce, EN_EK)
    if bilinmeyen:
        return bilmiyorum("bilinmeyen-sozcuk", bilinmeyen=bilinmeyen)
    vi = next((i for i, s in enumerate(soz)
               if s[1] in EN_BE or s[1] in EN_EK or en_var(s[2], tur="fiil")), None)
    if not vi:
        return bilmiyorum("kalip-disi")
    ozne = en_obek(soz[:vi])
    if not ozne:
        return bilmiyorum("kalip-disi")
    kisi = en_sayi(ozne[1])
    if donusum == "edilgen":
        return en_edilgen(soz, vi, ozne)
    w = soz[vi][1]
    sonraki = soz[vi + 1][1] if vi + 1 < len(soz) else None
    if donusum == "olumsuz":
        if w in EN_KISALTMA or sonraki == "not":
            return bilmiyorum("zaten-olumsuz")
        if w in EN_BE or w == "will":
            return kesin(degistir(tumce, soz, vi, vi + 1, soz[vi][0] + " not", en_buyuk_bas))
        if w in ("do", "does", "did"):
            return bilmiyorum("kalip-disi")
        yalin, bicim = en_fiil_okuma(soz[vi][2])
        if len(yalin) != 1:
            return bilmiyorum("belirsiz" if yalin else "kalip-disi")
        y = yalin[0][1]
        if "s" in bicim:
            yeni = "does not " + y if kisi == "3t" else None
        elif "gecmis" in bicim and "yalin" in bicim:
            if kisi != "3t":
                return bilmiyorum("belirsiz")
            yeni = "did not " + y
        elif "gecmis" in bicim:
            yeni = "did not " + y
        elif "yalin" in bicim:
            yeni = "do not " + y if kisi != "3t" else None
        else:
            yeni = None
        if yeni is None:
            return bilmiyorum("kalip-disi")
        return kesin(degistir(tumce, soz, vi, vi + 1, yeni, en_buyuk_bas))
    # olumlu
    if w in EN_KISALTMA:
        taban, uzunluk = EN_KISALTMA[w], 1
    elif sonraki == "not":
        taban, uzunluk = w, 2
    else:
        return bilmiyorum("zaten-olumlu")
    if taban in EN_BE or taban == "will":
        return kesin(degistir(tumce, soz, vi, vi + uzunluk, taban, en_buyuk_bas))
    fi = vi + uzunluk
    if fi >= len(soz):
        return bilmiyorum("kalip-disi")
    yalin, bicim = en_fiil_okuma(soz[fi][2])
    if len(yalin) != 1 or "yalin" not in bicim:
        return bilmiyorum("kalip-disi")
    if (taban == "does") != (kisi == "3t") and taban != "did":
        return bilmiyorum("kalip-disi")
    yeni = en_formlar(*yalin[0])[{"do": "yalin", "does": "s", "did": "gecmis"}[taban]]
    return kesin(degistir(tumce, soz, vi, fi + 1, yeni, en_buyuk_bas))


def islev_cagri(girdi):
    if girdi["dil"] == "tr":
        return tr_donustur(girdi["tumce"], girdi["donusum"])
    return en_donustur(girdi["tumce"], girdi["donusum"])


def _yaz(zarf, kod):
    sys.stdout.buffer.write((jcs(zarf) + "\n").encode("utf-8"))
    sys.stdout.flush()
    return kod


def _hata(kod_adi):
    kod, mesaj = HATALAR[kod_adi]
    return _yaz({"ok": False, "error": {"code": kod_adi, "message": mesaj}}, kod)


def main():
    ham = sys.stdin.buffer.read(SINIR + 1)
    if len(ham) > SINIR:
        return _hata("INPUT_TOO_LARGE")
    try:
        nesne = ayristir(ham)
    except Exception:
        return _hata("INVALID_JSON")
    try:
        sema = json.loads((KOK / "schema" / "input.schema.json").read_text("utf-8"))
        if not isinstance(nesne, dict) or not uygun(sema, nesne):
            return _hata("INVALID_INPUT")
        try:
            sonuc = islev_cagri(nesne)
        except GirdiHatasi:
            return _hata("INVALID_INPUT")
        cikti = jcs({"ok": True, "result": sonuc})
    except Exception:
        return _hata("INTERNAL_ERROR")
    if len(cikti.encode("utf-8")) + 1 > SINIR:
        return _hata("INTERNAL_ERROR")
    sys.stdout.buffer.write((cikti + "\n").encode("utf-8"))
    sys.stdout.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main())
