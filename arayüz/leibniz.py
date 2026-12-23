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

from . import ilke
from .dil_adim import kok_bulma

VERI = Path(__file__).resolve().parent.parent / "sunucu" / "dil-leibniz.json"
KOD_BAG = Path(__file__).resolve().parent.parent / "sunucu" / "kod-bag.json"


KUME = Path(__file__).resolve().parent.parent / "dil" / "kume"
_KUMELER = {}
_KUME_ICI = {}


class Bilinmeyen(Exception):
    """Eşleşmeyen kelime ya da öbek: cevap "bilmiyorum" ve adıdır."""


class Celiski(Exception):
    """Birden çok aday kaldı; seçilmez: cevap "çelişki" ve adaylarıdır."""


def _asallar(n):
    """İlk n asal (2'den)."""
    sinir = max(64, n * 12)
    elek = bytearray([1]) * sinir
    elek[0:2] = b"\x00\x00"
    for i in range(2, int(sinir ** 0.5) + 1):
        if elek[i]:
            elek[i * i::i] = bytearray(len(elek[i * i::i]))
    return [i for i in range(sinir) if elek[i]][:n]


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
            for kok, asal in zip(k["kokler"], _asallar(len(k["kokler"]))):   # her kökün kendi asalı; küme 2'den başlar
                dizin.setdefault((kok, "fiil" if k["tur"] == "fiil" else "ad"), []).append(
                    {"kume": k["kume"], "kopru": k["kopru"], "sayi": asal})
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


def kume_adaylari(sozcuk, tablo, dil="tr", hafiza=None):
    """Sözcük -> kümelerden adaylar. İş kümelere bölünür: her küme sözcüğü yalnız kendi kökleriyle çözer (repodaki
    kök bulma betiği, dil_adim/kok_bulma.cozumle) ve sonucu kendi ilkesine yazar; aynı sözcük yeniden gelirse küme
    işi ikinci kez yapmaz (ilke.yap). Kümeler birbirini okumaz. Aynı rolde birden çok küme kök verdiyse kök bulmanın
    kendi kuralı uygulanır (en uzun kök, sonra en çok ek); rolü farklı adaylar ayrı döner."""
    dizin = kumeler(dil)
    zincir, ekk = gramer(dil), ek_kumesi(dil)   # ek sırası hafızadaki gramerden; ek adları ek kümesinden
    kume_ici = _KUME_ICI.setdefault(dil, {})
    if not kume_ici:
        for (kok, tur), liste in dizin.items():
            for km in liste:
                kume_ici.setdefault(km["kume"], {"kopru": km["kopru"], "kokler": {}})["kokler"][(kok, tur)] = km["sayi"]
    rol = {}
    for kume in sorted(kume_ici):
        k = kume_ici[kume]

        def hesap(k=k):
            c = kok_bulma.cozumle(sozcuk, zincir, lambda kok, tur: (kok, tur) in k["kokler"])
            if not c:
                return None
            s = kok_bulma._sec(c)
            return [s[0], s[1], list(s[2])]
        sonuc, _ = ilke.yap(hafiza, kume, sozcuk, hesap)
        if sonuc:
            rol.setdefault(k["kopru"], []).append((sonuc, kume, k["kokler"][(sonuc[0], sonuc[1])]))
    adaylar = []
    for kopru, liste in rol.items():
        sec, kume, asal = sorted(liste, key=lambda x: (-len(x[0][0]), -len(x[0][2])))[0]
        adaylar.append({"sozcuk": sozcuk, "ozellik": kopru, "sayi": asal, "kume": kume, "ad": sec[0],
                        "kaynak": "küme " + kume + ", kök " + sec[0]
                                  + ("; ek kümesi tr/ek: " + ", ".join(e + " " + str(ekk[e]) for e in sec[2]) if sec[2] else "")})
    return adaylar, []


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


