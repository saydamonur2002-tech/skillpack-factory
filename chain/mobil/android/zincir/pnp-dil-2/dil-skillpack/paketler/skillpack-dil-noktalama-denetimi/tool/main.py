"""skillpack-dil-noktalama-denetimi: Bir metindeki eksik ya da yanlış noktalama işaretlerini konumuyla gösterir (tr, en); paket çağırmaz.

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
# Kullanıcı (19 Ara, onaylı liste 25): "Noktalama denetimi: eksik ya da yanlış noktalama işaretlerini gösterir."
# KURAL: metin bitirme işaretleriyle (. ! ? …) tümcelere bölünür; işaretten sonra boşluk ya da metin sonu
#   gelirse tümce biter (kısaltmanın noktası tümce bitirmez: dr., vb., e.g. ...; liste hafızada).
#   1 bitirme-isareti-yok: metnin son tümcesi bitirme işaretiyle bitmiyor.
#   2 soru-noktayla-bitmis: soru tümcesi (tr: mi/mı/mu/mü eki ya da soru sözcüğü; en: soru sözcüğüyle
#     ya da yardımcı fiille başlayan) tek nokta ile bitmiş.
#   3 isaretten-once-bosluk: , . ; : ! ? işaretinden önce boşluk var.
#   4 isaretten-sonra-bosluk-yok: virgül ya da noktadan sonra boşluksuz harf geliyor (sayı içi 3.5, 1,5
#     ve kısaltma içi e.g. hariç).
#   5 kucuk-harfle-baslama: tümcenin ilk harfi küçük (üç noktadan sonraki devam hariç).
#   6 ardisik-ayni-isaret: aynı işaret art arda iki ya da daha çok kez (tam üç nokta ... hariç).
# SEÇİM (benim): konum 0'dan başlayan karakter sırası; hatalar konuma göre sıralı. Harf içermeyen metin
#   için bilmiyorum. Büyük harf önerisi dilin kuralıyla (tr: i -> İ, ı -> I).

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
        _HAFIZA = None
    return _HAFIZA


ISARET = ",.;:!?"
BITIRME = ".!?…"
ACAN = "\"'“«("
KAPAYAN = "\"'”»)"
KURAL_SIRA = ["kucuk-harfle-baslama", "isaretten-once-bosluk", "isaretten-sonra-bosluk-yok",
              "ardisik-ayni-isaret", "soru-noktayla-bitmis", "bitirme-isareti-yok"]
TR_SORU = {"kim", "kimi", "kime", "kimin", "kimde", "kimden", "kimle", "kiminle", "kimler", "kimleri",
           "kimlere", "kimlerin", "kimdir", "ne", "neyi", "neye", "neyin", "neyle", "neden", "neler",
           "neleri", "nedir", "niçin", "niye", "kaç", "kaçta", "kaçı", "kaçını", "kaçına", "kaçıncı",
           "kaçar", "kaçtır", "kaçtan"}
TR_SORU_ON = ("nere", "nasıl", "hangi")
TR_MI = re.compile("^m[ıiuü](y[ıiuü]m|s[ıiuü]n|y[ıiuü]z|s[ıiuü]n[ıiuü]z|d[ıiuü]r|yd[ıiuü]|yd[ıiuü][mnk]"
                   "|yd[ıiuü]n[ıiuü]z|yd[ıiuü]lar|yd[ıiuü]ler|ym[ıiuü]ş|ler|lar)?$")
EN_SORU = {"who", "whom", "whose", "what", "where", "when", "why", "how", "which"}
EN_YARDIMCI = {"am", "is", "are", "was", "were", "do", "does", "did", "have", "has", "had", "can",
               "could", "will", "would", "shall", "should", "may", "might", "must", "isn't", "aren't",
               "wasn't", "weren't", "don't", "doesn't", "didn't", "haven't", "hasn't", "hadn't", "can't",
               "couldn't", "won't", "wouldn't", "shouldn't", "mustn't"}


def kucult(dil, s):
    return s.replace("I", "ı").replace("İ", "i").lower() if dil == "tr" else s.lower()


def buyut(dil, c):
    if dil == "tr":
        return {"i": "İ", "ı": "I"}.get(c, c.upper())
    return c.upper()


def soru_mu(dil, parca):
    soz = [kucult(dil, h.replace("’", "'").strip(ISARET + BITIRME + ACAN + KAPAYAN)) for h in parca.split()]
    soz = [s for s in soz if s]
    if not soz:
        return False
    if dil == "en":
        return soz[0] in EN_SORU or soz[0] in EN_YARDIMCI
    return any(s in TR_SORU or s.startswith(TR_SORU_ON) or TR_MI.match(s) for s in soz)


def islev_cagri(girdi):
    dil, metin = girdi["dil"], girdi["metin"]
    if not any(c.isalpha() for c in metin):
        return {"durum": "bilmiyorum", "neden": "harf-yok"}
    kis = set(_kume_oku(dil)["kisaltmalar"][dil])
    n = len(metin)

    def kisaltma_mi(i):
        """metin[i] noktası bir kısaltmanın parçası mı (sözcük başından i'yi kapsayan kısaltma)."""
        a = i
        while a > 0 and not metin[a - 1].isspace():
            a -= 1
        while a < i and metin[a] in ACAN:
            a += 1
        b = i
        while b < n and not metin[b].isspace():
            b += 1
        t = kucult(dil, metin[a:b])
        return any(t.startswith(k) and i - a < len(k) for k in kis)

    hatalar = []

    def hata(konum, kural, oneri):
        hatalar.append({"konum": konum, "kural": kural, "oneri": oneri})

    # tümcelere bölme
    tumceler, bas, i = [], 0, 0
    while i < n:
        if metin[i] in BITIRME:
            j = i
            while j + 1 < n and metin[j + 1] in BITIRME:
                j += 1
            k = j + 1
            while k < n and metin[k] in KAPAYAN:
                k += 1
            sonda = k >= n or metin[k].isspace()
            if sonda and not (metin[i] == "." and j == i and kisaltma_mi(i)):
                tumceler.append((bas, i, j))
                bas = k
            i = j + 1
            continue
        i += 1
    if metin[bas:].strip():
        tumceler.append((bas, None, None))

    onceki_uc_nokta = False
    for bas, isaret_bas, isaret_son in tumceler:
        govde_son = isaret_bas if isaret_bas is not None else n
        parca = metin[bas:govde_son]
        # 5: ilk harf
        k = bas
        while k < govde_son and (metin[k].isspace() or metin[k] in ACAN):
            k += 1
        if k < govde_son and metin[k].isalpha() and metin[k].islower() and not onceki_uc_nokta:
            hata(k, "kucuk-harfle-baslama", "'" + metin[k] + "' yerine '" + buyut(dil, metin[k]) + "' yaz")
        soru = soru_mu(dil, parca)
        if isaret_bas is None:
            hata(len(metin.rstrip()), "bitirme-isareti-yok", "tümce sonuna '" + ("?" if soru else ".") + "' koy")
            onceki_uc_nokta = False
        else:
            run = metin[isaret_bas:isaret_son + 1]
            if soru and run == ".":
                hata(isaret_bas, "soru-noktayla-bitmis", "'.' yerine '?' koy")
            onceki_uc_nokta = run == "..." or run == "…"
    # 3, 4, 6: işaret çevresi
    i = 0
    while i < n:
        c = metin[i]
        if c not in ISARET:
            i += 1
            continue
        j = i
        while j + 1 < n and metin[j + 1] == c:
            j += 1
        if i > 0 and metin[i - 1] in " \t":
            a = i - 1
            while a > 0 and metin[a - 1] in " \t":
                a -= 1
            if a > 0 and not metin[a - 1].isspace():
                hata(a, "isaretten-once-bosluk", "işaretten önceki boşluğu sil")
        uzunluk = j - i + 1
        if uzunluk >= 2 and not (c == "." and uzunluk == 3):
            hata(i + 1, "ardisik-ayni-isaret", "yinelenen işareti sil")
        if c in ",." and j + 1 < n and metin[j + 1].isalpha() and not (c == "." and kisaltma_mi(j)):
            hata(j, "isaretten-sonra-bosluk-yok", "işaretten sonra boşluk bırak")
        i = j + 1
    hatalar.sort(key=lambda h: (h["konum"], KURAL_SIRA.index(h["kural"])))
    return {"durum": "kesin", "hatalar": hatalar}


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
