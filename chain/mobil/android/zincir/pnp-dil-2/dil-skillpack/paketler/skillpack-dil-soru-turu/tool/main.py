"""skillpack-dil-soru-turu: Bir sorunun türünü (kim, ne, nerede, ne zaman, nasıl, neden, kaç, hangi, evet-hayır) söyler (tr, en); paket çağırmaz.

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
# Kullanıcı (19 Ara, onaylı liste 27): "Soru türü: sorunun kim, ne, nerede, ne zaman ya da nasıl diye sorduğunu söyler."
# KURAL (tr): tümcedeki ilk soru sözcüğü türü belirler (çekimli biçimleriyle):
#   kim (kimi, kime, kimin, kimde, kimden, kimle ...), ne (neyi, neye, neyin, neyle, neler, nedir),
#   nerede (nere- ile başlayan her biçim: nerede, nereye, nereden, neresi ...), ne_zaman ("ne zaman"),
#   nasil (nasıl-), neden (neden, niçin, niye), kac (kaç, kaçta, kaçıncı ...; "ne kadar"),
#   hangi (hangi- ile başlayan her biçim). Soru sözcüğü yok ama soru eki mi/mı/mu/mü (misin, mıydı,
#   midir ...) ayrı yazılmış -> evet_hayir.
# KURAL (en): ilk sözcük: who/whom/whose -> kim, what -> ne, where -> nerede, when -> ne_zaman,
#   why -> neden, which -> hangi, how many/how much -> kac, öteki how -> nasil; yardımcı fiille
#   (is, are, do, did, can, will ...) başlıyorsa evet_hayir.
# SEÇİM (benim): tür yalnız soru sözcüğünden ve soru ekinden çıkar (kapalı sözcük kümesi, kodda);
#   tümcenin öteki sözcükleri türü değiştirmediği için dil hafızasında aranmaz. Hiçbir ipucu yoksa
#   tahmin yok: bilmiyorum. ipucu alanı türü belirleyen sözcük(ler)dir (küçük harfle).

NOKTALAMA = ".,;:!?…\"“”«»()"
TR_KIM = {"kim", "kimi", "kime", "kimin", "kimde", "kimden", "kimle", "kiminle", "kimler", "kimleri",
          "kimlere", "kimlerin", "kimlerden", "kimdir", "kimsin", "kimsiniz"}
TR_NE = {"ne", "neyi", "neye", "neyin", "neyle", "neler", "neleri", "nelere", "nelerin", "nedir", "neyden"}
TR_NEDEN = {"neden", "niçin", "niye"}
TR_KAC = {"kaç", "kaçta", "kaçı", "kaçını", "kaçına", "kaçıncı", "kaçar", "kaçtır", "kaçtan"}
TR_MI = re.compile("^m[ıiuü](y[ıiuü]m|s[ıiuü]n|y[ıiuü]z|s[ıiuü]n[ıiuü]z|d[ıiuü]r|yd[ıiuü]|yd[ıiuü][mnk]"
                   "|yd[ıiuü]n[ıiuü]z|yd[ıiuü]lar|yd[ıiuü]ler|ym[ıiuü]ş|ler|lar)?$")
EN_SORU = {"who": "kim", "whom": "kim", "whose": "kim", "what": "ne", "where": "nerede", "when": "ne_zaman",
           "why": "neden", "which": "hangi"}
EN_YARDIMCI = {"am", "is", "are", "was", "were", "do", "does", "did", "have", "has", "had", "can",
               "could", "will", "would", "shall", "should", "may", "might", "must", "isn't", "aren't",
               "wasn't", "weren't", "don't", "doesn't", "didn't", "haven't", "hasn't", "hadn't", "can't",
               "couldn't", "won't", "wouldn't", "shouldn't", "mustn't"}


def sozcukler(dil, soru):
    out = []
    for h in soru.split():
        s = h.replace("’", "'").strip(NOKTALAMA)
        if s:
            out.append(s.replace("I", "ı").replace("İ", "i").lower() if dil == "tr" else s.lower())
    return out


def tr_tur(soz):
    for i, s in enumerate(soz):
        sonraki = soz[i + 1] if i + 1 < len(soz) else None
        if s == "ne" and sonraki == "zaman":
            return "ne_zaman", "ne zaman"
        if s == "ne" and sonraki == "kadar":
            return "kac", "ne kadar"
        if s in TR_KIM:
            return "kim", s
        if s in TR_NEDEN:
            return "neden", s
        if s in TR_NE:
            return "ne", s
        if s.startswith("nere"):
            return "nerede", s
        if s.startswith("nasıl"):
            return "nasil", s
        if s in TR_KAC:
            return "kac", s
        if s.startswith("hangi"):
            return "hangi", s
    for s in soz:
        if TR_MI.match(s):
            return "evet_hayir", s
    return None


def en_tur(soz):
    if not soz:
        return None
    ilk = soz[0]
    if ilk == "how":
        if len(soz) > 1 and soz[1] in ("many", "much"):
            return "kac", "how " + soz[1]
        return "nasil", "how"
    if ilk in EN_SORU:
        return EN_SORU[ilk], ilk
    if ilk in EN_YARDIMCI:
        return "evet_hayir", ilk
    return None


def islev_cagri(girdi):
    soz = sozcukler(girdi["dil"], girdi["soru"])
    r = tr_tur(soz) if girdi["dil"] == "tr" else en_tur(soz)
    if r is None:
        return {"durum": "bilmiyorum", "neden": "ipucu-yok"}
    return {"durum": "kesin", "tur": r[0], "ipucu": r[1]}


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
