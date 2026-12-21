"""skillpack-dil-ozet: Metinden en çok anahtar sözcük taşıyan tümceleri değiştirmeden seçerek özet çıkarır; paket çağırmaz.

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
# Kullanıcı (19 Ara, onaylı liste 33): "Özet: metinden en çok anahtar sözcük taşıyan tümceleri seçer, yeni tümce yazmaz."
# KURAL (çıkarımsal özet):
# 1. Tümcelere bölme: . ! ? karakterlerinden (ardışıklar tek sınır, ör. "?!") sonra boşluk ya da
#    metin sonu gelirse tümce biter. Tek "." hafızadaki kisaltmalar[dil] listesinden bir kısaltmanın
#    (ör. "Dr.", "örn.") noktasıysa bölünmez. Son sınırdan sonra kalan metin de bir tümcedir.
# 2. Sözcükler: harf dizileri (sözcük içindeki kesme sözcükte kalır; tr'de kesmeden sonraki ek,
#    en'de sondaki 's atılır), o dilin küçük harf kuralıyla küçültülür (tr: I -> ı, İ -> i),
#    durak_sozcukler[dil] atılır. Sıklık tüm metin üzerinden sayılır.
# 3. Tümce puanı = tümcedeki her (durak olmayan) sözcük geçişinin metin sıklıkları toplamı.
# 4. En yüksek puanlı tumce_sayisi tümce seçilir (eşitse erken olan); metindeki sırasıyla, metni
#    değiştirmeden verilir. Tümce sayısı istenenden azsa hepsi.
# SEÇİM (benim): tümcenin başındaki/sonundaki boşluk atılır, içi değiştirilmez. Seçilen tümcelerde
# hafızada bulunan sözcüklerin etiket ve Leibniz sayısı da verilir (ilk geçiş sırası, yinelenmeden).
# Tümce yoksa ya da içerikli sözcük yoksa bilmiyorum.
import unicodedata

SOZCUK = re.compile(r"[^\W\d_]+(?:['’][^\W\d_]+)*")
ACILIS = "\"'“”‘’«»([{"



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


def tumcelere_bol(dil, metin, kisalt):
    tumceler, bas, i, n = [], 0, 0, len(metin)
    while i < n:
        if metin[i] not in ".!?":
            i += 1
            continue
        j = i
        while j + 1 < n and metin[j + 1] in ".!?":
            j += 1
        if j + 1 == n or metin[j + 1].isspace():
            kisaltma = False
            if j == i and metin[i] == ".":
                k = i
                while k > bas and not metin[k - 1].isspace():
                    k -= 1
                kisaltma = kucuk(dil, metin[k:i + 1].lstrip(ACILIS)) in kisalt
            if not kisaltma:
                t = metin[bas:j + 1].strip()
                if t:
                    tumceler.append(t)
                bas = j + 1
        i = j + 1
    t = metin[bas:].strip()
    if t:
        tumceler.append(t)
    return tumceler


def sozcukler(dil, tumce, durak):
    cikti = []
    for m in SOZCUK.finditer(tumce):
        s = unicodedata.normalize("NFC", kucuk(dil, taban(dil, m.group())))
        if s not in durak:
            cikti.append(s)
    return cikti


def islev_cagri(girdi):
    h = hafiza(girdi["dil"])
    dil, metin, istenen = girdi["dil"], girdi["metin"], girdi["tumce_sayisi"]
    durak = set(h["durak_sozcukler"][dil])
    sozluk = h["sozcukler"][dil]
    tumceler = tumcelere_bol(dil, metin, set(h["kisaltmalar"][dil]))
    if not tumceler:
        return {"durum": "bilmiyorum", "neden": "tumce-yok"}
    parcalar = [sozcukler(dil, t, durak) for t in tumceler]
    siklik = {}
    for p in parcalar:
        for s in p:
            siklik[s] = siklik.get(s, 0) + 1
    if not siklik:
        return {"durum": "bilmiyorum", "neden": "icerikli-sozcuk-yok"}
    puan = [sum(siklik[s] for s in p) for p in parcalar]
    secilen = sorted(sorted(range(len(tumceler)), key=lambda i: (-puan[i], i))[:istenen])
    kavramlar, gorulen = [], set()
    for i in secilen:
        for s in parcalar[i]:
            if s in sozluk and s not in gorulen:
                gorulen.add(s)
                kavramlar.append({"sozcuk": s, "etiket": sozluk[s], "leibniz": leibniz(h, sozluk[s])})
    return {"durum": "kesin", "toplam_tumce": len(tumceler),
            "tumceler": [{"sira": i + 1, "tumce": tumceler[i], "puan": puan[i]} for i in secilen],
            "kavramlar": kavramlar}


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
