"""zincir-dogrulayici: Eşleştiricinin aday zincirlerini örnekle doğrulama kararını verir; paket çağırmaz.

Skillpack 3.0.0 function paketi. Tek giriş noktası: python -B tool/main.py
stdin: tek JSON nesnesi (en çok 65.536 bayt). stdout: JCS yanıtı ve tek LF.
"""
import itertools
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
import hashlib

TABLO = None
DOGRU_PUAN, YANLIS_PUAN = 11, 10      # birim 0,00001: doğru 0,00011, yanlış 0,0001
KOORD = re.compile(r"[01]{8}")


def _tablo():
    global TABLO
    if TABLO is None:
        TABLO = json.loads((KOK / "assets" / "kumeler.json").read_text("utf-8"))
    return TABLO


def _ozet(v):
    return hashlib.sha256(jcs(v).encode("utf-8")).hexdigest()


def _surumsuz(dugum):
    """Zincir kimliği: plan, sürüm alanı çıkarılarak (kanıt özetle, sürüm sayılmaz)."""
    if "baslangic" in dugum:
        return {"baslangic": dugum["baslangic"]}
    a = dugum["adim"]
    k = {x: y for x, y in a.items() if x not in ("surum", "girdiler")}
    k["girdiler"] = {x: _surumsuz(y) for x, y in a["girdiler"].items()}
    return {"adim": k}


def _bit(n, genislik):
    return "".join("1" if n >> i & 1 else "0" for i in range(genislik))


def _koordinat(kume, paket, alan, son, baska_kume):
    """TASLAK 8 özellik (karar Onur'un). Karakter j = bit j.
    0-3: paketin kümedeki sırası (alfabetik, en çok 16)
    4-5: çıktı alanının paketteki sırası (alfabetik, 4 ile kalan; 4'ten çok alanlı pakette çakışır)
    6:   zincirin son adımı mı
    7:   girdisinde başka kümeden gelen bir adım var mı"""
    t = _tablo()
    return (_bit(t["kumeler"][kume].index(paket), 4) + _bit(t["alanlar"][paket].index(alan) % 4, 2)
            + ("1" if son else "0") + ("1" if baska_kume else "0"))


def _dugum_denetle(d, alanlar, derinlik, son):
    """Plan düğümünü denetler; adımları yürütme sırasıyla (önce girdiler) döndürür:
    her adım için (paket, [(kume, koordinat), ...])."""
    if not isinstance(d, dict):
        raise GirdiHatasi("düğüm")
    if set(d) == {"baslangic"}:
        if not isinstance(d["baslangic"], str) or d["baslangic"] not in alanlar:
            raise GirdiHatasi("başlangıç alanı örnekte yok")
        return []
    if set(d) != {"adim"} or not isinstance(d["adim"], dict):
        raise GirdiHatasi("düğüm")
    a = d["adim"]
    # 6.2.0: sürüm ve özet isteğe bağlı; doğrulayıcı onları kullanmaz (sürüm sayılmaz, özeti yürütücü denetler).
    # Yürütücü sıra çağrısında planları onlarsız gönderebilir; 100 aday böylece 64 KB'ye sığar (benim seçimim).
    izinli = {"paket", "surum", "cikti_alani", "girdiler", "archive_sha256", "manifest_sha256"}
    if not set(a) <= izinli or not {"paket", "cikti_alani", "girdiler"} <= set(a):
        raise GirdiHatasi("adım alanları")
    if "archive_sha256" in a and "manifest_sha256" in a:
        raise GirdiHatasi("özet")
    for x in ("paket", "surum", "cikti_alani"):
        if x in a and (not isinstance(a[x], str) or not a[x]):
            raise GirdiHatasi("adım alanları")
    ozet = a.get("archive_sha256", a.get("manifest_sha256"))
    if ozet is not None and (not isinstance(ozet, str) or not re.fullmatch(r"[a-f0-9]{64}", ozet)):
        raise GirdiHatasi("özet")
    t = _tablo()
    if a["paket"] not in t["paketler"] or a["cikti_alani"] not in t["alanlar"][a["paket"]]:
        raise GirdiHatasi("paket veya çıktı alanı bilinmiyor")
    if not isinstance(a["girdiler"], dict) or not a["girdiler"]:
        raise GirdiHatasi("adım girdileri")
    adimlar, girdi_paketleri = [], []
    for alan in sorted(a["girdiler"]):
        alt = a["girdiler"][alan]
        adimlar += _dugum_denetle(alt, alanlar, derinlik + 1, False)
        if isinstance(alt, dict) and "adim" in alt:
            girdi_paketleri.append(alt["adim"]["paket"])
    yerler = []
    for kume in t["paketler"][a["paket"]]:
        baska = any(p not in t["kumeler"][kume] for p in girdi_paketleri)
        yerler.append((kume, _koordinat(kume, a["paket"], a["cikti_alani"], son, baska)))
    return adimlar + [(a["paket"], yerler)]


def _hafiza_denetle(h):
    """hafiza: küme -> {agirlik: {koordinat: [dogru_puan, yanlis_puan]}, ilke: [yanlış koordinatlar]}."""
    if not isinstance(h, dict):
        raise GirdiHatasi("hafıza")
    for kume, k in h.items():
        if kume not in _tablo()["kumeler"] or not isinstance(k, dict) or set(k) != {"agirlik", "ilke"}:
            raise GirdiHatasi("hafıza")
        if not isinstance(k["agirlik"], dict) or not isinstance(k["ilke"], list):
            raise GirdiHatasi("hafıza")
        for koord, puan in k["agirlik"].items():
            if not KOORD.fullmatch(koord) or not isinstance(puan, list) or len(puan) != 2:
                raise GirdiHatasi("hafıza")
            if not all(type(x) is int and x >= 0 for x in puan):
                raise GirdiHatasi("hafıza")
        if not all(isinstance(x, str) and KOORD.fullmatch(x) for x in k["ilke"]) or len(set(k["ilke"])) != len(k["ilke"]):
            raise GirdiHatasi("hafıza")


# ---------------------------------------------------------------- vektör: örneğin içindeki matematiksel yönerge
# Doğrulayıcıda sabit kural türü yoktur. Sonucun taşıması gereken özelliği örnek kendi vektöründe, aşağıdaki
# matematiksel işlemlerle yazar; doğrulayıcı yalnız bu işlemleri yürütür. (Onur: "Hakemi kaldır. kuralı sürece ekle.
# Yani vektörlere"; "Vektörün asıl vasfının matematiksel bir yönerge olduğunu bil.")
# İşlem adları ve yazım biçimi benim seçimim (TASLAK).
MAKS_PERMUTASYON = 16          # permutasyonlar en çok 16 öğe: Onur "16 aday olsun" (16 Ara 08:59)
MAKS_ADIM = None            # sürüm-b: işlem sınırı yok. Onur (16 Ara 14:53): "Zincir/işlem sınırı yok." (6.2.0'da 100.000.000)
_SIMGE = re.compile(r"\s*(<=>|==>|=>|<==|~|&|\||\(|\)|[A-Za-z_][A-Za-z0-9_]*)")


class Cozulemez(Exception):
    pass


_ONCELIK = {"<=>": 1, "==>": 2, "=>": 2, "<==": 2, "|": 3, "&": 4}


def _formul(metin):
    """Önerme formülü (aima yazımı): ~ & | ==> (=>) <== <=> ve parantez. İkili işlemler sağa bağlanır.
    Okuma iç içe çağrı kullanmaz (5.6.0, Onur: "Düzelt"): 1.210 parçalı bir CNF'de Python'un çağrı sınırına
    takılıyordu. Yığınla okunur; geçerli her formül için sonuç eski okuyucununkiyle aynıdır."""
    if not isinstance(metin, str):
        raise Cozulemez()
    simgeler, i = [], 0
    while i < len(metin):
        if metin[i:].strip() == "":
            break
        m = _SIMGE.match(metin, i)
        if not m:
            raise Cozulemez()
        simgeler.append(m.group(1))
        i = m.end()
    if not simgeler:
        raise Cozulemez()
    cikti, yigin = [], []

    def indir(op):
        if op == "~":
            cikti.append(("~", cikti.pop()))
            return
        sag, sol = cikti.pop(), cikti.pop()
        if op == "<==":
            cikti.append(("==>", sag, sol))
        else:
            cikti.append(("==>" if op == "=>" else op, sol, sag))

    terim_bekleniyor = True
    for t in simgeler:
        if terim_bekleniyor:
            if t in ("~", "("):
                yigin.append(t)
            elif re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", t):
                cikti.append(("sabit", t == "True") if t in ("True", "False") else ("v", t))
                terim_bekleniyor = False
            else:
                raise Cozulemez()
        elif t in _ONCELIK:
            while yigin and yigin[-1] != "(" and (yigin[-1] == "~" or _ONCELIK[yigin[-1]] > _ONCELIK[t]):
                indir(yigin.pop())
            yigin.append(t)
            terim_bekleniyor = True
        elif t == ")":
            while yigin and yigin[-1] != "(":
                indir(yigin.pop())
            if not yigin:
                raise Cozulemez()
            yigin.pop()
        else:
            raise Cozulemez()
    if terim_bekleniyor:
        raise Cozulemez()
    while yigin:
        op = yigin.pop()
        if op == "(":
            raise Cozulemez()
        indir(op)
    return cikti[0]


def _degiskenler(e, kume=None):
    kume = set() if kume is None else kume
    yigin = [e]
    while yigin:
        x = yigin.pop()
        if x[0] == "v":
            kume.add(x[1])
        elif x[0] != "sabit":
            yigin.extend(x[1:])
    return kume


def _deger(e, ata):
    """Formülün değeri; iç içe çağrı kullanmaz (5.6.0). İşlemler eskisiyle aynı ifadelerle hesaplanır."""
    yigin, degerler = [(e, False)], []
    while yigin:
        x, cocuklar_hazir = yigin.pop()
        t = x[0]
        if t == "v":
            degerler.append(ata[x[1]])
        elif t == "sabit":
            degerler.append(x[1])
        elif not cocuklar_hazir:
            yigin.append((x, True))
            yigin.extend((c, False) for c in reversed(x[1:]))
        elif t == "~":
            degerler.append(not degerler.pop())
        else:
            b = degerler.pop()
            a = degerler.pop()
            degerler.append({"&": a and b, "|": a or b, "==>": (not a) or b, "<=>": a == b}[t])
    return degerler[0]


def _cnf_mi(e):
    # Onur (16 Ara 13:18): "Saysın" — sabit True da CNF sayılır (sıfır yan tümceli bağlaç). Yalnız bütün formül True ise.
    if e == ("sabit", True):
        return True

    def literal(x):
        return x[0] == "v" or (x[0] == "~" and x[1][0] == "v")

    def tumce(x):
        yigin = [x]
        while yigin:
            y = yigin.pop()
            if literal(y):
                continue
            if y[0] != "|":
                return False
            yigin.extend((y[1], y[2]))
        return True
    yigin = [e]
    while yigin:
        x = yigin.pop()
        if tumce(x):
            continue
        if x[0] != "&":
            return False
        yigin.extend((x[1], x[2]))
    return True


class _Formul:
    """Vektör içinde ayrıştırılmış formül; dışarıya değer olarak çıkmaz."""
    __slots__ = ("e",)

    def __init__(self, e):
        self.e = e


def _tur(x):
    if x is None:
        return "bos"
    if isinstance(x, bool):
        return "bool"
    if isinstance(x, int):
        return "tamsayi"
    if isinstance(x, float):
        return "sayi"
    if isinstance(x, str):
        return "metin"
    if isinstance(x, list):
        return "liste"
    if isinstance(x, dict):
        return "nesne"
    return "formul"


def _ayni(a, b):
    if isinstance(a, _Formul) or isinstance(b, _Formul):
        raise Cozulemez()
    return jcs(a) == jcs(b)


# işlem adı -> (bağlayan mı, en az, en çok bağımsız değişken); bağlayanların 2. öğesi ad
_ISLEMLER = {
    "deger": (False, 0, 0), "girdi": (False, 1, 1), "ad": (False, 1, 1), "liste": (False, 0, None),
    "esit": (False, 2, 2), "ve": (False, 1, None), "veya": (False, 1, None), "degil": (False, 1, 1),
    "eger": (False, 3, 3), "tur": (False, 1, 1), "uzunluk": (False, 1, 1), "us2": (False, 1, 1),
    "icinde": (False, 2, 2), "anahtarlar": (False, 1, 1), "degerler": (False, 1, 1), "al": (False, 2, 2),
    "nesne_kur": (False, 2, 2), "birlestir_nesne": (False, 2, 2), "birlesim": (False, 2, 2), "cikar": (False, 2, 2),
    "benzersiz": (False, 1, 1), "kume_esit": (False, 2, 2), "alt_diziler": (False, 1, 1),
    "formul": (False, 1, 1), "degiskenler": (False, 1, 1), "atamalar": (False, 1, 1), "hesapla": (False, 2, 2),
    "cnf_mi": (False, 1, 1), "dene": (False, 2, 2), "adaylar": (False, 0, 0), "fark": (False, 2, 2),
    "permutasyonlar": (False, 1, 1),
    "olsun": (True, 3, 3), "hepsi": (True, 3, 3), "herhangi": (True, 3, 3), "esle": (True, 3, 3),
}


def vektor_denetle(v, girdi, adlar=frozenset(), derinlik=0, okur="deger"):
    """Vektör biçimi: liste ise [işlem, ...], değilse sabit değer. Kullanılan her ad önce bağlanmış,
    okunan her girdi alanı örnekte olmalı. okur: yönergede "deger" (sonuç), seçimde "adaylar" okunur."""
    if not isinstance(v, list):
        if isinstance(v, dict):
            raise GirdiHatasi("vektör")
        return
    if not v or not isinstance(v[0], str) or v[0] not in _ISLEMLER:
        raise GirdiHatasi("vektör")
    baglar, enaz, encok = _ISLEMLER[v[0]]
    n = len(v) - 1
    if n < enaz or (encok is not None and n > encok):
        raise GirdiHatasi("vektör")
    if v[0] in ("deger", "adaylar") and v[0] != okur:
        raise GirdiHatasi("vektör")
    if v[0] in ("girdi", "ad") and not isinstance(v[1], str):
        raise GirdiHatasi("vektör")
    if v[0] == "ad":
        if v[1] not in adlar:
            raise GirdiHatasi("vektör")
        return
    if v[0] == "girdi":
        if v[1] not in girdi:
            raise GirdiHatasi("vektör alanı örnekte yok")
        return
    if baglar:                     # [işlem, ad, ilk, gövde] ya da olsun: [olsun, ad, değer, gövde]
        if not isinstance(v[1], str):
            raise GirdiHatasi("vektör")
        vektor_denetle(v[2], girdi, adlar, derinlik + 1, okur)
        vektor_denetle(v[3], girdi, adlar | {v[1]}, derinlik + 1, okur)
        return
    for x in v[1:]:
        vektor_denetle(x, girdi, adlar, derinlik + 1, okur)


