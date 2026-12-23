"""skillpack-sema-zincir: Paketlerin girdi ve çıktı şemalarına bakıp hangi paketin hangisini izleyebileceğini ve zincir adaylarını listeler

Skillpack 3.0.0 function paketi. Tek giriş noktası: python -B tool/main.py
stdin: tek JSON nesnesi (en çok 65.536 bayt). stdout: JCS yanıtı ve tek LF.

İşlev bölümü ChainWeaver'dan uyarlanmıştır (Apache-2.0; licenses/Apache-2.0.txt, NOTICE, SOURCE.md).
Bu dosya değiştirilmiş bir dosyadır: kaynak chainweaver/analyzer.py, sabit sürüm ve değişiklikler SOURCE.md'de.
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


# ---------------------------------------------------------------- işlev (ChainWeaver analyzer.py'den uyarlama)
# Kaynak: _schema_field_types, _schema_required_fields, _is_compatible, ChainAnalyzer.compatibility_matrix,
# ChainAnalyzer.find_chains. Kural kaynaktaki gibidir: tüketicinin her alanı için, alan üreticinin çıktısında yoksa
# ve zorunluysa uyumsuz; varsa ve türü farklıysa uyumsuz; öteki durumda uyumlu. Tür zorlaması, alt tür, eş anlamlı
# ad eşlemesi yoktur. Değişiklik: Pydantic modeli yerine JSON Schema okunur (alan = properties anahtarı, tür = alanın
# "type" değeri, zorunlu = required listesi).
def _alan_turleri(sema):
    """Kaynak: _schema_field_types. {alan adı: tür}; tür alanın "type" değerinin JCS yazımıdır (yoksa null)."""
    alanlar = sema.get("properties") if isinstance(sema, dict) else None
    if not isinstance(alanlar, dict):
        return {}
    return {ad: jcs(tanim.get("type") if isinstance(tanim, dict) else None) for ad, tanim in alanlar.items()}


def _zorunlu_alanlar(sema):
    """Kaynak: _schema_required_fields."""
    zorunlu = sema.get("required") if isinstance(sema, dict) else None
    return set(z for z in zorunlu if isinstance(z, str)) if isinstance(zorunlu, list) else set()


def _sonuc_semasi(sema):
    """Skillpack çıktı şeması zarflıdır (Ek B: oneOf içinde ok=true dalı). Zarf varsa o dalın result şeması,
    yoksa şemanın kendisi çıktı şemasıdır."""
    if isinstance(sema, dict) and isinstance(sema.get("oneOf"), list):
        for dal in sema["oneOf"]:
            ozellik = dal.get("properties") if isinstance(dal, dict) else None
            if isinstance(ozellik, dict) and isinstance(ozellik.get("ok"), dict) and ozellik["ok"].get("const") is True:
                return ozellik.get("result")
    return sema


def _uyumlu(uretici, tuketici):
    """Kaynak: _is_compatible. tuketici, ureticiyi doğrudan izleyebiliyorsa True."""
    cikti_turleri = _alan_turleri(_sonuc_semasi(uretici["cikti_semasi"]))
    girdi_turleri = _alan_turleri(tuketici["girdi_semasi"])
    zorunlu = _zorunlu_alanlar(tuketici["girdi_semasi"])
    for alan, girdi_turu in girdi_turleri.items():
        if alan not in cikti_turleri:
            if alan in zorunlu:
                return False
            continue
        if cikti_turleri[alan] != girdi_turu:
            return False
    return True


def uyumluluk_matrisi(paketler):
    """Kaynak: ChainAnalyzer.compatibility_matrix. {ad: [ardıllar]}; ardıllar veriliş sırasıyla, paket kendini izlemez."""
    matris = {}
    for uretici in paketler:
        ardillar = []
        for tuketici in paketler:
            if tuketici["ad"] == uretici["ad"]:
                continue
            if _uyumlu(uretici, tuketici):
                ardillar.append(tuketici["ad"])
        matris[uretici["ad"]] = ardillar
    return matris


def zincir_adaylari(girdi):
    """Kaynak: ChainAnalyzer.__init__ ve ChainAnalyzer.find_chains. Derinlik öncelikli, döngüsüz, derinlik sınırlı."""
    paketler = girdi["paketler"]
    adlar = [p["ad"] for p in paketler]
    if len(set(adlar)) != len(adlar):
        raise GirdiHatasi()
    azami, bas, son = girdi.get("azami_derinlik", 3), girdi.get("baslangic"), girdi.get("bitis")
    if (bas is not None and bas not in adlar) or (son is not None and son not in adlar):
        raise GirdiHatasi()
    matris = uyumluluk_matrisi(paketler)
    zincirler = []

    def gez(yol):
        if son is None or yol[-1] == son:
            zincirler.append(list(yol))
        if len(yol) >= azami:
            return
        for ardil in matris[yol[-1]]:
            if ardil in yol:
                continue
            yol.append(ardil)
            gez(yol)
            yol.pop()

    for ad in ([bas] if bas is not None else adlar):
        gez([ad])
    return {"uyumluluk": [{"ad": ad, "ardillar": matris[ad]} for ad in adlar], "zincirler": zincirler}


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
            sonuc = zincir_adaylari(nesne)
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
