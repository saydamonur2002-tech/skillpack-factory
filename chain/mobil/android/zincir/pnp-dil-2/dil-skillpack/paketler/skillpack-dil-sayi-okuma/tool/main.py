"""skillpack-dil-sayi-okuma: Yazıyla yazılmış Türkçe ya da İngilizce sayıyı rakama çevirir; paket çağırmaz.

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
# Kullanıcı (19 Ara, onaylı liste 28): "Sayı okuma: yazıyla yazılmış sayıyı rakama çevirir (yüz yirmi üç: 123)."
# KURAL: sayı = [grup milyar] [grup milyon] [grup bin] [grup]; ölçek sözcükleri büyükten küçüğe,
#   her biri en çok bir kez. grup (1..999) = [yüzler] [onlar] [birler].
#   tr: sıfır, bir..dokuz, on..doksan, yüz, bin, milyon, milyar. "yüz" önüne "bir" konmaz
#       (yüzler = "yüz" ya da "iki..dokuz yüz"); "bin" tek başına 1000'dir, "bir bin" yazılmaz;
#       milyon ve milyarın önünde grup gerekir ("bir milyon").
#   en: zero..nineteen, twenty..ninety, hundred, thousand, million, billion, and. yüzler =
#       "one..nine hundred"; onlar ve birler "twenty-three" (tireli) ya da "twenty three";
#       her ölçeğin önünde grup gerekir ("one thousand"). "and" yalnız "hundred"den sonra ya da
#       bir ölçek sözcüğünden sonra, ardından 1..99 gelecekse ("two thousand and five").
# SEÇİM (benim): metin o dilin küçük harf kuralıyla küçültülür, boşluklarla bölünür. "sıfır"/"zero"
#   yalnız tek başına. Aralık 0 .. 999.999.999.999. Tanınmayan sözcük -> bilmiyorum
#   (taninmayan-sozcuk); sözcükler tanınıp dizilim kurala aykırıysa -> bilmiyorum (kurala-aykiri).

TR_BIRLER = {"bir": 1, "iki": 2, "üç": 3, "dört": 4, "beş": 5, "altı": 6, "yedi": 7, "sekiz": 8, "dokuz": 9}
TR_ONLAR = {"on": 10, "yirmi": 20, "otuz": 30, "kırk": 40, "elli": 50, "altmış": 60,
            "yetmiş": 70, "seksen": 80, "doksan": 90}
EN_BIRLER = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7,
             "eight": 8, "nine": 9}
EN_ONLULAR = {"ten": 10, "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14,
              "fifteen": 15, "sixteen": 16, "seventeen": 17, "eighteen": 18, "nineteen": 19}
EN_ONLAR = {"twenty": 20, "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60, "seventy": 70,
            "eighty": 80, "ninety": 90}
OLCEK = {"tr": {"bin": 10 ** 3, "milyon": 10 ** 6, "milyar": 10 ** 9},
         "en": {"thousand": 10 ** 3, "million": 10 ** 6, "billion": 10 ** 9}}
SIFIR = {"tr": "sıfır", "en": "zero"}
YUZ = {"tr": "yüz", "en": "hundred"}


class Aykiri(Exception):
    pass


def kucult(s, dil):
    if dil == "tr":
        s = s.replace("I", "ı").replace("İ", "i")
    return s.lower()


def sozluk(dil):
    if dil == "tr":
        return set(TR_BIRLER) | set(TR_ONLAR) | set(OLCEK["tr"]) | {"sıfır", "yüz"}
    return (set(EN_BIRLER) | set(EN_ONLULAR) | set(EN_ONLAR) | set(OLCEK["en"])
            | {"zero", "hundred", "and"})


def alt_yuz(t, i, dil):
    """1..99 parçası: onlar [birler] | (en) onlular | birler. (değer, yeni i) döner."""
    birler = TR_BIRLER if dil == "tr" else EN_BIRLER
    onlar = TR_ONLAR if dil == "tr" else EN_ONLAR
    v = 0
    if i < len(t) and t[i] in onlar:
        v, i = onlar[t[i]], i + 1
        if i < len(t) and t[i] in birler and not (i + 1 < len(t) and t[i + 1] == YUZ[dil]):
            v, i = v + birler[t[i]], i + 1
    elif dil == "en" and i < len(t) and t[i] in EN_ONLULAR:
        v, i = EN_ONLULAR[t[i]], i + 1
    elif i < len(t) and t[i] in birler and not (i + 1 < len(t) and t[i + 1] == YUZ[dil]):
        v, i = birler[t[i]], i + 1
    return v, i


def grup(t, i, dil):
    """1..999 grubu. (değer, yeni i, yüzler var mı) döner; hiçbir şey okunmazsa değer 0."""
    birler = TR_BIRLER if dil == "tr" else EN_BIRLER
    v, yuzlu = 0, False
    if i + 1 < len(t) and t[i] in birler and t[i + 1] == YUZ[dil]:
        if dil == "tr" and t[i] == "bir":
            raise Aykiri()                 # "bir yüz" yazılmaz
        v, i, yuzlu = birler[t[i]] * 100, i + 2, True
    elif i < len(t) and t[i] == YUZ[dil]:
        if dil == "en":
            raise Aykiri()                 # "hundred" önünde birler gerekir
        v, i, yuzlu = 100, i + 1, True
    if dil == "en" and yuzlu and i < len(t) and t[i] == "and":
        a, j = alt_yuz(t, i + 1, dil)
        if a == 0:
            raise Aykiri()
        return v + a, j, yuzlu
    a, i = alt_yuz(t, i, dil)
    return v + a, i, yuzlu


def coz(t, dil):
    if not t:
        raise Aykiri()
    if SIFIR[dil] in t:
        if len(t) != 1:
            raise Aykiri()
        return 0
    olcek = OLCEK[dil]
    toplam, onceki, i = 0, None, 0
    while i < len(t):
        bas = i
        ve = False
        if dil == "en" and t[i] == "and":
            if i == 0 or t[i - 1] not in olcek:
                raise Aykiri()
            ve, i = True, i + 1
            bas = i
        g, i, yuzlu = grup(t, i, dil)
        if i < len(t) and t[i] in olcek:
            s = olcek[t[i]]
            if ve or (onceki is not None and s >= onceki):
                raise Aykiri()
            if i == bas:                    # önünde grup yok
                if dil == "tr" and t[i] == "bin":
                    g = 1
                else:
                    raise Aykiri()
            elif dil == "tr" and t[i] == "bin" and t[bas:i] == ["bir"]:
                raise Aykiri()              # "bir bin" yazılmaz
            toplam += g * s
            onceki, i = s, i + 1
            continue
        if i == bas or i != len(t):         # son grup boş ya da ardında artık sözcük var
            raise Aykiri()
        if ve and (yuzlu or g > 99):
            raise Aykiri()
        toplam += g
    return toplam


def islev_cagri(girdi):
    dil = girdi["dil"]
    t = kucult(girdi["metin"], dil).split()
    sozler = sozluk(dil)
    parca = []
    for s in t:
        if dil == "en" and "-" in s:
            p = s.split("-")
            if len(p) == 2 and p[0] in EN_ONLAR and p[1] in EN_BIRLER:
                parca.extend(p)
                continue
            if all(x in sozler for x in p):
                return {"durum": "bilmiyorum", "neden": "kurala-aykiri"}
            return {"durum": "bilmiyorum", "neden": "taninmayan-sozcuk"}
        if s not in sozler:
            return {"durum": "bilmiyorum", "neden": "taninmayan-sozcuk"}
        parca.append(s)
    try:
        sayi = coz(parca, dil)
    except Aykiri:
        return {"durum": "bilmiyorum", "neden": "kurala-aykiri"}
    return {"durum": "kesin", "sayi": sayi}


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