class _Yurut:
    def __init__(self, girdi, deger, adaylar=None):
        self.girdi, self.deger, self.adaylar, self.adim = girdi, deger, adaylar, 0

    def say(self, n=1):
        self.adim += n
        if MAKS_ADIM is not None and self.adim > MAKS_ADIM:
            raise Cozulemez()

    def liste(self, x):
        if not isinstance(x, list):
            raise Cozulemez()
        return x

    def degerlendir(self, v, ortam):
        self.say()
        if not isinstance(v, list):
            return v
        op, a = v[0], v[1:]
        if op == "deger":
            return self.deger
        if op == "adaylar":
            if self.adaylar is None:
                raise Cozulemez()
            return self.adaylar
        if op == "girdi":
            if a[0] not in self.girdi:
                raise Cozulemez()
            return self.girdi[a[0]]
        if op == "ad":
            return ortam[a[0]]
        if op == "dene":
            try:
                return self.degerlendir(a[0], ortam)
            except Cozulemez:
                if MAKS_ADIM is not None and self.adim > MAKS_ADIM:
                    raise
                return self.degerlendir(a[1], ortam)
        if op == "ve":
            for x in a:
                if self.degerlendir(x, ortam) is not True:
                    return False
            return True
        if op == "veya":
            for x in a:
                if self.degerlendir(x, ortam) is True:
                    return True
            return False
        if op == "eger":
            return self.degerlendir(a[1] if self.degerlendir(a[0], ortam) is True else a[2], ortam)
        if op == "olsun":
            return self.degerlendir(a[2], dict(ortam, **{a[0]: self.degerlendir(a[1], ortam)}))
        if op in ("hepsi", "herhangi", "esle"):
            ad, liste = a[0], self.liste(self.degerlendir(a[1], ortam))
            yerel = dict(ortam)
            cikti = []
            for x in liste:
                yerel[ad] = x
                r = self.degerlendir(a[2], yerel)
                if op == "hepsi" and r is not True:
                    return False
                if op == "herhangi" and r is True:
                    return True
                if op == "esle":
                    cikti.append(r)
            return op == "hepsi" if op != "esle" else cikti
        d = [self.degerlendir(x, ortam) for x in a]
        if op == "liste":
            return d
        if op == "esit":
            return _ayni(d[0], d[1])
        if op == "fark":
            if _tur(d[0]) != "tamsayi" or _tur(d[1]) != "tamsayi":
                raise Cozulemez()
            return d[0] - d[1]
        if op == "degil":
            return d[0] is not True
        if op == "tur":
            return _tur(d[0])
        if op == "uzunluk":
            if not isinstance(d[0], (list, dict, str)):
                raise Cozulemez()
            return len(d[0])
        if op == "us2":
            if _tur(d[0]) != "tamsayi" or not 0 <= d[0] <= 62:
                raise Cozulemez()
            return 2 ** d[0]
        if op == "icinde":
            return any(_ayni(d[0], x) for x in self.liste(d[1]))
        if op in ("anahtarlar", "degerler"):
            if not isinstance(d[0], dict):
                raise Cozulemez()
            k = sorted(d[0])
            return k if op == "anahtarlar" else [d[0][x] for x in k]
        if op == "al":
            if isinstance(d[0], dict) and isinstance(d[1], str) and d[1] in d[0]:
                return d[0][d[1]]
            if isinstance(d[0], list) and _tur(d[1]) == "tamsayi" and 0 <= d[1] < len(d[0]):
                return d[0][d[1]]
            raise Cozulemez()
        if op == "nesne_kur":
            k, w = self.liste(d[0]), self.liste(d[1])
            if len(k) != len(w) or not all(isinstance(x, str) for x in k):
                raise Cozulemez()
            return dict(zip(k, w))
        if op == "birlestir_nesne":
            if not isinstance(d[0], dict) or not isinstance(d[1], dict):
                raise Cozulemez()
            return dict(d[0], **d[1])
        if op in ("birlesim", "cikar"):
            x, y = self.liste(d[0]), self.liste(d[1])
            yk = {jcs(t) for t in y}
            if op == "cikar":
                r = [t for t in x if jcs(t) not in yk]
            else:
                r = list(x) + [t for t in y if jcs(t) not in {jcs(s) for s in x}]
            tek = {}
            for t in r:
                tek.setdefault(jcs(t), t)
            return [tek[s] for s in sorted(tek)]
        if op == "benzersiz":
            x = self.liste(d[0])
            return len({jcs(t) for t in x}) == len(x)
        if op == "kume_esit":
            return sorted(jcs(t) for t in self.liste(d[0])) == sorted(jcs(t) for t in self.liste(d[1]))
        if op == "permutasyonlar":
            x = self.liste(d[0])
            if len(x) > MAKS_PERMUTASYON:
                raise Cozulemez()
            self.say(math.factorial(len(x)) * max(1, len(x)))
            return [list(t) for t in itertools.permutations(x)]
        if op == "alt_diziler":
            x = self.liste(d[0])
            self.say(2 ** len(x))
            # Onur (16 Ara 13:00 "boş ve tekrar eden parçayı gereksiz yere ekleme", 14:16 "Yaz ve koştur"):
            # aynı alt dizi bir kez; ilk göründüğü yerde kalır (benim seçimim).
            r, gorulen = [], set()
            for n in range(2 ** len(x)):
                t = [x[i] for i in range(len(x)) if n >> i & 1]
                k = jcs(t)
                if k not in gorulen:
                    gorulen.add(k)
                    r.append(t)
            return r
        if op == "formul":
            return _Formul(_formul(d[0]))
        if op in ("degiskenler", "cnf_mi"):
            if not isinstance(d[0], _Formul):
                raise Cozulemez()
            return sorted(_degiskenler(d[0].e)) if op == "degiskenler" else _cnf_mi(d[0].e)
        if op == "atamalar":
            adlar = sorted(set(self.liste(d[0])))
            if not all(isinstance(t, str) for t in adlar):
                raise Cozulemez()
            self.say(2 ** len(adlar))
            return [{t: bool(n >> i & 1) for i, t in enumerate(adlar)} for n in range(2 ** len(adlar))]
        if op == "hesapla":
            if not isinstance(d[0], _Formul) or not isinstance(d[1], dict):
                raise Cozulemez()
            try:
                return _deger(d[0].e, d[1]) is True
            except (KeyError, TypeError):
                raise Cozulemez()
        raise Cozulemez()


def vektore_uyar(vektor, girdi, deger):
    """Sonuç, örneğin vektöründeki yönergeye göre True mu? Yönerge yürütülemezse girdi hatasıdır
    (doğrulayıcı tahmin etmez)."""
    try:
        return _Yurut(girdi, deger).degerlendir(vektor, {}) is True
    except Cozulemez:
        raise GirdiHatasi("vektör yürütülemedi")
    except RecursionError:
        raise GirdiHatasi("vektör yürütülemedi")


def permutasyon_sec(secim, girdi, adaylar):
    """Vektörün seçim yönergesini yürütür. Yönerge bekleyen adayların bir permütasyonunu, yani
    adayların "sira" numaralarının her biri tam bir kez geçen bir liste döndürür; adaylar o sırayla denenir.
    Yürütülemezse ya da permütasyon değilse girdi hatasıdır (tahmin yok)."""
    try:
        p = _Yurut(girdi, None, adaylar).degerlendir(secim, {})
    except (Cozulemez, RecursionError):
        raise GirdiHatasi("vektör seçimi yürütülemedi")
    beklenen = sorted(a["sira"] for a in adaylar)
    if not isinstance(p, list) or any(_tur(x) != "tamsayi" for x in p) or sorted(p) != beklenen:
        raise GirdiHatasi("vektör seçimi permütasyon değil")
    return p


VEKTOR_SAYISI = 4   # Onur 17 Ara 17:51: "ana vektor sayısın 4 vektır=>1.062 al" (önceki 10: Onur 16 Ara 08:50 "her ilke 10 tane vektör")


def on_vektor_sec(secim, girdi, gorunumler):
    """10 vektör (Onur, 16 Ara): "aynı girdinin farklı yorumları ayrı vektörlere verilirse her vektörün seçimi
    ayrışır. örnek aynı kalır."; "A,B ile B,A"; hakem yok, en az adım yok; "Sayı var? koordinat var? ilke de var.
    hepsi statik değil. birleşik. ve vektöre özgü."; "Aynı anda belirlenecek? seçim ise karşılaştırma ile olacak?
    ama burada hakem yok... herkes bildiği ölçüde. orta yol". Onur 12:41 önerimin 1, 2, 3. maddelerini kabul etti:
    1. 10 vektörün her biri aynı anda kendi tam sırasını verir. k. vektör bekleyen adayları eşleştiricinin sırasının
       k kez kaydırılmış hâliyle görür (kaydırma benim seçimim).
    2. Her yolun 10 vektördeki yerleri (0'dan sayılır) toplanır; toplamı en küçük olan önce denenir.
    3. Toplam eşitse eşleştiricinin sırası kalır.
    Kodda ölçü yok: hangi yolun kolay olduğuna her vektör kendi seçim yönergesiyle karar verir."""
    n = len(gorunumler)
    if n == 0:
        return []
    siralar = [permutasyon_sec(secim, girdi, gorunumler[k % n:] + gorunumler[:k % n]) for k in range(VEKTOR_SAYISI)]
    toplam = {g["sira"]: 0 for g in gorunumler}
    for sira in siralar:
        for yer, yol in enumerate(sira):
            toplam[yol] += yer
    esl = {g["sira"]: i for i, g in enumerate(gorunumler)}
    return sorted(toplam, key=lambda yol: (toplam[yol], esl[yol]))


def zincirleri_dogrula(girdi):
    """6.2.0, sıfır toplam (Onur 16 Ara 14:46: "Girdi => çıktı döngüsünde sıfır toplam olması lazım"). İki çağrı vardır;
    hiçbir çağrının çıktısı sonraki çağrıya geri verilmez, aday listesi çıktıda taşınmaz (benim kurgum):
    - Sıra çağrısı {adaylar, ornek, hafiza}: eşleştiricinin adayları 10 vektörle sıralanır; çıktı yalnız
      `sira`dır (adayların eşleştirici listesindeki yerleri, denenme sırasıyla).
    - Zincir çağrısı {aday, sonuc, ornek, hafiza}: tek zincirin sonucu yönergeyle denetlenir; çıktı zincirin
      durumu (gecti, kaldi, hata), izi ve dokunulan kümelerin yeni hafızasıdır. Sürüm-b: yalnız geçen zincir yazılır."""
    ornek = girdi["ornek"]
    if set(ornek) != {"girdi", "vektor"} or not isinstance(ornek["girdi"], dict) or not ornek["girdi"]:
        raise GirdiHatasi("örnek")
    vektor = ornek["vektor"]
    if not isinstance(vektor, dict) or set(vektor) != {"secim", "yonerge"}:
        raise GirdiHatasi("vektör")
    try:
        vektor_denetle(vektor["yonerge"], ornek["girdi"], okur="deger")
        vektor_denetle(vektor["secim"], ornek["girdi"], okur="adaylar")
    except RecursionError:
        raise GirdiHatasi("vektör")
    hafiza = girdi["hafiza"]
    _hafiza_denetle(hafiza)
    if "adaylar" in girdi:
        if set(girdi) & {"aday", "sonuc"}:
            raise GirdiHatasi("çağrı")
        return {"sira": _sira_cagrisi(girdi["adaylar"], ornek, vektor, hafiza)}
    if "aday" not in girdi or "sonuc" not in girdi:
        raise GirdiHatasi("çağrı")
    return _zincir_cagrisi(girdi, ornek, vektor, hafiza)


def _adimlar(aday, ornek):
    if not isinstance(aday, dict) or set(aday) != {"adim_sayisi", "plan"}:
        raise GirdiHatasi("aday")
    adimlar = _dugum_denetle(aday["plan"], ornek["girdi"], 0, True)
    if not adimlar:
        raise GirdiHatasi("aday")
    return [{"adim": i, "kume": k, "koordinat": c, "paket": p} for i, (p, yer) in enumerate(adimlar, 1) for k, c in yer]


def _sira_cagrisi(adaylar_girdi, ornek, vektor, hafiza):
    """Sıra 10 vektörün aynı anda verdiği sıralardan kurulur (on_vektor_sec, orta yol). Her vektör adayları
    eşleştiricinin sırasının kaydırılmış hâliyle görür; her aday geriye doğru (son adımdan ilk adıma), her adım
    koordinatının o kümenin ağırlığındaki doğru ve yanlış puanıyla (bilinmeyen koordinat 0, 0) ve o koordinatın o
    kümenin ilkesinde yanlış olarak durup durmadığıyla (ilkede). Adayın koordinat puanı (Onur: "sadece girdi olarak
    gözükecek. sakın bağlantı kurma", "serbest bırak") ve her kümenin doğru-yanlış dağılımı (Onur: "Her bir dağılımı
    göster", "neden seçimleri sınırlayayım") yalnız girdi olarak görünür; kod onlara bağlı bir şey yapmaz.
    İlkedeki adım atlanmaz (Onur: "Yanlış > doğru kalsın")."""
    ilke = {k: set(v["ilke"]) for k, v in hafiza.items()}
    dagilim = {k: dict(hafiza.get(k, {"agirlik": {}})["agirlik"]) for k in sorted(_tablo()["kumeler"])}
    gorunumler = []
    for i, aday in enumerate(adaylar_girdi):
        ad = _adimlar(aday, ornek)
        puan, geri = 0, []
        for y in ad:
            d, yy = hafiza.get(y["kume"], {"agirlik": {}})["agirlik"].get(y["koordinat"], [0, 0])
            puan += d - yy
        for y in reversed(ad):
            d, yy = hafiza.get(y["kume"], {"agirlik": {}})["agirlik"].get(y["koordinat"], [0, 0])
            geri.append({"adim": y["adim"], "kume": y["kume"], "koordinat": y["koordinat"], "paket": y["paket"],
                         "dogru": d, "yanlis": yy, "ilkede": y["koordinat"] in ilke.get(y["kume"], ())})
        gorunumler.append({"adim_sayisi": len({y["adim"] for y in ad}), "dagilim": dagilim, "geri": geri,
                           "koordinat_puani": puan, "sira": i})
    return on_vektor_sec(vektor["secim"], ornek["girdi"], gorunumler)


def _zincir_cagrisi(girdi, ornek, vektor, hafiza):
    ad = _adimlar(girdi["aday"], ornek)
    s = girdi["sonuc"]
    if isinstance(s, dict) and s.get("durum") == "cikti" and set(s) == {"durum", "deger"}:
        durum = "gecti" if vektore_uyar(vektor["yonerge"], ornek["girdi"], s["deger"]) else "kaldi"
    elif isinstance(s, dict) and s == {"durum": "hata"}:
        durum = "hata"
    else:
        raise GirdiHatasi("sonuç")
    # Sürüm-b (Onur 16 Ara 14:53): "Sadece sonuç yazılır. işlem sürecinde kayıt tutulmaz". Kalan zincir iz ve
    # hafıza bırakmaz; aramada kayıt tutulmadığı için yazilan alanı yoktur.
    iz = []
    if durum == "gecti":
        iz = [{"kume": y["kume"], "koordinat": y["koordinat"], "sonuc": "dogru"} for y in ad]
    yeni_hafiza = {}
    for kume in sorted({i["kume"] for i in iz}):
        eski = hafiza.get(kume, {"agirlik": {}, "ilke": []})
        agirlik = {k: list(v) for k, v in eski["agirlik"].items()}
        yeni_ilke = set(eski["ilke"])
        for koord in sorted({i["koordinat"] for i in iz if i["kume"] == kume}):
            p = agirlik.setdefault(koord, [0, 0])
            p[0] += DOGRU_PUAN
            d, y = p                         # doğru > yanlış ise sil, değilse yanlış ilkede kalır
            if y > 0 and d <= y:
                yeni_ilke.add(koord)
            else:
                yeni_ilke.discard(koord)
        yeni_hafiza[kume] = {"agirlik": dict(sorted(agirlik.items())), "ilke": sorted(yeni_ilke)}
    tekil = []
    for i in iz:
        if i not in tekil:
            tekil.append(i)
    return {"durum": durum, "iz": tekil, "hafiza": yeni_hafiza}


# ---------------------------------------------------------------- 17 Ara ÖLÇÜM KOPYASI: bugünkü kurallar + koordinatör
# Bu bölüm 6.2.2-b'nin asıl paketinde yoktur; yalnız pnp-olcum/622b-bugun/ kopyasına eklendi (Onur 13:00, 13:07:
# "bugun ekledigimiz kuralları ekle Ve mimariyi ekle"; "Koordinator nerede? paylasım? Hepsini ekle 6.2.2-b ye").
# 13:16 koordinatör tarifi: "asalları=>kümelere bölüp yani her kümeyi konusuna göre asal skillpack mimarisi ile
# ayırmayı düşündüm. koordinator işi işlemlerin hangi küme mimarilerine aktarılacagını bulacaktı".
# Onur'un sözleri "Onur:" ile, benim seçimlerim "SEÇİM:" ile işaretli. Yukarıdaki 6.2.2-b kodu değişmedi;
# bu bölüm onun _formul, permutasyon_sec, vektore_uyar, DOGRU_PUAN/YANLIS_PUAN ve hafıza biçimini kullanır.
SORU_DEGISKEN = 2                 # Onur 12:23: "yönerge 2 li <değişkenlerin> kombinasyonlarını alır"
SORU_SAYISI = 5  # Onur 12:23: "10 vektör vardır. Yani küme 5 hesabı aynı anda yapar". 17:51'den sonra vektör sayısına bağlı değil (koordinatör notu): ×1,062 ölçümü 4 vektör + 5 soruyla yapıldı
# SEÇİM: konu kümesinin boyu = 5 soru x 2 değişken = 10 değişken (12:23 cümlesinden benim çıkarımım).
KUME_BOYU = SORU_SAYISI * SORU_DEGISKEN
# 13:28 "Koda yerleştirmediğin şeyi de ekle": eklemeler ayrı ayrı açılıp kapatılabilir ki hangisinin hangi sayıyı
# değiştirdiği ölçülsün. EKLER boşsa 13:20 sürümüyle aynı çalışır.
import os  # yalnız EKLER okumak için; 1-810. satırlara dokunmamak için burada
EKLER = set(x for x in os.environ.get("EKLER", "").split(",") if x)


