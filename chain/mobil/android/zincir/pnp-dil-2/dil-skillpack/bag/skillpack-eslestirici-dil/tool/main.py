"""skillpack-eslestirici: Arşivdeki etiketlere bakarak istenen çıktı etiketine giden aday Skillpack zincirlerini listeler.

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
        raise ValueError("bu paket ondalık sayı üretmez")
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
import itertools

TAVAN = 20000
CIKTI_SINIRI = 65536
KABUL = {
    # yayin: yalnız RELEASE_READY (usta onayı ve imza dış kayıttan gelir; bu arşivde henüz yok).
    "yayin": lambda k: k["karar"] == "RELEASE_READY",
    # gelistirme: kararı FAIL olmayan ve kendi testleri geçen paket (kanıt sayılır, sürüm sayılmaz).
    "gelistirme": lambda k: k["karar"] != "FAIL" and k["on_test"] == "PASS",
}


class ArsivHatasi(Exception):
    """Paketle gelen arşiv veya sözlük kuralları bozuk (INTERNAL_ERROR, ayrıntı stderr'e)."""


def _sozluk_kur(sozluk):
    """Etiket ve işlev adlarını (sıra, çarpım) çiftine çevirir. Sıra çarpımdan ayrı tutulur."""
    oz = sozluk["ozellikler"]
    if len(set(oz.values())) != len(oz):
        raise ArsivHatasi("iki özellik aynı asalı taşıyor")

    def kur(tablo, tur):
        sonuc, gorulen = {}, {}
        for ad, liste in tablo.items():
            if not liste or len(set(liste)) != len(liste) or any(o not in oz for o in liste):
                raise ArsivHatasi(f"{tur} tanımı bozuk: {ad}")
            sira = tuple(liste)
            if sira in gorulen:
                raise ArsivHatasi(f"eş anlamlı {tur}: {gorulen[sira]} = {ad} (takma ad kullanılmalı)")
            gorulen[sira] = ad
            n = 1
            for o in liste:
                n *= oz[o]
            sonuc[ad] = (sira, n)
        return sonuc

    return kur(sozluk["etiketler"], "etiket"), kur(sozluk.get("islevler", {}), "işlev")


def _altdizi(kisa, uzun):
    """kisa, uzun içinde sırası bozulmadan geçiyor mu."""
    it = iter(uzun)
    return all(o in it for o in kisa)


def _karsilar(istenen, saglanan):
    """Leibniz eşleşmesi: istenen | sağlanan VE istenenin sırası sağlananın içinde korunuyor."""
    return saglanan[1] % istenen[1] == 0 and _altdizi(istenen[0], saglanan[0])


def _cozumle(tablo, takma, ad):
    ad = takma.get(ad, ad)
    if ad not in tablo:
        raise GirdiHatasi()
    return tablo[ad]


def _arsiv_kur(satirlar, etk, isl):
    """Arşivi denetler. Aynı küme ve işlevde ikinci paket sessizce atılmaz, hata verir."""
    gorulen = {}
    for s in satirlar:
        for alan in ("girdi", "istege_bagli_girdi", "cikti"):
            for ad in s[alan].values():
                if ad not in etk:
                    raise ArsivHatasi(f"{s['kimlik']}: sözlükte olmayan etiket {ad}")
        if s["islev_etiketi"] not in isl:
            raise ArsivHatasi(f"{s['kimlik']}: sözlükte olmayan işlev {s['islev_etiketi']}")
        anahtar = (s["kume"], isl[s["islev_etiketi"]][1])
        if anahtar in gorulen and gorulen[anahtar] != s["kimlik"]:
            raise ArsivHatasi(f"benzersizlik ihlali: küme {s['kume']} içinde {gorulen[anahtar]} ve "
                              f"{s['kimlik']} aynı işlevi taşıyor")
        gorulen.setdefault(anahtar, s["kimlik"])


def _adim(d):
    return 0 if "baslangic" in d else 1 + sum(_adim(c) for c in d["adim"]["girdiler"].values())


def aday_zincirleri_listele(girdi):
    """Çıktıdan geriye: istenen etiket sağlanan etiketi böler ve sırası korunur (Leibniz)."""
    sozluk = json.loads((KOK / "assets" / "sozluk.json").read_text("utf-8"))
    satirlar = [json.loads(s) for s in (KOK / "assets" / "arsiv.jsonl").read_text("utf-8").splitlines() if s]
    etk, isl = _sozluk_kur(sozluk)
    _arsiv_kur(satirlar, etk, isl)
    takma = sozluk["takma_adlar"]
    hedef = _cozumle(etk, takma, girdi["cikti"])
    hedef_islev = _cozumle(isl, {}, girdi["islev"]) if "islev" in girdi else None
    kaynak = sorted((alan, _cozumle(etk, takma, ad)) for alan, ad in girdi["girdiler"].items())
    onek = girdi["uygulama"] + "/"
    paketler = [s for s in satirlar if s["kume"].startswith(onek) and KABUL[girdi["kabul"]](s["kanit"])]
    indeks = {}                         # asal -> [(satır, çıktı alanı)]
    asallar = sorted(sozluk["ozellikler"].values())
    for s in paketler:
        for alan, ad in sorted(s["cikti"].items()):
            for p in asallar:
                if etk[ad][1] % p == 0:
                    indeks.setdefault(p, []).append((s, alan))
    kesildi = [False]

    def ara(maks):
        """maks derinliğe kadar arar; TAVAN aşılırsa sonuç eksiktir (taştı=True)."""
        sayac, bellek, tasti = [0], {}, [False]

        def geri(h, derinlik, islev):
            if (h, derinlik, islev) in bellek:
                return bellek[(h, derinlik, islev)]
            sonuc = [] if islev else [{"baslangic": alan} for alan, e in kaynak if _karsilar(h, e)]
            if derinlik > 0:
                h_asal = [p for p in asallar if h[1] % p == 0]
                adaylar = min((indeks.get(p, []) for p in h_asal), key=len) if h_asal else []
                for s, calan in adaylar:
                    if not _karsilar(h, etk[s["cikti"][calan]]):
                        continue
                    if islev and not _karsilar(islev, isl[s["islev_etiketi"]]):
                        continue
                    alanlar = sorted(s["girdi"])
                    alt = [geri(etk[s["girdi"][a]], derinlik - 1, None) for a in alanlar]
                    ad, surum = s["kimlik"].split("@")
                    ozet = {"zip": "archive_sha256", "manifest": "manifest_sha256"}[s["ozet"]["tur"]]
                    for kombin in itertools.product(*alt):
                        sayac[0] += 1
                        if sayac[0] > TAVAN:
                            tasti[0] = True
                            break
                        sonuc.append({"adim": {"paket": ad, "surum": surum, ozet: s["ozet"]["sha256"],
                                               "cikti_alani": calan, "girdiler": dict(zip(alanlar, kombin))}})
            bellek[(h, derinlik, islev)] = sonuc
            return sonuc

        return geri(hedef, maks, hedef_islev), tasti[0]

    # Derinlik derinlik arama: TAVAN bir derinlikte aşılırsa bir önceki tam sonuç kullanılır ve
    # kesildi işaretlenir. Böylece ağır sorgu boş dönmez, kısa zincirler eksiksiz gelir.
    bulunan = []
    for d in range(1, girdi["maks_derinlik"] + 1):
        sonuc, tasti = ara(d)
        if tasti:
            kesildi[0] = True
            if not bulunan:
                bulunan = sonuc
            break
        bulunan = sonuc

    onbellek = {}

    def metin(d):
        """Düğümün JCS metni. Ortak alt zincirler bir kez yazılır (bellekteki aynı nesne)."""
        if id(d) in onbellek:
            return onbellek[id(d)][0]
        if "baslangic" in d:
            m = jcs(d)
        else:
            a = d["adim"]
            parca = []
            for k in sorted(a, key=lambda k: k.encode("utf-16-be")):
                if k == "girdiler":
                    g = a[k]
                    v = "{" + ",".join(json.dumps(x, ensure_ascii=False) + ":" + metin(g[x])
                                       for x in sorted(g, key=lambda x: x.encode("utf-16-be"))) + "}"
                else:
                    v = jcs(a[k])
                parca.append(json.dumps(k, ensure_ascii=False) + ":" + v)
            m = '{"adim":{' + ",".join(parca) + "}}"
        onbellek[id(d)] = (m, d)
        return m

    tekil = {}
    for d in bulunan:
        if "adim" in d:
            m = metin(d)
            tekil.setdefault(m, (_adim(d), m, d))
    sirali = sorted(tekil.values(), key=lambda t: t[:2])
    if len(sirali) > girdi["maks_aday"]:
        kesildi[0] = True
    secilen = sirali[:girdi["maks_aday"]]

    def boyut(liste):
        govde = ",".join('{"adim_sayisi":%d,"plan":%s}' % (n, m) for n, m, _ in liste)
        return len(('{"ok":true,"result":{"adaylar":[' + govde + '],"kesildi":true}}').encode("utf-8")) + 1

    # Çıktı sınırı: yanıt 65.536 baytı aşacaksa sondan aday düşülür ve kesildi işaretlenir.
    while secilen and boyut(secilen) > CIKTI_SINIRI:
        secilen.pop()
        kesildi[0] = True
    return {"adaylar": [{"adim_sayisi": n, "plan": d} for n, _, d in secilen], "kesildi": kesildi[0]}


# ---------------------------------------------------------------- giriş noktası
def _yaz(zarf, kod):
    sys.stdout.buffer.write((jcs(zarf) + "\n").encode("utf-8"))
    sys.stdout.flush()
    return kod


def _hata(kod_adi):
    kod, mesaj = HATALAR[kod_adi]
    return _yaz({"ok": False, "error": {"code": kod_adi, "message": mesaj}}, kod)


def sohbet_surucu(nesne):
    """21 Ara (usta 14:14: "phyton sürücü => eşleştiricinin algoritması"): arayuz-sohbet.py'nin işi. Her "persona:mesaj"
    turunu arayüzün çalıştırıcısına (bag/bagla.sh --sohbet, aynı oturum dosyası) yollar, cevabın özet satırlarını basar.
    Kart ve düzeltici satırları sunucunun kart işinden geliyordu; burada yoktur."""
    import subprocess
    bagla = KOK.parent / "bagla.sh"
    satirlar = []
    for pm in nesne["sohbet"]:
        persona, _, m = pm.partition(":")
        r = subprocess.run(["sh", str(bagla), "--sohbet", nesne["oturum"], persona, m], capture_output=True)
        sh = json.loads(r.stdout.decode("utf-8").strip().splitlines()[-1])
        d = sh.get("dogrulama")
        satirlar.append(f"### [{persona}] «{m}»  tür={sh.get('tur')}  cevap: {sh.get('tumce')}")
        satirlar.append(f"  çalıştırılan: {' > '.join(str(x['sira']) + ':' + x['paket'].replace('skillpack-dil-', '') + ('<' + ','.join(map(str, x['kaynaklar'])) if x.get('kaynaklar') else '') for x in sh.get('iz') or [])}")
        if d: satirlar.append(f"  kimlik girdi {d['girdi']} çıktı {d['cikti']} korunuyor: {d['korunuyor']}")
        p = sh.get("paragraf")
        if p: satirlar.append(f"  paragraf: {p.get('sozcuk_sayisi')} sözcük, hedef {p.get('hedef')}, eksik {p.get('eksik')}, fazla {p.get('fazla')}")
    sys.stdout.buffer.write(("\n".join(satirlar) + "\n").encode("utf-8"))
    return 0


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
        if isinstance(nesne, dict) and "sohbet" in nesne:
            return sohbet_surucu(nesne)
        if not isinstance(nesne, dict) or not uygun(sema, nesne):
            return _hata("INVALID_INPUT")
        for alan, tanim in sema.get("properties", {}).items():
            if alan not in nesne and "default" in tanim:
                nesne[alan] = tanim["default"]
        try:
            sonuc = aday_zincirleri_listele(nesne)
        except GirdiHatasi:
            return _hata("INVALID_INPUT")
        except ArsivHatasi as h:
            sys.stderr.write("arsiv: " + str(h) + "\n")   # §5.2: tanılama stderr'e, kullanıcı verisi olmadan
            return _hata("INTERNAL_ERROR")
        cikti = jcs({"ok": True, "result": sonuc})
    except Exception:
        return _hata("INTERNAL_ERROR")
    sys.stdout.buffer.write((cikti + "\n").encode("utf-8"))
    sys.stdout.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main())
