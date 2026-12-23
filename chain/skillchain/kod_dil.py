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
kip (rol_atama KIP "emir": 1. tekil, şimdiki)."""
import re

from .dil_adim import cekim_plani_tr, rol_atama, tumce_dizme

PARCA = re.compile(r"\s*(==|!=|<=|>=|\+\+|--|&&|\|\||[^\W\d]\w*|\d+|[;(){}\[\]=!,<>+\-*/^])")
YAPI = ("if", "else", "while", "for", "return", "break")
KARSILASTIRMA = ("==", "!=", "<", ">", "<=", ">=")
ISLEM = ("+", "-", "*", "/", "^")



class Tanimsiz(Exception):
    pass


class _Soz(dict):
    """Sembolün sözü ustanın tablosunda yoksa çeviri yoktur (bilmiyorum); söz uydurulmaz."""
    def __missing__(self, k):
        raise Tanimsiz()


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
    if p[-1] not in (";", "}"):   # son deyimde ";" zorunlu değil (kısıt kaldırıldı, 23 Ara 2026)
        p.append(";")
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
        elif isinstance(d, dict):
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


def isler(deyimler):
    """Koddaki işler: her çağrı [işlev, argümanlar...] (rol sırasıyla: eylem, nesne), yinelenmeden, sırayla."""
    bulunan = []

    def gez(d):
        if isinstance(d, list):
            for x in d:
                gez(x)
        elif isinstance(d, dict):
            if d.get("tur") == "cagri":
                i = [d["islev"]] + list(d["arg"])
                if i not in bulunan:
                    bulunan.append(i)
            else:
                for k, v in d.items():
                    if k != "tur":
                        gez(v)
    gez(deyimler)
    return bulunan


def _kucult(s):
    return ({"İ": "i", "I": "ı"}.get(s[0]) or s[0].lower()) + s[1:] if s else s


def yollar(deyimler):
    """Kodun seçenekleri: her if bir çatal (ise / değilse). Dönüş: (yollar, eksikler). Yol, sırayla işlenen
    deyimlerin listesidir (if yerine seçilen dalın deyimleri; döngü gövdesi bir kez). else'i yazılmamış if'in
    "değilse" dalı boş yoldur ve koşulu eksikler listesine girer."""
    eksik = []

    def ac(d):
        if d["tur"] == "{}":
            return dizi(d["ic"])
        if d["tur"] == "if":
            if "degilse" not in d:
                eksik.append(d["kosul"])
            return ac(d["govde"]) + (ac(d["degilse"]) if "degilse" in d else [[]])
        if d["tur"] in ("while", "for"):
            return ac(d["govde"])
        return [[d]]

    def dizi(ds):
        y = [[]]
        for d in ds:
            y = [a + b for a in y for b in ac(d)]
        return y
    return dizi(deyimler), eksik


class Belirsiz(Exception):
    """Bir gereklilik (koşul) iletideki veriyle karşılanıp karşılanmadığı bilinemiyor."""


def erdem_yol(deyimler):
    """Erdem'in seçtiği yol: gerekliliği (z) tam karşılanan yöntem; yoksa None.
    Kaynak: erdem.SKILL.md ("İş yapar ve ayırt eder", "en turarlı seçeneği uygular") ve eğitim.SKILL.md ("En mantıklı
    seçenek = gerekliliği (z) tam karşılanan yöntem. Birden çoksa en az adımlısı. Hiçbiri karşılamıyorsa "bilmiyorum"").
    Gereklilik: yolun üstündeki koşullar (if, while, for). Karşılanma: koşul iletinin kendi verisiyle (atanan sayılar)
    doğru çıkar. Verisi iletide olmayan koşul karşılanmış sayılmaz: Belirsiz -> None ("bilmiyorum").
    Veri belli olduğunda en çok bir yol karşılanır; "birden çoksa en az adımlısı" bu yüzden burada hiç devreye girmez.
    Döngü gövdesi bir kez alınır (Loki'nin yollarındaki gibi); arayüz kodu çalıştırmaz, döngüyü döndürmez.
    KOD (Claude'un, onay bekliyor): gerekliliğin koşul sayılması ve karşılanmanın iletideki sayılarla ölçülmesi."""
    c = cikarim(deyimler)
    return None if c is None else c["yol"]


def cikarim(deyimler):
    """Bilge'nin mantıksal çıkarımı (usta, 23 Ara 2026: "Bilge mantıksal çıkarım yapabilir ... Modele bırak").
    Hangi yapının neden-sonuç olduğu tabloya yazılmaz; iletinin verisinden çıkarılır: bir koşul iletideki atamalarla
    kesinleşiyorsa atamalar neden (öncül), koşulun açtığı yol sonuçtur. Dönüş: {"yol": seçilen deyimler,
    "onculler": koşulu kesinleştiren atamalar (sırayla), "kosul": kesinleşen koşul sayısı} ya da None (veri yetmiyor).
    kosul 0 ise çıkarım yoktur, yalnız sıra vardır."""
    ortam, yol, oncul, sayac = {}, [], [], [0]

    def deger(k):
        t = k["tur"]
        if t == "ad":
            return int(k["ad"]) if k["ad"].isdigit() else ortam.get(k["ad"])
        if t == "!":
            v = deger(k["ic"])
            return None if v is None else int(not v)
        if t in ("&&", "||"):
            a, b = deger(k["sol"]), deger(k["sag"])
            if t == "&&":
                return 0 if a == 0 or b == 0 else None if a is None or b is None else 1
            return 1 if (a not in (None, 0)) or (b not in (None, 0)) else None if a is None or b is None else 0
        if t in KARSILASTIRMA or t in ISLEM:
            a, b = deger(k["sol"]), deger(k["sag"])
            if a is None or b is None or (t == "/" and b == 0):
                return None
            return {"==": a == b, "!=": a != b, "<": a < b, ">": a > b, "<=": a <= b, ">=": a >= b,
                    "+": a + b, "-": a - b, "*": a * b, "/": a // b}[t] + 0
        return None   # çağrı, dizi öğesi: değeri iletide yok

    def ata(d):
        oncul.append(d)
        if d["tur"] == "=" and d["sol"]["tur"] == "ad":
            v = deger(d["sag"])
            ortam.pop(d["sol"]["ad"], None) if v is None else ortam.__setitem__(d["sol"]["ad"], v)
        elif d["tur"] in ("++", "--") and d["ic"]["tur"] == "ad" and d["ic"]["ad"] in ortam:
            ortam[d["ic"]["ad"]] += 1 if d["tur"] == "++" else -1

    def gerek(k):
        v = deger(k)
        if v is None:
            raise Belirsiz()
        sayac[0] += 1
        return bool(v)

    def isle(d):
        t = d["tur"]
        if t == "{}":
            for x in d["ic"]:
                isle(x)
        elif t == "if":
            if gerek(d["kosul"]):
                isle(d["govde"])
            elif "degilse" in d:
                isle(d["degilse"])
        elif t == "while":
            if gerek(d["kosul"]):
                isle(d["govde"])
        elif t == "for":
            ata(d["ilk"])
            if gerek(d["kosul"]):
                isle(d["govde"])
        elif t in ("=", "++", "--"):
            ata(d)
        else:
            yol.append(d)
    try:
        for d in deyimler:
            isle(d)
    except Belirsiz:
        return None
    return {"yol": yol, "onculler": oncul if sayac[0] else [], "kosul": sayac[0]}


def loki(deyimler, tablo, oyun, anlam, nesne, dil="tr"):
    """Loki metninin (dil_adim/loki.SKILL.md, ustanın sözü) uygulaması. Her dönüş alanı metnin bir tümcesine bağlıdır:
    "Her zaman en zor ve en basit çözümü önerir" -> basit, zor (kodun en az ve en çok deyimli yolu);
    "kullanıcıyı eksik bıraktıgı güvenilir secenegi aktarmaktır" -> eksik (else'i yazılmamış if; yeri "bilmiyorum");
    "eylem yapmaz.secenek sunar" -> seçenek mastarla yazılır ("dosyayı silmek"), eylem bildirilmez.
    Dönüş: {"basit", "zor", "eksik": [...]} ya da None. Metnin hangi tümcesinin neye bağlandığı Claude'un okumasıdır
    (usta: "Metni uygulat"); usta onayı yok. "hilebaz", "yalancı", "oyun oynar" tümceleri uygulanmadı."""
    hepsi, eksik = yollar(deyimler)
    dolu = sorted((y for y in hepsi if y), key=len)
    if not dolu:
        return None
    yaz = lambda ds: cevir(ds, tablo, oyun, anlam, nesne, dil, secenek=True)
    soz = _Soz({k: v[dil] for k, v in tablo["semboller"].items()})
    return {"basit": yaz(dolu[0]), "zor": yaz(dolu[-1]),
            "eksik": [(yaz([{"tur": "if", "kosul": k, "govde": {"tur": "{}", "ic": []}}]) or "bilmiyorum") + ", " + soz["else"]
                      + " bilmiyorum" for k in eksik]}


def cevir(deyimler, tablo, oyun, anlam, nesne, dil="tr", secenek=False):
    """Deyim listesi -> tümce ya da None. tablo: kod-bag.json; oyun, anlam, nesne: yuvaların paket çıktıları.
    secenek=True: eylem bildirilmez; çağrı mastarla yazılır, deyimler tek tümcede bağlanır (loki)."""
    soz = _Soz({k: v[dil] for k, v in tablo["semboller"].items()})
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
            if c["alan"] == "cekim" and secenek:
                s = g["fiil"]   # mastar: kavramın kendisi
            elif c["alan"] == "cekim":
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
        return ((", " + _kucult(soz[";"]) + " ") if secenek else (". " + soz[";"] + " ")).join(deyim(x) for x in ds)

    try:
        s = dizi(deyimler)
    except Tanimsiz:
        return None
    if secenek:
        return s.strip() or None
    return ". ".join(x[0].upper() + x[1:] if x[0] not in "iı" else {"i": "İ", "ı": "I"}[x[0]] + x[1:] for x in s.split(". ")) + "." if s else None