def _tumceler(e):
    """CNF ağacından tümceler: [(değişken adı, işaret), ...]. Yığınla (6.2.2-b'deki gibi iç içe çağrı yok)."""
    tumce, yigin = [], [e]
    while yigin:
        x = yigin.pop()
        if x[0] == "&":
            yigin.extend((x[2], x[1]))
            continue
        lit, y2 = [], [x]
        while y2:
            y = y2.pop()
            if y[0] == "|":
                y2.extend((y[2], y[1]))
            elif y[0] == "v":
                lit.append((y[1], True))
            elif y[0] == "~" and y[1][0] == "v":
                lit.append((y[1][1], False))
            else:
                raise Cozulemez()
        tumce.append(lit)
    return tumce


def _asallar(k):
    p, x = [], 2
    while len(p) < k:
        if all(x % q for q in p if q * q <= x):
            p.append(x)
        x += 1
    return p


class SinirAsildi(Exception):
    pass


class Kesinlesti(Exception):
    pass


UC_ADIM = int(os.environ.get("UC_ADIM", "0") or 0)
UC_UZAT = os.environ.get("UC_UZAT", "0") == "1"
UC_BILMIYORUM = os.environ.get("UC_BILMIYORUM", "0") == "1"


class ButceDoldu(Exception):
    pass


# Onur 13:37: "Vektörler aynı anda koşar. cevaba en önce ulaşan kabul edilir." Ölçüm aracı (olc_paralel.py) her vektörü
# ayrı bir arama olarak koşturur: KOSAN_VEKTOR = vektörün numarası, BUTCE = o ana kadar en önce bitenin işi
# (aşan vektör durdurulur; o anda zaten başka bir vektör cevaba ulaşmıştır).
KOSAN_VEKTOR = None
# 18 Ara 08:0x Onur "Sıralı aynı anda çözülür.saniyede hepsi"; "Çözülse evet ama?burada o yok.ve işe yarayacak"; "Denemeden bilemeyiz".
# Ölçüm aracı (paylas_kos.py) 4 vektörü aynı süreçte, sırayla birer düğüm ilerletir ve PAYLAS'ı verir. SEÇİM (benim, koordinatörün
# tarifiyle): bir vektör yeni bir yanlış (m, d) yazınca onu o anda ortak havuza gönderir; öteki vektörler bir sonraki düğümlerinin
# başında havuzdan gelenleri kendi yanlışları gibi ilkelerine alır (izlemeye kurar). Tümceden zorunlu çıkan atama aktarılmaz:
# yalnız onu üreten vektörün o anki atamasında geçerlidir, başka vektörün atamasında doğru olmayabilir. PAYLAS None ise etkisiz.
PAYLAS = None
# 19 Ara 04:09 Onur "Sp sabitini sabit yapmayalım.o da değişsin" (04:08 "sp nin kilitleme yapmaması gerek"). Ölçüm aracı (spt_kos.py)
# SP'nin sabitlediği değerleri kilit olarak değil SP_TERCIH (ad -> 0/1) olarak verir; formülün hepsi aranır. SEÇİM (bizim): bir sorunun
# adaylarından SP değerlerine en az uymayanı (uymayan değişken sayısı küçük) önce denenir; eşitlikte vektörün kendi sırası kalır.
# Tutmazsa arama her seçimde olduğu gibi geri döner ve öteki değerleri dener. SP_TERCIH None ise hiçbir şey değişmez.
SP_TERCIH = None
# 19 Ara 06:5x Onur 06:54 "seçim yönlerini hatırlama ihtimali?hafızadan daha az yer kaplar."; 06:55 "Bit olarak deil. Başlangıc-son.fazlası yok.";
# "3" (çözüme varan yönü izle, takılan yönden kaçın). YON=1 iken açık. SEÇİMLER (bizim):
# - Yol = bir çıkmazdan (ya da en baştan) sonraki ilk inişten bir sonraki çıkmaza (ya da çözüme) kadar atanan sorular.
#   Başlangıç = o inişte atanan ilk sorunun koordinatı (değişkenler=değerler), son = çıkmazdan önce atanan son sorunun koordinatı.
# - Vektörün hafızası yalnız son yolun (başlangıç, son, sonuç: takıldı/çözüm). Her vektör kendi; formül içinde; paylaşım yok.
# - Sonraki yollarda: o anki dal başlangıç koordinatını taşıyorsa ve sıradaki soru son koordinatın sorusuysa, son koordinatın
#   değeri takılan yolda en sona alınır (kaçın: yasak değil, sonra denenir), çözüme varan yolda en öne alınır (izle).
#   Bu, adayların sırasında SP tercihinden sonra uygulanır; zorunlu atama dalının aday sırasına dokunmaz.
YON = os.environ.get("YON", "0") == "1"
# Açık kutu (Onur 13:57). Yalnız ölçüm: KAHIN verilirse (deney) adaylardan bu atamaya uyan önce denenir.
KAHIN = None
ILKE_SAYISI = os.environ.get("ILKE_SAYISI", "5")
# Onur 15:18 "hatanın kendisi basit kümede. değişkenlerin kendisi doğru küme alanlarına doğru sıra ile koordine edilmedi".
# Deney ayarları (hepsi SEÇİM): KUME_DAGILIM = acgozlu (13:48) | kisit | kesim; KUME_ICI_SIRA = kurulus (13:48) | derece.
KUME_DAGILIM = os.environ.get("KUME_DAGILIM", "acgozlu")
KUME_ICI_SIRA = os.environ.get("KUME_ICI_SIRA", "kurulus")
# Onur 17 Ara 15:30 "n log n diye bir skillpack tasarlasak. ve sıralamayı algoritmaya bıraksak"; 15:31 "Skillpack'i yaz, ölç".
# SEÇİM (benim): ölçüm için skillpack-sirala'nın işlevi süreç içinde çağrılır (her çağrıda CLI açmak yerine); yaptığı
# karşılaştırmalar siralama_bakis'e, çağrı sayısı siralama_cagri'ya yazılır. KUME_DAGILIM=kisit_sp: 15:18 "kisit" dağılımı,
# bütün seçimleri skillpack sıralamasıyla. EKLER=dsira: her adımda açık sorular o anki kısıt ölçüsüne göre sıralanır.
_SIRALA = [None]


def sp_sirala(ogeler, sayac):
    if _SIRALA[0] is None:
        import importlib.util
        yol = Path(__file__).resolve().parent.parent.parent / "skillpack-sirala" / "tool" / "main.py"
        spec = importlib.util.spec_from_file_location("skillpack_sirala", yol)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        _SIRALA[0] = mod.sirala
    sira, kar = _SIRALA[0](ogeler)
    sayac["siralama_bakis"] += kar
    sayac["siralama_cagri"] += 1
    return sira


# Onur 17 Ara 18:03 "o halde skillpack hazırlamıstık. kümeler için.şimdi her bir kümeye ondan ekleyelim."; 18:03 "ikisini ekle";
# 18:04 "1 v ve 2 arka arkaya bagla."; 18:04 "hatta 2 - 1 yap" (2 = skillpack-sirala, 1 = adım skillpack'i zincir-adimi 0.1.0;
# numaralar koordinatörün 18:03 mesajındaki). EKLER=kume_sp ile açılır.
# SEÇİM (benim, bağlama): iki paketin işlevi süreç içinde çağrılır (CLI açılmaz, giriş şeması denetimi çalışmaz). Paketler
# çağrılar arasında bir şey saklamadığı için "her kümeye bir tane" = her kümenin kendi çağrısı; çağrılar küme başına sayılır.
_ADIM = [None]


def sp_adim(girdi, sayac, ki):
    if _ADIM[0] is None:
        import importlib.util
        yol = Path(__file__).resolve().parent.parent.parent / "zincir-adimi" / "tool" / "main.py"
        spec = importlib.util.spec_from_file_location("zincir_adimi_paket", yol)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        _ADIM[0] = mod.zincir_adimi
    sayac["adim_sp_cagri"] += 1
    sayac["adim_sp_kume%d" % ki] += 1
    return _ADIM[0](girdi)
BUTCE = None


