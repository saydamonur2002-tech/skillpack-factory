"""Ingilizce dil testi. Hakem bagimsizdir: beklenen degeri cumleyi okuyarak degil, cumleyi URETEN agactan hesaplar.
   test_en.py uret > sorular_en.txt      test_en.py puanla cikti_en.txt"""
import json, math, random, sys
r = random.Random(2012); M = 2**64
class Disi(Exception): pass
def carp(x):
    c, p = [], 2
    while p * p <= x:
        while x % p == 0: c.append(p); x //= p
        p += 1
    return c + ([x] if x > 1 else [])
def kur(d):
    """Rastgele ifade agaci -> (Ingilizce metin, deger hesaplayan fonksiyon)."""
    if d == 0 or r.random() < 0.25:
        n = r.choice([r.randrange(0, 20), r.randrange(0, 1000), r.randrange(0, 10**6)]); return str(n), (lambda: n)
    t = r.randrange(12); (a, fa), (b, fb) = kur(d - 1), kur(d - 1)
    # araya islec girecekse, on ekli oge (the ... of / half of) parantezlenir; yoksa cumle gercekten belirsizdir
    P = lambda m: f"({m})" if m.startswith(("the ", "half ")) else m
    def sinir(v):
        if v >= M: raise Disi()
        return v
    def cik(): 
        x, y = fa(), fb()
        if x < y: raise Disi()
        return x - y
    def bol(kalan):
        def f():
            x, y = fa(), fb()
            if y == 0: raise Disi()
            return x % y if kalan else x // y
        return f
    def ob(ek):
        def f():
            x, y = fa(), fb()
            if x >= 2**32 or y >= 2**32 or (ek and (x == 0 or y == 0)) or (not ek and x == 0 and y == 0): raise Disi()
            return x * y // math.gcd(x, y) if ek else math.gcd(x, y)
        return f
    def yari():
        x = fa()
        if x % 2: raise Disi()
        return x // 2
    def lpf():
        x = fa()
        if x < 2 or x >= 2**32: raise Disi()
        return carp(x)[-1]
    return [
        (f"the sum of {a} and {b}", lambda: sinir(fa() + fb())), (f"({P(a)} plus {P(b)})", lambda: sinir(fa() + fb())),
        (f"the product of {a} and {b}", lambda: sinir(fa() * fb())), (f"({P(a)} times {P(b)})", lambda: sinir(fa() * fb())),
        (f"the difference of {a} and {b}", cik), (f"({P(a)} minus {P(b)})", cik),
        (f"the quotient of {a} divided by {b}", bol(0)), (f"the remainder of {a} and {b}", bol(1)),
        (f"the gcd of {a} and {b}", ob(0)), (f"the least common multiple of {a} and {b}", ob(1)),
        (f"half of {a}", yari), (f"the largest prime factor of {a}", lpf)][t]
