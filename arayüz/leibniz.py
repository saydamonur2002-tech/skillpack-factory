"""Leibniz eşlemesi ve gündelik tümce -> C (deney).

Usta, 23 Ara 2026: "hepsini liebneze bagla.ve liebnezi yazıyı biliyorsun.kelimerleri ve sembolleri kod diline
eşlestirelim diye.bunu yap. c de. deney bu.kod yazımı".

Kural, eşleştirici paketinin kuralıdır (skillpack-eslestirici tool/main.py, _karsilar): her öğenin sayısı
özelliklerinin asallarının çarpımıdır; istenen sayı sağlanan sayıyı tam bölüyorsa VE istenenin sırası sağlananın
içinde korunuyorsa bağlanır. Sayılar sunucu/dil-leibniz.json dosyasındadır (deney verisi, usta onaylamadı);
sembollerin sözleri ustanın tablosundan (sunucu/kod-bag.json) okunur, kelimelerin etiketleri yuvalardan.

Bu bir çeviridir: üretilen C derlenmez, çalıştırılmaz.

Bölünmeyle verilen kararlar: kelime -> özellik sayısı; kelime öbeği -> kod parçası (cagri, atama, eşitlik, ...).
Bölünmeyle VERİLMEYEN, sözdizimiyle (sırayla) verilen kararlar: tümcenin virgül ve bağ sözleriyle deyimlere
bölünmesi, koşul / gövde / değilse ayrımı, "ve" / "ya da" / "değil" in iç içe sırası. Bunlar hesap olarak kaldı."""
import itertools
import json
from pathlib import Path

from .dil_adim import kok_bulma

VERI = Path(__file__).resolve().parent.parent / "sunucu" / "dil-leibniz.json"
KOD_BAG = Path(__file__).resolve().parent.parent / "sunucu" / "kod-bag.json"


KUME = Path(__file__).resolve().parent.parent / "dil" / "kume"
_KUMELER = {}


class Bilinmeyen(Exception):
    """Eşleşmeyen kelime ya da öbek: cevap "bilmiyorum" ve adıdır."""


class Celiski(Exception):
    """Birden çok aday kaldı; seçilmez: cevap "çelişki" ve adaylarıdır."""


def kumeler(dil="tr"):
    """Dilin kümeleri (dil/kume/<dil>/kume-*.json; usta: "basit küme mimarisi"). Dönüş: (kök, biçim türü) ->
    [{"kume", "kopru", "sayi"}]. Her kümenin asalı kendi dosyasındadır ve 2'den başlar; kümeler birbirini okumaz,
    köprü etiket adıdır (kopru). Biçim türü repodaki kök bulmanın beklediği türdür: fiil kümesi "fiil", ötekiler "ad"."""
    if dil not in _KUMELER:
        dizin = {}
        for p in sorted((KUME / dil).glob("kume-*.json")):
            k = json.loads(p.read_text(encoding="utf-8"))
            if "kokler" not in k:   # ek kümesi kök kümesi değildir; ayrı okunur (ek_kumesi)
                continue
            assert len(k["kokler"]) <= k["satir_siniri"], p.name
            for kok in k["kokler"]:
                dizin.setdefault((kok, "fiil" if k["tur"] == "fiil" else "ad"), []).append(
                    {"kume": k["kume"], "kopru": k["kopru"], "sayi": list(k["ozellikler"].values())[0]})
        _KUMELER[dil] = dizin
    return _KUMELER[dil]


_EK, _GRAMER = {}, {}


def ek_kumesi(dil="tr"):
    """Ekler ayrı kümedir (usta: "ekleri ayrı bir küme olarak yap"): dil/kume/<dil>/kume-ek.json. Ek adı -> asal;
    asallar 2'den başlar, kök kümelerine karışmaz. Köprü ek adıdır."""
    if dil not in _EK:
        _EK[dil] = json.loads((KUME / dil / "kume-ek.json").read_text(encoding="utf-8"))["ozellikler"]
    return _EK[dil]