def gundelik_c(metin, oyun, anlam, dil="tr", hafiza=None):
    """Gündelik tümce -> C. Kalıp tablosu yoktur (usta, 23 Ara 2026: "Kalıp tablosunu kaldır, çarpım ve sıra ile kur").
    Her sözcüğün bir sayısı vardır (kümesindeki asalı ya da tablodaki sembol asalı). Tümcenin anlamı sözcüklerin
    SIRASI ve küme başına ÇARPIMIdır; ikisi "anlam" alanında döner. C, sıradan kurulur:
      - işlenen (eylem ve sembol olmayan her sözcük) sıraya girer;
      - eylem, kendinden önce sırada bekleyen işlenenleri alır: eylem(işlenen, ...);
      - sembol, tablodaki sözüyle gelir ve kendi yerine göre bağlanır (dil-leibniz.json "sembol_yeri").
    Koşul, döngü, değilse, sonuç ve sıra sözleri ustanın tablosundaki biçimleriyle ayrılır (kod-bag.json).
    Bir sözcüğün birden çok adayı varsa bütün dizilimler kurulur; tam kurulan tek bir C kalırsa o alınır (birim
    yayılım), birden çok farklı C kalırsa çelişki, hiçbiri kurulmazsa bilmiyorum.
    Dönüş: {"c", "bilinmeyen", "celiski", "eslesmeler", "anlam": {"sira", "carpim"}}."""
    tablo, soz = veri(), sembol_sozleri(dil)
    yer = {s: y for y, liste in tablo["sembol_yeri"].items() if not y.startswith("_") for s in liste}
    t = " " + " ".join(metin.lower().replace(",", " , ").replace("?", " ").replace(";", " ").split()) + " "
    if t.endswith(". "):
        t = t[:-2] + " "
    for cok in sorted((s for s in soz if "_" in s), key=len, reverse=True):
        t = t.replace(" " + cok.replace("_", " ") + " ", " " + cok + " ")
    S = lambda sembol: [s for s, v in soz.items() if v == sembol]

    def adaylar(w):
        """Sözcüğün adayları: tablo sözü ya da sembolün kendisi; rakam; tek harf; kümeler; kümede yoksa yuvalar."""
        if soz.get(w) in tablo["semboller"] or w in tablo["semboller"]:
            s = soz.get(w, w)
            return [{"sozcuk": w, "sinif": "sembol", "ad": s, "ozellik": tablo["semboller"][s][0],
                     "sayi": tablo["ozellikler"][tablo["semboller"][s][0]], "kume": "sembol", "kaynak": "tablo"}]
        if w.isdigit():
            return [{"sozcuk": w, "sinif": "islenen", "ad": w, "ozellik": "sayi", "sayi": tablo["ozellikler"]["sayi"], "kume": "rakam", "kaynak": "rakam"}]
        if len(w) == 1 and w.isalpha():
            return [{"sozcuk": w, "sinif": "islenen", "ad": w, "ozellik": "degisken", "sayi": tablo["ozellikler"]["degisken"], "kume": "tek harf", "kaynak": "tek harf"}]
        kume, _ = kume_adaylari(w, tablo, dil, hafiza)
        if not kume:
            try:
                k = kelime(w, oyun, anlam, tablo, soz)
                kume = [dict(k, kume="yuva")]
            except Bilinmeyen:
                raise Bilinmeyen(w)
        return [dict(k, sinif="eylem" if k["ozellik"] == "eylem" else "islenen") for k in kume]

    def kur(dizilim, deyim_mi):
        """Bir dizilimi sırayla kurar; kurulamıyorsa None."""
        sira, bekleyen = [], None   # sira: kurulmuş işlenenler; bekleyen: arada-ikili sembol
        def koy(x):
            nonlocal bekleyen
            if bekleyen:
                if not sira:
                    return False
                sira.append(sira.pop() + " " + bekleyen + " " + x)
                bekleyen = None
            else:
                sira.append(x)
            return True
        son = None
        for k in dizilim:
            if k["sinif"] == "islenen":
                if not koy(k["ad"]):
                    return None
            elif k["sinif"] == "eylem":
                if bekleyen:
                    return None
                arg = ", ".join(sira)
                sira.clear()
                sira.append(k["ad"] + "(" + arg + ")")
            else:
                y = yer.get(k["ad"])
                if y == "arada-ikili":
                    if bekleyen or not sira:
                        return None
                    bekleyen = k["ad"]
                elif y == "sonda-ikili":
                    if bekleyen or len(sira) != 2:
                        return None
                    b, a = sira.pop(), sira.pop()
                    sira.append(a + " " + k["ad"] + " " + b)
                elif y == "sonda-tekli":
                    if bekleyen or not sira:
                        return None
                    ic = sira.pop()
                    sira.append((k["ad"] + (ic if ic.replace("_", "").isalnum() else "(" + ic + ")")) if k["ad"] == "!" else ic + k["ad"])
                else:
                    return None
            son = k
        if bekleyen or len(sira) != 1:
            return None
        if deyim_mi and not (son["sinif"] == "eylem" or son["ad"] in ("=", "++", "--")):
            return None   # deyim bir işle biter: eylem ya da atama
        return sira[0] + (";" if deyim_mi else "")

    iz, anlam_sira = [], []

    def obek(ws, deyim_mi):
        if not ws:
            raise Bilinmeyen("(boş)")
        import itertools
        uyan = {}
        for dizilim in itertools.product(*[adaylar(w) for w in ws]):
            c = kur(dizilim, deyim_mi)
            if c is not None:
                uyan.setdefault(c, dizilim)
        if len(uyan) > 1:
            raise Celiski(" ".join(ws) + " -> " + " / ".join(sorted(uyan)))
        if not uyan:
            raise Bilinmeyen(" ".join(ws))
        c, dizilim = next(iter(uyan.items()))
        for k in dizilim:
            iz.append({"kelime": k["sozcuk"], "istenen": k["sayi"], "parca": k["ozellik"], "saglanan": k["kume"], "kaynak": k["kaynak"]})
            anlam_sira.append((k["kume"], k["sayi"]))
        return c

    def bol(ws, ayrac):
        parcalar, simdi = [], []
        for w in ws:
            if w in ayrac:
                parcalar.append(simdi)
                simdi = []
            else:
                simdi.append(w)
        return parcalar + [simdi]

    def deyim(ws):
        if not ws:
            raise Bilinmeyen("(boş deyim)")
        if ws[0] in S("else"):
            return "else", deyim(ws[1:])[1]
        for sembol in ("if", "while"):
            for i, w in enumerate(ws):
                if w in S(sembol) and i > 0 and i + 1 < len(ws):
                    return sembol, sembol + " (" + obek([x for x in ws[:i] if x not in S("if")], False) + ") " + deyim(ws[i + 1:])[1]
        if ws[0] in S("return"):
            return "return", "return " + obek(ws[1:], False) + ";"
        if len(ws) == 1 and ws[0] in S("break"):
            return "break", "break;"
        return "deyim", obek(ws, True)

    def son():
        carpim = {}
        for kume, n in anlam_sira:
            carpim[kume] = carpim.get(kume, 1) * n
        return {"sira": [list(x) for x in anlam_sira], "carpim": carpim}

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
        return {"c": " ".join(cikti) or None, "bilinmeyen": None, "celiski": None, "eslesmeler": iz, "anlam": son()}
    except Bilinmeyen as b:
        return {"c": None, "bilinmeyen": str(b), "celiski": None, "eslesmeler": iz, "anlam": son()}
    except Celiski as b:
        return {"c": None, "bilinmeyen": None, "celiski": str(b), "eslesmeler": iz, "anlam": son()}
