"""skillpack-dil-tarih-saat-okuma: Türkçe ya da İngilizce metindeki tarihi YYYY-MM-DD, saati HH:MM biçiminde verir; paket çağırmaz.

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
# Kullanıcı (19 Ara, onaylı liste 30): "Tarih ve saat okuma: metindeki tarihi ve saati tek bir biçimde verir."
# KURAL: tanınan tarih kalıpları
#   tr: "19 Aralık 2026", "19.12.2026", "19/12/2026" (gün.ay.yıl), "2026-12-19";
#   en: "December 19, 2026", "19 December 2026", "12/19/2026" (ay/gün/yıl), "2026-12-19".
#   Saat: "14:30" (iki dil), "2:30 pm" / "2:30 PM" (en), "14.30" (yalnız tr, saat bağlamında).
#   Çıktı tarih "YYYY-MM-DD", saat "HH:MM". Takvim: Gregoryen (artık yıl: 4'e bölünür, 100'e
#   bölünmez ya da 400'e bölünür).
# SEÇİM (benim):
#   - Metin o dilin küçük harf kuralıyla küçültülür (ay adları büyük-küçük harf duyarsız).
#   - Sayılar rakam dizisinin parçası olmamalı: kalıbın önünde ve ardında rakam (ya da kalıbın
#     kendi ayracı + rakam) varsa kalıp sayılmaz.
#   - "14.30" yalnız şu iki durumda saattir: hemen önünde (boşlukla) "saat" sözcüğü varsa, ya da
#     tanınan bir tarihin hemen ardından (arada yalnız boşluk ya da tek virgül) geliyorsa.
#     Başka yerde "14.30" ondalık sayı olabilir: saat sayılmaz.
#   - Önce tarihler bulunur, sonra tarihlerin dışında kalan metinde saatler; en'de önce am/pm'li
#     saatler. 12 saatli biçimde saat 1-12 olmalı (12 am = 00, 12 pm = 12).
#   - Bulunan tarihlerden biri geçersizse (31 Şubat, 13. ay) bilmiyorum (gecersiz-tarih); saat
#     kalıplarından biri geçersizse (25:00, 13:30 pm) bilmiyorum (gecersiz-saat).
#   - Birden çok tarih ya da saat varsa metindeki ilki verilir, sayıları bildirilir.
#   - Ne tarih ne saat bulunursa bilmiyorum (kalip-yok).

TR_AYLAR = ["ocak", "şubat", "mart", "nisan", "mayıs", "haziran", "temmuz", "ağustos",
            "eylül", "ekim", "kasım", "aralık"]
EN_AYLAR = ["january", "february", "march", "april", "may", "june", "july", "august",
            "september", "october", "november", "december"]

ISO = re.compile(r"(?<![\d-])(\d{4})-(\d{2})-(\d{2})(?!\d|-\d)")
TR_AD = re.compile(r"(?<!\d)(\d{1,2})\s+(" + "|".join(TR_AYLAR) + r")\s+(\d{4})(?!\d)")
TR_NOKTA = re.compile(r"(?<![\d.])(\d{1,2})\.(\d{1,2})\.(\d{4})(?!\d|\.\d)")
EGIK = re.compile(r"(?<![\d/])(\d{1,2})/(\d{1,2})/(\d{4})(?!\d|/\d)")
EN_AY_GUN = re.compile(r"(?<![a-z])(" + "|".join(EN_AYLAR) + r")\s+(\d{1,2})(?:,\s*|\s+)(\d{4})(?!\d)")
EN_GUN_AY = re.compile(r"(?<!\d)(\d{1,2})\s+(" + "|".join(EN_AYLAR) + r")\s+(\d{4})(?!\d)")
SAAT_IKI = re.compile(r"(?<![\d:.,/])(\d{1,2}):(\d{2})(?!\d|[:.,/]\d)")
SAAT_AMPM = re.compile(r"(?<![\d:.,/])(\d{1,2}):(\d{2})\s?(am|pm)(?![a-z])")
SAAT_NOKTA = re.compile(r"(?<![\d:.,/])(\d{1,2})\.(\d{2})(?!\d|[:.,/]\d)")


def kucult(s, dil):
    if dil == "tr":
        s = s.replace("I", "ı").replace("İ", "i")
    return s.lower()


def ay_gunu(yil, ay):
    if ay == 2:
        artik = yil % 4 == 0 and (yil % 100 != 0 or yil % 400 == 0)
        return 29 if artik else 28
    return 30 if ay in (4, 6, 9, 11) else 31


def tarihler(m, dil):
    """(başlangıç, bitiş, yıl, ay, gün) listesi."""
    bulunan = []
    for r in ISO.finditer(m):
        bulunan.append((r.start(), r.end(), int(r[1]), int(r[2]), int(r[3])))
    if dil == "tr":
        for r in TR_AD.finditer(m):
            bulunan.append((r.start(), r.end(), int(r[3]), TR_AYLAR.index(r[2]) + 1, int(r[1])))
        for r in TR_NOKTA.finditer(m):
            bulunan.append((r.start(), r.end(), int(r[3]), int(r[2]), int(r[1])))
        for r in EGIK.finditer(m):
            bulunan.append((r.start(), r.end(), int(r[3]), int(r[2]), int(r[1])))
    else:
        for r in EN_AY_GUN.finditer(m):
            bulunan.append((r.start(), r.end(), int(r[3]), EN_AYLAR.index(r[1]) + 1, int(r[2])))
        for r in EN_GUN_AY.finditer(m):
            bulunan.append((r.start(), r.end(), int(r[3]), EN_AYLAR.index(r[2]) + 1, int(r[1])))
        for r in EGIK.finditer(m):
            bulunan.append((r.start(), r.end(), int(r[3]), int(r[1]), int(r[2])))
    bulunan.sort()
    secilen, son = [], -1
    for t in bulunan:                       # örtüşenlerden önce başlayan kalır
        if t[0] >= son:
            secilen.append(t)
            son = t[1]
    return secilen


def ort(m, bas, bit):
    return m[:bas] + " " * (bit - bas) + m[bit:]


def islev_cagri(girdi):
    dil = girdi["dil"]
    m = kucult(girdi["metin"], dil)
    tlist = tarihler(m, dil)
    for _, _, y, a, g in tlist:
        if not (1 <= y and 1 <= a <= 12 and 1 <= g <= ay_gunu(y, a)):
            return {"durum": "bilmiyorum", "neden": "gecersiz-tarih"}
    tarih_bitisleri = {t[1] for t in tlist}
    ortulu = m
    for bas, bit, *_ in tlist:
        ortulu = ort(ortulu, bas, bit)
    saatler = []                            # (başlangıç, saat, dakika) ya da None (geçersiz)
    if dil == "en":
        for r in SAAT_AMPM.finditer(ortulu):
            s, d = int(r[1]), int(r[2])
            if not (1 <= s <= 12 and d <= 59):
                return {"durum": "bilmiyorum", "neden": "gecersiz-saat"}
            s = s % 12 + (12 if r[3] == "pm" else 0)
            saatler.append((r.start(), s, d))
            ortulu = ort(ortulu, r.start(), r.end())
    for r in SAAT_IKI.finditer(ortulu):
        saatler.append((r.start(), int(r[1]), int(r[2])))
    if dil == "tr":
        for r in SAAT_NOKTA.finditer(ortulu):
            once = m[:r.start()]
            yalin = once.rstrip()
            sozcuk_saat = (yalin.endswith("saat") and len(yalin) < len(once)
                           and (len(yalin) == 4 or not yalin[-5].isalpha()))
            arada = once.rstrip()
            if arada.endswith(","):
                arada = arada[:-1].rstrip()
            tarih_ardi = len(arada) in tarih_bitisleri
            if sozcuk_saat or tarih_ardi:
                saatler.append((r.start(), int(r[1]), int(r[2])))
    for _, s, d in saatler:
        if not (s <= 23 and d <= 59):
            return {"durum": "bilmiyorum", "neden": "gecersiz-saat"}
    saatler.sort()
    if not tlist and not saatler:
        return {"durum": "bilmiyorum", "neden": "kalip-yok"}
    sonuc = {"durum": "kesin", "tarih_sayisi": len(tlist), "saat_sayisi": len(saatler)}
    if tlist:
        _, _, y, a, g = tlist[0]
        sonuc["tarih"] = "%04d-%02d-%02d" % (y, a, g)
    if saatler:
        sonuc["saat"] = "%02d:%02d" % (saatler[0][1], saatler[0][2])
    return sonuc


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
