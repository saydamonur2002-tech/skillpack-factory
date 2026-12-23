"""Sembolik dil (C) -> gündelik dil. Dil arayüzünün parçası; karar ve birleştirme burada, sözcükler dört yuvadan.

Kullanıcı (23 Ara 2026): "C dilini =>gündelik dile çeviricek.tek iş bu."; "Sembolik dil=>gündelik dil ama daha
net.sebep-sonuc bagıntılı idi.4 beceri bu yüzden var.netlik."

Sembolün sözü sunucu/kod-bag.json tablosundan okunur (veri); burada sabit yazılı değildir. Çağrı f(x) bir cevap
ağacıdır (rol_atama'nın ağacı: eylem = işlev, nesne = argüman); rolü ek değil sözdizimi verir. Ağaç
cekim_plani_tr ile çekim çağrılarına çevrilir, sözcükler yuvaların tablolarından seçilir, tumce_dizme dizer.
Tanınmayan yapı ya da hafızada olmayan sözcük: None (cevapta "bilmiyorum"). Arayüz işi yapmaz: çıkan yalnız yazıdır.

KOD (Claude'un yazdığı, ustanın kuralı değil; onay bekliyor): ayrıştırıcının kabul ettiği yapılar; işlenenin
sembol sözünden önce yazılması ("x 5 olur", "a b eşitse", "x değil"); işlem sözünün iki işlenen arasına
yazılması ("y artı 1"); "…" yer tutucusuna koşulun (for'da üç parçanın virgülle) konması;
kip (rol_atama KIP "emir": 1. tekil, şimdiki).

Persona (kullanıcı, 23 Ara 2026: "jung persona=>insan davranısları bir oyundur.rol tanımıdır.sübjektif kavramlae
örüntüsel bir hştap halidir"): rol sembolik dilde tanımlanır: "persona = <arketip>;". Bu deyim tümceye çevrilmez;
arketipin şeması (dil_adim/persona: hitap ve söylem işareti) çevirinin başına işaret olarak girer. Tanım yoksa
işaret yoktur; arketip şemada yoksa çeviri yoktur (None). KOD (Claude'un, onay bekliyor): rolün atama deyimiyle
tanımlanması; çevirinin buyruk (emir) yuvasının işaretini alması; işaretin çevirinin yalnız başına konması."""
import re

from .dil_adim import cekim_plani_tr, persona, rol_atama, tumce_dizme

PARCA = re.compile(r"\s*(==|!=|<=|>=|\+\+|--|&&|\|\||[^\W\d]\w*|\d+|[;(){}\[\]=!,<>+\-*/])")
YAPI = ("if", "else", "while", "for", "return", "break")
KARSILASTIRMA = ("==", "!=", "<", ">", "<=", ">=")
ISLEM = ("+", "-", "*", "/")


class Tanimsiz(Exception):
    pass


