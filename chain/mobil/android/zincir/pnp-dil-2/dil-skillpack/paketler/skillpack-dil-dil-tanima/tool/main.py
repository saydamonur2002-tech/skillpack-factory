"""skillpack-dil-dil-tanima: Metnin dilini yazı sistemi, ayırt edici harfler ve Leibniz hafızasındaki sözcük eşleşmeleriyle 50 dil arasından bulur; paket çağırmaz.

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
# Kullanıcı (19 Ara, onaylı liste 16): "Dil tanıma: metnin hangi dilde olduğunu harflerinden ve sözcüklerinden bulur."
# KURAL iki katlı:
# (a) Yazı: metnin harf/işaret karakterleri (Unicode kategorisi L ya da M) Unicode bloklarına
#     göre yazı sistemine atanır; her yazı aday dilleri daraltır (Latin: 30 dil; Kiril: ru uk bg sr kk;
#     Yunan: el; Arap: ar fa ur; İbrani: he; Devanagari: hi mr; Bengal: bn; Tamil: ta; Telugu: te;
#     Tay: th; Hangul: ko; Gürcü: ka; Kana varsa Kana ve Han: ja; Kana yoksa Han: zh).
#     Birden çok yazı varsa adaylar birleşimdir.
# (b) Kanıt: her aday dil için sozcuk = metindeki hafıza sözcüğü eşleşmesi sayısı; harf = metindeki
#     o dilin ayırt edici harflerinin sayısı (AYIRT tablosu).
# PUAN VE SIRALAMA: adaylar önce sozcuk (büyükten küçüğe), eşitse harf (büyükten küçüğe), eşitse
# hafızanın _diller sırasıyla dizilir. Aday tek dilse: kesin (yontem "yazi"). Değilse: ilk dilin
# (sozcuk, harf) ikilisi ikinciden büyükse kesin (yontem "puan"); eşitse bilmiyorum (esitlik,
# adaylar = eşit olanlar); ilk dilde ikisi de 0 ise bilmiyorum (kanit-yok, adaylar = tüm adaylar).
# SEÇİM (benim): metin NFC'ye çevrilir. Sözcük eşleşmesi için metin her dilin kendi küçük harf
# kuralıyla küçültülür (tr/az: I -> ı, İ -> i). zh, ja, th boşluksuz yazıldığından bu dillerde
# soldan sağa en uzun hafıza sözcüğü aranır; öteki dillerde metin harf/işaret dizilerine bölünür
# ve en uzun eşleşme (çok sözcüklü girdiler dahil) aranır. Ayırt edici harfler büyük/küçük ayrımsız.
import unicodedata

YAZILAR = (
    ("latin", ((0x41, 0x5A), (0x61, 0x7A), (0xC0, 0x24F), (0x2BB, 0x2BB), (0x1E00, 0x1EFF))),
    ("kiril", ((0x400, 0x52F),)),
    ("yunan", ((0x370, 0x3FF), (0x1F00, 0x1FFF))),
    ("arap", ((0x600, 0x6FF), (0x750, 0x77F), (0xFB50, 0xFDFF), (0xFE70, 0xFEFF))),
    ("ibrani", ((0x590, 0x5FF),)),
    ("devanagari", ((0x900, 0x97F),)),
    ("bengal", ((0x980, 0x9FF),)),
    ("tamil", ((0xB80, 0xBFF),)),
    ("telugu", ((0xC00, 0xC7F),)),
    ("tay", ((0xE00, 0xE7F),)),
    ("hangul", ((0x1100, 0x11FF), (0x3130, 0x318F), (0xAC00, 0xD7AF))),
    ("kana", ((0x3040, 0x30FF), (0x31F0, 0x31FF))),
    ("han", ((0x3400, 0x4DBF), (0x4E00, 0x9FFF), (0xF900, 0xFAFF))),
    ("gurcu", ((0x10A0, 0x10FF), (0x1C90, 0x1CBF))),
)
YAZI_ADAY = {
    "latin": ("en", "de", "fr", "es", "it", "pt", "nl", "sv", "nb", "da", "fi", "is", "pl", "cs",
              "sk", "sl", "hr", "ro", "hu", "et", "lv", "lt", "tr", "az", "uz", "vi", "id", "ms",
              "tl", "sw"),
    "kiril": ("ru", "uk", "bg", "sr", "kk"),
    "yunan": ("el",), "arap": ("ar", "fa", "ur"), "ibrani": ("he",), "devanagari": ("hi", "mr"),
    "bengal": ("bn",), "tamil": ("ta",), "telugu": ("te",), "tay": ("th",), "hangul": ("ko",),
    "gurcu": ("ka",),
}
# Ayırt edici harfler (küçük biçim; büyük biçim küçültülerek denetlenir, İ ayrıca yazılı).
AYIRT = {d: frozenset(h) for d, h in {
    "tr": "ğşıİ", "az": "əğşıİ", "de": "ß", "fr": "œÿùë", "es": "ñ", "pt": "ãõ", "it": "ìò",
    "sv": "åä", "nb": "åæø", "da": "åæø", "fi": "ä", "is": "ðþæ", "pl": "ąęłńśźżć",
    "cs": "ěřů", "sk": "ľĺŕôä", "sl": "čšž", "hr": "đćčšž", "ro": "ășț", "hu": "őű",
    "et": "õä", "lv": "āēģīķļņū", "lt": "ėįųūąę", "uz": "ʻ", "vi": "ơưđă",
    "ru": "ыэёъ", "uk": "іїєґ", "bg": "ъ", "sr": "ђјљњћџ", "kk": "әғқңөұүһі",
    "ar": "ةىكي", "fa": "پچژگکی", "ur": "ٹڈڑںےھپچژگکی", "mr": "ळ",
}.items()}
VI_ARALIK = (0x1EA0, 0x1EF9)   # Vietnamca ton imli harfler de vi kanıtıdır
BITISIK = ("zh", "ja", "th")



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


def harf_mi(c):
    return unicodedata.category(c)[0] in "LM"


def yazi_bul(c):
    k = ord(c)
    for ad, araliklar in YAZILAR:
        for a, b in araliklar:
            if a <= k <= b:
                return ad
    return None


def parcala(s):
    parca, simdi = [], []
    for c in s:
        if harf_mi(c):
            simdi.append(c)
        elif simdi:
            parca.append("".join(simdi))
            simdi = []
    if simdi:
        parca.append("".join(simdi))
    return parca


def eslesmeler(h, dil, metin):
    sozluk = h["sozcukler"].get(dil, {})
    if not sozluk:
        return []
    low = kucuk(dil, metin)
    bulunan = []
    if dil in BITISIK:
        anahtarlar = sorted(sozluk, key=lambda s: (-len(s), s))
        i = 0
        while i < len(low):
            for s in anahtarlar:
                if low.startswith(s, i):
                    bulunan.append(s)
                    i += len(s)
                    break
            else:
                i += 1
        return bulunan
    t = parcala(low)
    enuzun = max(len(s.split(" ")) for s in sozluk)
    i = 0
    while i < len(t):
        for n in range(min(enuzun, len(t) - i), 0, -1):
            aday = " ".join(t[i:i + n])
            if aday in sozluk:
                bulunan.append(aday)
                i += n
                break
        else:
            i += 1
    return bulunan


def harf_kaniti(dil, metin):
    kume = AYIRT.get(dil, frozenset())
    n = 0
    for c in metin:
        if c in kume or c.lower() in kume:
            n += 1
        elif dil == "vi" and VI_ARALIK[0] <= ord(c) <= VI_ARALIK[1]:
            n += 1
    return n


def islev_cagri(girdi):
    diller = _kume_listesi()
    metin = unicodedata.normalize("NFC", girdi["metin"])
    harfler = [c for c in metin if harf_mi(c)]
    if not harfler:
        return {"durum": "bilmiyorum", "neden": "harf-yok", "adaylar": [], "yazi": [], "puanlar": []}
    gorulen = {yazi_bul(c) for c in harfler} - {None}
    yazi = [ad for ad, _ in YAZILAR if ad in gorulen]
    if not yazi:
        return {"durum": "bilmiyorum", "neden": "yazi-bilinmiyor", "adaylar": [], "yazi": [], "puanlar": []}
    aday = set()
    for y in yazi:
        if y == "han":
            aday.add("ja" if "kana" in gorulen else "zh")
        elif y == "kana":
            aday.add("ja")
        else:
            aday.update(YAZI_ADAY[y])
    adaylar = [d for d in diller if d in aday]
    puan = {}
    for d in adaylar:
        s = eslesmeler(hafiza(d), d, metin)
        puan[d] = (len(s), harf_kaniti(d, metin), s)
    sirali = sorted(adaylar, key=lambda d: (-puan[d][0], -puan[d][1], diller.index(d)))
    puanlar = [{"dil": d, "sozcuk": puan[d][0], "harf": puan[d][1]}
               for d in sirali if puan[d][0] or puan[d][1]]

    def kesin(d, yontem):
        h = hafiza(d)
        sozluk = h["sozcukler"].get(d, {})
        return {"durum": "kesin", "dil": d, "yontem": yontem, "yazi": yazi,
                "kanit": {"sozcuk": puan[d][0], "harf": puan[d][1]}, "puanlar": puanlar,
                "eslesen_sozcukler": [{"sozcuk": s, "etiket": sozluk[s], "leibniz": leibniz(h, sozluk[s])}
                                      for s in puan[d][2]]}

    if len(adaylar) == 1:
        return kesin(adaylar[0], "yazi")
    ilk = sirali[0]
    if puan[ilk][:2] == (0, 0):
        return {"durum": "bilmiyorum", "neden": "kanit-yok", "adaylar": adaylar, "yazi": yazi, "puanlar": puanlar}
    esit = [d for d in sirali if puan[d][:2] == puan[ilk][:2]]
    if len(esit) > 1:
        return {"durum": "bilmiyorum", "neden": "esitlik", "adaylar": esit, "yazi": yazi, "puanlar": puanlar}
    return kesin(ilk, "puan")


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
