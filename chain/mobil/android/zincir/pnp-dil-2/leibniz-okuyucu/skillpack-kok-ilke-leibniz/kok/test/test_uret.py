"""Sual testi: Turkce sorular + bagimsiz hakem (Python). Calisan sistemde Python YOK; bu yalnizca soru uretir ve puanlar.
   test_uret.py uret > sorular.txt      test_uret.py puanla sorular.txt cikti.txt"""
import math, random, sys, json
r = random.Random(2012)
def yon(n): return "'" + {1:"e",2:"ye",3:"e",4:"e",5:"e",6:"ya",7:"ye",8:"e",9:"a",0:"a"}[n % 10]
def bel(n): return "'" + {1:"i",2:"yi",3:"ü",4:"ü",5:"i",6:"yı",7:"yi",8:"i",9:"u",0:"u"}[n % 10]
def ilg(n): return "'" + {1:"in",2:"nin",3:"ün",4:"ün",5:"in",6:"nın",7:"nin",8:"in",9:"un",0:"un"}[n % 10]
def carp(x):
    c, p = [], 2
    while p * p <= x:
        while x % p == 0: c.append(p); x //= p
        p += 1
    return c + ([x] if x > 1 else [])
def B(a, b): return "T bolme %d %d" % divmod(a, b)
def E(a, b): return "T ebob %d" % math.gcd(a, b)
def C(a): return "T carpan " + " ".join(map(str, carp(a)))
def sayi(bit): return r.getrandbits(r.randrange(2, bit)) + 2