def gramer(dil="tr"):
    """Gramer hafızada veridir (usta: "grameri hafızaya ekle"): dil/kume/<dil>/gramer.json. Ek sırası ve hangi ekin
    hangi türe geldiği buradan okunur, koda gömülmez. Dönüş: {"ad": [ek zincirleri], "fiil": [ek zincirleri]}."""
    if dil not in _GRAMER:
        g = json.loads((KUME / dil / "gramer.json").read_text(encoding="utf-8"))
        cikti = {}
        for tur, kaliplar in g["kaliplar"].items():
            cikti[tur] = []
            for kalip in kaliplar:
                dizi = [[]]
                for yer in kalip:
                    ad = yer.rstrip("?")
                    secenek = ([None] if yer.endswith("?") else []) + list(g["gruplar"].get(ad, [ad]))
                    dizi = [d + ([s] if s else []) for d in dizi for s in secenek]
                cikti[tur] += dizi
        _GRAMER[dil] = cikti
    return _GRAMER[dil]


def kume_adaylari(sozcuk, tablo, dil="tr"):
    """Sözcük -> kümelerden adaylar. Kök ve ekler repodaki kök bulma parçasıyla ayrılır (dil_adim/kok_bulma.cozumle;
    aday kök yalnız kümede varsa geçerli). Her köprü (rol) için kök bulmanın kendi seçimi uygulanır (_sec: en uzun
    kök, sonra en çok ek). Rolü farklı adaylar ayrı ayrı döner; hangisinin geçerli olduğuna kod parçası eşleşmesi
    karar verir (birim yayılım), birden çok kalırsa çelişki. Köprüsü olmayan kümedeki sözcük rol almaz."""
    dizin = kumeler(dil)
    zincir, ekk = gramer(dil), ek_kumesi(dil)   # ek sırası hafızadaki gramerden; ek adları ek kümesinden
    cozum = kok_bulma.cozumle(sozcuk, zincir, lambda k, t: (k, t) in dizin)
    rol, rolsuz = {}, []
    for c in cozum:
        for km in dizin[(c[0], c[1])]:
            if km["kopru"] is None:
                rolsuz.append(km["kume"])
            else:
                rol.setdefault(km["kopru"], []).append((c, km))
    adaylar = []
    for kopru, liste in rol.items():
        sec = kok_bulma._sec([c for c, _ in liste])
        km = next(k for c, k in liste if c is sec)
        adaylar.append({"sozcuk": sozcuk, "ozellik": kopru, "sayi": tablo["ozellikler"][kopru], "ad": sec[0],
                        "kaynak": "küme " + km["kume"] + " (kök " + sec[0] + "; küme asalı " + str(km["sayi"]) + ")"
                                  + ("; ek kümesi tr/ek: " + ", ".join(e + " " + str(ekk[e]) for e in sec[2]) if sec[2] else "")})
    return adaylar, sorted(set(rolsuz))


def veri():
    return json.loads(VERI.read_text(encoding="utf-8"))


def sayi(ozellikler, tablo):
    """Özellik listesi -> (sıra, çarpım)."""
    n = 1
    for o in ozellikler:
        n *= tablo["ozellikler"][o]
    return tuple(ozellikler), n


def karsilar(istenen, saglanan):
    """Leibniz eşleşmesi: istenen | sağlanan VE istenenin sırası sağlananın içinde korunuyor."""
    it = iter(saglanan[0])
    return saglanan[1] % istenen[1] == 0 and all(o in it for o in istenen[0])


def sembol_sozleri(dil="tr"):
    """Ustanın tablosundan: söz (küçük harf; çok kelimeli söz "_" ile tek parça) -> sembol."""
    soz = {}
    for sembol, s in json.loads(KOD_BAG.read_text(encoding="utf-8"))["semboller"].items():
        for parca in s[dil].split("…"):
            parca = " ".join(parca.lower().split())
            if parca:
                soz[parca.replace(" ", "_")] = sembol
    return soz


