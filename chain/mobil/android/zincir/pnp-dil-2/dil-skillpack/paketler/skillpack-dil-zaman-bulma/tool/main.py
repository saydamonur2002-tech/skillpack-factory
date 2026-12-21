"""skillpack-dil-zaman-bulma: Bir tümcenin yükleminin zamanını söyler (geçmiş, şimdiki, gelecek, geniş ...) ve zamanı veren işareti verir; paket çağırmaz.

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
# Kullanıcı (19 Ara, onaylı liste 22): "Zaman bulma: yüklemin zamanını söyler (geçmiş, şimdiki, gelecek)."
# KURAL (tr): yüklem (son sözcük) ekinden: -(I)yor simdiki, -DI gecmis, -mIş
# ogrenilen_gecmis, -(y)AcAk gelecek, -Ar/-Ir/-r genis, -mAlI gereklilik; ad yüklem
# (-DIr ya da eksiz) "zamansiz_ad_yuklem".
# KURAL (en): will/shall -> gelecek; am/is/are + -ing -> simdiki; was/were + -ing ->
# gecmis_surekli; hafızadaki geçmiş biçim ya da -ed -> gecmis; aksi genis.
# Çıktı zaman ve isaret; çözülemezse bilmiyorum.
# SEÇİM (benim, tr): yüklem ortak ek tablosuyla (olumsuz)+zaman+kişi olarak çözülür. Sıra:
#   1) sözcük hafızada ad/sıfat -> zamansiz_ad_yuklem (eksiz);
#   2) gövdesi hafızadaki fiil olan çözüm -> onun zamanı;
#   3) -DIr ile bitiyorsa -DIr'den önceki kısım fiil olarak denenir (gelmiştir ->
#      ogrenilen_gecmis), olmazsa zamansiz_ad_yuklem (-dir);
#   4) herhangi bir gövdeyle çözüm, en kısa gövdeli (en çok ek ayıran) çözümler;
#   5) kökü hafızada ad/sıfat olan ad çekimi (evde) -> zamansiz_ad_yuklem (eksiz);
#   6) bilmiyorum. Seçilen çözümler farklı zaman veriyorsa bilmiyorum.
# SEÇİM (benim, en): "won't" ve "'ll" will sayılır; be ile -ing arasında en çok bir sözcük
# (not, zamir ya da belirteç) olabilir; -ing sözcüğü en az 5 harf. Hafızadaki geçmiş biçim
# yalın biçimden farklıysa sayılır (read hem yalın hem geçmiş: sayılmaz). -ed: en az 4 harf,
# -eed değil. was, were, did, had de geçmiş işaretidir.

# ---------------------------------------------------------------- ortak Türkçe ek tablosu
# Bu blok kok-bulma, ek-cozumleme, ad-cekimi, fiil-cekimi, tumce-turu, olumsuzluk ve
# zaman-bulma paketlerinde harfi harfine aynıdır; paketler birbirini içe aktarmaz.
# Büyük harfler arkasesbirimdir: A = a/e (büyük ünlü uyumu), I = ı/i/u/ü (dört yönlü i),
# D = d/t (sert ünsüzden sonra t). (y), (n), (s) kaynaştırma ünsüzü: yalnız ünlüden sonra.
# (I) bağlantı ünlüsü: yalnız ünsüzden sonra.
# Yumuşama: ünlüyle başlayan ekten önce p->b, ç->c, t->d, k->ğ (nk->ng);
#   ad kökünde yalnız çok heceliyse (genelleme), fiil gövdesinde FIIL_YUMUSAR ve ET_BILESIK
#   listesinde, ekte (-AcAk) her zaman k->ğ.
TR_UNLU = "aeıioöuü"
TR_KALIN = "aıou"
TR_SERT = "çfhkpsşt"
TR_HARF = set("abcçdefgğhıijklmnoöprsştuüvyz")
TR_DAR = {"a": "ı", "ı": "ı", "e": "i", "i": "i", "o": "u", "u": "u", "ö": "ü", "ü": "ü"}
TR_YUMUSA = {"p": "b", "ç": "c", "t": "d", "k": "ğ"}
TR_SERTLES = {"b": "p", "c": "ç", "d": "t", "ğ": "k"}

EK_TABLOSU = {
    # ad çekimi (sıra: cogul, iyelik, hal)
    "cogul": "lAr",
    "iyelik_1t": "(I)m", "iyelik_2t": "(I)n", "iyelik_3t": "(s)I",
    "iyelik_1c": "(I)mIz", "iyelik_2c": "(I)nIz", "iyelik_3c": "lArI",
    "belirtme": "(y)I", "yonelme": "(y)A", "bulunma": "DA", "ayrilma": "DAn",
    "tamlayan": "(n)In", "vasita": "(y)lA",
    # fiil çekimi (sıra: olumsuz, zaman, kişi)
    "olumsuz": "mA", "mastar": "mAk",
    "simdiki": "(I)yor", "gecmis": "DI", "ogrenilen_gecmis": "mIş",
    "gelecek": "(y)AcAk", "gereklilik": "mAlI",
    "genis": "Ar / Ir / r (aşağıdaki kural)",
    "emir_2c": "(y)In", "emir_2c_kibar": "(y)InIz",
}
# Kişi ekleri: I. tip (zamir kökenli; -yor, -AcAk, geniş, -mIş, -mAlI sonrası),
# II. tip (iyelik kökenli; -DI sonrası). 3. tekil eksizdir ("").
KISI_I = {"kisi_1t": "(y)Im", "kisi_2t": "sIn", "kisi_3t": "", "kisi_1c": "(y)Iz",
          "kisi_2c": "sInIz", "kisi_3c": "lAr"}
KISI_II = {"kisi_1t": "m", "kisi_2t": "n", "kisi_3t": "", "kisi_1c": "k",
           "kisi_2c": "nIz", "kisi_3c": "lAr"}
# 3. kişi iyelikten sonra hâl eki n kaynaştırmasıyla gelir (evi-n-de).
IYELIK_3_SONRASI = {"belirtme": "nI", "yonelme": "nA", "bulunma": "nDA", "ayrilma": "nDAn"}
IYELIKLER = ["iyelik_1t", "iyelik_2t", "iyelik_3t", "iyelik_1c", "iyelik_2c", "iyelik_3c"]
HALLER = ["belirtme", "yonelme", "bulunma", "ayrilma", "tamlayan", "vasita"]
KISILER = ["kisi_1t", "kisi_2t", "kisi_3t", "kisi_1c", "kisi_2c", "kisi_3c"]
ZAMANLAR = ["simdiki", "gecmis", "gelecek", "genis", "ogrenilen_gecmis", "gereklilik"]
# Geniş zaman: ünlüyle biten gövde -r; tek heceli -Ar, şu 13 gövde -Ir; çok heceli -Ir.
GENIS_IR_TEK_HECE = {"al", "bil", "bul", "dur", "gel", "gör", "kal", "ol", "öl", "san",
                     "var", "ver", "vur"}
# Fiilde yumuşama yalnız bunlarda (git->gid-iyor); "et" ile kurulan bileşikler de "et" gibi.
FIIL_YUMUSAR = {"git", "tat", "güt", "dit", "et"}
ET_BILESIK = {"kaydet", "kaybet", "seyret", "affet", "reddet", "hallet", "hisset",
              "emret", "sabret", "zannet", "terket"}
# Ünlüyle biten bu iki ad her kaynaştırmada y alır (su-y-u, su-y-un, su-y-um).
Y_KAYNASTIR = {"su", "ne"}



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

def tr_kucuk(s):
    return s.replace("I", "ı").replace("İ", "i").lower()


def son_unlu(s):
    for c in reversed(s):
        if c in TR_UNLU:
            return c
    return None


def hece_sayisi(s):
    return sum(1 for c in s if c in TR_UNLU)


def _son_sozcuk(s):
    return s.split(" ")[-1]


def _yumusat(parca, turler, yumusama):
    p, t = parca[-1], turler[-1]
    if not p or p[-1] not in TR_YUMUSA:
        return
    if t == "ek":
        if p[-1] == "k":
            parca[-1] = p[:-1] + "ğ"
        return
    if not yumusama:
        return
    if t == "ad":
        if hece_sayisi(p) < 2:
            return
        parca[-1] = p[:-1] + ("g" if p.endswith("nk") else TR_YUMUSA[p[-1]])
    elif t == "fiil":
        son = _son_sozcuk(p)
        if son in FIIL_YUMUSAR or son in ET_BILESIK:
            parca[-1] = p[:-1] + "d"


def _gercekle(govde, baglam):
    """Arkasesbirimleri (A, I, D) önceki dizeye göre gerçekler."""
    cikti = ""
    for ch in govde:
        ctx = baglam + cikti
        if ch == "A":
            cikti += "a" if son_unlu(ctx) in TR_KALIN else "e"
        elif ch == "I":
            cikti += TR_DAR[son_unlu(ctx)]
        elif ch == "D":
            cikti += "t" if ctx[-1] in TR_SERT else "d"
        else:
            cikti += ch
    return cikti


def _ekle(parca, turler, sablon, yumusama):
    onceki = "".join(parca)
    if sablon == "":
        parca.append("")
        turler.append("ek")
        return
    if sablon == "(I)yor":
        son = onceki[-1]
        if son in "ae":                       # daralma: anla -> anlı-yor, ye -> yi-yor
            v = son_unlu(onceki[:-1])
            parca[-1] = parca[-1][:-1] + (TR_DAR[v] if v else TR_DAR[son])
            ek = "yor"
        elif son in TR_UNLU:
            ek = "yor"
        else:
            ek = TR_DAR[son_unlu(onceki)] + "yor"
            _yumusat(parca, turler, yumusama)
        parca.append(ek)
        turler.append("ek")
        return
    tampon, govde = None, sablon
    if sablon.startswith("("):
        tampon, govde = sablon[1], sablon[3:]
    unlu_son = onceki[-1] in TR_UNLU
    kok_y = len(parca) == 1 and turler[0] == "ad" and parca[0] in Y_KAYNASTIR
    bas = ""
    if tampon == "I":
        bas = ("yI" if kok_y else "") if unlu_son else "I"
    elif tampon:
        bas = ("y" if kok_y else tampon) if unlu_son else ""
    govde = bas + govde
    if len(parca) == 1 and turler[0] == "fiil" and parca[0] in ("ye", "de") and govde.startswith("y"):
        parca[0] = parca[0][0] + "i"          # ye-y-ecek -> yi-yecek
    ek = _gercekle(govde, "".join(parca))
    if ek and ek[0] in TR_UNLU:
        _yumusat(parca, turler, yumusama)
    parca.append(ek)
    turler.append("ek")


def _ek_sablonu(ad, adlar, i, parca):
    onceki = adlar[i - 1] if i > 0 else None
    if ad in KISI_I:
        if onceki not in ZAMANLAR:
            return None
        if onceki == "gecmis":
            return KISI_II[ad]
        if onceki == "genis" and i >= 2 and adlar[i - 2] == "olumsuz" and ad == "kisi_1t":
            return "m"                        # gel-me-m
        return KISI_I[ad]
    if ad == "genis":
        if onceki == "olumsuz":               # gel-me-z; 1t ve 1c'de eksiz (gel-me-m, gel-me-yiz)
            sonraki = adlar[i + 1] if i + 1 < len(adlar) else None
            return "" if sonraki in ("kisi_1t", "kisi_1c") else "z"
        if onceki is not None:
            return None
        g = _son_sozcuk(parca[0])
        if g[-1] in TR_UNLU:
            return "r"
        if g in ET_BILESIK:
            return "Ar"
        if hece_sayisi(g) == 1:
            return "Ir" if g in GENIS_IR_TEK_HECE else "Ar"
        return "Ir"
    if ad in IYELIK_3_SONRASI and onceki in ("iyelik_3t", "iyelik_3c"):
        return IYELIK_3_SONRASI[ad]
    if ad == "iyelik_3c" and onceki == "cogul":
        return "I"                            # ev-ler + lArI -> ev-ler-i
    return EK_TABLOSU.get(ad)


def zincir_uret(kok, tur, adlar, yumusama=True):
    """Kök (ad kökü ya da fiil gövdesi) + ek adları -> [kök yüzeyi, ek yüzeyleri...]."""
    if son_unlu(kok) is None:
        return None
    parca, turler = [kok], [tur]
    for i, ad in enumerate(adlar):
        sablon = _ek_sablonu(ad, adlar, i, parca)
        if sablon is None:
            return None
        _ekle(parca, turler, sablon, yumusama)
    return parca


def ad_zincirleri():
    z = []
    for c in ([], ["cogul"]):
        for iy in [None] + IYELIKLER:
            for h in [None] + HALLER:
                z.append(c + ([iy] if iy else []) + ([h] if h else []))
    return z


def fiil_zincirleri(zamanlar, yalin=True, mastar=True, emir=False):
    z = [[]] if yalin else []
    if mastar:
        z += [["mastar"], ["olumsuz", "mastar"]]
    if emir:
        z += [["olumsuz"], ["emir_2c"], ["emir_2c_kibar"]]
    for o in ([], ["olumsuz"]):
        for zm in zamanlar:
            for k in KISILER:
                z.append(o + [zm, k])
    return z


def geri_al(on):
    """Sondan ayırmada aday kök: önek, yumuşamanın ve daralmanın geri alınmış biçimleri."""
    adaylar = [on]
    if on[-1] in TR_SERTLES:
        adaylar.append(on[:-1] + TR_SERTLES[on[-1]])
    if on.endswith("ng"):
        adaylar.append(on[:-1] + "k")
    if on[-1] in "ıiuü":
        adaylar += [on[:-1] + "a", on[:-1] + "e"]
    return adaylar


def cozumle(sozcuk, zincirler, kok_suzgec=None, yumusama=True):
    """Sondan başlayarak ek dizisi ayırır: her önekten aday kök üretir, kural tablosuyla
    yeniden kurup sözcüğe eşit olanları verir. zincirler: {"ad": [...], "fiil": [...]}."""
    sonuc = []
    for n in range(len(sozcuk), 0, -1):
        for kok in dict.fromkeys(geri_al(sozcuk[:n])):
            if son_unlu(kok) is None:
                continue
            for tur in ("ad", "fiil"):
                if kok_suzgec is not None and not kok_suzgec(kok, tur):
                    continue
                for z in zincirler.get(tur, []):
                    p = zincir_uret(kok, tur, z, yumusama)
                    if p is not None and "".join(p) == sozcuk:
                        sonuc.append((kok, tur, z, p))
    return sonuc


# ---------------------------------------------------------------- zaman bulma
NOKTALAMA = ".,;:!?…\"“”‘’«»()[]"
TR_ZAMAN_ADLARI = ["simdiki", "gecmis", "gelecek", "genis", "ogrenilen_gecmis", "gereklilik"]
EN_OL_SIMDI = {"am", "is", "are", "'m", "'re", "'s"}
EN_OL_GECMIS = {"was", "were"}
EN_GECMIS_YARDIMCI = {"was", "were", "did", "had"}


def _hafiza():
    return _kumeleri_yan_yana(("tr", "en"))


def _sozcukler(tumce, dil):
    kucuk = tr_kucuk(tumce) if dil == "tr" else tumce.lower()
    return [s.strip(NOKTALAMA + "'") for s in kucuk.split() if s.strip(NOKTALAMA + "'")]


def _tr_sozluk(h):
    adlar, govdeler = set(), set()
    for s, kavram in h["sozcukler"]["tr"].items():
        etiket = h["etiketler"].get(kavram, [])
        if "tur_fiil" in etiket and s[-3:] in ("mak", "mek"):
            govdeler.add(s[:-3])
        else:
            adlar.add(s)
    return adlar, govdeler




def _tr_fiil_zamani(w, govdeler, yalniz_hafiza):
    cozum = cozumle(w, {"fiil": fiil_zincirleri(TR_ZAMAN_ADLARI, yalin=False, mastar=False)})
    secilen = [c for c in cozum if c[0] in govdeler]
    if not secilen and not yalniz_hafiza and cozum:
        en_kisa = min(len(c[0]) for c in cozum)
        secilen = [c for c in cozum if len(c[0]) == en_kisa]
    sonuc = set()
    for kok, _tur, adlar, parca in secilen:
        i = next(j for j, a in enumerate(adlar) if a in TR_ZAMAN_ADLARI)
        ek = parca[i + 1] or parca[i] + " (olumsuz geniş, eksiz)"   # gel-me-m
        sonuc.add((adlar[i], "-" + ek))
    return sonuc


def _sonuc(z):
    if len({a for a, _ in z}) > 1:
        return {"durum": "bilmiyorum", "neden": "birden-cok-zaman"}
    zaman, isaret = sorted(z)[0]
    return {"durum": "kesin", "zaman": zaman, "isaret": isaret}


def tr_zaman(sozcukler, h):
    adlar, govdeler = _tr_sozluk(h)
    w = sozcukler[-1]
    if any(c not in TR_HARF for c in w) or son_unlu(w) is None:
        return {"durum": "bilmiyorum", "neden": "yuklem-cozulemedi"}
    # 1) hafızada ad/sıfat
    if w in adlar:
        return {"durum": "kesin", "zaman": "zamansiz_ad_yuklem", "isaret": "eksiz"}
    # 2) gövdesi hafızadaki fiil olan çözüm
    z = _tr_fiil_zamani(w, govdeler, True)
    if z:
        return _sonuc(z)
    # 3) -DIr: önceki kısım fiilse onun zamanı, değilse ad yüklem
    if re.search(r"[dt][ıiuü]r$", w) and son_unlu(w[:-3]) is not None:
        z = _tr_fiil_zamani(w[:-3], govdeler, False)
        if z:
            return _sonuc(z)
        return {"durum": "kesin", "zaman": "zamansiz_ad_yuklem", "isaret": "-" + w[-3:]}
    # 4) herhangi bir gövdeyle çözüm (en kısa gövde)
    z = _tr_fiil_zamani(w, govdeler, False)
    if z:
        return _sonuc(z)
    # 5) eksiz ad yüklem: kökü hafızada ad/sıfat olan ad çekimi
    if cozumle(w, {"ad": ad_zincirleri()}, lambda k, t: k in adlar):
        return {"durum": "kesin", "zaman": "zamansiz_ad_yuklem", "isaret": "eksiz"}
    return {"durum": "bilmiyorum", "neden": "yuklem-cozulemedi"}


def _ing_sonra(sozcukler, oller):
    for i, s in enumerate(sozcukler):
        if s in oller:
            for t in sozcukler[i + 1:i + 3]:
                if t.endswith("ing") and len(t) >= 5:
                    return s + " ... " + t
                if t.endswith("ing"):
                    break
    return None


def en_zaman(sozcukler, h):
    gecmis = set()
    for b in h["en_fiil_bicimleri"].values():
        if b["gecmis"] != b["yalin"]:
            gecmis.add(b["gecmis"])
    for s in sozcukler:
        if s in ("will", "shall", "won't", "won’t") or s.endswith("'ll") or s.endswith("’ll"):
            return {"durum": "kesin", "zaman": "gelecek", "isaret": s}
    i = _ing_sonra(sozcukler, EN_OL_GECMIS)
    if i:
        return {"durum": "kesin", "zaman": "gecmis_surekli", "isaret": i}
    yalin = [s.replace("’", "'") for s in sozcukler]
    ekli = []
    for s in yalin:
        for son in ("'m", "'re", "'s"):
            if s.endswith(son) and len(s) > len(son):
                ekli += [s[:-len(son)], son]
                break
        else:
            ekli.append(s)
    i = _ing_sonra(ekli, EN_OL_SIMDI)
    if i:
        return {"durum": "kesin", "zaman": "simdiki", "isaret": i}
    for s in sozcukler:
        if s in gecmis or s in EN_GECMIS_YARDIMCI:
            return {"durum": "kesin", "zaman": "gecmis", "isaret": s}
        if s.endswith("ed") and len(s) >= 4 and not s.endswith("eed"):
            return {"durum": "kesin", "zaman": "gecmis", "isaret": s}
    return {"durum": "kesin", "zaman": "genis", "isaret": "varsayilan"}


def islev_cagri(girdi):
    h = _hafiza()
    dil = girdi["dil"]
    sozcukler = _sozcukler(girdi["tumce"], dil)
    if not sozcukler:
        return {"durum": "bilmiyorum", "neden": "sozcuk-yok"}
    if dil == "tr":
        return tr_zaman(sozcukler, h)
    return en_zaman(sozcukler, h)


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
