"""Ortak tablo yardımcıları (fabrika, sürüm 0.1.0).

Tablo sözleşmesi: {"columns": [ad, ...], "rows": [[metin, ...], ...]}. Sütun adları boş değil ve benzersiz,
her satır başlık genişliğinde. Ondalık metin: ^-?[0-9]{1,32}(\\.[0-9]{1,8})?$ ; hesap kesin (Fraction ya da
100 basamaklı Decimal bağlamı), yuvarlama yalnız açıkça istenen yerde. Bu dosya tablo paketlerinin
tool/main.py dosyasına aynen gömülür; değişirse onu gömen paketler yeni sürüm alır.
"""
import re as _re
from decimal import (ROUND_HALF_EVEN, ROUND_HALF_UP, Context, Decimal, DivisionByZero, InvalidOperation,
                     Overflow)

ONDALIK_DESENI = _re.compile(r"-?[0-9]{1,32}(?:\.[0-9]{1,8})?")
KURALLAR = {"half_up": ROUND_HALF_UP, "half_even": ROUND_HALF_EVEN}
BAGLAM = Context(prec=100, rounding=ROUND_HALF_EVEN, Emin=-999999, Emax=999999,
                 traps=[InvalidOperation, DivisionByZero, Overflow])


def tablo_ac(tablo):
    """(sütunlar, satırlar); başlık ya da satır genişliği kurala uymazsa ValueError."""
    sutunlar = list(tablo["columns"])
    if not sutunlar or len(set(sutunlar)) != len(sutunlar) or any(not ad for ad in sutunlar):
        raise ValueError("gecersiz basliklar")
    satirlar = [list(satir) for satir in tablo["rows"]]
    if any(len(satir) != len(sutunlar) for satir in satirlar):
        raise ValueError("satir genisligi")
    return sutunlar, satirlar


def sutun_yeri(sutunlar, ad):
    if ad not in sutunlar:
        raise ValueError("bilinmeyen sutun")
    return sutunlar.index(ad)


def yeni_sutun(sutunlar, ad):
    if ad in sutunlar:
        raise ValueError("sutun zaten var")


def ondalik(metin):
    if not isinstance(metin, str) or not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("ondalik degil")
    return Decimal(metin)


def ondalik_yaz(deger):
    """Decimal → metin; -0 yazılmaz, 32 tam / 8 kesir basamağını aşan sonuç ValueError."""
    if deger.is_zero():
        deger = deger.copy_abs()
    metin = format(deger, "f")
    if not ONDALIK_DESENI.fullmatch(metin):
        raise ValueError("aralik disi")
    return metin


def yuvarla(deger, basamak, kural):
    return deger.quantize(Decimal(1).scaleb(-basamak), rounding=KURALLAR[kural], context=BAGLAM)


import re as _svgl_re
from fractions import Fraction as _SvglKesir

_SVGL_DEGER_DESENI = _svgl_re.compile(r"-?[0-9]{1,15}(\.[0-9]{1,8})?")
_SVGL_ALANLAR = {"table", "label_column", "value_column", "title", "width", "height"}


def _svgl_tam_sayi(deger, en_az, en_cok):
    if isinstance(deger, bool) or not isinstance(deger, int) or not en_az <= deger <= en_cok:
        raise ValueError("tam sayi alani")
    return deger


def _svgl_istek_denetle(request):
    if not isinstance(request, dict) or set(request) != _SVGL_ALANLAR:
        raise ValueError("istek alanlari")
    tablo = request["table"]
    if not isinstance(tablo, dict) or set(tablo) != {"columns", "rows"}:
        raise ValueError("tablo alanlari")
    if not isinstance(tablo["columns"], list) or not all(isinstance(ad, str) for ad in tablo["columns"]):
        raise ValueError("tablo basliklari")
    if not isinstance(tablo["rows"], list) or not all(
            isinstance(satir, list) and all(isinstance(h, str) for h in satir) for satir in tablo["rows"]):
        raise ValueError("tablo satirlari")
    if not 1 <= len(tablo["rows"]) <= 200:
        raise ValueError("satir sayisi")
    for alan in ("label_column", "value_column"):
        if not isinstance(request[alan], str):
            raise ValueError("sutun adi")
    if request["label_column"] == request["value_column"]:
        raise ValueError("ayni sutun")
    baslik = request["title"]
    if not isinstance(baslik, str) or len(baslik) > 200:
        raise ValueError("title")
    _svgl_tam_sayi(request["width"], 200, 2000)
    _svgl_tam_sayi(request["height"], 150, 2000)