def kelime(sozcuk, oyun, anlam, tablo, soz):
    """Kelime -> {"sozcuk", "ozellik", "sayi", "ad" (C'de yazılacak biçim), "kaynak"}; eşleşmezse Bilinmeyen."""
    def k(oz, ad, kaynak):
        return {"sozcuk": sozcuk, "ozellik": oz, "sayi": tablo["ozellikler"][oz], "ad": ad, "kaynak": kaynak}
    if sozcuk in soz and soz[sozcuk] in tablo["semboller"]:
        return k(tablo["semboller"][soz[sozcuk]][0], soz[sozcuk], "tablo")
    if sozcuk in tablo["semboller"]:   # sembolün kendisi (tablo iki yönlü okunur; kısıt kaldırıldı, 23 Ara 2026)
        return k(tablo["semboller"][sozcuk][0], sozcuk, "sembol")
    if sozcuk.isdigit():
        return k(tablo["kelime_kurallari"]["rakam"], sozcuk, "rakam")
    if len(sozcuk) == 1 and sozcuk.isalpha():
        return k(tablo["kelime_kurallari"]["tek_harf"], sozcuk, "tek harf")
    kok = (anlam.get("kokler") or {}).get(sozcuk, sozcuk)
    for o in oyun.get("oyun", []):
        if o["sozcuk"] == sozcuk:
            i = o["islev"]
            if i.endswith("-is"):
                return k("eylem", kok, "oyun yuvası")
            if "konu" in i:
                return k("nesne", kok, "oyun yuvası")
            if "nitelik" in i:
                return k("nitelik", kok, "oyun yuvası")
    for a in anlam.get("anlam", []):
        if a["sozcuk"] == sozcuk and a.get("kavram"):
            if a["kavram"].endswith(("mak", "mek")):
                return k("eylem", kok, "anlam yuvası")
            if any(x.startswith("kutup_") for x in a.get("ozellik", [])):
                return k("nitelik", kok, "anlam yuvası")
            return k("nesne", kok, "anlam yuvası")
    raise Bilinmeyen(sozcuk)


def parca(kelimeler, adaylar, tablo, iz):
    """Kelime öbeği -> kod parçası. Her kelimenin sayısı parçanın sayısını böler ve sıra korunur (istenen | sağlanan);
    parçanın sayısı da öbeğin çarpımını böler (parçanın her yeri dolar). Eşleşme yoksa Bilinmeyen."""
    # kelimeler: her sözcük için aday listesi (yuvadan ya da tablodan gelen sözcükte tek aday; kümeden gelende rol
    # başına bir aday). Birim yayılım: aday dizilimlerinden yalnız bir kod parçasına tam oturanlar kalır.
    uyan = {}
    for dizilim in itertools.product(*kelimeler):
        if len({k["ozellik"] for k in dizilim}) != len(dizilim):
            continue
        obek = sayi([k["ozellik"] for k in dizilim], tablo)
        for ad in adaylar:
            p = tablo["parcalar"][ad]
            s = sayi(p["ozellik"], tablo)
            if karsilar(obek, s) and karsilar(s, obek):
                c = p["kalip"]
                for k in dizilim:
                    c = c.replace("{" + k["ozellik"] + "}", k["ad"])
                uyan.setdefault(c, (dizilim, ad, s))
                break
    if len(uyan) > 1:
        raise Celiski(" ".join(k[0]["sozcuk"] for k in kelimeler) + " -> " + " / ".join(sorted(uyan)))
    if not uyan:
        raise Bilinmeyen(" ".join(k[0]["sozcuk"] for k in kelimeler))
    c, (dizilim, ad, s) = next(iter(uyan.items()))
    for k in dizilim:
        iz.append({"kelime": k["sozcuk"], "istenen": k["sayi"], "parca": ad, "saglanan": s[1], "kaynak": k["kaynak"]})
    return c