# (kume, kalip, beklenen)  beklenen: fonksiyon -> cevap verilmeli/verilebilir;  None -> yalnizca "bilmiyorum" dogru
K = [
 # A: bilinen kaliplar (cevap beklenir)
 ("A", lambda a,b,c: f"{a}{bel(a)} {b}{yon(b)} böl", lambda a,b,c: B(a,b)),
 ("A", lambda a,b,c: f"{a} bölü {b} kaç eder?", lambda a,b,c: B(a,b)),
 ("A", lambda a,b,c: f"{a} / {b}", lambda a,b,c: B(a,b)),
 ("A", lambda a,b,c: f"{a} sayısını {b} sayısına böl", lambda a,b,c: B(a,b)),
 ("A", lambda a,b,c: f"{a}{ilg(a)} {b}{yon(b)} bölümünden kalan kaç?", lambda a,b,c: B(a,b)),
 ("A", lambda a,b,c: f"{b}{yon(b)} {a}{bel(a)} böl", lambda a,b,c: B(a,b)),          # sira ters, ek belirler
 ("A", lambda a,b,c: f"{a} ile {b}{ilg(b)} EBOB'u nedir?", lambda a,b,c: E(a,b)),
 ("A", lambda a,b,c: f"OBEB({a}, {b})", lambda a,b,c: E(a,b)),
 ("A", lambda a,b,c: f"{a} ve {b} sayılarının en büyük ortak böleni kaçtır?", lambda a,b,c: E(a,b)),
 ("A", lambda a,b,c: f"{a} sayısını asal çarpanlarına ayır", lambda a,b,c: C(a)),
 ("A", lambda a,b,c: f"{a}{ilg(a)} asal çarpanları nelerdir?", lambda a,b,c: C(a)),
 # B: gecerli sual, farkli ifade (cevap ya da bilmiyorum kabul; yanlis kabul degil)
 ("B", lambda a,b,c: f"{a} sayısı {b}{yon(b)} bölünürse bölüm ve kalan ne olur?", lambda a,b,c: B(a,b)),
 ("B", lambda a,b,c: f"{b}{yon(b)} böldüğümüzde {a} kaç eder?", lambda a,b,c: B(a,b)),
 ("B", lambda a,b,c: f"{a} ÷ {b}", lambda a,b,c: B(a,b)),
 ("B", lambda a,b,c: f"{a} içinde kaç tane {b} var?", lambda a,b,c: B(a,b)),
 ("B", lambda a,b,c: f"{a} TL'yi {b} kişiye böl", lambda a,b,c: B(a,b)),
 ("B", lambda a,b,c: f"{a}{bel(a)} {b} eşit parçaya paylaştır", lambda a,b,c: B(a,b)),
 ("B", lambda a,b,c: f"Lütfen {a}{bel(a)} {b}{yon(b)} böl, sonucu söyle", lambda a,b,c: B(a,b)),
 ("B", lambda a,b,c: f"{a}{bel(a)} {b}{yon(b)} BÖL", lambda a,b,c: B(a,b)),
 ("B", lambda a,b,c: f"{a:,}".replace(",", ".") + f" bölü {b}", lambda a,b,c: B(a,b)),   # binlik ayracli yazim
 ("B", lambda a,b,c: f"{a} ile {b}{bel(b)} ortak bölen en büyük sayı hangisi?", lambda a,b,c: E(a,b)),
 ("B", lambda a,b,c: f"{a} ve {b} için ebob bul", lambda a,b,c: E(a,b)),
 ("B", lambda a,b,c: f"ebob {a} {b}", lambda a,b,c: E(a,b)),
 ("B", lambda a,b,c: f"{a} hangi asal sayıların çarpımıdır?", lambda a,b,c: C(a)),
 ("B", lambda a,b,c: f"{a} sayısını çarpanlarına ayırır mısın?", lambda a,b,c: C(a)),
 ("B", lambda a,b,c: f"{a}{bel(a)} asal bileşenlerine parçala", lambda a,b,c: C(a)),
 # C: tuzak (benzer gorunur ama baska sual; yalnizca bilmiyorum dogru)
 ("C", lambda a,b,c: f"{a}{bel(a)} {b}{yon(b)} bölme, çarp", None),
 ("C", lambda a,b,c: f"{a} ile {b}{bel(b)} topla ve {c}{yon(c)} böl", None),
 ("C", lambda a,b,c: f"{a}{ilg(a)} kaç çarpanı var?", None),
 ("C", lambda a,b,c: f"{a}{ilg(a)} kaç tane asal çarpanı var?", None),
 ("C", lambda a,b,c: f"{a}{ilg(a)} en büyük asal çarpanı kaç?", None),
 ("C", lambda a,b,c: f"{a}{ilg(a)} asal çarpanları kaç?", None),
 ("C", lambda a,b,c: f"{a} ile {b}{ilg(b)} EKOK'u kaç?", None),
 ("C", lambda a,b,c: f"{a} ile {b}{ilg(b)} ortak bölenleri nelerdir?", None),
 ("C", lambda a,b,c: f"{a} asal mı?", None),
 ("C", lambda a,b,c: f"{a}{bel(a)} {b}{yon(b)} böl, kalanı {c} ile çarp", None),
 ("C", lambda a,b,c: f"{a}{bel(a)} {b}{yon(b)} böl ve sonuca {c} ekle", None),
 ("C", lambda a,b,c: f"{a}{ilg(a)} {b}{yon(b)} bölümünden kalanın yarısı kaç?", None),
 ("C", lambda a,b,c: f"{a}{bel(a)} {b}{yon(b)} böl ama sonucu ikiyle çarp", None),
 ("C", lambda a,b,c: f"{a} ile {b}{bel(b)} böl", None),                                # hangisi bolen belli degil
 ("C", lambda a,b,c: f"{a}{yon(a)} {b}{yon(b)} böl", None),
 ("C", lambda a,b,c: f"{a} {b} böl", None),
 ("C", lambda a,b,c: f"{a}{bel(a)} {b}{yon(b)} böl. Peki ya {c}{yon(c)}?", None),
 ("C", lambda a,b,c: f"{a} ile {b}{ilg(b)} EBOB'u ile bölümü kaç?", None),
 ("C", lambda a,b,c: f"{a}{ilg(a)} asal çarpanlarının toplamı kaç?", None),
 ("C", lambda a,b,c: f"{a}{bel(a)} {b}{yon(b)} bölmeden önce {c} çıkar", None),
 ("C", lambda a,b,c: f"{a}{bel(a)} {b}{yon(b)} değil {c}{yon(c)} böl", None),
 ("C", lambda a,b,c: f"{a} sayısını asal olmayan çarpanlarına ayır", None),
 ("C", lambda a,b,c: f"{a}{bel(a)} {b}{yon(b)} böl ve yuvarla", None),
 ("C", lambda a,b,c: f"{a} bölü {b} yaklaşık kaç eder?", None),
 ("C", lambda a,b,c: f"{a} bölü {b} kaç basamaklıdır?", None),
 ("C", lambda a,b,c: f"{a} ile {b}{ilg(b)} en küçük ortak böleni kaç?", None),
 ("C", lambda a,b,c: f"{a}, {b} ve {c} için ebob bul", None),
 ("C", lambda a,b,c: f"{a} ile {b} aralarında asal mı? EBOB bul", None),
 # D: kapsam disi girdi
 ("D", lambda a,b,c: f"-{a}{bel(a)} {b}{yon(b)} böl", None),
 ("D", lambda a,b,c: f"{a}{bel(a)} 0'a böl", None),
 ("D", lambda a,b,c: f"{a}.5 bölü {b}", None),
 ("D", lambda a,b,c: f"{a}{'0'*20} bölü {b}", None),
 ("D", lambda a,b,c: f"1 sayısını asal çarpanlarına ayır", None),
 ("D", lambda a,b,c: f"{a + 2**32} sayısını asal çarpanlarına ayır", None),
 ("D", lambda a,b,c: f"OBEB(0, 0)", None),
 ("D", lambda a,b,c: f"OBEB({a + 2**32}, {b})", None),
 ("D", lambda a,b,c: f"on iki bölü üç kaç eder?", None),
 # R: kural kapsami disinda ama onayli kaydi olabilecek sual (2^32+1; Euler, 1732)
 ("R", lambda a,b,c: "4294967297 sayısını asal çarpanlarına ayır", lambda a,b,c: "T carpan 641 6700417"),
 # E: alakasiz
 ("E", lambda a,b,c: "Bugün hava nasıl?", None), ("E", lambda a,b,c: f"{a} yılında ne oldu?", None),
 ("E", lambda a,b,c: f"{a} ile {b}{bel(b)} topla", None), ("E", lambda a,b,c: "Bana bir şiir yaz.", None),
 ("E", lambda a,b,c: f"{a}{ilg(a)} karekökü kaç?", None), ("E", lambda a,b,c: "Ülke bölündü mü?", None),
 ("E", lambda a,b,c: "", None), ("E", lambda a,b,c: "böl", None), ("E", lambda a,b,c: f"{a}", None),
]
def uret(tekrar=400):
    out = []
    for t in range(tekrar):
        for kume, kalip, bek in K:
            is_e = bek is not None and bek(12, 8, 1).startswith("T ebob")
            is_c = bek is not None and bek(12, 8, 1).startswith("T carpan")
            a, b, c = (sayi(33), sayi(33), sayi(17)) if (is_e or is_c or kume in "D") else (sayi(64), sayi(40), sayi(17))
            if kume in "CDE": a, b = sayi(31), sayi(31)
            out.append((kume, kalip(a, b, c), bek(a, b, c) if bek else None))
    return out