def koordinator_coz(ifade, secim, karsilar, sayac):
    """Döner: (karar, model, hafıza, ozet)."""
    f = _formul(ifade)
    if not _cnf_mi(f):
        raise Cozulemez()
    adlar = sorted(_degiskenler(f), key=lambda a: (int(re.sub(r"\D", "", a) or 0), a))
    no = {a: i + 1 for i, a in enumerate(adlar)}
    nv = len(adlar)
    F = [[(no[a] if s else -no[a]) for a, s in t] for t in _tumceler(f)]
    tmask = [sum(1 << abs(l) for l in t) for t in F]
    sp_t = {no[a]: b for a, b in (SP_TERCIH or {}).items() if a in no}

    # ---- 1) Konu kümeleri. Onur 13:16: "asalları=>kümelere bölüp ... her kümeyi konusuna göre ... ayırmayı".
    # SEÇİM: "konu" = değişkenlerin aynı tümcede geçmesi. Küme açgözlü kurulur: yerleşmemiş en küçük numaralı
    # değişkenle başla; kümeyle en çok tümce paylaşan değişkeni ekle (eşitse küçük numara); bağlı değişken kalmazsa
    # en küçük numaralıyı ekle; KUME_BOYU dolunca yeni küme.
    komsu = [dict() for _ in range(nv + 1)]
    for t in F:
        vs = [abs(l) for l in t]
        for a in vs:
            for b in vs:
                if a != b:
                    komsu[a][b] = komsu[a].get(b, 0) + 1
    yerli = set()
    kumeler = []
    # SEÇİM (15:18 deneyi): derece = değişkenin geçtiği tümce sayısı. "kisit": küme en çok tümcede geçen yerleşmemiş
    # değişkenle başlar; eklenecek değişken kümeyle en çok tümce paylaşan, eşitse derecesi büyük, eşitse küçük numara.
    derece = [0] * (nv + 1)
    for t in F:
        for l in t:
            derece[abs(l)] += 1
    kisit = KUME_DAGILIM == "kisit"
    kisit_sp = KUME_DAGILIM == "kisit_sp"
    if kisit_sp:
        # Skillpack: bütün değişkenler bir kez derecelerine göre sıralanır (büyük önce, eşitse küçük numara).
        genel = sp_sirala([(v, (derece[v],)) for v in range(1, nv + 1)], sayac)
        gi = [0]

        def ilk_yerlesmemis():
            while genel[gi[0]] in yerli:
                gi[0] += 1
            return genel[gi[0]]
    while len(yerli) < nv:
        if KUME_DAGILIM == "numara":
            # Onur 16:06 "bizim seçimlerimizi kaldır". Kümeleme yöntemi kaldırılamaz (küme olmalı); yerine en yalın biçim:
            # değişkenler numara sırasıyla KUME_BOYU'luk parçalara bölünür (boy 10 = Onur 12:23'ün 5 soru × 2 değişkeni).
            k_ = [v for v in range(1, nv + 1) if v not in yerli][:KUME_BOYU]
            yerli.update(k_)
            kumeler.append(k_)
            continue
        if kisit_sp:
            bas = ilk_yerlesmemis()
        elif kisit:
            bas = min((v for v in range(1, nv + 1) if v not in yerli), key=lambda v: (-derece[v], v))
        else:
            bas = min(v for v in range(1, nv + 1) if v not in yerli)
        k_ = [bas]
        yerli.add(bas)
        bag = dict(komsu[bas])
        while len(k_) < KUME_BOYU and len(yerli) < nv:
            if kisit_sp:
                # Skillpack: adaylar (kümeyle paylaşılan tümce, derece) ölçüsüyle sıralanır; ilk gelen eklenir.
                sa = sp_sirala([(v, (c, derece[v])) for v, c in bag.items() if v not in yerli], sayac)
                v = sa[0] if sa else ilk_yerlesmemis()
                k_.append(v)
                yerli.add(v)
                for w, c in komsu[v].items():
                    bag[w] = bag.get(w, 0) + c
                continue
            if kisit:
                aday = [(c, derece[v], -v) for v, c in bag.items() if v not in yerli]
            else:
                aday = [(c, -v) for v, c in bag.items() if v not in yerli]
            if aday:
                v = -max(aday)[-1]
            elif kisit:
                v = min((x for x in range(1, nv + 1) if x not in yerli), key=lambda x: (-derece[x], x))
            else:
                v = min(x for x in range(1, nv + 1) if x not in yerli)
            k_.append(v)
            yerli.add(v)
            for w, c in komsu[v].items():
                bag[w] = bag.get(w, 0) + c
        kumeler.append(k_)
    if KUME_DAGILIM == "kesim":
        # SEÇİM: açgözlü kümelerden başlanır; iki farklı kümeden iki değişkenin yer değiştirmesi, birden çok kümeye değen
        # tümce sayısını azaltıyorsa yapılır (her turda en çok azaltan; eşitse küçük numaralar). Küme boyları değişmez.
        # Yapılan her tümce denetimi dagilim_bakis'e sayılır.
        ko = {}
        for ki, vs in enumerate(kumeler):
            for v in vs:
                ko[v] = ki
        vt_ = [[] for _ in range(nv + 1)]
        for i, t in enumerate(F):
            for l in t:
                vt_[abs(l)].append(i)

        def kesik(i, ko_):
            sayac["dagilim_bakis"] += 1
            return len({ko_[abs(l)] for l in F[i]}) > 1
        while True:
            en = None
            for a in range(1, nv + 1):
                for b in range(a + 1, nv + 1):
                    if ko[a] == ko[b]:
                        continue
                    ilg = set(vt_[a]) | set(vt_[b])
                    once = sum(kesik(i, ko) for i in ilg)
                    ko[a], ko[b] = ko[b], ko[a]
                    sonra = sum(kesik(i, ko) for i in ilg)
                    ko[a], ko[b] = ko[b], ko[a]
                    if sonra < once and (en is None or once - sonra > en[0]):
                        en = (once - sonra, a, b)
            if en is None:
                break
            _, a, b = en
            ko[a], ko[b] = ko[b], ko[a]
            sayac["dagilim_degisim"] += 1
        kumeler = [[v for v in vs if ko[v] == ki] + [v for v in sorted(ko) if ko[v] == ki and v not in vs]
                   for ki, vs in enumerate(kumeler)]
    if KUME_ICI_SIRA == "derece":
        # SEÇİM: küme içinde en çok tümcede geçen değişken önce (eşitse küçük numara); sorular bu sırayla ikişer kurulur.
        kumeler = [sorted(vs, key=lambda v: (-derece[v], v)) for vs in kumeler]
    # ---- Onur 19:31 "üreteç bagıntılar"; 19:33 "kümeye kesişim ekle." (EKLER=kesisim).
    # SEÇİM (nasıl yapıldığı benim): kesişim = birden çok kümeye değen tümcelerde geçen değişkenler. Her değişken için
    # kümeler arası tümce sayısı sayılır (her bakış kesisim_kurulum). En çok sayılan KUME_BOYU değişken (eşitse küçük
    # numara) eski kümelerinden alınır ve yeni bir kesişim kümesi olur; bu küme ilk sıraya konur, yani önce çözülür.
    # Boşalan küme düşer; öteki kümelerin sırası ve içleri aynı kalır. Kesişim kümesi de kendi asal mimarisini alır.
    if "kesisim" in EKLER:
        ko_ = {v: ki for ki, vs in enumerate(kumeler) for v in vs}
        kes_say = [0] * (nv + 1)
        for t in F:
            sayac["kesisim_kurulum"] += len(t)
            if len({ko_[abs(l)] for l in t}) > 1:
                for l in t:
                    kes_say[abs(l)] += 1
        kes_k = sorted(range(1, nv + 1), key=lambda v: (-kes_say[v], v))[:KUME_BOYU]
        kes_set = set(kes_k)
        kumeler = [sorted(kes_k)] + [k2 for k2 in ([v for v in vs if v not in kes_set] for vs in kumeler) if k2]
    # ---- Onur 19:13 "x2+x+x3 burada ki parcalar ayrı hesap modülleri yani fonksiyon. polinomlar birer fonksiyondır";
    # 19:15 "denklemin yerine koy. zincir çözsün. çözüm bu. bunun içinde sıra belli. o halde test et" (EKLER=denklem).
    # SEÇİM (nasıl yapıldığı benim): formül tek denkleme çevrilir: E(x) = toplam_tümce çarpım_literal (1 - literal),
    # x in {0,1}, x için literal = x, ~x için literal = 1 - x. Her tümce terimi 0 ya da 1'dir; E = 0 <=> bütün tümceler
    # sağlanır. E açılır: sabit + 1. derece + 2. derece + 3. derece terimler (Onur'un "parçaları"); eş terimler toplanır,
    # katsayısı 0 olan düşer. Sıra denklemden okunur: küme içinde değişkenler (|1. derece katsayısı|, 2. derece terimlerdeki
    # |katsayı| toplamı, 3. derecedeki toplam) büyükten küçüğe, eşitse küçük numara; sorular bu sırayla ikişer kurulur.
    # Kümeler ve küme sırası 17:51'deki gibi kalır. Adayların sırası orta_yol'da: denkleme yerine koyma (aşağıda).
    if "denklem" in EKLER:
        from itertools import combinations as _komb
        terim = {}
        for t in F:
            pos = [l for l in t if l > 0]
            neg = frozenset(-l for l in t if l < 0)
            for r_ in range(len(pos) + 1):
                for S_ in _komb(pos, r_):
                    sayac["denklem_kurulum"] += 1
                    m_ = neg | frozenset(S_)
                    terim[m_] = terim.get(m_, 0) + (-1) ** r_
        terim = {m_: c_ for m_, c_ in terim.items() if c_}
        dterim = [[] for _ in range(nv + 1)]
        agir = [[0, 0, 0] for _ in range(nv + 1)]
        for m_, c_ in terim.items():
            for v in m_:
                dterim[v].append((m_, c_))
                agir[v][len(m_) - 1] += abs(c_)
        kumeler = [sorted(vs, key=lambda v: (-agir[v][0], -agir[v][1], -agir[v][2], v)) for vs in kumeler]
        ozet_denklem = {"denklem_terim": len(terim), "denklem_derece": [sum(1 for m_ in terim if len(m_) == d) for d in range(4)]}
    else:
        dterim, ozet_denklem = None, {}
    K = len(kumeler)
    kume_of = {}
    yerel = {}
    for ki, vs in enumerate(kumeler):
        for j, v in enumerate(vs):
            kume_of[v] = ki
            yerel[v] = j + 1
    # Onur 11:04 "eşleştirici liebnez mimarisini asal sınırı olduğu için farklı kümeler ile bir araya getirme":
    # her konu kümesinin kendi asal mimarisi var; asallar her kümede 2'den yeniden başlar.
    P = _asallar(KUME_BOYU)
    kad = ["konu%d" % ki for ki in range(K)]

    def bilesen(ki, vs):
        loc = tuple(sorted(yerel[v] for v in vs))
        c = 1
        for j in loc:
            c *= P[j - 1]
        return (loc, c)

    # ---- 2) Koordinatör. Onur 13:16: "koordinator işi işlemlerin hangi küme mimarilerine aktarılacagını bulacaktı".
    # İşlem = tümce denetimi. Her tümce, değişkenlerinin konu kümelerine bakılarak bir küme mimarisine aktarılır:
    # hepsi tek kümedeyse o kümenin mimarisine; değilse dokunduğu kümelerin birleşik mimarisine (Onur 11:04
    # "farklı kümeler ile bir araya getirme"). Birleşik mimaride etiket = her kümenin kendi (sıra, çarpım) bileşeni.
    mimari = {}
    tet = []
    for i, t in enumerate(F):
        kmap = {}
        for l in t:
            sayac["koordinator_bakis"] += 1
            kmap.setdefault(kume_of[abs(l)], []).append(abs(l))
        anahtar = tuple(sorted(kmap))
        mimari.setdefault(anahtar, []).append(i)
        tet.append(tuple((ki, bilesen(ki, vs)) for ki, vs in sorted(kmap.items())))
    ozet = {"konu_kumesi": K, "tek_kume_tumce": sum(len(v) for a, v in mimari.items() if len(a) == 1),
            "birlesik_tumce": sum(len(v) for a, v in mimari.items() if len(a) > 1),
            "mimari_sayisi": len(mimari), "en_buyuk_birlesik": max(len(a) for a in mimari)}
    ozet.update(ozet_denklem)

    # Sorular: her konu kümesi kendi değişken sırasında ikişer (Onur 12:23 "2 li değişkenlerin kombinasyonları").
    kvar, kkume = [], []
    for ki, vs in enumerate(kumeler):
        for j in range(0, len(vs), SORU_DEGISKEN):
            kvar.append(vs[j:j + SORU_DEGISKEN])
            kkume.append(ki)
    k = len(kvar)
    kmask = [sum(1 << v for v in vs) for vs in kvar]
    # Sorunun ilgili işlemleri: sorunun kümesini içeren mimarilere aktarılmış tümcelerden, sorunun değişkenini taşıyanlar
    # (eşleştiricinin _karsilar'ıyla: değişkenin yerel asalı tümce bileşenini böler mi).
    ilgili = []
    for c in range(k):
        ki = kkume[c]
        l_ = []
        for a, idx in mimari.items():
            if ki not in a:
                continue
            for i in idx:
                comp = dict(tet[i])[ki]
                sayac["koordinator_bakis"] += 1
                if any(karsilar(bilesen(ki, [v]), comp) for v in kvar[c]):
                    l_.append(i)
        ilgili.append(sorted(l_))

    hafiza = {}
    dizin = [[] for _ in range(k)]
    # ---- Onur 14:16 "koordinasyon merkezini dağıtık ve eşgüdümlü yapalım" (EKLER=dagitik). SEÇİM (nasıl yapılacağı benim):
    # (a) Merkezde sıradaki-küme kuralı yok: bitiren küme işi, kendisiyle en çok işlem (tümce) paylaşan açık kümeye aktarır.
    #     Paylaşım her kümenin kendi mimari satırlarından sayılır (pay[ki][kj] = ki ve kj'nin birlikte aktarıldığı tümce sayısı).
    # (b) Her kümenin ilkesi ayrı (Onur 16 Ara "Dağıtık. Her kümenin ilkesi ayrı. merkez yok."): bir soru yalnız kendi
    #     kümesinin yazdığı yanlışlara bakar (dizin_k), bütün kümelerin ortak dizinine değil.
    pay = [dict() for _ in range(K)]
    for a, idx in mimari.items():
        for x in a:
            for y in a:
                if x != y:
                    if "dagitik" in EKLER:
                        sayac["koordinator_bakis"] += 1
                    pay[x][y] = pay[x].get(y, 0) + len(idx)
    dizin_k = [[] for _ in range(k)]
    # Onur 14:16 "bakış açısı değişikliği bir soruda her zaman yeni çözüm bulur" (EKLER=bakis; ölçümü her zaman yapılır).
    vt = [[] for _ in range(nv + 1)]
    for i, t in enumerate(F):
        for l in t:
            vt[abs(l)].append(i)
    onarimda = [False]
    # Onur 14:55 "ilke sayısını arttıralım. belkide biraz fazla olursa bulunduğu kümedeki değişkenleri ayrı olarak çözümler"
    # (EKLER=ilke_n, ILKE_SAYISI = kümedeki ilke sayısı ya da "deg" = değişken başına bir ilke).
    # SEÇİM: kümenin değişkenleri kendi sırasıyla ILKE_SAYISI ardışık parçaya bölünür; her parça bir ilke. Bir yanlış, içinde
    # değişkeni bulunan her ilkeye yazılır (yanlış bölünmez; parçası yanlış değildir). Bir soru atanınca yalnız o sorunun
    # değişkenlerinin ilkelerine bakılır. 10 değişkenli kümede 5 ilke = 2'şerli parçalar = sorular = 13:48'deki dizin.
    ilke_of = {}
    ilke_say = 0
    if "ilke_n" in EKLER:
        for vs in kumeler:
            p_ = len(vs) if ILKE_SAYISI == "deg" else max(1, min(int(ILKE_SAYISI), len(vs)))
            for j, v in enumerate(vs):
                ilke_of[v] = ilke_say + (j * p_) // len(vs)
            ilke_say += p_
    ilke_dizin = [[] for _ in range(ilke_say)]
    soru_ilke = [sorted({ilke_of[v] for v in kvar[c]}) if ilke_of else [] for c in range(k)]
    kume_mask = [sum(1 << v for v in vs) for vs in kumeler]

    def koord(m, d):
        return ",".join("%s=%d" % (adlar[v - 1], d >> v & 1) for v in range(1, nv + 1) if m >> v & 1)

    def puanla(ki, kd, puan):
        if "puansiz" in EKLER:
            # 17:04 parça ölçümü (SEÇİM): puanlama/hafıza kapalı
            return
        # 6.2.2-b _zincir_cagrisi'ndaki satırlar: puan ekle; "Doğru>yanlışsa sil. Yanlış>doğru kalsın".
        h = hafiza.setdefault(kad[ki], {"agirlik": {}, "ilke": []})
        sayac["P_puan_bakis"] += len(h["ilke"]) + 1
        p = h["agirlik"].setdefault(kd, [0, 0])
        p[0 if puan == DOGRU_PUAN else 1] += puan
        d, y = p
        ilke = set(h["ilke"])
        if y > 0 and d <= y:
            ilke.add(kd)
        else:
            ilke.discard(kd)
        h["ilke"] = sorted(ilke)

    gorulen = set()
    sonuc = {}
    # Onur 15:06 "Silmeyi ekle, ölç" (16 Ara kuralları: "ağırlıklarda doğru oranı artarsa yanlış ilkede silinsin";
    # "0.00011 doğru 0.0001 ise yanlış olarak puanla"; "Doğru>yanlışsa sil. Yanlış>doğru kalsın"). EKLER=silme.
    # SEÇİM: arama yanlışları soru başına sıralı sözlükte tutar (silme tek adım). Yanlışın puanı kendi koordinatında
    # (m, d) tutulur: yazılınca yanlış +10; arama o koordinata yeniden varınca (değişkenlerinin hepsi atanmış, değerleri d,
    # her adım tümcelerden geçmiş) dal yine kapanır ve koordinat doğru +11 alır. Doğru > yanlış ise yanlış aramanın
    # listelerinden ve hafızadaki ilkeden silinir; aynı çıkmaz yeniden yazılırsa yanlış puanı birikir.
    silme = "silme" in EKLER
    dizin_s = [dict() for _ in range(k)]
    puan_s = {}
    yazan_s = {}
    canli = [0]

    # 15:50 deneyi (ölçüm, benim seçimlerimin etkisi): EKLER=ilkesiz -> yanlış yazılmaz, ilkeye bakılmaz.
    # EKLER=ilke_dizinli -> yanlışlar soru başına maske -> değerler kümesi olarak tutulur; okuma her maskeye bir bakış.
    # Onur 16:06 "bizim seçimlerimizi kaldır. ve tekrar çalıstır" (EKLER=yalin). Kaldırılamayanların yerine konanlar:
    # yanlış = o çıkmazın kendi tümce değişkenleri (yukarı birleştirme yok); alt yolu denenmiş düğümde, birleştirme
    # olmadan doğru kalan tek yanlış o düğümün koordinatı (bütün atanmış değişkenler ve değerleri). Yanlış çıkmaz olan
    # sorunun kümesinin ilkesine yazılır (Onur "Her kümenin ilkesi ayrı"); bir küme sorusu atanınca o küme kendi
    # ilkesine baştan sona bakar (Onur "her küme kendi hatasını düzeltecek"). Geri atlama yok: düz geri dönüş.
    yalin = "yalin" in EKLER
    dizin_y = [[] for _ in range(K)]
    ilkesiz = "ilkesiz" in EKLER
    dizinli = "ilke_dizinli" in EKLER
    idx = [dict() for _ in range(k)]
    # Onur 16:32 "yani ana odaklanmak. o an o hesap yanlış olduğu vakit ilke fark eder ve kaydedilir. ikinci ölçüm yok"
    # (EKLER=anlik, zorunlu ile birlikte). SEÇİM (nasıl yapıldığı benim; koordinatörün okuması): her yanlışa ait listeyi
    # her atamada baştan sona taramak yerine, her yanlış iki sorusundan "izlenir". Bir soru atanınca yalnız o soruyu
    # izleyen yanlışlara bakılır. O soru yanlışla tutmuyorsa yanlış o yolda kapanmaz, bırakılır. Tutuyorsa yanlışın tutmayan
    # ya da açık başka bir sorusu aranır, izleme oraya taşınır. Yoksa: öteki izlenen soru açıksa zorunlu sonuç (16:24),
    # o da tutuyorsa çıkmaz. Yanlışın tanımı, yazılışı ve zorunlu yönelme 16:24 ile aynı.
    anlik = "anlik" in EKLER
    # Onur 16:47 "neden ilke kendisi okuyor. yanlış direkt yazılsa olmaz mı"; "Tümce olarak yaz, ölç" (EKLER=tumce_yanlis).
    # SEÇİM (nasıl yapıldığı benim): yazılan yanlış (m, d) probleme yeni tümce olur: "bu değerler birlikte olamaz"
    # (her değişken için d'deki değerin tersi). Koordinatör onu ilk tümceler gibi dokunduğu kümelerin mimarisine
    # yönlendirir; tümce, değişkeni bulunan her sorunun ilgili tümcelerine eklenir ve normal tümce denetimi yakalar.
    # Ölçüm: eklenen tümcelere her bakış sayılır (eklenen_yonlendirme = henüz denetlenmeyen bakış; denetlenenler tumce'de).
    tumce_yanlis = "tumce_yanlis" in EKLER
    n_ilk = len(F)

    def tumce_ekle(m, d):
        t = [(-v if d >> v & 1 else v) for v in range(1, nv + 1) if m >> v & 1]
        if not t:
            return
        i = len(F)
        F.append(t)
        tmask.append(m)
        kmap = {}
        for l in t:
            sayac["koordinator_bakis"] += 1
            kmap.setdefault(kume_of[abs(l)], []).append(abs(l))
        anahtar = tuple(sorted(kmap))
        mimari.setdefault(anahtar, []).append(i)
        tet.append(tuple((ki, bilesen(ki, vs)) for ki, vs in sorted(kmap.items())))
        for cc in range(k):
            if m & kmask[cc]:
                sayac["koordinator_bakis"] += 1
                ilgili[cc].append(i)
        sayac["eklenen_tumce"] += 1

    Y = []          # yanlış no -> (m, d, sorular)
    disari = set()  # 18 Ara ölçüm: öteki vektörlerden gelen yanlışların Y numaraları
    W = []          # yanlış no -> [izlenen1, izlenen2]
    izleyen = [[] for _ in range(k)]
    zaman = [0] * k
    saat = [0]

    def izle_kur(m, d, at):
        qs = sorted({qof[v] for v in range(1, nv + 1) if m >> v & 1})
        if not qs:
            return
        i = len(Y)
        Y.append((m, d, qs))
        sayac["izle_kurulum"] += len(qs)
        acik = [q for q in qs if not at & kmask[q]]
        atan = sorted((q for q in qs if at & kmask[q]), key=lambda q: -zaman[q])
        sec = (acik + atan)[:2]
        if len(sec) == 1:
            sec = [sec[0], sec[0]]
        W.append(sec)
        izleyen[sec[0]].append(i)
        if sec[1] != sec[0]:
            izleyen[sec[1]].append(i)

    def yaz(c, m, d, at=None):
        """Onur 16 Ara: "İlke hafızası koordinattaki yanlışları kaydeder"; "0.00011 doğru 0.0001 ise yanlış olarak puanla".
        SEÇİM: yanlış, çıkmaz olan sorunun konu kümesinin ilkesine yazılır."""
        if yalin:
            sayac["yazilan_yanlis"] += 1
            sayac["neden_deg"] += bin(m).count("1")
            if (m, d) in gorulen:
                sayac["tekrar_eden_yanlis"] += 1
            else:
                gorulen.add((m, d))
                dizin_y[kkume[c]].append((m, d))
            puanla(kkume[c], koord(m, d), YANLIS_PUAN)
            return
        if ilkesiz:
            sayac["yazilmayan_yanlis"] += 1
            sayac["neden_deg"] += bin(m).count("1")
            return
        if dizinli and (m, d) not in gorulen:
            for cc in range(k):
                if m & kmask[cc]:
                    idx[cc].setdefault(m, set()).add(d)
        if silme:
            p_ = puan_s.setdefault((m, d), [0, 0])
            if (m, d) in gorulen:
                sayac["yeniden_yazilan"] += 1
            gorulen.add((m, d))
            p_[1] += YANLIS_PUAN
            yazan_s[(m, d)] = kkume[c]
            eklendi = False
            for cc in range(k):
                if m & kmask[cc] and (m, d) not in dizin_s[cc]:
                    dizin_s[cc][(m, d)] = None
                    eklendi = True
            if eklendi:
                canli[0] += 1
                if p_[1] > YANLIS_PUAN:
                    sayac["silindikten_sonra_yeniden"] += 1
                sayac["ilke_boyu_max"] = max(sayac["ilke_boyu_max"], canli[0])
        elif (m, d) in gorulen:
            sayac["tekrar_eden_yanlis"] += 1
        else:
            gorulen.add((m, d))
            if kavram_ac:
                kavram_ekle(m, d)
            if PAYLAS is not None:
                PAYLAS.gonder(m, d)
            if anlik and at is not None:
                izle_kur(m, d, at)
            if tumce_yanlis:
                tumce_ekle(m, d)
            for cc in range(k):
                if tumce_yanlis:
                    break
                if m & kmask[cc]:
                    dizin[cc].append((m, d))
                    if kkume[cc] == kkume[c]:
                        dizin_k[cc].append((m, d))
            if ilke_of:
                for il in {ilke_of[v] for v in range(1, nv + 1) if m >> v & 1}:
                    ilke_dizin[il].append((m, d))
        sayac["yazilan_yanlis"] += 1
        sayac["P_yaz_bit"] += nv * (3 if (anlik and at is not None) else 2)
        # açık kutu (ölçüm): yazılan yanlışın kaç değişken ve kaç konu kümesi taşıdığı
        sayac["neden_deg"] += bin(m).count("1")
        sayac["neden_kume"] += len({kume_of[v] for v in range(1, nv + 1) if m >> v & 1})
        puanla(kkume[c], koord(m, d), YANLIS_PUAN)
        # 6.2.2-b'nin kendi 64 KB sınırı (SINIR; Onur 16 Ara "64 kb zaten olmalı"). 13:20 sürümünde işlev süreç içinden
        # çağrıldığı için uygulanmıyordu. "sinir" açıkken hafıza 64 KB'yi geçince 6.2.2-b gibi hata verir.
        if "sinir" in EKLER and len(jcs(hafiza).encode("utf-8")) > SINIR:
            raise SinirAsildi()

    def ekle(etiket, c):
        ki = kkume[c]
        eski = etiket[ki]
        yeni = bilesen(ki, [v for v in kvar[c]])
        loc = tuple(sorted(eski[0] + yeni[0]))
        return etiket[:ki] + ((loc, eski[1] * yeni[1]),) + etiket[ki + 1:]

    kume_sp = "kume_sp" in EKLER
    # Onur 18:09 "ikinci koşu da sadece 2 yi zorunlu kıl"; 18:11 "1 kapalı" (EKLER=kume_sira: yalnız sıralama paketi).
    kume_sira = "kume_sira" in EKLER

    def _say_kars(a, b):
        sayac["P_yonlendirme_bakis"] += 1
        return karsilar(a, b)

    at_simdi = [0]
    def gecer(c, o, atama, etiket):
        ye = atama
        for j, v in enumerate(kvar[c]):
            if o >> j & 1:
                ye |= 1 << v
        ylab = ekle(etiket, c)
        sayac["P_gecer_cagri"] += 1
        sayac["P_etiket_carpim"] += 1
        sayac["P_etiket_bit"] += ylab[kkume[c]][1].bit_length()
        for i in ilgili[c]:
            sayac["P_yonlendirme_tumce"] += 1
            # Onur "Eşleştirici ana merkez": işlem, aktarıldığı mimarinin her kümesinde eşleştiricinin _karsilar'ı geçerse yapılır.
            # 19 Ara 06:43 Onur "Kümenin kendisi?" (doğruya küme kendisi bakar); 06:44 "basit tutalım. hiç bir şey değiştirmeyelim.
            # sadece bu tanımı koyalım ve ölçelim". SEÇİM (bizim): küme tümcenin değişkenlerinin hepsinin atanmış olduğunu (bu soru
            # dahil) kendi atama maskesiyle denetler: tek maske karşılaştırması = 1 küme_bakış. Eşleştiricinin çağrısı burada yok.
            # Maske, çağıran düğümün o anki ataması (at_simdi; atanmis_g çocuk düğümden dönünce eski kalabildiği için kullanılmadı).
            sayac["kume_tumce_bakis"] += 1
            if tmask[i] & ~(at_simdi[0] | kmask[c]) == 0:
                if i >= n_ilk:
                    sayac["eklenen_tumce_denetim"] += 1
                sayac["tumce"] += 1
                if len(tet[i]) > 1:
                    sayac["tumce_birlesik"] += 1
                if BUTCE is not None and sayac["tumce"] + sayac["ilke_bakis"] > BUTCE:
                    raise ButceDoldu()
                if kume_sp:
                    # SEÇİM (bağlama, 2 -> 1): sorunun kümesinin adım paketi, sorunun kendi değerleri (yerel) ve tümcenin
                    # öteki, atanmış değişkenleri (onceki) ile tümceyi sınar. Paket kümeleri numara sırasıyla ister
                    # (k. küme k*boy+1..(k+1)*boy): soru = bu adımın kümesi (boy = soru değişken sayısı, 2), öteki
                    # değişkenler numara sırasıyla 1..m (önceki adımlar). Tümce tek tek verilir ki bozulan tümce bilinsin
                    # (yanlış yazma onu kullanır). Paketin cevabı (gecti) eski denetimle aynı tümcede aynıdır.
                    q = kvar[c]; boy = len(q)
                    diger = sorted({abs(l) for l in F[i]} - set(q))
                    kk = -(-len(diger) // boy)
                    num = {v: j + 1 for j, v in enumerate(diger)}
                    for j, v in enumerate(q):
                        num[v] = kk * boy + j + 1
                    r = sp_adim({"kume": kk, "kume_boyu": boy, "yerel": [bool(ye >> v & 1) for v in q],
                                 "onceki": {str(num[v]): bool(ye >> v & 1) for v in diger},
                                 "kurallar": [[num[abs(l)] if l > 0 else -num[abs(l)] for l in F[i]]]}, sayac, kkume[c])
                    if not r["gecti"]:
                        return None, i
                elif not any(((ye >> abs(l)) & 1) == (l > 0) for l in F[i]):
                    return None, i
            elif i >= n_ilk:
                sayac["eklenen_yonlendirme"] += 1
        return (ye, ylab), None

    gorulen_soru = set()

    def soru(c, atama, etiket):
        # Onur: "Tekrar => bir işte ikinci defa yapılan rutinler"; "Bağıntı => hangi kombinasyonlar ile işlediği".
        # SEÇİM: rutin = soru + ilgili tümcelerindeki atanmış değişkenlerin değerleri (sorunun girdisi). Aynı girdiyle
        # aynı soru ikinci kez hesaplanırsa sayılır. Yalnız ölçüm; sonuç saklanıp yeniden kullanılmaz.
        gm = 0
        sayac["P_soru_hazirlik"] += len(ilgili[c])
        for i in ilgili[c]:
            gm |= tmask[i]
        gm &= atanmis_g[0] & ~kmask[c]
        anahtar = (c, gm, atama & gm)
        if anahtar in gorulen_soru:
            sayac["tekrar_eden_soru"] += 1
        else:
            gorulen_soru.add(anahtar)
        sayac["soru"] += 1
        ok, kes = [], set()
        for o in range(1 << len(kvar[c])):
            r, i = gecer(c, o, atama, etiket)
            if r:
                ok.append((o, r))
            else:
                kes.add(i)
        return ok, kes

    girdi = {"ifade": ifade}

    def gorunum(c, kodlar):
        r = []
        h = hafiza.get(kad[kkume[c]], {"agirlik": {}, "ilke": []})
        for i, o in enumerate(kodlar):
            d = 0
            for j, v in enumerate(kvar[c]):
                if o >> j & 1:
                    d |= 1 << v
            kd = koord(kmask[c], d)
            dg, yn = h["agirlik"].get(kd, [0, 0])
            r.append({"sira": i, "koordinat": kd, "dogru": dg, "yanlis": yn, "ilkede": kd in h["ilke"]})
        return r

    def orta_yol(c, ok, atama=0):
        """Onur 12:23 "her yönergede 2 vektör bir sorunun 2 olası yönüne bakar"; 16 Ara "A,B ile B,A";
        12:32 "orta yol=>soru için kullan genel için değil". AB: A dışta; BA: B dışta. Her vektörün seçimi
        6.2.2-b permutasyon_sec ile; yerler toplanır, küçük önce, eşitse eşleştiricinin sırası."""
        n_ = len(kvar[c])
        ab = sorted((o for o, _ in ok), key=lambda o: [o >> j & 1 for j in range(n_)])
        ba = sorted(ab, key=lambda o: [o >> j & 1 for j in reversed(range(n_))])
        gab = gorunum(c, ab)
        gba = [gab[ab.index(o)] for o in ba]
        if KOSAN_VEKTOR is not None and "secimsiz" in EKLER:
            # Onur 13:45: "Seçimlerini de kaldır"; "Eşleştirici kuralları geçerli". Kaydırma yok, soruya göre sayma yok,
            # orta yol yok. Sıra eşleştiricinin kendi kuralıyla: "Adaylar adım sayısı, sonra planın JCS metni sırasıyla
            # dizilir." Her aday tek adımdır; metni koordinatının JCS metnidir. Vektör kendi seçim yönergesiyle seçer.
            sayac["vektor_calisma"] += 1
            sirali = sorted(ab, key=lambda o: (1, jcs(koord(kmask[c], sum(1 << v for j, v in enumerate(kvar[c]) if o >> j & 1)))))
            if dterim is not None:
                # SEÇİM (denklemin yerine koyma): her aday denkleme konur: atanmış değişkenler kendi değerleriyle, sorunun
                # değişkenleri adayın değerleriyle, atanmamış öteki değişkenler 1/2 ile. Adaylar arasında yalnız sorunun
                # değişkenlerini taşıyan terimler değişir; yalnız onlar hesaplanır (her terim bir denklem_bakis). E küçük olan
                # önce; eşitse eşleştiricinin sırası. Vektörün kaydırması bu sıranın üstünde (13:48).
                at_ = atanmis_g[0]
                qv = kvar[c]
                ev = {}
                for o in ab:
                    val = {v: (o >> j & 1) for j, v in enumerate(qv)}
                    top_, gor_ = 0.0, set()
                    for v in qv:
                        for m_, c_ in dterim[v]:
                            if m_ in gor_:
                                continue
                            gor_.add(m_)
                            sayac["denklem_bakis"] += 1
                            p_ = float(c_)
                            for w in m_:
                                x_ = val[w] if w in val else ((atama >> w & 1) if at_ >> w & 1 else 0.5)
                                p_ *= x_
                                if p_ == 0:
                                    break
                            top_ += p_
                    ev[o] = top_
                sira_ = {o: i for i, o in enumerate(sirali)}
                sirali = sorted(ab, key=lambda o: (ev[o], sira_[o]))
            if "kaydirma" in EKLER:
                # Onur 13:48: "6.2.2-b kaydırma kuralı ne ise ekle". 6.2.2-b on_vektor_sec: k. vektör eşleştiricinin
                # sırasını k % n kez kaydırılmış görür (gorunumler[k % n:] + gorunumler[:k % n]). Yer toplamı (orta yol)
                # 13:33'te kaldırıldı; vektörler 13:44'e göre ayrı koşar, ilk ulaşan kabul.
                gor = gorunum(c, sirali)
                kk = KOSAN_VEKTOR % len(gor)
                secilen = permutasyon_sec(secim, girdi, gor[kk:] + gor[:kk])
                liste = [sirali[i] for i in secilen]
                if sp_t:
                    def _uymaz(o):
                        sayac["sp_tercih_bakis"] += 1
                        return sum(1 for j, v in enumerate(kvar[c]) if v in sp_t and (o >> j & 1) != sp_t[v])
                    liste.sort(key=_uymaz)
                if YON and yon_hafiza[0] is not None:
                    (bm_, bd_, bc_), (em_, ed_, ec_), sn_ = yon_hafiza[0]
                    sayac["yon_bakis"] += 1
                    if c == ec_ and at_simdi[0] & bm_ == bm_ and atama & bm_ == bd_:
                        hd_ = sum(1 << j for j, v in enumerate(kvar[c]) if ed_ >> v & 1)
                        if hd_ in liste:
                            liste.remove(hd_)
                            if sn_ == "takildi":
                                liste.append(hd_)
                                sayac["yon_kacindi"] += 1
                            else:
                                liste.insert(0, hd_)
                                sayac["yon_izledi"] += 1
                if KAHIN is not None:
                    hedef = sum(1 << j for j, v in enumerate(kvar[c]) if KAHIN >> v & 1)
                    liste.sort(key=lambda o: o != hedef)
                return liste
            secilen = permutasyon_sec(secim, girdi, gorunum(c, sirali))
            return [sirali[i] for i in secilen]
        if KOSAN_VEKTOR is not None and "soruya" not in EKLER:
            # Onur 13:44: "Kural koyma=>akışa bırak. her soru için kullandığın yöntemi kaldır.=>vektör için Vektörler aynı
            # anda koşar. cevaba en önce ulaşan kabul edilir.=>kuralını ekle. Bitti". Soruya göre sayma yok, orta yol yok.
            # SEÇİM (6.2.2-b on_vektor_sec'teki gibi): k. vektör adayları üretim sırasından (00,01,10,11) k kez kaydırılmış
            # görür ve kendi seçim yönergesiyle (permutasyon_sec) seçer.
            sayac["vektor_calisma"] += 1
            kk = KOSAN_VEKTOR % len(gab)
            secilen = permutasyon_sec(secim, girdi, gab[kk:] + gab[:kk])
            return [(ab[kk:] + ab[:kk])[i] for i in secilen]
        if "soruya" in EKLER:
            # Onur 13:36: "O sıraya gerek yok? çünkü itidal sınırı kurala değil? göreceli gerçeklik dediğim şey?
            # soruya göre cevap? kurala değil". Sabit aday sırası (önce A sonra B) kalktı; vektör yerleri toplanmıyor.
            # SEÇİM: her soru kendi cevabını kendi tümcelerinden verir: adayın, bu sorunun ilgili tümcelerinden şu ana kadar
            # karşılanmamış olanlardan kaçını karşıladığı sayılır; çok olan önce. Sayı her sorunun kendi tümcelerine ve o anki
            # atamaya göre çıkar, sorular arasında sabit bir sıra yoktur. Eşitlikte bir şeyin önce denenmesi gerektiği için
            # üretim sırası kalır; bunun kaç kez olduğu "esitlik" sayacında.
            for gor in (gab, gba):
                sayac["vektor_calisma"] += 1
                permutasyon_sec(secim, girdi, gor)
            onceki = [i for i in ilgili[c] if any(((atama >> abs(l)) & 1) == (l > 0) and atanmis_g[0] >> abs(l) & 1 for l in F[i])]
            onceki = set(onceki)
            deger = {}
            for o, (ye, _) in ok:
                say = 0
                for i in ilgili[c]:
                    if i in onceki:
                        continue
                    if any(((ye >> abs(l)) & 1) == (l > 0) and (abs(l) in kvar[c]) for l in F[i]):
                        say += 1
                deger[o] = say
            sayac["soru_cevap"] += 1
            if len(set(deger[o] for o in ab)) < len(ab):
                sayac["esitlik"] += 1
            sirali = sorted(ab, key=lambda o: -deger[o])
            if KOSAN_VEKTOR is not None:
                # SEÇİM (6.2.2-b on_vektor_sec'teki gibi): k. vektör adayları k kez kaydırılmış görür ve kendi seçim
                # yönergesiyle (permutasyon_sec) seçer; yolu bu seçim belirler. Orta yol yok, her vektör kendi yolunda.
                gor = gorunum(c, sirali)
                kk = KOSAN_VEKTOR % len(gor)
                secilen = permutasyon_sec(secim, girdi, gor[kk:] + gor[:kk])
                return [sirali[i] for i in secilen]
            return sirali
        if "ortasiz" in EKLER:
            # Onur 13:33: "Orta yolu kaldır". İki vektör yine çalışır (12:23 "her yönergede 2 vektör"), yerleri toplanmaz.
            # SEÇİM: sıra = AB vektörünün (A dışta) 6.2.2-b permutasyon_sec seçimi. Örnek seçim yönergesi gelen sırayı
            # aynen verdiği için bu, adayların üretildiği değer sırasıdır (00, 01, 10, 11).
            secimler = []
            for gor in (gab, gba):
                sayac["vektor_calisma"] += 1
                secimler.append(permutasyon_sec(secim, girdi, gor))
            return [ab[i] for i in secimler[0]]
        toplam = [0] * len(ab)
        for gor in (gab, gba):
            sayac["vektor_calisma"] += 1
            for yer, s in enumerate(permutasyon_sec(secim, girdi, gor)):
                toplam[s] += yer
        if "goreceli" in EKLER:
            # Onur: "İşte kesinlik değil = [göreceli keskinlik]. Yani işi anlat kural koyma. hesap kendiliğinden kesinleşecek".
            # SEÇİM: yer toplamı eşit olanlarda adayın koordinatındaki yanlışın doğru+yanlışa oranı (göreli) küçük olan önce.
            oran = [(g["yanlis"] / (g["dogru"] + g["yanlis"])) if g["dogru"] + g["yanlis"] else 0.0 for g in gab]
            return [ab[i] for i in sorted(range(len(ab)), key=lambda i: (toplam[i], oran[i], i))]
        return [ab[i] for i in sorted(range(len(ab)), key=lambda i: (toplam[i], i))]

    def kisit_olcu(c, atama):
        """SEÇİM (benim, dsira): sorunun o anki kısıt ölçüsü [z, y]. Sorunun ilgili tümcelerinden atanmış değişkenlerce
        sağlanmamış olanlar sayılır: z = soru dışındaki bütün değişkenleri atanmış olanlar (soruyu yalnız bu soru
        karşılayabilir), y = soru dışında atanmamış değişkeni olanlar. Her bakılan tümce olcu_bakis'e sayılır."""
        z = y = 0
        at = atanmis_g[0]
        for i in ilgili[c]:
            sayac["olcu_bakis"] += 1
            if any(at >> abs(l) & 1 and ((atama >> abs(l)) & 1) == (l > 0) for l in F[i]):
                continue
            if tmask[i] & ~kmask[c] & ~at:
                y += 1
            else:
                z += 1
        return (z, y)

    def paylastir(kalan, son=(), atama=None):
        """Bir adımın 5 sorusu: sıradaki konu kümesinin kalan soruları (Onur 12:23 "küme 5 hesabı aynı anda yapar").
        SEÇİM: konu kümeleri kuruldukları sırayla alınır."""
        ki = min(kkume[c] for c in kalan)
        if "dagitik" in EKLER and son:
            # Onur 14:16 "dağıtık ve eşgüdümlü". SEÇİM: işi son bitiren küme aktarır; kendi açık sorusu varsa kendisi,
            # yoksa kendisiyle en çok tümce paylaşan açık küme; eşitse (paylaşım yoksa da) eşleştirici sırası = küçük numara.
            acik = {kkume[x] for x in kalan}
            ben = kkume[son[-1]]
            if ben in acik:
                ki = ben
            else:
                sayac["koordinator_bakis"] += len(acik)
                ki = min(acik, key=lambda x: (-pay[ben].get(x, 0), x))
        if "sira" in EKLER:
            # Onur: "Aynı işlemci=>sıra aynı tutulmayacak"; "Paylaşımı=>örüntü analizcisi yapacak. bunu kural olarak ekleme".
            # SEÇİM: sıradaki küme her adımda mimari tablosundan (örüntü) seçilir: bitmiş kümelerle aynı mimariye
            # aktarılmış işlem sayısı en çok olan; eşitse küçük numara. Sıra formüle ve o anki duruma göre değişir.
            acik = {kkume[x] for x in kalan}
            bitti = set(range(K)) - acik
            puan = dict.fromkeys(acik, 0)
            for a, idx in mimari.items():
                sayac["koordinator_bakis"] += 1
                if bitti.intersection(a):
                    for x in acik.intersection(a):
                        puan[x] += len(idx)
            ki = min(acik, key=lambda x: (-puan[x], x))
        if "dsira" in EKLER and atama is not None:
            # Onur 15:30 "sıralamayı algoritmaya bıraksak". SEÇİM (benim): her adımda bütün açık sorular kısıt ölçüsüyle
            # skillpack'e sıralatılır; en kısıtlı sorunun kümesi seçilir (küme 5 hesabı aynı anda yapar), o kümenin
            # soruları da bu sırayla verilir.
            sira = sp_sirala([(c, kisit_olcu(c, atama)) for c in kalan], sayac)
            ki = kkume[sira[0]]
            return [c for c in sira if kkume[c] == ki][:SORU_SAYISI]
        if (kume_sp or kume_sira) and atama is not None:
            # SEÇİM (bağlama, 2 -> 1): sıradaki küme eskisi gibi seçilir; o kümenin sıralama paketi kendi açık sorularını
            # kısıt ölçüsüne [z, y] (15:31 dsira ölçüsü, benim) göre sıralar; ilk 5 soru bu sırayla verilir ve her biri
            # gecer'de kümenin adım paketinden geçer.
            sira = sp_sirala([(c, kisit_olcu(c, atama)) for c in kalan if kkume[c] == ki], sayac)
            return sira[:SORU_SAYISI]
        return [c for c in sorted(kalan) if kkume[c] == ki][:1 if "tekli" in EKLER else SORU_SAYISI]

    atanmis_g = [0]

    def bakis(c, kes, atama, atanmis, etiket):
        """Onur 14:16 "bakış açısı değişikliği bir soruda her zaman yeni çözüm bulur".
        SEÇİM (koddaki anlamı): c sorusunun hiçbir adayı geçmiyorsa, aday sırasını değiştirmek (kaydırma) işe yaramaz, çünkü
        hepsi aynı atamaya karşı geçmiyor. Bakış açısı değişikliği = sorunun çıkmazını yapan tümcelerdeki, c dışındaki atanmış
        bir değişkenin (suçlu) değerini çevirip soruya o atamadan bakmak. "Yeni çözüm" = çevrilmiş atamada (1) o değişkeni
        taşıyan, tamamı atanmış hiçbir tümce bozulmuyor ve (2) c'nin en az bir adayı ilgili tümcelerini geçiyor.
        Suçlular değişken numarası sırasıyla denenir; ilk bulunanda durulur. Her çıkmazda sayılır (ölçüm)."""
        sayac["bakis_denendi"] += 1
        sus = 0
        for i in kes:
            sus |= tmask[i]
        sus &= atanmis & ~kmask[c]
        ek = "bakis" in EKLER and not onarimda[0]
        if not sus:
            sayac["bakis_suclu_yok"] += 1
        for v in range(1, nv + 1):
            if not sus >> v & 1:
                continue
            sayac["bakis_aday"] += 1
            ya = atama ^ (1 << v)
            bozuk = False
            for i in vt[v]:
                if tmask[i] & ~atanmis:
                    continue
                sayac["bakis_tumce"] += 1
                if ek:
                    sayac["tumce"] += 1
                if not any(((ya >> abs(l)) & 1) == (l > 0) for l in F[i]):
                    bozuk = True
                    break
            if bozuk:
                sayac["bakis_cevirme_bozdu"] += 1
                continue
            tam = atanmis | kmask[c]
            for o in range(1 << len(kvar[c])):
                ye = ya
                for j, w in enumerate(kvar[c]):
                    if o >> j & 1:
                        ye |= 1 << w
                gecti = True
                for i in ilgili[c]:
                    if tmask[i] & ~tam:
                        continue
                    sayac["bakis_tumce"] += 1
                    if ek:
                        sayac["tumce"] += 1
                    if not any(((ye >> abs(l)) & 1) == (l > 0) for l in F[i]):
                        gecti = False
                        break
                if gecti:
                    sayac["bakis_buldu"] += 1
                    return ya
            sayac["bakis_aday_gecmedi"] += 1
        return None

    def c_gecer_mi(c, ya, tam, sinir_mask):
        """c'nin bir adayı, c'nin tamamı atanmış ilgili tümcelerinden sinir_mask'e dokunanları geçiyor mu (None: hepsi)."""
        for o in range(1 << len(kvar[c])):
            ye = ya
            for j, w in enumerate(kvar[c]):
                if o >> j & 1:
                    ye |= 1 << w
            ok_ = True
            for i in ilgili[c]:
                if tmask[i] & ~tam:
                    continue
                if sinir_mask is not None and not tmask[i] & sinir_mask:
                    continue
                sayac["es_tumce"] += 1
                sayac["tumce"] += 1
                if not any(((ye >> abs(l)) & 1) == (l > 0) for l in F[i]):
                    ok_ = False
                    break
            if ok_:
                return True
        return False

    def es_bakis(c, neden, atama, atanmis, kes):
        """Onur 14:44: "sadece hesapta çözüme ulaşılmadığında devreye girmeli bakış açısı. eğer işe yararsa. aynı anda
        kümelerin önerisini birleştirmeden her kümenin kendi alanında bildiği değil hesapladığı ölçüde öneriyi uygulaması".
        SEÇİM (nasıl yapıldığı benim):
        - Suçlular: başarısızlığın nedenindeki (soru çıkmazında: geçmeyen tümceler; düğümde: geri dönüş nedeni) c dışındaki
          atanmış değişkenler. Suçlusu olan her küme önerisini AYNI anlık atamadan, ötekilerden habersiz hesaplar.
        - Kümenin alanı = kendi değişkenleri ve onları taşıyan tümceler. Öneri: en az bir suçlusunu içeren, kendi atanmış
          değişkenlerinde bir değişiklik (az değişken önce); kendi değişkenlerini taşıyan, tamamı atanmış hiçbir tümceyi
          bozmamalı ve c'nin kendi değişkenine dokunan tümcelerinde c'ye geçen bir aday bırakmalı. Yalnız tümce hesabı;
          ilke, ağırlık, hafıza okunmaz ("bildiği değil hesapladığı").
        - Bütün öneriler aynı anda kendi değişkenlerine uygulanır, birleştirilmez, aralarında seçim yapılmaz.
        - "İşe yararsa": uygulanmış atamada değişen değişkenleri taşıyan tamamı atanmış bütün tümceler sağlanıyor ve c'nin
          bir adayı bütün ilgili tümcelerini geçiyorsa yeni atama döner; değilse None."""
        sayac["es_tetik"] += 1
        sus = 0
        if kes is not None:
            for i in kes:
                sus |= tmask[i]
        else:
            sus = neden
        sus &= atanmis & ~kmask[c]
        kms = sorted({kume_of[v] for v in range(1, nv + 1) if sus >> v & 1})
        if not kms:
            sayac["es_kume_yok"] += 1
            return None
        tam = atanmis | kmask[c]
        toplam_fm = 0
        for ki in kms:
            sayac["es_kume_hesap"] += 1
            vs = [v for v in kumeler[ki] if atanmis >> v & 1]
            smask = sum(1 << j for j, v in enumerate(vs) if sus >> v & 1)
            bulundu = False
            for x in sorted(range(1, 1 << len(vs)), key=lambda x: (bin(x).count("1"), x)):
                if not x & smask:
                    continue
                sayac["es_aday"] += 1
                fm = sum(1 << v for j, v in enumerate(vs) if x >> j & 1)
                ya = atama ^ fm
                bak = set()
                for v in vs:
                    if fm >> v & 1:
                        bak.update(vt[v])
                bozuk = False
                for i in bak:
                    if tmask[i] & ~atanmis:
                        continue
                    sayac["es_tumce"] += 1
                    sayac["tumce"] += 1
                    if not any(((ya >> abs(l)) & 1) == (l > 0) for l in F[i]):
                        bozuk = True
                        break
                if bozuk:
                    continue
                if not c_gecer_mi(c, ya, tam, kume_mask[ki]):
                    continue
                toplam_fm |= fm
                sayac["es_oneri"] += 1
                sayac["es_degisen"] += bin(x).count("1")
                bulundu = True
                break
            if not bulundu:
                sayac["es_kume_onerisiz"] += 1
        if not toplam_fm:
            sayac["es_hic_oneri_yok"] += 1
            return None
        ya = atama ^ toplam_fm
        bak = set()
        for v in range(1, nv + 1):
            if toplam_fm >> v & 1:
                bak.update(vt[v])
        for i in bak:
            if tmask[i] & ~atanmis:
                continue
            sayac["es_tumce"] += 1
            sayac["tumce"] += 1
            if not any(((ya >> abs(l)) & 1) == (l > 0) for l in F[i]):
                sayac["es_birlikte_bozdu"] += 1
                return None
        if not c_gecer_mi(c, ya, tam, None):
            sayac["es_c_gecmedi"] += 1
            return None
        sayac["es_ise_yaradi"] += 1
        return ya

    def kume_bakis(c, kes, atama, atanmis):
        """Onur 14:36: "koordinatör koordine ederken, dağıtık ise sadece çözümü olmayan sorularda bakış açısını bulur".
        Koordinatör (13:48) aynen kalır. Bu işlev yalnız c'nin hiçbir adayı geçmediğinde çağrılır.
        SEÇİM (nasıl yapıldığı benim): çıkmazı yapan tümcelerin dokunduğu öteki kümeler (c'nin kümesi dışında) sırayla,
        eşleştirici sırası = küçük numara önce, kendi atanmış değişkenlerinin değerlerini kendileri değiştirerek yeni bakış
        arar. Her küme yalnız kendi değişkenlerine dokunur. Kümenin denediği değişiklikler: az değişken önce (en kolay),
        eşitse sayı sırası. Bir değişiklik "yeni bakış" sayılır: (1) değişen değişkenleri taşıyan, tamamı atanmış hiçbir
        tümce bozulmuyor; (2) c'nin en az bir adayı ilgili tümcelerini geçiyor. İlk bulan kümede durulur."""
        sayac["kbakis_denendi"] += 1
        dok = 0
        for i in kes:
            dok |= tmask[i]
        kms = sorted({kume_of[v] for v in range(1, nv + 1) if dok >> v & 1 and atanmis >> v & 1} - {kkume[c]})
        if not kms:
            sayac["kbakis_kume_yok"] += 1
            return None
        tam = atanmis | kmask[c]
        ek = not onarimda[0]
        for ki in kms:
            sayac["kbakis_kume_soruldu"] += 1
            vs = [v for v in kumeler[ki] if atanmis >> v & 1]
            degisim = sorted(range(1, 1 << len(vs)), key=lambda x: (bin(x).count("1"), x))
            for x in degisim:
                sayac["kbakis_aday"] += 1
                fm = sum(1 << v for j, v in enumerate(vs) if x >> j & 1)
                ya = atama ^ fm
                bozuk = False
                bak = set()
                for j, v in enumerate(vs):
                    if x >> j & 1:
                        bak.update(vt[v])
                for i in bak:
                    if tmask[i] & ~atanmis:
                        continue
                    sayac["kbakis_tumce"] += 1
                    if ek:
                        sayac["tumce"] += 1
                    if not any(((ya >> abs(l)) & 1) == (l > 0) for l in F[i]):
                        bozuk = True
                        break
                if bozuk:
                    sayac["kbakis_bozdu"] += 1
                    continue
                for o in range(1 << len(kvar[c])):
                    ye = ya
                    for j, w in enumerate(kvar[c]):
                        if o >> j & 1:
                            ye |= 1 << w
                    gecti = True
                    for i in ilgili[c]:
                        if tmask[i] & ~tam:
                            continue
                        sayac["kbakis_tumce"] += 1
                        if ek:
                            sayac["tumce"] += 1
                        if not any(((ye >> abs(l)) & 1) == (l > 0) for l in F[i]):
                            gecti = False
                            break
                    if gecti:
                        sayac["kbakis_buldu"] += 1
                        sayac["kbakis_degisen"] += bin(x).count("1")
                        return ya
                sayac["kbakis_gecmedi"] += 1
        return None

    # Onur 16:18 "yanlısın tanımı=>sadece genel yanlıslar=dogru soru yazılmaz=>çalıstıgı anda okunur.(ilke)/geri dönüşlü
    # aramada yanıs ilke kaydedildiginde dogru seçenege yönelinir."; 16:19 genel = "Her yolda geçerli" (EKLER=zorunlu).
    # SEÇİM (nasıl yapıldığı benim): yanlış = 13:48'deki tanım (çıkmazı açıklayan değişken-değer kümesi; bu yola özgü
    # değil, her yolda geçerli). Bir soru atanınca, o soruya dokunan yanlışlar okunur: atanmış parçaları tutup açık kalan
    # değişkenlerinin hepsi tek bir sorudaysa, o soru sıradaki iş olur ve yanlışı tamamlayan seçenekleri çıkarılır
    # (zorunlu sonuç); tek seçenek kalırsa o atanır, hiç kalmazsa çıkmaz. Geri dönüş 13:48'deki gibi.
    zorlu = "zorunlu" in EKLER
    # 17:04 Onur "hangi parcadan hangisini silersek fazla olan daha da azalır" — parça ölçümü için kapatma anahtarları
    # (SEÇİM, hepsi varsayılanda kapalı): ilke_zorsuz = yanlışlardan zorunlu yön çıkarılmaz (yanlış yalnız yolu kapatır);
    # atlamasiz = alt yolun yanlışı bu soruya dokunmuyorsa yukarı atlanmaz, sıradaki seçenek denenir;
    # tekli = adım başına 5 yerine 1 soru; puansiz = puanla çalışmaz.
    ilke_zorsuz = "ilke_zorsuz" in EKLER
    atlamasiz = "atlamasiz" in EKLER
    # Onur 16:40 "O halde geri dönüş değil. yanlış kaydedilir. ve tekrar hesaplanır." (EKLER=yeniden; sabahki
    # "Geriye dönüş kalsın"ı değiştiriyor). SEÇİM (nasıl yapıldığı benim): çıkmazda yanlış ilkeye yazılır ve hesap
    # baştan başlar (atamalar sıfırlanır, bütün yanlışlar kalır). Bir soru atanır atanmaz ilkeyle çatışırsa aynı
    # sorunun sıradaki seçeneği denenir (yukarı dönülmez); seçenekleri biterse bu da çıkmazdır. Çıkmazın yanlışı boşsa
    # (hiçbir atamaya bağlı değilse) "çözüm yok".
    yeniden = "yeniden" in EKLER

    class Yeniden(Exception):
        pass

    class CozumYok(Exception):
        pass

    def yeniden_basla(neden):
        if neden == 0:
            raise CozumYok()
        if sayac["yazilan_yanlis"] == yazilan_once[0] or sayac.get("tekrar_eden_yanlis", 0) != tekrar_once[0]:
            # yeni yanlış yazılmadıysa baştan başlamak aynı yolu tekrar eder: ölçümde hata olarak durdurulur
            raise RuntimeError("ilerlemesiz yeniden baslama")
        raise Yeniden()

    yazilan_once = [0]
    tekrar_once = [0]
    qof = {}
    for c_ in range(k):
        for v in kvar[c_]:
            qof[v] = c_
    # Onur 17:00 "Tümceden zorunlu ekle" (koordinatörün önerisine yanıt; EKLER=tumce_zorunlu, zorunlu ve anlik ile).
    # SEÇİM (nasıl yapıldığı benim): her asıl tümce, onu bozan değer kümesi (m = tümcenin değişkenleri, d = her
    # literali yanlış yapan değerler) olarak 16:32'deki iki izli okumaya baştan eklenir. Yanlışlardan farkı yok: bir
    # sorusu dışında bütün soruları bozan değerlerle atanınca kalan soru sıradaki iş olur ve tümceyi bozan seçenekleri
    # çıkarılır (2 değişkenli soruda: tümcenin o sorudaki değişkenlerini bozan değerlere götüren seçenekler). Aynı anda
    # bulunan zorunlularda tümceden gelenler önce işlenir (izleme numarası küçük). Tümce denetimi (gecer) aynen kalır.
    tumce_zor = "tumce_zorunlu" in EKLER and zorlu
    n_tz = 0
    if tumce_zor:
        once = sayac["izle_kurulum"]
        for i_ in range(len(F)):
            d_ = 0
            for l in F[i_]:
                if l < 0:
                    d_ |= 1 << abs(l)
            izle_kur(tmask[i_], d_, 0)
        n_tz = len(Y)
        sayac["tumce_izle_kurulum"] += sayac["izle_kurulum"] - once
        sayac["izle_kurulum"] = once

    atla = [0]

    # ---- Parça 1 (Onur 17:42 "1 ve 2 iki parcayı ekleyelim"; 1 = sebebi kısaltan çıkarım, rezolüsyon). EKLER=kisalt.
    # BİZİM SEÇİMİMİZ (nasıl): her çıkmazda yazılacak yanlış (neden değişkenleri, atamadaki değerleri) yalnız asıl tümcelerle
    # değişken düzeyinde birim yayılım kullanılarak kısaltılır: bir değişken u, öteki değişkenlerin değerleri birim yayılımla ya
    # çelişki ya da u'nun kendi değerini veriyorsa yanlıştan atılır (bir rezolüsyon zinciri; doğru kalır). Değişkenler büyük
    # numaradan küçüğe denenir, son değişken atılmaz. Kısa yanlış uzun yanlışın YERİNE yazılır ve geri dönüşe neden olarak
    # o gider. Birim yayılımın her tümce bakışı iş olarak sayılır (kisaltma_bakis).
    kisalt_ac = "kisalt" in EKLER
    kavram_ac = "kavram" in EKLER
    _occ = {}
    for _ti, _t in enumerate(F):
        for _l in _t:
            _occ.setdefault(_l, []).append(_ti)
    def _birim(val):
        kuyruk = list(val.items())
        while kuyruk:
            v_, b_ = kuyruk.pop()
            for ti in _occ.get(-v_ if b_ else v_, ()):
                sayac["kisaltma_bakis"] += 1
                acik_, nacik = None, 0
                for l in F[ti]:
                    a_ = abs(l)
                    if a_ in val:
                        if val[a_] == (l > 0):
                            break
                    else:
                        nacik += 1
                        acik_ = l
                else:
                    if nacik == 0:
                        return False
                    if nacik == 1:
                        val[abs(acik_)] = acik_ > 0
                        kuyruk.append((abs(acik_), acik_ > 0))
        return True
    def kisalt(m, atama):
        if not kisalt_ac or not m:
            return m
        sayac["kisaltma_cagri"] += 1
        vs = [v for v in range(m.bit_length() - 1, 0, -1) if m >> v & 1]
        sayac["kisaltma_once_deg"] += len(vs)
        kal = list(vs)
        for u in vs:
            if len(kal) == 1:
                break
            R = [w for w in kal if w != u]
            val = {w: bool(atama >> w & 1) for w in R}
            if not _birim(val) or (u in val and val[u] == bool(atama >> u & 1)):
                kal = R
        sayac["kisaltma_sonra_deg"] += len(kal)
        return sum(1 << w for w in kal)

    # ---- Parça 2 (Onur 17:42; 2 = yeni kavram tanımlayan çıkarım; 3 "hangi kavram": "ya çıkar ya çıkmaz.bilmiyorum"). EKLER=kavram.
    # BİZİM SEÇİMİMİZ (hangi kavram, tamamen bizim): yazılan yanlışlarda en sık birlikte geçen iki değer (ör. x3=0 ve x8=1),
    # en az 2 yanlışta birlikteyse, yeni kavram olur: k_j = (x3=0 ve x8=1) (sınırlı değişken ekleme, Manthey-Heule-Biere 2012
    # benzeri). Her 100 yeni yanlışta bir kavram tanımlanır. Kavram kavramla da kurulabilir. Tanımlanınca o ikiliyi taşıyan bütün
    # yanlışlar kavramla yeniden yazılır, sonraki yanlışlar da yazılırken. Hafıza koordinatları kavramla yazılır, tanımlar hafızada
    # durur. Aramadaki eşleşme yanlışın açık hali ile yapılır (aynı anlam); kavram aramanın kestiği yeri değiştirmez.
    _yasak, _kavram = [], []
    _cift, _cift_yer = {}, {}
    def _ciftler(i, lits, k_):
        ls = sorted(lits)
        for a_ in range(len(ls)):
            for b_ in range(a_ + 1, len(ls)):
                p_ = (ls[a_], ls[b_])
                sayac["kavram_bakis"] += 1
                _cift[p_] = _cift.get(p_, 0) + k_
                if k_ > 0:
                    _cift_yer.setdefault(p_, set()).add(i)
                else:
                    _cift_yer[p_].discard(i)
    def _yeniden(lits):
        for j, (l1, l2) in enumerate(_kavram):
            sayac["kavram_bakis"] += 1
            if l1 in lits and l2 in lits:
                lits = (lits - {l1, l2}) | {("k", j, 1)}
        return lits
    def kavram_ekle(m, d):
        lits = _yeniden(frozenset(("x", v, d >> v & 1) for v in range(1, m.bit_length()) if m >> v & 1))
        i = len(_yasak)
        _yasak.append(lits)
        _ciftler(i, lits, 1)
        if len(_yasak) % 100 == 0:
            sayac["kavram_bakis"] += len(_cift)
            p_, c_ = max(_cift.items(), key=lambda e: e[1]) if _cift else (None, 0)
            if c_ >= 2:
                j = len(_kavram)
                _kavram.append(p_)
                sayac["kavram_sayisi"] += 1
                for i2 in list(_cift_yer.get(p_, ())):
                    eski = _yasak[i2]
                    _ciftler(i2, eski, -1)
                    _yasak[i2] = (eski - set(p_)) | {("k", j, 1)}
                    _ciftler(i2, _yasak[i2], 1)
    def _lit_metin(l):
        return ("%s=%d" % (adlar[l[1] - 1], l[2])) if l[0] == "x" else ("k%d=1" % (l[1] + 1))
    def kavramli_hafiza():
        sayac["depo_literal_kavramli"] = sum(len(y) for y in _yasak)
        h2 = {}
        for kad_, h in hafiza.items():
            ag = {}
            for kd_, pv in h["agirlik"].items():
                if not kd_:
                    ag[kd_] = pv
                    continue
                lits = frozenset(("x", no[e.split("=")[0]], int(e.split("=")[1])) for e in kd_.split(","))
                ag[",".join(_lit_metin(l) for l in sorted(_yeniden(lits)))] = pv
            h2[kad_] = {"agirlik": ag, "ilke": sorted(k_ for k_, (d_, y_) in ag.items() if y_ > 0 and d_ <= y_)}
        h2["kavramlar"] = {"k%d" % (j + 1): ",".join(_lit_metin(l) for l in p_) for j, p_ in enumerate(_kavram)}
        return h2

    # Onur 13:55: "3 adımı geçen bir işlem doğrudur. yanlışsa 3 adım önceye döner. ondan önceki cevap adımları kesinleşmiştir."
    # SEÇİM (benim): adım = bir sorunun atanması (düğüm derinliği d). d derinliğindeki düğümün ataması, altındaki arama
    # bu atamadan sonra UC_ADIM atama daha geçtiyse (ulaşılan en derin nokta >= d+1+UC_ADIM) kesinleşir: başka seçeneği denenmez.
    ulas = [0]
    def git(kalan, atama, atanmis, etiket, son, bekleyen, zor=()):
        ust = ulas[0]; ulas[0] = k - len(kalan)
        if YON and son:
            c_ = son[-1]
            kd_ = (kmask[c_], atama & kmask[c_], c_)
            if not yon_inis[0]:
                yon_inis[0] = True
                yon_bas[0] = kd_
            yon_son[0] = kd_
        try:
            r_ = _git(kalan, atama, atanmis, etiket, son, bekleyen, zor)
            if YON and yon_inis[0] and yon_bas[0] is not None:
                yon_hafiza[0] = (yon_bas[0], yon_son[0], "cozum" if r_[0] else "takildi")
                yon_inis[0] = False
                sayac["yon_kayit_" + yon_hafiza[0][2]] += 1
                b_ = len(koord(yon_bas[0][0], yon_bas[0][1])) + len(koord(yon_son[0][0], yon_son[0][1])) + 1
                if b_ > sayac["yon_hafiza_bayt_max"]:
                    sayac["yon_hafiza_bayt_max"] = b_
            return r_
        finally:
            ulas[0] = max(ust, ulas[0])
    taban = [10 ** 9]
    yon_inis, yon_bas, yon_son, yon_hafiza = [False], [None], [None], [None]
    def _kesin_mi(d):
        if UC_ADIM and ulas[0] - d >= UC_ADIM + 1:
            if UC_UZAT:
                # Onur 17:11 "26 adım daha döner". SEÇİM (bizim): kesinleşmiş düğüme çıkmaz gelince bu düğüm ve üstündeki
                # 25 düğüm (26 adım) açılır, kalan seçenekleri sırayla denenir; açılan düğüm sonra kapanmaz. En başa (derinlik 0)
                # gelinip orası da tükenirse dönülecek adım kalmaz: arama biter, cevap "çözümsüz" (17:51'deki gibi).
                if d < taban[0]:
                    taban[0] = max(0, d - UC_ADIM + 1)
                    sayac["uzatma"] += 1
                    sayac["uzatma_d%03d" % d] += 1
                return
            sayac["kesin_bitti"] += 1
            sayac["kesin_bitti_derinlik"] = d
            raise Kesinlesti()
    def _git(kalan, atama, atanmis, etiket, son, bekleyen, zor=()):
        sayac["adim"] += 1
        if PAYLAS is not None:
            PAYLAS.sira()
            for m_, d_ in PAYLAS.al():
                sayac["paylas_gelen"] += 1
                sayac["paylas_bakis"] += 1  # gelen yanlışın kendi yanlışlarında aranması
                if (m_, d_) in gorulen:
                    sayac["paylas_zaten_vardi"] += 1
                    continue
                gorulen.add((m_, d_))
                y0 = len(Y)
                k0 = sayac["izle_kurulum"]
                izle_kur(m_, d_, atanmis)
                sayac["paylas_izle_kurulum"] += sayac["izle_kurulum"] - k0
                if len(Y) > y0:
                    disari.add(y0)
                    sayac["paylas_alinan"] += 1
        sayac["d%03d" % (k - len(kalan))] += 1  # açık kutu: derinliğe göre düğüm sayısı (ölçüm)
        _der = k - len(kalan)
        _on = (10 * _der) // k
        def _cik(tur):
            sayac["G_" + tur] += 1
            sayac["G_%s_r%d" % (tur, _on)] += 1
            sayac["G_%s_dertop" % tur] += _der
            atla[0] = 0
        atanmis_g[0] = atanmis
        # Onur: "Atlanması değil=>daha hızlı. çünkü biliniyor"; "gereksiz olanları tekrar ettirmeyiz"
        for c in son:
            if anlik or tumce_zor:
                saat[0] += 1
                zaman[c] = saat[0]
                cm = kmask[c]
                kalsin, catisan, birim = [], [], []
                for i in izleyen[c]:
                    if i < n_tz:
                        sayac["tumce_izle_bakis"] += 1
                    else:
                        sayac["ilke_bakis"] += 1
                        sayac["anlik_bakis"] += 1
                    m, d, qs = Y[i]
                    if atama & m & cm != d & cm:
                        kalsin.append(i)
                        continue
                    w1, w2 = W[i]
                    oteki = w2 if w1 == c else w1
                    yeni = None
                    for q in qs:
                        if q == c or q == oteki:
                            continue
                        if i < n_tz:
                            sayac["tumce_izle_bakis"] += 1
                        else:
                            sayac["ilke_bakis"] += 1
                            sayac["anlik_tasima_bakis"] += 1
                        qm = kmask[q]
                        if not atanmis & qm or atama & m & qm != d & qm:
                            yeni = q
                            break
                    if yeni is not None:
                        W[i] = [yeni, oteki]
                        izleyen[yeni].append(i)
                        sayac["anlik_tasinan"] += 1
                        continue
                    kalsin.append(i)
                    om = kmask[oteki]
                    if not atanmis & om:
                        if i >= n_tz and ilke_zorsuz:
                            continue
                        birim.append((i, oteki))
                    elif atama & m & om == d & om:
                        catisan.append(i)
                izleyen[c] = kalsin
                if disari:
                    sayac["paylas_zorladi"] += sum(1 for i, _ in birim if i in disari)
                    if catisan and min(catisan) in disari:
                        sayac["paylas_kapatti"] += 1
                sayac["zorunlu_bulunan"] += len(birim)
                sayac["zorunlu_bulunan_tumce"] += sum(1 for i, _ in birim if i < n_tz)
                if catisan:
                    if min(catisan) < n_tz:
                        sayac["tumceden_kapanan"] += 1
                        _cik("izle_tumce")
                    else:
                        _cik("izle_ilke")
                    sayac["ilkeden_kapanan"] += 1
                    return False, Y[min(catisan)][0]
                for i, q in sorted(birim):
                    zor = zor + ((q, Y[i][0], Y[i][1], i < n_tz),)
                if anlik:
                    continue
            if yalin:
                for m, d in dizin_y[kkume[c]]:
                    sayac["ilke_bakis"] += 1
                    if atanmis & m == m and atama & m == d:
                        sayac["ilkeden_kapanan"] += 1
                        return False, m
                continue
            if ilkesiz:
                continue
            if dizinli:
                for m, ds in idx[c].items():
                    sayac["ilke_bakis"] += 1
                    if atanmis & m == m and atama & m in ds:
                        sayac["ilkeden_kapanan"] += 1
                        return False, m
                continue
            if silme:
                kaynak = dizin_s[c]
            elif ilke_of:
                kaynak = [e for il in soru_ilke[c] for e in ilke_dizin[il]]
            else:
                kaynak = dizin_k[c] if "dagitik" in EKLER else dizin[c]
            for m, d in kaynak:
                sayac["ilke_bakis"] += 1
                if BUTCE is not None and sayac["tumce"] + sayac["ilke_bakis"] > BUTCE:
                    raise ButceDoldu()
                if zorlu and atanmis & m != m:
                    acik = m & ~atanmis
                    if atama & m & atanmis == d & atanmis:
                        v = (acik & -acik).bit_length() - 1
                        q = qof[v]
                        if acik & ~kmask[q] == 0:
                            sayac["zorunlu_bulunan"] += 1
                            zor = zor + ((q, m, d),)
                    continue
                if atanmis & m == m and atama & m == d:
                    sayac["ilkeden_kapanan"] += 1
                    if silme:
                        p_ = puan_s[(m, d)]
                        p_[0] += DOGRU_PUAN
                        sayac["dogru_puanlanan"] += 1
                        puanla(yazan_s[(m, d)], koord(m, d), DOGRU_PUAN)
                        if p_[0] > p_[1]:
                            for cc in range(k):
                                if m & kmask[cc]:
                                    dizin_s[cc].pop((m, d), None)
                            canli[0] -= 1
                            sayac["silinen_yanlis"] += 1
                    return False, m
        if not kalan:
            sonuc["atama"] = atama
            return True, 0
        neden = 0
        if zorlu and zor:
            q = zor[0][0]
            benim = [(e[1], e[2]) for e in zor if e[0] == q]
            if any(len(e) > 3 and e[3] for e in zor if e[0] == q):
                sayac["zorunlu_dugum_tumce"] += 1
            else:
                sayac["zorunlu_dugum_ilke"] += 1
            zor_kalan = tuple(e for e in zor if e[0] != q)
            bek = tuple(b for b in bekleyen if b[0] != q)
            gm = kmask[q]
            at_simdi[0] = atanmis
            ok, kes = soru(q, atama, etiket)
            for i in kes:
                neden |= tmask[i]
            secenek = []
            for o, r in ok:
                d_o = sum(1 << v for j, v in enumerate(kvar[q]) if o >> j & 1)
                cik = [m for m, d in benim if (d_o & m & gm) == (d & gm)]
                if cik:
                    neden |= cik[0]
                    sayac["zorunlu_cikan"] += 1
                else:
                    secenek.append((o, r))
            neden &= ~gm
            sayac["zorunlu_dugum"] += 1
            if len(secenek) == 1:
                sayac["zorunlu_tek"] += 1
            if not secenek:
                _cik("zorunlu_bos")
                sayac["zorunlu_bos"] += 1
                sayac["cikmaz"] += 1
                neden = kisalt(neden, atama)
                yaz(q, neden, atama & neden, atanmis)
                if yeniden:
                    yeniden_basla(neden)
                sayac["geri"] += 1
                return False, neden
            sira = orta_yol(q, secenek, atama) if len(secenek) > 1 else [secenek[0][0]]
            rmap = dict(secenek)
            for o in sira:
                ye, ylab = rmap[o]
                sayac["P_cocuk_zorunlu"] += 1
                r2, alt = git(kalan - {q}, ye, atanmis | gm, ylab, (q,), bek, zor_kalan)
                if r2:
                    return True, 0
                _kesin_mi(_der)
                if not alt & gm and not yeniden and not atlamasiz:
                    sayac["ilkeden_kapanan_geri"] += 1
                    sayac["G_atlayan_zorunlu"] += 1
                    atla[0] += 1
                    return False, alt
                sayac["A_%02d" % min(atla[0], 99)] += 1
                sayac["A_top"] += atla[0]
                atla[0] = 0
                neden |= alt & ~gm
            _cik("zorunlu_bitti")
            neden = kisalt(neden, atama)
            yaz(q, neden, atama & neden, atanmis)
            if yeniden:
                yeniden_basla(neden)
            sayac["geri"] += 1
            return False, neden
        if not bekleyen:
            # Onur: "aynı anda ... girdi=>çıktı=>girdi"; 12:32 "Eş zamanlılık": 5 soru aynı girdiye karşı hesaplanır.
            bekleyen = []
            for c in paylastir(kalan, son, atama):
                at_simdi[0] = atanmis
                ok, kes = soru(c, atama, etiket)
                if not ok:
                    _cik("soru_cikmaz_%d" % len(bekleyen))
                    sayac["cikmaz"] += 1
                    for i in kes:
                        neden |= tmask[i]
                    neden &= ~kmask[c]
                    if "es_soru" in EKLER:
                        yeni = es_bakis(c, 0, atama, atanmis, kes) if not onarimda[0] else None
                        if yeni is not None:
                            sayac["onarim"] += 1
                            onarimda[0] = True
                            try:
                                r_on, _ = git(kalan, yeni, atanmis, etiket, (c,), ())
                            finally:
                                onarimda[0] = False
                            if r_on:
                                sayac["onarim_basari"] += 1
                                return True, 0
                        yeni = None
                    elif "kume_bakis" in EKLER:
                        yeni = kume_bakis(c, kes, atama, atanmis)
                    elif "bakis" in EKLER or "bakis_olc" in EKLER:
                        yeni = bakis(c, kes, atama, atanmis, etiket)
                    else:
                        yeni = None
                    if yeni is not None and "kume_bakis" in EKLER and not onarimda[0]:
                        sayac["onarim"] += 1
                        onarimda[0] = True
                        try:
                            r_on, _ = git(kalan, yeni, atanmis, etiket, (c,), ())
                        finally:
                            onarimda[0] = False
                        if r_on:
                            sayac["onarim_basari"] += 1
                            return True, 0
                    if yeni is not None and "bakis" in EKLER and not onarimda[0]:
                        # SEÇİM: bulunan yeni bakışla (bir suçlu değişken çevrilmiş atama) arama bu düğümden bir kez
                        # yeniden denenir; onarım içinde yeni onarım açılmaz. Başarısızsa her zamanki gibi geri dönülür.
                        sayac["onarim"] += 1
                        onarimda[0] = True
                        try:
                            r_on, _ = git(kalan, yeni, atanmis, etiket, (c,), ())
                        finally:
                            onarimda[0] = False
                        if r_on:
                            sayac["onarim_basari"] += 1
                            return True, 0
                    neden = kisalt(neden, atama)
                    yaz(c, neden, atama & neden, atanmis)
                    if yeniden:
                        yeniden_basla(neden)
                    sayac["geri"] += 1
                    return False, neden
                km = 0
                for i in kes:
                    km |= tmask[i]
                bekleyen.append((c, orta_yol(c, ok, atama), km))
            bekleyen = tuple(bekleyen)
        # Onur: "biri diğerine aktarılarak ... sıralı ama değil". SEÇİM: seçimler sırayla aktarılır, yeniden denetlenir.
        c, sec, km = bekleyen[0]
        gm = kmask[c]
        neden |= km & ~gm
        cocuk = False
        cocuk_ = False
        for o in sec:
            at_simdi[0] = atanmis
            r, i = gecer(c, o, atama, etiket)
            if not r:
                neden |= tmask[i] & ~gm
                continue
            ye, ylab = r
            cocuk_ = True
            sayac["P_cocuk_parti"] += 1
            r2, alt = git(kalan - {c}, ye, atanmis | gm, ylab, (c,), bekleyen[1:], zor)
            if r2:
                return True, 0
            _kesin_mi(_der)
            if yalin:
                cocuk = True
                continue
            # Onur: "Geriye dönüş kalsın"; "Kural=>tekrar yok". SEÇİM: alt yolun yanlışı bu soruya dokunmuyorsa
            # şu anki atama ilkede zaten yanlış; başka seçenekle aynı çıkmaza girilmez.
            if not alt & gm and not yeniden and not atlamasiz:
                sayac["ilkeden_kapanan_geri"] += 1
                sayac["G_atlayan_parti"] += 1
                atla[0] += 1
                return False, alt
            sayac["A_%02d" % min(atla[0], 99)] += 1
            sayac["A_top"] += atla[0]
            atla[0] = 0
            neden |= alt & ~gm
        if "es_dugum" in EKLER and not onarimda[0]:
            yeni = es_bakis(c, neden, atama, atanmis, None)
            if yeni is not None:
                sayac["onarim"] += 1
                onarimda[0] = True
                try:
                    r_on, _ = git(kalan, yeni, atanmis, etiket, (c,), ())
                finally:
                    onarimda[0] = False
                if r_on:
                    sayac["onarim_basari"] += 1
                    return True, 0
        if yalin and cocuk:
            neden = atanmis
        _cik(("parti_bitti_%d" % len(bekleyen)) if cocuk_ else ("parti_bos_%d" % len(bekleyen)))
        neden = kisalt(neden, atama)
        yaz(c, neden, atama & neden, atanmis)
        if yeniden:
            yeniden_basla(neden)
        sayac["geri"] += 1
        return False, neden

    # Onur 18 Ara 02:34 "işlem hatası kaydedilir. ve soru tekrar çözümlenir. =>hatadan önce"; "Geri dönüş yok / Israr var";
    # 02:35 "Ve dogru yapıldugunda yanlıs silinir" (EKLER=israr; silme ile birlikte EKLER=israr_sil).
    # SEÇİM (nasıl yapıldığı benim): arama özyinelemeli değil, düz ilerler; geri dönülüp aradaki adımlar yeniden
    # çözülmez. Bir sorunun hiçbir seçeneği tümceleri ve kayıtlı yanlışları geçmezse çıkmazdır: neden (geçmeyen
    # tümcelerin ve kapatan yanlışların, soru dışındaki değişkenleri ve değerleri) yanlış olarak yazılır. "Hatadan önce"
    # = nedendeki sorulardan en son atanmış olanı (hatayı yapan seçim). Yalnız o soru açılır ve kayıtlı yanlışlar okunarak
    # yeniden çözülür; öteki atamalar yerinde kalır. Yeniden çözülen sorunun da hiçbir seçeneği geçmezse bu yeni bir
    # çıkmazdır ve aynı kuralla işlenir (yeniden_cozulen_bos sayılır). Neden boşsa çözüm yok. Silme (israr_sil): bir soru
    # geçen bir değerle atanınca ("doğru yapıldı"), o soruyu başka değerle içeren ve o sorunun kendisini düzeltmek için
    # yazılmamış yanlışlar silinir (dynamic backtracking kuralı, Ginsberg 1993). zorunlu/anlik izleme bu kipte yok;
    # soru sırası paylastir ile, tek tek.
    israr = "israr" in EKLER or "israr_sil" in EKLER
    israr_sil = "israr_sil" in EKLER

    def israr_coz():
        atama = 0
        atanmis = 0
        zamanq = {}
        t = 0
        yan = {}
        soru_yan = [dict() for _ in range(k)]
        acilan = set()

        def etiket_kur(at):
            e = tuple(((), 1) for _ in range(K))
            for c_ in range(k):
                if at & kmask[c_]:
                    e = ekle(e, c_)
            return e

        etiket = etiket_kur(0)
        kalan = set(range(k))
        sonraki = None
        while True:
            if not kalan:
                sonuc["atama"] = atama
                return True
            if sonraki is not None and sonraki in kalan:
                q = sonraki
            else:
                q = paylastir(frozenset(kalan), (), atama)[0]
            sonraki = None
            sayac["adim"] += 1
            atanmis_g[0] = atanmis
            at_simdi[0] = atanmis
            ok, kes = soru(q, atama, etiket)
            neden = 0
            for i in kes:
                neden |= tmask[i]
            gm = kmask[q]
            sira = orta_yol(q, ok, atama) if ok else []
            rmap = dict(ok)
            secilen = None
            for o in sira:
                ye, ylab = rmap[o]
                at2 = atanmis | gm
                kapandi = None
                for (m, d) in soru_yan[q]:
                    sayac["ilke_bakis"] += 1
                    if at2 & m == m and ye & m == d:
                        kapandi = m
                        break
                if kapandi is not None:
                    neden |= kapandi
                    sayac["ilkeden_kapanan"] += 1
                    continue
                secilen = (ye, ylab)
                break
            if secilen is not None:
                atama, etiket = secilen
                atanmis |= gm
                t += 1
                zamanq[q] = t
                kalan.discard(q)
                acilan.discard(q)
                if israr_sil:
                    for md in list(soru_yan[q]):
                        sayac["ilke_bakis"] += 1
                        m, d = md
                        if yan[md] != q and d & m & gm != atama & m & gm:
                            for c_ in range(k):
                                if m & kmask[c_]:
                                    soru_yan[c_].pop(md, None)
                            del yan[md]
                            sayac["silinen_yanlis"] += 1
                continue
            neden &= ~gm
            sayac["cikmaz"] += 1
            if q in acilan:
                sayac["yeniden_cozulen_bos"] += 1
            if neden == 0:
                return False
            d_ = atama & neden
            if (neden, d_) in yan:
                raise RuntimeError("ilerlemesiz israr")
            yaz(q, neden, d_)
            c = max((c_ for c_ in zamanq if neden & kmask[c_]), key=lambda c_: zamanq[c_])
            yan[(neden, d_)] = c
            for c_ in range(k):
                if neden & kmask[c_]:
                    soru_yan[c_][(neden, d_)] = None
            sayac["ilke_boyu_max"] = max(sayac["ilke_boyu_max"], len(yan))
            atama &= ~kmask[c]
            atanmis &= ~kmask[c]
            del zamanq[c]
            kalan.add(c)
            acilan.add(c)
            etiket = etiket_kur(atanmis)
            sayac["yeniden_cozum"] += 1
            sonraki = c

    bos = tuple(((), 1) for _ in range(K))
    if israr:
        r = israr_coz()
    elif yeniden:
        while True:
            yazilan_once[0] = sayac["yazilan_yanlis"]
            tekrar_once[0] = sayac.get("tekrar_eden_yanlis", 0)
            try:
                r, _ = git(frozenset(range(k)), 0, 0, bos, (), ())
                break
            except Yeniden:
                sayac["yeniden"] += 1
            except CozumYok:
                r = False
                break
    else:
        try:
            r, _ = git(frozenset(range(k)), 0, 0, bos, (), ())
        except Kesinlesti:
            r = False  # SEÇİM (benim): 3 adımlık geri dönüş tükenirse bu vektör "çözümsüz" der.
            if UC_BILMIYORUM:
                # Onur 17:29 "modül çelişki bulamıyor? o halde olması gereken bilmiyorum". Okuma (bizim): kesinleşme bir
                # seçeneği kestiyse ve pencere tükendiyse cevap "bilmiyorum"; "çözümsüz" yalnız hiçbir seçenek kesilmeden her şey denenince.
                return "BILMIYORUM", None, hafiza, None
    sayac["depo_yanlis"] = len(gorulen)
    sayac["depo_literal"] = sum(bin(m_).count("1") for (m_, d_) in gorulen)
    model = None
    if r:
        a = sonuc["atama"]
        model = {adlar[v - 1]: bool(a >> v & 1) for v in range(1, nv + 1)}
        # Sürüm-b: "işlem kaydedilmesin, sonuç kaydedilsin". SEÇİM: koordinat = konu kümesinin değişkenleri ve değerleri.
        for ki, vs in enumerate(kumeler):
            m = sum(1 << v for v in vs)
            puanla(ki, koord(m, a & m), DOGRU_PUAN)
        # açık kutu (ölçüm): yazılmış yanlışlardan kaçının koordinatı bulunan çözümün içinde (sonda doğru eşleşmesi)
        sayac["sonda_cozumde_yanlis"] = sum(1 for (m, d) in gorulen if a & m == d)
    if silme:
        sayac["ilke_boyu_son"] = canli[0]
    if kavram_ac:
        hafiza = kavramli_hafiza()
    return ("SAT" if r else "UNSAT"), model, hafiza, ozet


# ---------------------------------------------------------------- giriş noktası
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
        for alan, tanim in sema.get("properties", {}).items():
            if alan not in nesne and "default" in tanim:
                nesne[alan] = tanim["default"]
        try:
            sonuc = zincirleri_dogrula(nesne)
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