def gundelik_c(metin, oyun, anlam, dil="tr"):
    """Gündelik tümce -> {"c": C metni ya da None, "bilinmeyen": eşleşmeyen kelime/öbek ya da None, "eslesmeler": iz}."""
    tablo, soz, iz = veri(), sembol_sozleri(dil), []
    t = " " + " ".join(metin.lower().replace(",", " , ").replace("?", " ").replace(";", " ").split()) + " "
    if t.endswith(". "):
        t = t[:-2] + " "
    for cok in sorted((s for s in soz if "_" in s), key=len, reverse=True):
        t = t.replace(" " + cok.replace("_", " ") + " ", " " + cok + " ")
    ters = {v: k for k, v in soz.items()}   # sembol -> söz (tek parça)
    S = lambda sembol: [s for s, v in soz.items() if v == sembol]

    def kel(ws):
        """Her sözcük için aday listesi. Önce bugünkü dağarcık (tablo, rakam, tek harf, yuvalar); orada yoksa kümeler."""
        sonuc = []
        for w in ws:
            try:
                sonuc.append([kelime(w, oyun, anlam, tablo, soz)])
            except Bilinmeyen:
                adaylar, rolsuz = kume_adaylari(w, tablo, dil)
                if not adaylar:
                    raise Bilinmeyen(w)
                sonuc.append(adaylar)
        return sonuc

    def bol(ws, ayrac):
        parcalar, simdi = [], []
        for w in ws:
            if w in ayrac:
                parcalar.append(simdi)
                simdi = []
            else:
                simdi.append(w)
        return parcalar + [simdi]

    def atom(ws):
        if ws and ws[-1] in S("!"):
            kelime(ws[-1], oyun, anlam, tablo, soz)
            iz.append({"kelime": ws[-1], "istenen": tablo["ozellikler"]["degil"], "parca": "!", "saglanan": tablo["ozellikler"]["degil"], "kaynak": "tablo"})
            ic = atom(ws[:-1])
            return "!" + (ic if ic.replace("_", "").isalnum() else "(" + ic + ")")
        if not ws:
            raise Bilinmeyen("(boş koşul)")
        return parca(kel(ws), ["esit", "esit-sozlu", "kucuk", "buyuk", "tek-nesne", "tek-degisken"], tablo, iz)

    def kosul(ws):
        return " || ".join(" && ".join(atom(a) for a in bol(o, S("&&"))) for o in bol(ws, S("||")))

    def deyim(ws):
        """Tek deyim (virgülsüz kelime dizisi) -> ("tur", C)."""
        if not ws:
            raise Bilinmeyen("(boş deyim)")
        if ws[0] in S("else"):
            return "else", deyim(ws[1:])[1]
        for sembol, ad in (("if", "if"), ("while", "while")):
            for i, w in enumerate(ws):
                if w in S(sembol) and i > 0:
                    bas = [x for x in ws[:i] if x not in S("if")]
                    return ad, ad + " (" + kosul(bas) + ") " + deyim(ws[i + 1:])[1]
        for i, w in enumerate(ws):   # "küçükse", "büyükse", "eşitse": tablonun sözü koşulu da taşır
            if soz.get(w) in ("<", ">", "==") and i + 1 < len(ws):
                return "if", "if (" + kosul(ws[:i + 1]) + ") " + deyim(ws[i + 1:])[1]
        if ws[0] in S("return"):
            return "return", "return " + parca(kel(ws[1:]), ["tek-nesne", "tek-degisken"], tablo, iz) + ";"
        if ws == S("break")[:1] or (len(ws) == 1 and ws[0] in S("break")):
            return "break", "break;"
        return "deyim", parca(kel(ws), ["cagri", "atama"], tablo, iz)

    try:
        cikti = []
        for ws in bol(t.split(), [","] + S(";")):
            if not ws:
                continue
            tur, c = deyim(ws)
            if tur == "else":
                if not cikti or not cikti[-1].startswith("if "):
                    raise Bilinmeyen(" ".join(ws))
                cikti[-1] += " else " + c
            else:
                cikti.append(c)
        return {"c": " ".join(cikti) or None, "bilinmeyen": None, "celiski": None, "eslesmeler": iz}
    except Bilinmeyen as b:
        return {"c": None, "bilinmeyen": str(b), "celiski": None, "eslesmeler": iz}
    except Celiski as b:
        return {"c": None, "bilinmeyen": None, "celiski": str(b), "eslesmeler": iz}