def ayristir(metin):
    """C metni -> deyim listesi ya da None (metin bu küçük dilbilgisine uymuyorsa)."""
    p, i = [], 0
    while i < len(metin.rstrip()):
        m = PARCA.match(metin, i)
        if not m:
            return None
        p.append(m.group(1))
        i = m.end()
    if not any(x in p for x in (";", "(", "=")):
        return None
    konum = [0]

    def bak():
        return p[konum[0]] if konum[0] < len(p) else None

    def al(beklenen=None):
        x = bak()
        if x is None or (beklenen is not None and x != beklenen):
            raise Tanimsiz()
        konum[0] += 1
        return x

    def ad():
        x = al()
        if not re.fullmatch(r"[^\W\d]\w*|\d+", x) or x in YAPI:
            raise Tanimsiz()
        return x

    def birim():
        a = ad()
        if bak() == "[":
            al()
            i = ifade()
            al("]")
            return {"tur": "[]", "ad": a, "sira": i}
        return {"tur": "ad", "ad": a}

    def ifade():
        k = birim()
        while bak() in ISLEM:
            k = {"tur": al(), "sol": k, "sag": birim()}
        return k

    def atama():
        a = birim()
        if bak() in ("++", "--"):
            return {"tur": al(), "ic": a}
        al("=")
        return {"tur": "=", "sol": a, "sag": ifade()}

    def cagri(isim):
        al("(")
        arg = []
        while bak() != ")":
            arg.append(ad())
            if bak() == ",":
                al()
        al(")")
        return {"tur": "cagri", "islev": isim, "arg": arg}

    def terim():
        if bak() == "!":
            al()
            return {"tur": "!", "ic": terim()}
        if bak() == "(":
            al()
            k = kosul()
            al(")")
            return k
        if konum[0] + 1 < len(p) and p[konum[0] + 1] == "(":
            return cagri(ad())
        a = ifade()
        if bak() in KARSILASTIRMA:
            return {"tur": al(), "sol": a, "sag": ifade()}
        return a

    def kosul():
        k = terim()
        while bak() in ("&&", "||"):
            k = {"tur": al(), "sol": k, "sag": terim()}
        return k

    def deyim():
        x = bak()
        if x == "{":
            al()
            ic = []
            while bak() != "}":
                ic.append(deyim())
            al("}")
            return {"tur": "{}", "ic": ic}
        if x in ("if", "while"):
            al()
            al("(")
            k = kosul()
            al(")")
            d = {"tur": x, "kosul": k, "govde": deyim()}
            if x == "if" and bak() == "else":
                al()
                d["degilse"] = deyim()
            return d
        if x == "for":
            al()
            al("(")
            ilk = atama()
            al(";")
            k = kosul()
            al(";")
            adim = atama()
            al(")")
            return {"tur": "for", "ilk": ilk, "kosul": k, "adim": adim, "govde": deyim()}
        if x == "return":
            al()
            d = {"tur": "return", "ic": None if bak() == ";" else ifade()}
            al(";")
            return d
        if x == "break":
            al()
            al(";")
            return {"tur": "break"}
        d = cagri(ad()) if konum[0] + 1 < len(p) and p[konum[0] + 1] == "(" else atama()
        al(";")
        return d

    try:
        deyimler = []
        while bak() is not None:
            deyimler.append(deyim())
        return deyimler
    except Tanimsiz:
        return None


def adlar(deyimler):
    """Yuvalara verilecek sözcükler: önce argümanlar ve öteki adlar, sonra işlev adları (yüklem sonda)."""
    ad, islev = [], []

    def gez(d):
        if isinstance(d, list):
            for x in d:
                gez(x)
        elif isinstance(d, dict) and not _rol(d):
            if d.get("tur") == "cagri":
                islev.append(d["islev"])
                ad.extend(d["arg"])
            else:
                for k, v in d.items():
                    if k == "ad" and isinstance(v, str):
                        ad.append(v)
                    elif k != "tur":
                        gez(v)
    gez(deyimler)
    return [x for x in dict.fromkeys(ad + islev) if not x.isdigit()]


def _rol(d):
    return d.get("tur") == "=" and d["sol"] == {"tur": "ad", "ad": "persona"} and d["sag"].get("tur") == "ad"


def rol(deyimler, dil="tr"):
    """Koddaki rol tanımı: None (tanım yok), {"durum": "bilmiyorum", "arketip"} (şemada yok) ya da persona
    adımının çıktısı (arketip, istek, hitap, isaret; işaret buyruk yuvasınındır). Son tanım geçerlidir."""
    tanim = [d["sag"]["ad"] for d in deyimler if _rol(d)]
    if not tanim:
        return None
    if tanim[-1] not in persona.SEMA:
        return {"durum": "bilmiyorum", "arketip": tanim[-1]}
    return persona.islev_cagri({"dil": dil, "arketip": tanim[-1], "yuva": "emir"})


def _kucult(s):
    return ({"İ": "i", "I": "ı"}.get(s[0]) or s[0].lower()) + s[1:] if s else s