def _svgl_sayi(deger):
    """Kesin değer → ⌊x·100 + ½⌋ / 100; sondaki sıfırlar ve gereksiz nokta atılır, -0 yazılmaz."""
    kaydir = _SvglKesir(deger) * 100 + _SvglKesir(1, 2)
    n = kaydir.numerator // kaydir.denominator
    if n == 0:
        return "0"
    isaret = "-" if n < 0 else ""
    tam, kesir = divmod(abs(n), 100)
    if kesir == 0:
        return f"{isaret}{tam}"
    return f"{isaret}{tam}.{kesir:02d}".rstrip("0")


def _svgl_kacis(metin):
    return metin.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def perform(request):
    _svgl_istek_denetle(request)
    sutunlar, satirlar = tablo_ac(request["table"])
    etiket_yeri = sutun_yeri(sutunlar, request["label_column"])
    deger_yeri = sutun_yeri(sutunlar, request["value_column"])
    degerler = []
    for satir in satirlar:
        hucre = satir[deger_yeri]
        if not _SVGL_DEGER_DESENI.fullmatch(hucre):
            raise ValueError("deger ondalik degil")
        degerler.append(_SvglKesir(hucre))
    w, h_ = request["width"], request["height"]
    sol, ust = 60, 40
    pw, ph = w - 80, h_ - 90
    n = len(satirlar)
    mn, mx = min(degerler), max(degerler)
    noktalar = []
    for i, v in enumerate(degerler):
        x = sol + _SvglKesir(pw, 2) if n == 1 else sol + _SvglKesir(i * pw, n - 1)
        y = ust + _SvglKesir(ph, 2) if mx == mn else ust + ph - ph * (v - mn) / (mx - mn)
        noktalar.append((_svgl_sayi(x), _svgl_sayi(y)))
    sy = _svgl_sayi
    cizgi = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{sy(w)}" height="{sy(h_)}" viewBox="0 0 {sy(w)} {sy(h_)}">',
             f'<rect x="0" y="0" width="{sy(w)}" height="{sy(h_)}" fill="#ffffff"/>']
    if request["title"]:
        cizgi.append(f'<text x="{sy(_SvglKesir(w, 2))}" y="24" text-anchor="middle" font-family="sans-serif" '
                     f'font-size="16">{_svgl_kacis(request["title"])}</text>')
    cizgi.append(f'<line x1="{sy(sol)}" y1="{sy(ust + ph)}" x2="{sy(sol + pw)}" y2="{sy(ust + ph)}" '
                 f'stroke="#333333" stroke-width="1"/>')
    cizgi.append('<polyline points="' + " ".join(f"{x},{y}" for x, y in noktalar) +
                 '" fill="none" stroke="#4c78a8" stroke-width="2"/>')
    for (x, y), satir in zip(noktalar, satirlar):
        cizgi.append(f'<circle cx="{x}" cy="{y}" r="3" fill="#4c78a8"/>')
        cizgi.append(f'<text x="{x}" y="{sy(h_ - 30)}" text-anchor="middle" font-family="sans-serif" '
                     f'font-size="12">{_svgl_kacis(satir[etiket_yeri])}</text>')
    cizgi.append("</svg>")
    return {"svg": "".join(c + "\n" for c in cizgi)}


"""Ortak sözleşme katmanı (Standart v3.0.0 §5.1, §5.2): runner ve paket sarmalayıcısı aynı metni kullanır.

- json_coz: json.loads ile aynı kabul kümesi (UTF-8 metin, BOM yok, yinelenen anahtar yok,
  NaN/Infinity yok), ama iç içelik derinliğinden bağımsız; özyineleme yok, Python sürümüne bağlı eşik yok.
- jcs: RFC 8785 gösterimi; skalerler rfc8785 kütüphanesiyle, kaplar yığınla yazılır. Aralık dışı
  tamsayı, sonlu olmayan sayı ve eşsiz vekil içeren metin ValueError verir.
- Dogrulayici: Draft 2020-12; `pattern`, `patternProperties` ve `additionalProperties` desenleri
  ECMA-262 (u bayrağı) anlamıyla eşlenir. Python `re` farkı (örneğin `$` sondaki LF'den önce de
  eşleşir) burada kapanır.
Bu dosya paketlerin tool/main.py içine aynen gömülür; değişirse paketler yeni sürüm alır.
"""
import json
import re

