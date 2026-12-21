"""skillpack-dil-persona: Arketipin hitabını ve tümce türüne göre söylem işaretini verir (deterministik persona şeması)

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
# Usta (21 Ara 2026): "Eksik olan şey persona <jung>"; "Arayüze => arketiplere göre informal dil referansı verecez? gündelik informal kalıplar?"; "12 arketip"; "Ve en önemlisi? informal dil? sohbet buyruğu olması gerek?"; "İnformal kalıpları? deterministik? şemaya <personaya> çevir => gerisi sende".
# KAYNAK: 12 arketip ve temel istekleri: Margaret Mark, Carol S. Pearson, "The Hero and the Outlaw" (McGraw-Hill, 2001).
#   Söylem işaretleri: UD Turkish-BOUN (CC BY-SA 4.0), deprel=discourse sözcükleri; sayı = derlemdeki geçiş sayısı:
#   tabii 25, işte 22, yani 21, peki 14, evet 13, aman 9, hadi 7, tamam 5, haydi 5, valla 4, neyse 3.
#   Selam sözcükleri: Amazon MASSIVE 1.1 (CC BY 4.0) tr-TR general_greet ifadelerinin ilk sözcükleri (bkz. skillpack-dil-selamlama).
# SEÇİM (Claude'un, usta kuralı değil; onay bekliyor): hangi arketipe hangi hitabın ve hangi işaretin düştüğü.
#   Şema hazır tümce değildir: yalnız tümcenin başına gelen tek sözcük (isaret, selam) ve hitap (sen/siz) verir.
#   Bildirme yuvasındaki işaret tek başına tümce olabilen işaretlerden seçildi (peki, tamam, neyse).
ISTEK = {"masum": "mutlu ve güvende olmak", "kasif": "özgürce keşfetmek", "bilge": "gerçeği anlamak",
         "kahraman": "cesaretle ustalık göstermek", "asi": "kuralı yıkmak", "buyucu": "dönüştürmek",
         "siradan": "ait olmak", "sevgili": "yakınlık kurmak", "soytari": "eğlenmek", "bakici": "başkasını korumak",
         "yaratici": "kalıcı bir şey yaratmak", "yonetici": "düzen kurmak"}
SEMA = {  # arketip: (hitap, emir, soru, bildirme, selam)
    "masum": ("siz", "tamam", "evet", "peki", "merhaba"),
    "kasif": ("sen", "hadi", "evet", "peki", "selam"),
    "bilge": ("siz", "peki", "evet", "peki", "merhaba"),
    "kahraman": ("sen", "tamam", "tabii", "tamam", "selam"),
    "asi": ("sen", "hadi", "valla", "neyse", "naber"),
    "buyucu": ("siz", "işte", "evet", "peki", "merhaba"),
    "siradan": ("sen", "tamam", "valla", "tamam", "selam"),
    "sevgili": ("sen", "tabii", "tabii", "peki", "merhaba"),
    "soytari": ("sen", "haydi", "tabii", "neyse", "hey"),
    "bakici": ("siz", "tabii", "evet", "peki", "merhaba"),
    "yaratici": ("sen", "hadi", "evet", "peki", "selam"),
    "yonetici": ("siz", "tamam", "evet", "tamam", "merhaba"),
}
YUVA = ["emir", "soru", "bildirme", "selam"]


def islev_cagri(girdi):
    if girdi["dil"] != "tr":
        return {"durum": "bilmiyorum", "neden": "dil-kapsam-disi"}
    s = SEMA[girdi["arketip"]]
    return {"durum": "kesin", "arketip": girdi["arketip"], "istek": ISTEK[girdi["arketip"]], "hitap": s[0],
            "isaret": s[1 + YUVA.index(girdi["yuva"])]}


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