def cevir(deyimler, tablo, oyun, anlam, nesne, dil="tr"):
    """Deyim listesi -> tümce ya da None. tablo: kod-bag.json; oyun, anlam, nesne: yuvaların paket çıktıları."""
    soz = {k: v[dil] for k, v in tablo["semboller"].items()}
    kavram = {o["sozcuk"]: o for o in oyun.get("oyun") or []}

    def cagri(d):
        o = kavram.get(d["islev"])
        if o is None or not o["islev"].endswith("-is") or len(d["arg"]) > 1:
            raise Tanimsiz()
        n = None
        if d["arg"]:
            a = d["arg"][0]
            if a not in kavram or a not in (anlam.get("kokler") or {}):
                raise Tanimsiz()
            n = {"kavram": kavram[a]["kavram"], "kok": anlam["kokler"][a]}
        agac = {"eylemler": [{"kavram": o["kavram"]}], "nesne": n, "ilgi": [], "kip": rol_atama.KIP["emir"]}
        ogeler = []
        for c in cekim_plani_tr.islev_cagri({"agac": agac})["cagrilar"]:
            g = c["girdi"]
            if c["alan"] == "cekim":
                s = (((oyun.get("fiil_cekimi") or {}).get(g["fiil"]) or {}).get(g["zaman"]) or {}).get(g["kisi"], {}) \
                    .get("olumsuz" if g["olumsuz"] else "olumlu")
            else:
                s = ((nesne.get("ad_cekimi") or {}).get(g["kok"]) or {}).get("+".join(g["ekler"]) or "yalin")
            if not s:
                raise Tanimsiz()
            ogeler.append({"rol": c["rol"], "sozcuk": s})
        t = tumce_dizme.islev_cagri({"dil": dil, "ogeler": ogeler}).get("tumce")
        if not t:
            raise Tanimsiz()
        return _kucult(t.rstrip("."))

    def kosul(k):
        if k["tur"] == "ad":
            return k["ad"]
        if k["tur"] == "[]":
            return k["ad"] + " " + kosul(k["sira"]) + " " + soz["[]"]
        if k["tur"] == "cagri":
            return cagri(k)
        if k["tur"] == "!":
            return kosul(k["ic"]) + " " + soz["!"]
        if k["tur"] in ("++", "--"):
            return kosul(k["ic"]) + " " + soz[k["tur"]]
        if k["tur"] in KARSILASTIRMA or k["tur"] == "=":
            return kosul(k["sol"]) + " " + kosul(k["sag"]) + " " + soz[k["tur"]]
        return kosul(k["sol"]) + " " + soz[k["tur"]] + " " + kosul(k["sag"])

    def yer(kalip, ic):
        return kalip.replace("…", ic) if "…" in kalip else kalip + " " + ic

    def deyim(d):
        t = d["tur"]
        if t == "cagri":
            return cagri(d)
        if t == "{}":
            return dizi(d["ic"])
        if t == "if":
            s = yer(soz["if"], kosul(d["kosul"])) + " " + deyim(d["govde"])
            return s + ", " + soz["else"] + " " + deyim(d["degilse"]) if "degilse" in d else s
        if t == "while":
            return yer(soz["while"], kosul(d["kosul"])) + " " + deyim(d["govde"])
        if t == "for":
            return yer(soz["for"], kosul(d["ilk"]) + ", " + kosul(d["kosul"]) + ", " + kosul(d["adim"])) + " " + deyim(d["govde"])
        if t == "return":
            return soz["return"] + (" " + kosul(d["ic"]) if d["ic"] else "")
        if t == "break":
            return soz["break"]
        return kosul(d)

    def dizi(ds):
        return (". " + soz[";"] + " ").join(deyim(x) for x in ds)

    r = rol(deyimler, dil)
    if r is not None and r["durum"] != "kesin":
        return None
    try:
        s = dizi([d for d in deyimler if not _rol(d)])
    except Tanimsiz:
        return None
    if r is not None and s:
        s = r["isaret"] + ", " + s
    return ". ".join(x[0].upper() + x[1:] if x[0] not in "iı" else {"i": "İ", "ı": "I"}[x[0]] + x[1:] for x in s.split(". ")) + "." if s else None
