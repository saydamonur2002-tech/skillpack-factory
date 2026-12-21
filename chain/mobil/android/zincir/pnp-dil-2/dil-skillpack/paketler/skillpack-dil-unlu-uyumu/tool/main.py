"""skillpack-dil-unlu-uyumu: Türkçe bir sözcüğün büyük ve küçük ünlü uyumuna uyup uymadığını söyler; paket çağırmaz.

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
# Kullanıcı (19 Ara, onaylı liste 2): "Ünlü uyumu denetimi: sözcük büyük ve küçük ünlü uyumuna uyuyor mu, söyler."
# KURAL (Türkçe):
#   Büyük ünlü uyumu: sözcüğün ünlüleri ya hep kalın (a ı o u) ya hep ince (e i ö ü) olur.
#   Küçük ünlü uyumu: düz ünlüden (a e ı i) sonra düz ünlü gelir; yuvarlak ünlüden (o ö u ü)
#   sonra ya dar-yuvarlak (u ü) ya düz-geniş (a e) gelir. Ardışık her ünlü çifti denetlenir.
# SEÇİM (benim): yalnız "tr"; sözcük Türkçe küçük harf kuralıyla küçültülür (I -> ı, İ -> i).
#   Düzeltme işaretli â, î, û sırasıyla a, i, u özellikleriyle sayılır. Tek ünlülü sözcük iki
#   uyuma da uyar. Harf dışı karakter ya da ünlüsüz sözcük -> bilmiyorum (tahmin yok).

TR_HARF = set("abcçdefgğhıijklmnoöprsştuüvyzâîû")
# ünlü -> (kalın mı, yuvarlak mı, dar mı)
TR_UNLU = {
    "a": (True, False, False), "ı": (True, False, True), "o": (True, True, False),
    "u": (True, True, True), "e": (False, False, False), "i": (False, False, True),
    "ö": (False, True, False), "ü": (False, True, True),
    "â": (True, False, False), "î": (False, False, True), "û": (True, True, True),
}


def tr_kucuk(s):
    return s.replace("I", "ı").replace("İ", "i").lower()


def islev_cagri(girdi):
    sozcuk = tr_kucuk(girdi["sozcuk"])
    if any(c not in TR_HARF for c in sozcuk):
        return {"durum": "bilmiyorum", "neden": "harf-disi"}
    unluler = [c for c in sozcuk if c in TR_UNLU]
    if not unluler:
        return {"durum": "bilmiyorum", "neden": "unlu-yok"}
    ozellik = [TR_UNLU[c] for c in unluler]
    kalin_ince = ["kalın" if o[0] else "ince" for o in ozellik]
    buyuk = len(set(kalin_ince)) == 1
    kucuk = True
    for (_, yuv1, _), (_, yuv2, dar2) in zip(ozellik, ozellik[1:]):
        if not yuv1 and yuv2:              # düzden sonra yuvarlak
            kucuk = False
        if yuv1 and not (dar2 and yuv2) and not (not dar2 and not yuv2):
            kucuk = False                  # yuvarlaktan sonra ne dar-yuvarlak ne düz-geniş
    return {"durum": "kesin", "unluler": unluler, "kalin_ince": kalin_ince,
            "buyuk_uyum": buyuk, "kucuk_uyum": kucuk}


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
