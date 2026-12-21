"""skillpack-dil-sozcuklere-bolme: Tümceyi sözcüklerine, sayılarına ve noktalama işaretlerine ayırır; paket çağırmaz.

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
# Kullanıcı (19 Ara, onaylı liste 18): "Sözcüklere bölme: tümceyi sözcüklerine ve noktalama işaretlerine ayırır."
# KURAL: metin soldan sağa okunur; boşluklar ögeleri ayırır ve öge olmaz.
#   sozcuk: harfle (Unicode L) başlar; harf, birleşik işaret (M) ve rakamla (Nd) sürer. Kesme
#     işaretinden (' ya da ’) hemen sonra harf geliyorsa kesme ve ardından gelen ek aynı ögededir
#     (İstanbul'a, Ali'nin, don't).
#   sayi: rakamla başlar; rakamla sürer. İki rakam arasındaki tek nokta ya da virgül sayının
#     içindedir (3,5 ; 1.000 ; 1.000.000,25). Ardından kesme ve harf gelirse ek de aynı ögededir (3'te).
#   noktalama: geri kalan her karakter tek başına bir ögedir (. , ; : ! ? ( ) " ' - — … ve
#     simgeler % $ + vb.).
# SEÇİM (benim): tire sözcüğü böler (Türk-Yunan -> Türk, -, Yunan). Kısaltmanın noktası ayrı
#   ögedir (Dr. -> Dr, .); sayının sonundaki nokta ayrı ögedir (5. -> 5, .). Hiç öge yoksa
#   (yalnız boşluk) bilmiyorum.
import unicodedata

KESME = "'\u2019"


def harf(c):
    return unicodedata.category(c).startswith("L")


def isaret(c):
    return unicodedata.category(c).startswith("M")


def rakam(c):
    return unicodedata.category(c) == "Nd"


def ek_al(m, j):
    """m[j] kesme ve ardından harf varsa ekin sonunu, yoksa j'yi döndürür."""
    while j + 1 < len(m) and m[j] in KESME and harf(m[j + 1]):
        j += 1
        while j < len(m) and (harf(m[j]) or isaret(m[j]) or rakam(m[j])):
            j += 1
    return j


def islev_cagri(girdi):
    m = girdi["metin"]
    ogeler, i = [], 0
    while i < len(m):
        c = m[i]
        if c.isspace():
            i += 1
            continue
        j = i + 1
        if harf(c):
            while j < len(m) and (harf(m[j]) or isaret(m[j]) or rakam(m[j])):
                j += 1
            j = ek_al(m, j)
            tur = "sozcuk"
        elif rakam(c):
            while j < len(m) and rakam(m[j]):
                j += 1
            while j + 1 < len(m) and m[j] in ".," and rakam(m[j + 1]):
                j += 1
                while j < len(m) and rakam(m[j]):
                    j += 1
            j = ek_al(m, j)
            tur = "sayi"
        else:
            tur = "noktalama"
        ogeler.append({"metin": m[i:j], "tur": tur})
        i = j
    if not ogeler:
        return {"durum": "bilmiyorum", "neden": "oge-yok"}
    return {"durum": "kesin", "ogeler": ogeler}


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