import jsonschema


class JsonListe(list):
    """Doğrulama iletileri derin değerin tamamını yazmasın diye kısa gösterimli liste."""
    __slots__ = ()

    def __repr__(self):
        return "[...]"


class JsonNesne(dict):
    """Doğrulama iletileri derin değerin tamamını yazmasın diye kısa gösterimli nesne."""
    __slots__ = ()

    def __repr__(self):
        return "{...}"


_BOSLUK = re.compile(r"[ \t\n\r]*")
_SAYI = re.compile(r"-?(?:0|[1-9][0-9]*)(\.[0-9]+)?([eE][-+]?[0-9]+)?")
_METIN = json.decoder.scanstring


def json_coz(metin):
    """Tek JSON değeri; hata ValueError. Kaplar JsonListe/JsonNesne olarak döner."""
    uzunluk = len(metin)
    i = _BOSLUK.match(metin, 0).end()
    kok = []
    yigin = []  # [kap, bekleyen_anahtar]
    while True:
        if i >= uzunluk:
            raise ValueError("eksik değer")
        c = metin[i]
        if c == "{":
            i = _BOSLUK.match(metin, i + 1).end()
            if i < uzunluk and metin[i] == "}":
                deger, i = JsonNesne(), i + 1
            else:
                if i >= uzunluk or metin[i] != '"':
                    raise ValueError("anahtar bekleniyor")
                anahtar, i = _METIN(metin, i + 1, True)
                i = _BOSLUK.match(metin, i).end()
                if i >= uzunluk or metin[i] != ":":
                    raise ValueError("':' bekleniyor")
                i = _BOSLUK.match(metin, i + 1).end()
                yigin.append([JsonNesne(), anahtar])
                continue
        elif c == "[":
            i = _BOSLUK.match(metin, i + 1).end()
            if i < uzunluk and metin[i] == "]":
                deger, i = JsonListe(), i + 1
            else:
                yigin.append([JsonListe(), None])
                continue
        elif c == '"':
            deger, i = _METIN(metin, i + 1, True)
        elif metin.startswith("true", i):
            deger, i = True, i + 4
        elif metin.startswith("false", i):
            deger, i = False, i + 5
        elif metin.startswith("null", i):
            deger, i = None, i + 4
        else:
            eslesme = _SAYI.match(metin, i)
            if eslesme is None:
                raise ValueError("değer bekleniyor")
            sayi = eslesme.group()
            deger = float(sayi) if eslesme.group(1) or eslesme.group(2) else int(sayi)
            i = eslesme.end()
        # Tamamlanan değeri üst kaba yerleştir; kapanan kaplar zincirleme yukarı taşınır.
        while True:
            if not yigin:
                i = _BOSLUK.match(metin, i).end()
                if i != uzunluk:
                    raise ValueError("fazladan veri")
                kok.append(deger)
                return kok[0]
            kap, anahtar = yigin[-1]
            if anahtar is None:
                kap.append(deger)
            else:
                if anahtar in kap:
                    raise ValueError("yinelenen anahtar")
                kap[anahtar] = deger
            i = _BOSLUK.match(metin, i).end()
            if i >= uzunluk:
                raise ValueError("kapanış bekleniyor")
            c = metin[i]
            if c == ",":
                i = _BOSLUK.match(metin, i + 1).end()
                if anahtar is not None:
                    if i >= uzunluk or metin[i] != '"':
                        raise ValueError("anahtar bekleniyor")
                    yigin[-1][1], i = _METIN(metin, i + 1, True)
                    i = _BOSLUK.match(metin, i).end()
                    if i >= uzunluk or metin[i] != ":":
                        raise ValueError("':' bekleniyor")
                    i = _BOSLUK.match(metin, i + 1).end()
                break
            if c == ("]" if anahtar is None else "}"):
                yigin.pop()
                deger, i = kap, i + 1
                continue
            raise ValueError("ayraç bekleniyor")