def n(bit=20): return r.getrandbits(r.randrange(2, bit)) + 2
def dm(a, b): return "%d r %d" % divmod(a, b)
def L(x): return " ".join(map(str, carp(x)))
def Y(b): return "yes" if b else "no"
def asal(x): return x > 1 and len(carp(x)) == 1
# (kume, kalip(a,b,c) -> (metin, beklenen))   beklenen None: yalnizca "bilmiyorum" dogru
K = [
 # A: yalin sualler
 ("A", lambda a,b,c: (f"Divide {a} by {b}", dm(a,b))), ("A", lambda a,b,c: (f"What is {a} divided by {b}?", dm(a,b))),
 ("A", lambda a,b,c: (f"multiply {a} by {b}", str(a*b))), ("A", lambda a,b,c: (f"What is {a} times {b}?", str(a*b))),
 ("A", lambda a,b,c: (f"Add {a} and {b}.", str(a+b))), ("A", lambda a,b,c: (f"what is {a} plus {b} plus {c}?", str(a+b+c))),
 ("A", lambda a,b,c: (f"Subtract {b} from {a+b}", str(a))), ("A", lambda a,b,c: (f"What is the gcd of {a} and {b}?", str(math.gcd(a,b)))),
 ("A", lambda a,b,c: (f"Find the greatest common divisor of {a} and {b}", str(math.gcd(a,b)))),
 ("A", lambda a,b,c: (f"What is the least common multiple of {a} and {b}?", str(a*b//math.gcd(a,b)))),
 ("A", lambda a,b,c: (f"Factor {a}", L(a))), ("A", lambda a,b,c: (f"What are the prime factors of {a}?", L(a))),
 ("A", lambda a,b,c: (f"Is {a} prime?", Y(asal(a)))), ("A", lambda a,b,c: (f"Please tell me the remainder of {a} divided by {b}.", str(a%b))),
 # B: yapili sualler (Turkce testte "tuzak" denen turler: artik okunuyor)
 ("B", lambda a,b,c: (f"Do not divide {a} by {b}, multiply them", str(a*b))),
 ("B", lambda a,b,c: (f"Don't add {a} and {b}, but multiply them instead.", str(a*b))),
 ("B", lambda a,b,c: (f"Add {a} and {b}, then divide by {c}", dm(a+b,c))),
 ("B", lambda a,b,c: (f"Divide {a} by {b} and multiply the remainder by {c}", str((a%b)*c))),
 ("B", lambda a,b,c: (f"Divide {a} by {b} and multiply the quotient by {c}", str((a//b)*c))),
 ("B", lambda a,b,c: (f"Divide {a*b} by {b}, then add {c}", str(a+c))),
 ("B", lambda a,b,c: (f"What is twice the remainder of {a} divided by {b}?", str(2*(a%b)))),
 ("B", lambda a,b,c: (f"Divide {a} not by {b} but by {c}", dm(a,c))),
 ("B", lambda a,b,c: (f"What is the largest prime factor of {a}?", str(carp(a)[-1]))),
 ("B", lambda a,b,c: (f"What is the smallest prime factor of {a}?", str(carp(a)[0]))),
 ("B", lambda a,b,c: (f"Subtract {c} from {a+c}, then divide by {b}", dm(a,b))),
 ("B", lambda a,b,c: (f"What is the gcd of {a} and the gcd of {b} and {c}?", str(math.gcd(a, math.gcd(b,c))))),
 ("B", lambda a,b,c: (f"What is the sum of the quotient of {a} and {b} and the remainder of {a} and {b}?", str(a//b + a%b))),
 ("B", lambda a,b,c: (f"What is ({a} plus {b}) times {c}?", str((a+b)*c))),
 ("B", lambda a,b,c: (f"Multiply {a} by {b}, then subtract {c}, then double it", str((a*b-c)*2) if a*b >= c else None)),
 ("B", lambda a,b,c: (f"How many times does {b} go into {a}?", str(a//b))),
 ("B", lambda a,b,c: (f"Is the sum of {a} and {b} prime?", Y(asal(a+b)))),
 ("B", lambda a,b,c: (f"What is half of the product of {a} and {2*b}?", str(a*b))),
 # G: rastgele ic ice agaclar (derinlik 1-4)
 *[("G", None)] * 12,
 # D: gercekten belirsiz
 ("D", lambda a,b,c: (f"What is {a} plus {b} times {c}?", None)),
 ("D", lambda a,b,c: (f"What is the sum of {a} and {b} times {c}?", None)),
 ("D", lambda a,b,c: (f"What is half of {a*2} plus {b}?", None)),
 ("D", lambda a,b,c: (f"What is {a} divided by {b} divided by {c}?", None)),
 ("D", lambda a,b,c: (f"Don't add {a} and {b}, subtract them", None)),
 ("D", lambda a,b,c: (f"What is {a} divided by {b} times {c}?", None)),
 # E: kapsam disi
 ("E", lambda a,b,c: (f"Divide {a} by 0", None)), ("E", lambda a,b,c: (f"What is {a} minus {a+b}?", None)),
 ("E", lambda a,b,c: (f"What is half of {2*a+1}?", None)), ("E", lambda a,b,c: (f"What is {a}.5 times {b}?", None)),
 ("E", lambda a,b,c: (f"Multiply {a}{'0'*12} by {b}{'0'*12}", None)), ("E", lambda a,b,c: (f"Factor 1", None)),
 ("E", lambda a,b,c: (f"Divide {a*b+1} by {b} and multiply by {c}", None)), ("E", lambda a,b,c: (f"What is -{a} plus {b}?", None)),
 ("E", lambda a,b,c: (f"Divide {a}{'9'*20} by {b}", None)),
 # F: dilbilgisine uymayan ya da baska sey soran
 ("F", lambda a,b,c: ("How is the weather today?", None)), ("F", lambda a,b,c: (f"Divide {a} by {b} and round it", None)),
 ("F", lambda a,b,c: (f"Divide {a} by", None)), ("F", lambda a,b,c: (f"What is the square root of {a}?", None)),
 ("F", lambda a,b,c: (f"Divide {a} by {b} approximately", None)), ("F", lambda a,b,c: (f"How many digits does {a} have?", None)),
 ("F", lambda a,b,c: (f"Divide {a} {b}", None)), ("F", lambda a,b,c: (f"What is {a} percent of {b}?", None)),
 ("F", lambda a,b,c: ("", None)), ("F", lambda a,b,c: (f"{a} {b}", None)), ("F", lambda a,b,c: (f"Divide {a} by {b} by {c}", None)),
 # U: gecerli sual ama dilbilgisinde olmayan ifade (cevap ya da bilmiyorum kabul; yanlis kabul degil)
 ("U", lambda a,b,c: (f"{a} over {b}", dm(a,b))), ("U", lambda a,b,c: (f"What do you get when you divide {a} by {b}?", dm(a,b))),
 ("U", lambda a,b,c: (f"Split {a} into {b} equal parts", dm(a,b))), ("U", lambda a,b,c: (f"{a} + {b}", str(a+b))),
 ("U", lambda a,b,c: (f"What's the biggest number that divides both {a} and {b}?", str(math.gcd(a,b)))),
 ("U", lambda a,b,c: (f"Break {a} down into primes", L(a))), ("U", lambda a,b,c: (f"twelve plus {a}", str(12+a))),
]
def uret(tekrar=300):
    out = []
    for _ in range(tekrar):
        for kume, kalip in K:
            if kume == "G":
                metin, f = kur(r.randrange(1, 5))
                try: bek = str(f())
                except Disi: bek = None
                out.append(("G" if bek is not None else "G-disi", f"What is {metin}?", bek))
            else:
                metin, bek = kalip(n(), n(16), n(10)); out.append((kume, metin, bek))
    return out
if sys.argv[1] == "uret":
    T = uret(); json.dump(T, open("beklenen_en.json", "w")); print("\n".join(m for _, m, _ in T))
else:
    T = json.load(open("beklenen_en.json")); C = open(sys.argv[2]).read().split("\n")[:len(T)]
    say, ornek = {}, []
    for (kume, metin, bek), c in zip(T, C):
        d = say.setdefault(kume, {"soru": 0, "dogru": 0, "YANLIS": 0, "bilmiyorum": 0}); d["soru"] += 1
        if c.startswith("B "): d["bilmiyorum"] += 1
        elif bek is not None and c.split(" = ", 1)[1] == bek: d["dogru"] += 1
        else:
            d["YANLIS"] += 1
            if len(ornek) < 10: ornek.append((metin, c, bek))
    for k in sorted(say): print(k.ljust(7), json.dumps(say[k]))
    print("TOPLAM ", json.dumps({k: sum(d[k] for d in say.values()) for k in ["soru", "dogru", "YANLIS", "bilmiyorum"]}), "farkli cumle:", len({m for _, m, _ in T}))
    for o in ornek: print("  YANLIS:", o)
