"""skillpack-json-alan-secme: JSON değerinden jq ifadeleriyle alan seçer (purejq 0.3.1)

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




# purejq kaynağı pakette değiştirilmeden references/upstream/src altında durur ve oradan içe aktarılır.
sys.path.insert(0, str(KOK / "references" / "upstream" / "src"))
import purejq as _jas_purejq  # noqa: E402
from purejq.parser import parse as _jas_parse  # noqa: E402

# Sonucu çağrıdan çağrıya değişebilen ya da işlevin dışına dokunan jq adları (saat, ortam, girdi akışı, stderr, çıkış).
_JAS_KAPSAM_DISI = frozenset((
    "now", "localtime", "gmtime", "mktime", "strftime", "strflocaltime", "strptime", "todate", "fromdate", "date",
    "todateiso8601", "fromdateiso8601", "dateadd", "datesub", "env", "input", "inputs", "input_line_number",
    "input_filename", "debug", "stderr", "halt", "halt_error", "builtins"))


def _jas_duz(deger):
    """Ayrıştırıcının liste ve nesne türlerini düz list ve dict'e çevirir (purejq düz Python değerleri bekler)."""
    if isinstance(deger, dict):
        return {k: _jas_duz(v) for k, v in deger.items()}
    if isinstance(deger, list):
        return [_jas_duz(v) for v in deger]
    return deger


def _jas_kapsam_disi(dugum):
    """Sözdizim ağacında kapsam dışı bir ad (çağrı, tanım ya da $ENV) var mı."""
    if isinstance(dugum, tuple):
        if len(dugum) > 1 and dugum[0] in ("call", "funcdef") and dugum[1] in _JAS_KAPSAM_DISI:
            return True
        if dugum[:2] == ("var", "ENV"):
            return True
    if isinstance(dugum, (tuple, list)):
        return any(_jas_kapsam_disi(alt) for alt in dugum)
    return False


def _jas_sayi_sinirinda(deger):
    if isinstance(deger, bool):
        return True
    if isinstance(deger, int):
        return abs(deger) <= MAKS_TAM
    if isinstance(deger, dict):
        return all(_jas_sayi_sinirinda(v) for v in deger.values())
    if isinstance(deger, list):
        return all(_jas_sayi_sinirinda(v) for v in deger)
    return True


def _jas_hesapla(kaynak, veri):
    try:
        if _jas_kapsam_disi(_jas_parse(kaynak)):
            return {"durum": "hata", "neden": "kapsam-disi"}
        program = _jas_purejq.compile(kaynak)
    except (_jas_purejq.JqError, _jas_purejq.JqParseError, RecursionError):
        return {"durum": "hata", "neden": "jq-hatasi"}
    try:
        for cikti in program.run(veri):
            # jq'nun kendi yazımıyla JSON metnine çevrilir (nan -> null, sonsuz -> en büyük sayı), sonra geri okunur.
            deger = json.loads(_jas_purejq.encode(cikti))
            if not _jas_sayi_sinirinda(deger):
                return {"durum": "hata", "neden": "sayi-siniri"}
            return {"durum": "deger", "deger": deger}
        return {"durum": "bos"}
    except (_jas_purejq.JqError, _jas_purejq.Halt, RecursionError, ArithmeticError):
        return {"durum": "hata", "neden": "jq-hatasi"}


def islev_cagri(nesne):
    """Her jq ifadesini (varsa tanımlar önüne eklenerek) veri üzerinde hesaplar; ifadenin ilk çıktısını seçer."""
    tanimlar = nesne.get("tanimlar", "")
    veri = _jas_duz(nesne["veri"])
    return {"sonuclar": [_jas_hesapla(f"{tanimlar} {ifade}" if tanimlar else ifade, veri)
                         for ifade in nesne["ifadeler"]]}


def _jas_sayi(f):
    """Kayan sayıyı RFC 8785'in (ECMAScript Number::toString) yazımıyla verir; repr en kısa geri dönen rakamları verir."""
    if f != f or f in (float("inf"), float("-inf")):
        raise ValueError("sonlu olmayan sayı")
    if f == 0:
        return "0"
    m, _, us = repr(abs(f)).partition("e")
    tam, _, kesir = m.partition(".")
    rakam = (tam + kesir).lstrip("0")
    n = len(rakam) + int(us or 0) - len(kesir)   # değer = 0.<rakam> x 10^n
    rakam = rakam.rstrip("0")
    k = len(rakam)
    isaret = "-" if f < 0 else ""
    if k <= n <= 21:
        return isaret + rakam + "0" * (n - k)
    if 0 < n <= 21:
        return isaret + rakam[:n] + "." + rakam[n:]
    if -6 < n <= 0:
        return isaret + "0." + "0" * (-n) + rakam
    e = n - 1
    return isaret + rakam[0] + ("." + rakam[1:] if k > 1 else "") + "e" + ("+" if e >= 0 else "-") + str(abs(e))


_jas_sablon_jcs = jcs


def jcs(v):
    """Şablondaki JCS'nin aynısı; yalnız kayan sayılar RFC 8785 yazımıyla (şablon repr kullanır, üslü sayılarda ayrışır)."""
    if isinstance(v, float):
        return _jas_sayi(v)
    if isinstance(v, list):
        return "[" + ",".join(jcs(x) for x in v) + "]"
    if isinstance(v, dict):
        anahtarlar = sorted(v, key=lambda a: a.encode("utf-16-be"))
        return "{" + ",".join(json.dumps(a, ensure_ascii=False) + ":" + jcs(v[a]) for a in anahtarlar) + "}"
    return _jas_sablon_jcs(v)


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