def jcs(deger):
    """RFC 8785 baytları (rfc8785.dumps ile aynı), yığınla."""
    import rfc8785
    parcalar = []
    yigin = [deger]
    while yigin:
        x = yigin.pop()
        if isinstance(x, bytes):
            parcalar.append(x)
        elif isinstance(x, (list, tuple)):
            if not x:
                parcalar.append(b"[]")
                continue
            yigin.append(b"]")
            for sira in range(len(x) - 1, -1, -1):
                yigin.append(x[sira])
                if sira:
                    yigin.append(b",")
            parcalar.append(b"[")
        elif isinstance(x, dict):
            if not x:
                parcalar.append(b"{}")
                continue
            for anahtar in x:
                if not isinstance(anahtar, str):
                    raise ValueError("anahtar metin değil")
            sirali = sorted(x.items(), key=lambda kv: kv[0].encode("utf-16be"))
            yigin.append(b"}")
            for sira in range(len(sirali) - 1, -1, -1):
                anahtar, alt = sirali[sira]
                yigin.append(alt)
                yigin.append(rfc8785.dumps(anahtar) + b":")
                if sira:
                    yigin.append(b",")
            parcalar.append(b"{")
        else:
            parcalar.append(rfc8785.dumps(x))
    return b"".join(parcalar)


# ---- ECMA-262 (u bayrağı) desenini Python re'ye çevirme -------------------------------------

_ECMA_BOSLUK = [(0x09, 0x0D), (0x20, 0x20), (0xA0, 0xA0), (0x1680, 0x1680), (0x2000, 0x200A),
                (0x2028, 0x2029), (0x202F, 0x202F), (0x205F, 0x205F), (0x3000, 0x3000),
                (0xFEFF, 0xFEFF)]
_SOZDIZIMI = set("^$\\.*+?()[]{}|/")
_DENETIM = {"t": 9, "n": 10, "v": 11, "f": 12, "r": 13}
_ONBES = "0123456789abcdefABCDEF"


def _kod(n):
    return "\\U%08x" % n


def _araliklar(liste):
    return "".join(_kod(a) if a == b else _kod(a) + "-" + _kod(b) for a, b in liste)


_BOSLUK_SINIFI = _araliklar(_ECMA_BOSLUK)