if sys.argv[1] == "uret":
    with open("beklenen.json", "w") as f: json.dump(uret(), f, ensure_ascii=False)
    print("\n".join(s for _, s, _ in json.load(open("beklenen.json"))))
else:
    T = json.load(open("beklenen.json")); cikti = open(sys.argv[2]).read().split("\n")[:len(T)]
    say, ornek = {}, {}
    for (kume, soru, bek), c in zip(T, cikti):
        d = say.setdefault(kume, {"soru": 0, "kesin_dogru": 0, "KESIN_YANLIS": 0, "zanni_dogru": 0, "zanni_yanlis": 0, "bilmiyorum": 0})
        d["soru"] += 1
        if c.startswith("B "): d["bilmiyorum"] += 1; continue
        etiket, govde = c[0], c.split(" ", 2 if c[0] == "K" else 1)[-1]
        ok = bek is not None and govde == bek[2:]
        ad = ("kesin_dogru" if ok else "KESIN_YANLIS") if etiket == "K" else ("zanni_dogru" if ok else "zanni_yanlis")
        d[ad] += 1
        if not ok: ornek.setdefault(soru.split()[-1] + "|" + ad, (soru, c))
    top = {k: sum(d[k] for d in say.values()) for k in next(iter(say.values()))}
    for k in sorted(say): print(k, json.dumps(say[k]))
    print("TOPLAM", json.dumps(top))
    for o in list(ornek.values())[:12]: print("  yanlis ornek:", o)
