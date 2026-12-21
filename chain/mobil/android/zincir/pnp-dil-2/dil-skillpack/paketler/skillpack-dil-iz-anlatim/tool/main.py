"""skillpack-dil-iz-anlatim: Zincirin koşu izinden ve paketlerin kendi tanımlarından adım önermeleri kurar (tanık gösterme)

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
# Usta (21 Ara 2026 09:13): "12 arketipi ekleyelim? hepsi konuşmada değişir? bu sayede tarzda değişir? Ama eksik bir şey var? => 400 kelimelik bir paragraf oluşturmadı?" Usta (20 Ara 11:44-11:46): "madem ki" karar bağı (işlem sonucunda oluşacak durumu anlatır); "bu yüzden, dolayısıyla, öyleyse" sonuç bağı.
# İçerik kaynağı (koordinatörün notu, 21 Ara): "çalışma mekaniği" için doğrulanmış içerik zincirin kendi koşu izi ve
#   paketlerin kendi tanımlarıdır. İz: arayüzün bu turda sırayla çağırdığı paketler. Tanım: paketin SKILL.md'sindeki
#   "Tek işi:" satırı, yoksa ön bilgideki description (arayüz dosyadan okuyup verir; bu paket dosya okumaz).
# KOD (Claude'un, onay bekliyor): düşünceyi geliştirme yolu "tanık gösterme" (paragraf-kurallari.txt: gelistir tr
#   tanik-gosterme tirnak, K2, K3): her adım bir tümce: "<sıra>. adımda <paket> <yüklem>: «<tanım>»". Yüklem arayüzün
#   fiil-cekimi'ne çektirdiği sözcüktür (çalışmak, 3. tekil, geniş: "çalışır"). Aynı paket art arda gelirse bir kez yazılır;
#   tanımı olmayan adım tümce olmaz, sayılır. Tanım değiştirilmez, kısaltılmaz.


# 0.2.0 (21 Ara 09:37, usta "eşleştiricinin aday zincirleri listelemesi, paketlerin gerçekten çalıştırıldığı anlamına
#   gelmez"): adımlar yalnız yürütme kaydında "calistirildi" olan paketlerdir ve sıraları kayıttaki sıradır; tümce
#   kaydın sırasını yazar ("<kayıt sırası>. adımda"). Girdisi önceki adımların çıktısından geldiyse tümcenin sonuna kaydın
#   gösterdiği kaynak sıraları yazılır ("girdisi 5. adımın çıktısı"). Bağ bu pakette konmaz (skillpack-dil-soylem-bag).
#   Aynı paket birden çok kez çalıştıysa bir kez anlatılır: bütün sıraları ("4. ve 33. adımlarda") yazılır; kaynak
#   her çalışma için ayrı yazılır ("33. adımda 30. adımın çıktısı girdi oldu"), birleştirilmez; önermenin sırası ilk
#   çalıştığı sıradır.


def _sira(k):
    k = [f"{x}." for x in k]
    return k[0] if len(k) == 1 else ", ".join(k[:-1]) + " ve " + k[-1]


def islev_cagri(girdi):
    tumceler, tanimsiz, grup = [], [], {}
    for a in girdi["adimlar"]:
        g = grup.setdefault(a["paket"], {"paket": a["paket"], "siralar": [], "ciftler": [], "tanim": a.get("tanim")})
        g["siralar"].append(a["sira"])
        if a.get("kaynaklar"):
            g["ciftler"].append((a["sira"], sorted(a["kaynaklar"])))
    for g in sorted(grup.values(), key=lambda g: g["siralar"][0]):
        if not g["tanim"]:
            tanimsiz.append(g["paket"])
            continue
        k = sorted({x for _, ks in g["ciftler"] for x in ks})
        yer = _sira(g["siralar"]) + (" adımda" if len(g["siralar"]) == 1 else " adımlarda")
        ek = (" (" + ", ".join(f"{s}. adımda {_sira(ks)} " + ("adımın" if len(ks) == 1 else "adımların") + " çıktısı"
                                for s, ks in g["ciftler"]) + " girdi oldu)") if g["ciftler"] else ""
        tumceler.append({"sira": g["siralar"][0], "siralar": g["siralar"], "kaynaklar": k, "paket": g["paket"],
                         "tumce": f"{yer} {g['paket']} {girdi['yuklem']}{ek}: «{g['tanim'].strip()}»"})
    if not tumceler:
        return {"durum": "bilmiyorum", "neden": "adim-yok", "tanimsiz": tanimsiz}
    return {"durum": "kesin", "onermeler": tumceler, "tanimsiz": tanimsiz}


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