class _Ceviri:
    def __init__(self, desen):
        self.d = desen
        self.i = 0

    def hata(self):
        raise ValueError("desteklenmeyen ECMA-262 deseni: %r" % self.d)

    def onbes(self, adet):
        parca = self.d[self.i:self.i + adet]
        if len(parca) != adet or any(ch not in _ONBES for ch in parca):
            self.hata()
        self.i += adet
        return int(parca, 16)

    def kacis_karakteri(self, ch, sinifta):
        """`\\` sonrası tek karakterlik kaçış; kod noktası döner ya da hata."""
        if ch in _DENETIM:
            return _DENETIM[ch]
        if ch == "0":
            if self.i < len(self.d) and self.d[self.i].isdigit():
                self.hata()
            return 0
        if ch == "c":
            if self.i < len(self.d) and ("a" <= self.d[self.i].lower() <= "z"):
                self.i += 1
                return ord(self.d[self.i - 1]) % 32
            self.hata()
        if ch == "x":
            return self.onbes(2)
        if ch == "u":
            if self.d.startswith("{", self.i):
                son = self.d.find("}", self.i)
                parca = self.d[self.i + 1:son] if son > self.i else ""
                if not parca or any(c not in _ONBES for c in parca) or int(parca, 16) > 0x10FFFF:
                    self.hata()
                self.i = son + 1
                return int(parca, 16)
            ust = self.onbes(4)
            if 0xD800 <= ust <= 0xDBFF and self.d.startswith("\\u", self.i):
                kayit = self.i
                self.i += 2
                try:
                    alt = self.onbes(4)
                except ValueError:
                    alt = None
                if alt is not None and 0xDC00 <= alt <= 0xDFFF:
                    return 0x10000 + ((ust - 0xD800) << 10) + (alt - 0xDC00)
                self.i = kayit
            return ust
        if ch in _SOZDIZIMI or (sinifta and ch == "-"):
            return ord(ch)
        if sinifta and ch == "b":
            return 8
        self.hata()

    def sinif(self):
        olumsuz = self.d.startswith("^", self.i)
        if olumsuz:
            self.i += 1
        icerik = []
        bosluk_disi = False
        ogeler = []  # ("k", kod) ya da ("s", python_parcasi)
        while True:
            if self.i >= len(self.d):
                self.hata()
            ch = self.d[self.i]
            self.i += 1
            if ch == "]":
                break
            if ch == "\\":
                if self.i >= len(self.d):
                    self.hata()
                e = self.d[self.i]
                self.i += 1
                if e == "d":
                    ogeler.append(("s", "0-9"))
                elif e == "D":
                    ogeler.append(("s", "\\D"))
                elif e == "w":
                    ogeler.append(("s", "A-Za-z0-9_"))
                elif e == "W":
                    ogeler.append(("s", "\\W"))
                elif e == "s":
                    ogeler.append(("s", _BOSLUK_SINIFI))
                elif e == "S":
                    ogeler.append(("S", None))
                elif e in "pPk" or e.isdigit() and e != "0":
                    self.hata()
                else:
                    ogeler.append(("k", self.kacis_karakteri(e, True)))
            else:
                ogeler.append(("k", ord(ch)))
        sira = 0
        while sira < len(ogeler):
            tur, deger = ogeler[sira]
            if (sira + 2 < len(ogeler) and ogeler[sira + 1] == ("k", 0x2D)):
                bitis_tur, bitis = ogeler[sira + 2]
                if tur != "k" or bitis_tur != "k":
                    self.hata()
                if deger > bitis:
                    self.hata()
                icerik.append(_kod(deger) + "-" + _kod(bitis))
                sira += 3
                continue
            if tur == "k":
                icerik.append(_kod(deger))
            elif tur == "s":
                icerik.append(deger)
            else:
                bosluk_disi = True
            sira += 1
        govde = "".join(icerik)
        if not bosluk_disi:
            if not govde:
                return "[\\s\\S]" if olumsuz else "(?!)"
            return "[" + ("^" if olumsuz else "") + govde + "]"
        if olumsuz:
            return "(?:(?![" + govde + "])[" + _BOSLUK_SINIFI + "])" if govde else "[" + _BOSLUK_SINIFI + "]"
        return "(?:[" + govde + "]|[^" + _BOSLUK_SINIFI + "])" if govde else "[^" + _BOSLUK_SINIFI + "]"

    def cevir(self):
        cikti = []
        nicelenebilir = False
        d = self.d
        while self.i < len(d):
            ch = d[self.i]
            self.i += 1
            if ch in "*+?" or ch == "{":
                if ch == "{":
                    son = d.find("}", self.i)
                    govde = d[self.i:son] if son >= 0 else ""
                    if not re.fullmatch(r"[0-9]+(,[0-9]*)?", govde):
                        self.hata()
                    alt, _, ust = govde.partition(",")
                    if ust and int(ust) < int(alt):
                        self.hata()
                    self.i = son + 1
                    parca = "{" + govde + "}"
                else:
                    parca = ch
                if not nicelenebilir:
                    self.hata()
                if d.startswith("?", self.i):
                    self.i += 1
                    parca += "?"
                cikti.append(parca)
                nicelenebilir = False
                continue
            nicelenebilir = True
            if ch == "^":
                cikti.append("^")
                nicelenebilir = False
            elif ch == "$":
                cikti.append("\\Z")
                nicelenebilir = False
            elif ch == ".":
                cikti.append("[^\\n\\r\\u2028\\u2029]")
            elif ch == "|":
                cikti.append("|")
                nicelenebilir = False
            elif ch == "(":
                if d.startswith("?", self.i):
                    for on, py in (("?:", "(?:"), ("?=", "(?="), ("?!", "(?!"), ("?<=", "(?<="), ("?<!", "(?<!")):
                        if d.startswith(on, self.i):
                            self.i += len(on)
                            cikti.append(py)
                            break
                    else:
                        ad = re.match(r"\?<([A-Za-z_][A-Za-z0-9_]*)>", d[self.i:])
                        if not ad:
                            self.hata()
                        self.i += ad.end()
                        cikti.append("(?P<" + ad.group(1) + ">")
                else:
                    cikti.append("(")
                nicelenebilir = False
            elif ch == ")":
                cikti.append(")")
            elif ch == "[":
                cikti.append(self.sinif())
            elif ch in "]}":
                self.hata()
            elif ch == "\\":
                if self.i >= len(d):
                    self.hata()
                e = d[self.i]
                self.i += 1
                if e in "dDwW":
                    cikti.append("\\" + e)
                elif e in "bB":
                    cikti.append("\\" + e)
                    nicelenebilir = False
                elif e == "s":
                    cikti.append("[" + _BOSLUK_SINIFI + "]")
                elif e == "S":
                    cikti.append("[^" + _BOSLUK_SINIFI + "]")
                elif e in "pPk" or (e.isdigit() and e != "0"):
                    self.hata()
                else:
                    cikti.append(_kod(self.kacis_karakteri(e, False)))
            else:
                cikti.append(re.escape(ch))
        return "".join(cikti)


_DERLENMIS = {}


