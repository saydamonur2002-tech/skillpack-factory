"""skillpack-dil-internet-esle: Hafızada olmayan sözcüğü 6 katmanlı kaynak listesinden en güvenilir kaynakta arar.

Skillpack 3.0.0 function paketi. Tek giriş noktası: python -B tool/main.py
stdin: tek JSON nesnesi (en çok 65.536 bayt). stdout: JCS yanıtı ve tek LF.
Ağ: yalnız assets/kaynak-katmanlari.txt satırındaki adrese HTTPS GET. kayitli_yanitlar verilirse ağa çıkılmaz.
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
# Kullanıcı (19 Ara, onaylı liste 9): "Ad çekimi: kökle ekleri birleştirir (ev, çoğul, bulunma: evlerde)."
# KURAL (tr): ekler sırayla (cogul, iyelik, hal) ortak ek tablosuyla eklenir: büyük ünlü
# uyumu (A), dört yönlü i (I), d/t benzeşmesi (D), kaynaştırma (y, n, s), çok heceli ve
# -p/-ç/-t/-k ile biten adda ünlüyle başlayan ekten önce yumuşama (kitap+ı -> kitabı,
# ağaç -> ağacı; -nk -> ng); tek heceliler yumuşamaz (genelleme; istisnalar SKILL.md'de).
# KURAL (en): yalnız cogul: +s; s/x/z/ch/sh sonrası +es; ünsüz+y -> ies. Başka ek INVALID_INPUT.
# SEÇİM (benim): ek sırası bozuksa ya da bir yuvaya iki ek verilmişse INVALID_INPUT.
# 3. kişi iyelikten sonra hâl n ile (evinde); çoğul + iyelik_3c -> -lArI tek kez (evleri);
# su ve ne her kaynaştırmada y alır (suyu). Kök Türkçe harf dışıysa ya da ünlüsüzse bilmiyorum.
# Bu paket hafıza okumaz: kural her köke uygulanır.

# ---------------------------------------------------------------- ortak Türkçe ek tablosu
# Bu blok kok-bulma, ek-cozumleme, ad-cekimi, fiil-cekimi, tumce-turu, olumsuzluk ve
# zaman-bulma paketlerinde harfi harfine aynıdır; paketler birbirini içe aktarmaz.
# Büyük harfler arkasesbirimdir: A = a/e (büyük ünlü uyumu), I = ı/i/u/ü (dört yönlü i),
# D = d/t (sert ünsüzden sonra t). (y), (n), (s) kaynaştırma ünsüzü: yalnız ünlüden sonra.
# (I) bağlantı ünlüsü: yalnız ünsüzden sonra.
# Yumuşama: ünlüyle başlayan ekten önce p->b, ç->c, t->d, k->ğ (nk->ng);
#   ad kökünde yalnız çok heceliyse (genelleme), fiil gövdesinde FIIL_YUMUSAR ve ET_BILESIK
#   listesinde, ekte (-AcAk) her zaman k->ğ.


# ---------------------------------------------------------------- işlev
import urllib.error
import urllib.request

AZAMI_GOVDE = 8388608        # 0.2.0: 8 MiB. wordset en büyük harf dosyası s.json 6.935.808 bayt (21 Ara 2026); kayıt sınırı HAM_SINIRI değişmedi
SURE_S = 8
SATIR_SINIRI = 2048           # veri standardı: kayıt satırı
HAM_SINIRI = 60000            # çağrı zarfı 65.536 bayt içinde kalsın diye
GUVEN = {"kesin", "zanni", "gundelik"}


class _Yonlendirmesiz(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def kaynaklari_oku():
    """Kaynak listesini veri standardının satır biçimiyle okur: alansoz <dil> kaynak-katman-<N> <guven> <okuyucu> <adres>."""
    satirlar = []
    metin = (KOK / "assets" / "kaynak-katmanlari.txt").read_text("utf-8")
    for no, s in enumerate(metin.split("\n"), 1):
        if not s or s.startswith("#"):
            continue
        if len(s.encode("utf-8")) + 1 > SATIR_SINIRI:
            raise RuntimeError(f"satır {no} 2.048 baytı aşıyor")
        p = s.split(" ")
        if len(p) != 6 or p[0] != "alansoz" or not p[2].startswith("kaynak-katman-") or p[3] not in GUVEN:
            raise RuntimeError(f"satır {no} biçim dışı")
        katman = int(p[2][len("kaynak-katman-"):])
        if not 1 <= katman <= 6:
            raise RuntimeError(f"satır {no} katman 1-6 dışında")
        satirlar.append({"sira": no, "dil": p[1], "katman": katman, "guven": p[3], "okuyucu": p[4], "adres": p[5]})
    # Seçim kuralı: önce katman (1 en güvenilir), aynı katmanda dosyadaki sıra.
    return sorted(satirlar, key=lambda r: (r["katman"], r["sira"]))


def _adres(kalip, sozcuk):
    ilk = sozcuk[0]
    if "{h}" in kalip and not ("a" <= ilk <= "z"):
        return None
    return kalip.replace("{h}", ilk).replace("{s}", urllib.request.quote(sozcuk))


def _getir(adres, kayitli):
    """(durum kodu, gövde) ya da hata adı. Kayıtlı yanıt varsa ağa çıkılmaz."""
    if kayitli is not None:
        if adres not in kayitli:
            return "erisilemedi", None
        k = kayitli[adres]
        return k["status"], (k["body"].encode("utf-8") if k["body"] is not None else b"")
    istek = urllib.request.Request(adres, headers={"User-Agent": "skillpack-dil-internet-esle/0.2.0"})
    try:
        with urllib.request.build_opener(_Yonlendirmesiz).open(istek, timeout=SURE_S) as yanit:
            return yanit.status, yanit.read(AZAMI_GOVDE + 1)
    except urllib.error.HTTPError as h:
        h.close()
        return h.code, b""
    except Exception:
        return "erisilemedi", None


def _wordset_json(govde, sozcuk):
    """wordset-json okuyucusu: gövde, wordset-dictionary harf dosyasıdır (sözcük -> {meanings: [{def, speech_part}]}). Sözcüğün kaydını olduğu gibi verir."""
    nesne = json.loads(govde.decode("utf-8"))
    if not isinstance(nesne, dict) or sozcuk not in nesne:
        return None
    kayit = nesne[sozcuk]
    anlamlar = kayit.get("meanings") if isinstance(kayit, dict) else None
    if not anlamlar or not isinstance(anlamlar[0], dict) or not isinstance(anlamlar[0].get("def"), str):
        return None
    return kayit, anlamlar[0]["def"], anlamlar[0].get("speech_part")


OKUYUCULAR = {"wordset-json": _wordset_json}


def islev_cagri(girdi):
    sozcuk = girdi["sozcuk"]
    dil = girdi.get("dil")
    kayitli = girdi.get("kayitli_yanitlar")
    denenen = []
    for r in kaynaklari_oku():
        if dil is not None and r["dil"] != dil:
            continue
        iz = {"katman": r["katman"], "adres": r["adres"]}
        okuyucu = OKUYUCULAR.get(r["okuyucu"])
        if okuyucu is None:
            denenen.append(dict(iz, sonuc="okuyucu-yok"))
            continue
        adres = _adres(r["adres"], sozcuk)
        if adres is None:
            denenen.append(dict(iz, sonuc="adres-kurulamadi"))
            continue
        iz["adres"] = adres
        kod, govde = _getir(adres, kayitli)
        if kod != 200:
            denenen.append(dict(iz, sonuc="erisilemedi" if kod == "erisilemedi" else f"http-{kod}"))
            continue
        if len(govde) > AZAMI_GOVDE:
            denenen.append(dict(iz, sonuc="sinir-asildi"))
            continue
        try:
            bulunan = okuyucu(govde, sozcuk)
        except Exception:
            denenen.append(dict(iz, sonuc="okunamadi"))
            continue
        if bulunan is None:
            denenen.append(dict(iz, sonuc="yok"))
            continue
        kayit, anlam, tur = bulunan
        ham = jcs(kayit)
        if len(ham.encode("utf-8")) > HAM_SINIRI:
            denenen.append(dict(iz, sonuc="sinir-asildi"))
            continue
        denenen.append(dict(iz, sonuc="bulundu"))
        sonuc = {"durum": r["guven"], "sozcuk": sozcuk, "dil": r["dil"], "katman": r["katman"],
                 "kaynak": {"adres": adres, "satir": r["sira"]}, "anlam": anlam, "ham": ham, "denenen": denenen}
        if isinstance(tur, str):
            sonuc["sozcuk_turu"] = tur
        return sonuc
    return {"durum": "bilmiyorum", "sozcuk": sozcuk, "denenen": denenen}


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
        sonuc = islev_cagri(nesne)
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
