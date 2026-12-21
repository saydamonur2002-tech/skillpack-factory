"""skillpack-dil-ozel-ad-bulma: Metindeki kişi, yer ve kurum adlarını Leibniz hafızasındaki özel ad özelliklerine bakarak seçer; paket çağırmaz.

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