def ecma_derle(desen):
    """ECMA-262 (u bayrağı, bayraksız eşleme) desenini derler; desteklenmeyen yapı ValueError verir."""
    derli = _DERLENMIS.get(desen)
    if derli is None:
        try:
            derli = re.compile(_Ceviri(desen).cevir(), re.ASCII)
        except re.error as exc:
            raise ValueError("desen derlenemedi: %r" % desen) from exc
        _DERLENMIS[desen] = derli
    return derli


def desenleri_denetle(sema):
    """Şemadaki bütün desenler çevrilebilir mi; değilse ValueError."""
    yigin = [sema]
    desen_ozellikleri = degerlendirilmemis = False
    while yigin:
        x = yigin.pop()
        if isinstance(x, list):
            yigin.extend(x)
        elif isinstance(x, dict):
            for anahtar, alt in x.items():
                if anahtar in ("const", "enum", "default", "examples"):
                    continue
                if anahtar == "pattern" and isinstance(alt, str):
                    ecma_derle(alt)
                elif anahtar == "patternProperties" and isinstance(alt, dict):
                    desen_ozellikleri = True
                    for desen in alt:
                        ecma_derle(desen)
                elif anahtar == "unevaluatedProperties":
                    degerlendirilmemis = True
                yigin.append(alt)
    if desen_ozellikleri and degerlendirilmemis:
        raise ValueError("patternProperties ile unevaluatedProperties birlikte desteklenmiyor")


def _desen(dogrulayici, desen, ornek, sema):
    if dogrulayici.is_type(ornek, "string") and not ecma_derle(desen).search(ornek):
        yield jsonschema.ValidationError("%r desenine uymuyor" % desen)


def _desen_ozellikleri(dogrulayici, desenler, ornek, sema):
    if not dogrulayici.is_type(ornek, "object"):
        return
    for desen, alt in desenler.items():
        derli = ecma_derle(desen)
        for anahtar, deger in ornek.items():
            if derli.search(anahtar):
                yield from dogrulayici.descend(deger, alt, path=anahtar, schema_path=desen)


def _ek_ozellikler(dogrulayici, ek, ornek, sema):
    if not dogrulayici.is_type(ornek, "object"):
        return
    bilinen = sema.get("properties", {})
    desenler = [ecma_derle(d) for d in sema.get("patternProperties", {})]
    fazla = [k for k in ornek if k not in bilinen and not any(d.search(k) for d in desenler)]
    if dogrulayici.is_type(ek, "object"):
        for anahtar in fazla:
            yield from dogrulayici.descend(ornek[anahtar], ek, path=anahtar)
    elif not ek and fazla:
        yield jsonschema.ValidationError("izin verilmeyen ek özellik")


Dogrulayici = jsonschema.validators.extend(
    jsonschema.Draft202012Validator,
    {"pattern": _desen, "patternProperties": _desen_ozellikleri, "additionalProperties": _ek_ozellikler},
)


def gecerli_mi(sema, deger):
    """Şema doğrulaması; hata iletisi kurulmadan ilk hatada durur."""
    return next(Dogrulayici(sema).iter_errors(deger), None) is None


import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MESSAGES = {
    "INPUT_TOO_LARGE": "Girdi boyut sınırını aştı.",
    "INVALID_JSON": "Girdi geçerli JSON değil.",
    "INVALID_INPUT": "Girdi koşulları karşılanmadı.",
    "INTERNAL_ERROR": "İşlev tamamlanamadı.",
}


def respond(result, code):
    sys.stdout.buffer.write(jcs(result) + b"\n")
    return code


def error(name, code=2):
    return respond({"ok": False, "error": {"code": name, "message": MESSAGES[name]}}, code)


def main():
    raw = sys.stdin.buffer.read(65537)
    if len(raw) > 65536:
        return error("INPUT_TOO_LARGE")
    try:
        request = json_coz(raw.decode("utf-8"))
        jcs(request)
    except (ValueError, OverflowError):
        return error("INVALID_JSON")
    schema = json.loads((ROOT / "schema/input.schema.json").read_text(encoding="utf-8"))
    try:
        if not gecerli_mi(schema, request):
            return error("INVALID_INPUT")
        result = perform(request)
    except ValueError:
        return error("INVALID_INPUT")
    except Exception:
        return error("INTERNAL_ERROR", 3)
    return respond({"ok": True, "result": result}, 0)


if __name__ == "__main__":
    raise SystemExit(main())
