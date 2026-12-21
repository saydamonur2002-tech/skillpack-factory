#!/usr/bin/env python3
"""Bagimsiz denetleyici. C programlarindan hicbir sey almaz: sualleri ve beklenen cevaplari Python'un
Fraction'i ve kendi kucuk algoritmalariyla uretir. Skill'i calistirmaz; skill kendi calistir.sh'iyle calisir.

  python3 denetle.py uret <paket> <adet> <klasor> [kayit.txt]   -> <klasor>/sualler.txt, <klasor>/beklenen.txt
  python3 denetle.py karsilastir <sualler> <beklenen> <cikti>   -> sayim ve uyusmayan satirlar

beklenen satiri: "K <deger>" (cikti " = <deger>" ile bitmeli) ya da "B" (cikti B ile baslamali).
"""
import sys, random, re, math
from fractions import Fraction as F

# ---------- yazim (C'den bagimsiz yazildi) ----------
def tam(fr):
    return fr.denominator == 1

def ondalik(fr):
    """sonlu ondalik ise tam ondalik metni, degilse None"""
    q = fr.denominator; c2 = c5 = 0
    while q % 2 == 0: q //= 2; c2 += 1
    while q % 5 == 0: q //= 5; c5 += 1
    if q != 1: return None
    k = max(c2, c5)
    n = abs(fr.numerator) * 10**k // fr.denominator
    s = str(n).rjust(k + 1, '0')
    s = s[:-k] + '.' + s[-k:]
    return ('-' if fr < 0 else '') + s

def yaklasik(fr):
    v = abs(fr.numerator) * 10**6
    d = (2 * v + fr.denominator) // (2 * fr.denominator)        # yarim yukari
    return ('-' if fr < 0 and d else '') + f"{d // 10**6}.{d % 10**6:06d}"

def yaz(fr, yak=True):
    if tam(fr): return str(fr.numerator)
    o = ondalik(fr)
    if o is not None: return o
    s = f"{fr.numerator}/{fr.denominator}"
    return s + " ≈ " + yaklasik(fr) if yak else s

def sayi_metni(fr, kesir_izin=True):
    """sual icinde bir sayinin yazilisi"""
    if tam(fr): return str(fr.numerator)
    o = ondalik(fr)
    if o is not None and (random.random() < 0.6 or not kesir_izin): return o
    return f"{fr.numerator}/{fr.denominator}"

def rsayi(kesir=True, eksi=True, buyuk=100):
    r = random.random()
    if r < 0.55: v = F(random.randint(0, buyuk))
    elif r < 0.8: v = F(random.randint(0, buyuk * 10), 10)
    elif kesir: v = F(random.randint(0, buyuk), random.randint(1, 12))
    else: v = F(random.randint(0, buyuk * 100), 100)
    if eksi and random.random() < 0.2: v = -v
    return v

def liste_metni(xs):
    ss = [sayi_metni(x) for x in xs]
    if len(ss) > 1 and random.random() < 0.5: return ", ".join(ss[:-1]) + " and " + ss[-1]
    return ", ".join(ss)

# ---------- paketler ----------
def g_yuzde(n):
    out = []
    for _ in range(n):
        x, y = rsayi(eksi=False), rsayi()
        t = random.choice(["What is {x} percent of {y}?", "{x}% of {y}", "calculate {x} percent of {y}", "what's {x} per cent of the {y}?", "tell me {x} percent of {y}"])
        out.append((t.format(x=sayi_metni(x), y=sayi_metni(y)), "K " + yaz(x * y / 100)))
    out += [("What is 15 percent?", "B"), ("what percent of 80 is 12?", "B"), ("15 percent of", "B")]
    return out

def g_us(n):
    out = []
    for _ in range(n):
        a = F(random.randint(-12, 12)) if random.random() < 0.7 else F(random.randint(1, 9), random.randint(2, 9))
        e = random.randint(-4, 14)
        if a == 0 and e < 0: e = -e
        if a < 0:
            t = random.choice(["(" + sayi_metni(a) + ")^{e}", "negative " + sayi_metni(-a) + " to the power of {e}"])
        else:
            t = random.choice(["What is {a} to the power of {e}?", "{a}^{e}", "{a} raised to the power of {e}", "compute {a} raised to {e}"])
        out.append((t.format(a=sayi_metni(a), e=e), "K " + yaz(a ** e)))
    out += [("5 squared", "K 25"), ("2 cubed", "K 8"), ("2 to the 10th power", "K 1024"), ("-2^2", "B"),
            ("2 to the power of 0.5", "B"), ("0^-1", "B"), ("2 to the power of 5000", "B")]
    return out

def g_karekok(n):
    out = []
    for _ in range(n):
        r = random.random()
        if r < 0.5: k = F(random.randint(0, 10**6)) ** 2
        elif r < 0.7: k = F(random.randint(1, 99), random.randint(1, 99)) ** 2
        else: k = F(random.randint(2, 10**6))
        t = random.choice(["What is the square root of {n}?", "sqrt({n})", "square root of {n}", "find the square root of {n}", "√{n}"])
        rt = None
        p, q = k.numerator, k.denominator
        if math.isqrt(p) ** 2 == p and math.isqrt(q) ** 2 == q: rt = F(math.isqrt(p), math.isqrt(q))
        out.append((t.format(n=sayi_metni(k)), "K " + yaz(rt) if rt is not None else "B"))
    out += [("square root of -4", "B"), ("square root of 2", "B"), ("square root", "B")]
    return out

def g_enbk(n):
    out = []
    for _ in range(n):
        xs = [rsayi() for _ in range(random.randint(1, 10))]
        b = random.random() < 0.5
        if len(xs) == 2 and random.random() < 0.5:
            w = random.choice(["larger", "bigger", "greater"] if b else ["smaller", "lower"])
            out.append((f"Which is {w}, {sayi_metni(xs[0])} or {sayi_metni(xs[1])}?", "K " + yaz(max(xs) if b else min(xs))))
            continue
        w = random.choice(["largest", "biggest", "greatest", "maximum", "highest"] if b else ["smallest", "least", "lowest", "minimum"])
        t = random.choice(["Which is the {w} number in this list: {l}?", "what is the {w} of {l}", "find the {w} among {l}", "{w} of these numbers: {l}"])
        out.append((t.format(w=w, l=liste_metni(xs)), "K " + yaz(max(xs) if b else min(xs))))
    out += [("which is the largest", "B"), ("largest number", "B")]
    return out

def g_ortalama(n):
    out = []
    for _ in range(n):
        xs = [rsayi() for _ in range(random.randint(1, 12))]
        t = random.choice(["What is the average of {l}?", "mean of {l}", "calculate the average of the numbers {l}", "find the arithmetic mean of {l}"])
        out.append((t.format(l=liste_metni(xs)), "K " + yaz(sum(xs, F(0)) / len(xs))))
    out += [("average of", "B"), ("what is the average", "B")]
    return out

def medyan(xs):
    s = sorted(xs); n = len(s)
    return s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2

def g_medyan(n):
    out = []
    for _ in range(n):
        xs = [rsayi() for _ in range(random.randint(1, 12))]
        t = random.choice(["Find the median of {l}.", "what is the median of {l}?", "median of the numbers {l}"])
        out.append((t.format(l=liste_metni(xs)), "K " + yaz(medyan(xs))))
    out += [("median", "B")]
    return out

def g_yd(n):
    out = []
    for _ in range(n):
        a = rsayi(eksi=False)
        if a == 0: a = F(7)
        b = rsayi(eksi=False)
        r = (b - a) / a * 100
        kind = random.choice(["increase", "decrease", "change"])
        if kind == "increase": exp = "K " + yaz(r) + " percent" if r >= 0 else "B"
        elif kind == "decrease": exp = "K " + yaz(-r) + " percent" if r <= 0 else "B"
        else: exp = "K " + yaz(r) + " percent"
        if random.random() < 0.5:
            t = f"What is the percent {kind} from {sayi_metni(a)} to {sayi_metni(b)}?"
        else:
            t = f"Sales were {sayi_metni(a)} in January and {sayi_metni(b)} in February. What is the percent {kind}?"
        out.append((t, exp))
    out += [("percent increase from 0 to 5", "B"), ("Prices were 40 in 2020 and 50 in 2024. What is the percentage change?", "K 25 percent")]
    return out

def kesir_yaz(fr):
    if tam(fr): return str(fr.numerator)
    o = ondalik(fr)
    return f"{fr.numerator}/{fr.denominator} (" + (o if o is not None else "≈ " + yaklasik(fr)) + ")"

def g_kesir(n):
    out = []
    for _ in range(n):
        x = F(random.randint(-20, 20), random.randint(1, 20)); y = F(random.randint(-20, 20), random.randint(1, 20))
        sx = f"{x.numerator}/{x.denominator}"; sy = f"{y.numerator}/{y.denominator}"   # en az biri a/b yazili
        op = random.choice(["plus", "minus", "times", "divided by", "+", "*", "multiplied by"])
        if op in ("divided by",) and y == 0: exp = "B"
        else:
            v = {"plus": x + y, "+": x + y, "minus": x - y, "times": x * y, "*": x * y, "multiplied by": x * y,
                 "divided by": x / y if y else None}[op]
            exp = "K " + kesir_yaz(v)
        out.append((random.choice(["What is {a} {o} {b}?", "{a} {o} {b}", "calculate {a} {o} {b}"]).format(a=sx, o=op, b=sy), exp))
    out += [("2 plus 3", "B"), ("sum of 1/3 and 1/6", "K 1/2 (0.5)"), ("1/2 divided by 0", "B")]
    return out

def g_ss(n):
    out = []
    for _ in range(n):
        xs = [F(random.randint(-20, 30)) if random.random() < 0.8 else rsayi() for _ in range(random.randint(1, 10))]
        orn = random.random() < 0.3 and len(xs) >= 2
        sd = random.random() < 0.6
        m = sum(xs, F(0)) / len(xs)
        var = sum((x - m) ** 2 for x in xs) / (len(xs) - 1 if orn else len(xs))
        w = ("sample " if orn else random.choice(["", "population "])) + ("standard deviation" if sd else "variance")
        t = random.choice(["What is the {w} of {l}?", "{w} of {l}", "calculate the {w} for these numbers: {l}"]).format(w=w, l=liste_metni(xs))
        if not sd: out.append((t, "K " + yaz(var))); continue
        p, q = var.numerator, var.denominator
        if math.isqrt(p) ** 2 == p and math.isqrt(q) ** 2 == q:
            out.append((t, "K " + yaz(F(math.isqrt(p), math.isqrt(q))))); continue
        s = math.isqrt(p * 10**12 // q)
        if (2 * s + 1) ** 2 * q <= 4 * p * 10**12: s += 1
        out.append((t, f"K sqrt({yaz(var, False)}) ≈ {s // 10**6}.{s % 10**6:06d}"))
    out += [("sample standard deviation of 5", "B"), ("standard deviation", "B")]
    return out

# islem-onceligi: agac -> metin (oncelige gore gereken parantezle) ve deger
PREC = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 4}
def agac(d):
    if d == 0 or random.random() < 0.3:
        v = F(random.randint(0, 30)) if random.random() < 0.85 else F(random.randint(1, 99), 10)
        return ('n', v)
    op = random.choice('+-*/+-*/^')
    if op == '^': return ('^', agac(0), ('n', F(random.randint(0, 3))))
    return (op, agac(d - 1), agac(d - 1))
def deger(t):
    if t[0] == 'n': return t[1]
    a, b = deger(t[1]), deger(t[2])
    if t[0] == '+': return a + b
    if t[0] == '-': return a - b
    if t[0] == '*': return a * b
    if t[0] == '/': return a / b               # ZeroDivisionError -> B
    return a ** int(b)
def metin(t, kelime):
    if t[0] == 'n': return sayi_metni(t[1], kesir_izin=False)
    op = t[0]
    def alt(c, sag):
        s = metin(c, kelime)
        if c[0] != 'n':
            pc, p = PREC[c[0]], PREC[op]
            if op == '^': need = pc <= p if not sag else pc < p
            else: need = pc < p or (sag and pc == p)
            if need: s = "(" + s + ")"
        return s
    W = {'+': ['plus', '+'], '-': ['minus', '-'], '*': ['times', '*', 'multiplied by', 'x'], '/': ['divided by', '/'], '^': ['^', 'to the power of']}
    o = random.choice(W[op]) if kelime else op
    return f"{alt(t[1], False)} {o} {alt(t[2], True)}"
def g_io(n):
    out = []
    while len(out) < n:
        t = agac(random.randint(1, 4))
        if t[0] == 'n': continue
        try: v = deger(t); exp = "K " + yaz(v)
        except ZeroDivisionError: exp = "B"
        if exp != "B" and (abs(v.numerator) > 2**80 or v.denominator > 2**80): continue
        s = metin(t, random.random() < 0.5)
        out.append((random.choice(["What is {}?", "{}", "calculate {}"]).format(s), exp))
    out += [("What is 7 plus 8 times 2?", "K 23"), ("-2^2", "K -4"), ("2^-1", "K 0.5"), ("(1+2", "B"), ("5", "B")]
    return out

BIRIM = {  # ad: (boyut, taban birimde deger)  tanim geregi tam
    'meters': (1, F(1)), 'centimeters': (1, F(1, 100)), 'millimeters': (1, F(1, 1000)), 'kilometers': (1, F(1000)),
    'inches': (1, F('0.0254')), 'feet': (1, F('0.3048')), 'yards': (1, F('0.9144')), 'miles': (1, F('1609.344')),
    'grams': (2, F(1, 1000)), 'kilograms': (2, F(1)), 'pounds': (2, F('0.45359237')), 'ounces': (2, F('0.45359237') / 16),
    'liters': (3, F(1)), 'milliliters': (3, F(1, 1000)), 'gallons': (3, F('3.785411784')),
    'celsius': (4, None), 'fahrenheit': (4, None), 'kelvin': (4, None)}
def sic(x, k, h):
    c = x if k == 'celsius' else (x - 32) * F(5, 9) if k == 'fahrenheit' else x - F('273.15')
    if c < F('-273.15'): return None
    return c if h == 'celsius' else c * F(9, 5) + 32 if h == 'fahrenheit' else c + F('273.15')
def g_bd(n):
    out = []; ad = list(BIRIM)
    for _ in range(n):
        k = random.choice(ad); h = random.choice(ad); x = rsayi(kesir=False, eksi=(BIRIM[k][0] == 4))
        if BIRIM[k][0] != BIRIM[h][0]: exp = "B"
        elif BIRIM[k][0] == 4:
            y = sic(x, k, h); exp = "B" if y is None else "K " + yaz(y)
        else: exp = "K " + yaz(x * BIRIM[k][1] / BIRIM[h][1])
        dk = ("degrees " if BIRIM[k][0] == 4 and random.random() < 0.5 else "") + k
        dh = ("degrees " if BIRIM[h][0] == 4 and random.random() < 0.5 else "") + h
        t = random.choice(["convert {x} {k} to {h}", "What is {x} {k} in {h}?", "how many {h} are in {x} {k}?", "{x} {k} into {h}"])
        out.append((t.format(x=sayi_metni(x, False), k=dk, h=dh), exp))
    out += [("What is the boiling point of water in Fahrenheit?", "B"), ("-40 degrees F in degrees C", "K -40")]
    return out

def terim_metni(c, us, ilk):
    if c == 0: return None
    s = ("-" if c < 0 else "") if ilk else (" - " if c < 0 else " + ")
    a = abs(c)
    k = "" if (a == 1 and us > 0) else sayi_metni(a, kesir_izin=False)
    v = "" if us == 0 else ("x" if us == 1 else random.choice(["x^2", "x squared", "x²"]))
    return s + k + v
def poli(cs):
    parts = []; ilk = True
    for us in (2, 1, 0):
        t = terim_metni(cs[us], us, ilk)
        if t: parts.append(t); ilk = False
    return "".join(parts) if parts else "0"
def g_denklem(n):
    out = []
    for _ in range(n):
        r = random.random()
        if r < 0.35:          # dogrusal
            b = F(random.choice([i for i in range(-9, 10) if i])); c = F(random.randint(-30, 30))
            cs = [c, b, F(0)]; exp = "K x = " + yaz(-c / b)
        elif r < 0.75:        # rasyonel kokler
            a = F(random.choice([1, 1, 2, -1, 3, 4])); r1 = F(random.randint(-9, 9), random.choice([1, 1, 2])); r2 = F(random.randint(-9, 9), random.choice([1, 1, 2]))
            cs = [a * r1 * r2, -a * (r1 + r2), a]
            lo, hi = sorted([r1, r2])
            exp = "K x = " + yaz(lo) + ("" if lo == hi else " or x = " + yaz(hi))
        elif r < 0.88:        # gercek kok yok
            a = F(random.randint(1, 5)); cs = [F(random.randint(1, 20)), F(0), a]; exp = "K no real solution"
        else:                 # irrasyonel
            k = random.choice([2, 3, 5, 6, 7, 8, 10]); cs = [F(-k), F(0), F(1)]; exp = "B"
        if any(c.denominator not in (1, 2, 4, 5, 10) for c in cs): continue
        # bir kismini saga tasi
        sag = [F(0), F(0), F(0)]
        if random.random() < 0.5:
            sag[0] = F(random.randint(-10, 10)); cs = [cs[0] + sag[0], cs[1], cs[2]]
        t = random.choice(["How do I solve {e}?", "Solve {e}.", "solve {e}", "{e}"])
        eq = poli(cs) + random.choice([" = ", " equals "]) + poli(sag)
        out.append((t.format(e=eq), exp))
    out += [("x + y = 3", "B"), ("x^3 = 8", "B"), ("2x = 2x", "K every x is a solution"), ("2x = 2x + 1", "K no solution"), ("1/2x + 1 = 0", "B")]
    return out

# xox: Python minimax (C'den bagimsiz), esitlikte en kucuk kare
CIZ = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
def kaz(b):
    for a, c, d in CIZ:
        if b[a] != '.' and b[a] == b[c] == b[d]: return b[a]
    return None
from functools import lru_cache
@lru_cache(None)
def mm(b, me):
    w = kaz(b)
    if w: return 1 if w == me else -1
    if '.' not in b: return 0
    op = 'o' if me == 'x' else 'x'
    return max(-mm(b[:i] + me + b[i+1:], op) for i in range(9) if b[i] == '.')
def en_iyi(b, me):
    op = 'o' if me == 'x' else 'x'
    vs = [(-mm(b[:i] + me + b[i+1:], op), i) for i in range(9) if b[i] == '.']
    best = max(v for v, _ in vs)
    return best, min(i for v, i in vs if v == best)
def ad(v, me): return "draw" if v == 0 else ("x wins" if (v > 0) == (me == 'x') else "o wins")
def g_xox(n):
    out = []
    while len(out) < n:
        b = '.' * 9; me = 'x'
        for _ in range(random.randint(0, 7)):
            if kaz(b) or '.' not in b: break
            i = random.choice([i for i in range(9) if b[i] == '.']); b = b[:i] + me + b[i+1:]; me = 'o' if me == 'x' else 'x'
        if kaz(b) or '.' not in b: continue
        g = b; pre = ""
        q = "tic tac toe " + random.choice([b, b[:3] + "/" + b[3:6] + "/" + b[6:], "board: " + b])
        if random.random() < 0.4:
            i = random.choice([i for i in range(9) if b[i] == '.'])
            q += random.choice([" my move ", ", i play ", " my move cell "]) + str(i + 1)
            b = b[:i] + me + b[i+1:]; pre = f"you ({me}) played {i + 1}; "; me = 'o' if me == 'x' else 'x'
            w = kaz(b)
            if w or '.' not in b:
                out.append((q, f"K {pre}game over: {w + ' wins' if w else 'draw'}; board {b}")); continue
        v, h = en_iyi(b, me); b2 = b[:h] + me + b[h+1:]; w = kaz(b2)
        if w or '.' not in b2: exp = f"K {pre}I ({me}) play {h + 1}; board {b2}; game over: {w + ' wins' if w else 'draw'}"
        else: exp = f"K {pre}I ({me}) play {h + 1}; board {b2}; with best play: {ad(v, me)}"
        out.append((q, exp))
    v, h = en_iyi('.' * 9, 'x'); b = '.' * 9; b = b[:h] + 'x' + b[h+1:]
    out += [("Play tic tac toe with me.", f'K I am x and I play {h + 1}; board {b}; you are o: write "tic tac toe {b} my move N" (cells 1-9, row by row)'),
            ("tic tac toe xxxooo...", "B"), ("tic tac toe xx.......", "B"), ("Let's play twenty questions.", "B")]
    return out

def g_kayit(n, dosya):
    kay = []
    for l in open(dosya, encoding='utf-8'):
        if l.startswith('#') or ' | ' not in l: continue
        a, c = l.rstrip('\n').split(' | ', 1)
        kay.append((" ".join(re.findall(r"[a-z']+", a.lower())), c))
    out = []
    for a, c in kay:
        for _ in range(3):
            s = a if random.random() < 0.5 else a.capitalize()
            s += random.choice(["", "?", "!", ".", " ?"])
            out.append((s, "K " + c))
    out += [("Tell me a joke.", "B"), ("hello 5", "B"), ("what is the weather", "B"), ("How are you feeling about life?", "B")]
    return out

URET = {'yuzde': g_yuzde, 'us': g_us, 'karekok': g_karekok, 'en-buyuk-kucuk': g_enbk, 'ortalama': g_ortalama,
        'medyan': g_medyan, 'yuzde-degisim': g_yd, 'kesir': g_kesir, 'standart-sapma': g_ss, 'islem-onceligi': g_io,
        'birim-donusum': g_bd, 'denklem': g_denklem, 'xox': g_xox}

def main():
    if sys.argv[1] == 'uret':
        p, n, k = sys.argv[2], int(sys.argv[3]), sys.argv[4]
        random.seed(p + "-2026-12-12")
        cs = g_kayit(n, sys.argv[5]) if p in ('selam', 'kendini-tanit') else URET[p](n)
        with open(k + '/sualler.txt', 'w', encoding='utf-8') as f: f.writelines(s + '\n' for s, _ in cs)
        with open(k + '/beklenen.txt', 'w', encoding='utf-8') as f: f.writelines(e + '\n' for _, e in cs)
        print(p, len(cs), "sual")
    else:
        s = open(sys.argv[2], encoding='utf-8').read().splitlines()
        e = open(sys.argv[3], encoding='utf-8').read().splitlines()
        c = open(sys.argv[4], encoding='utf-8').read().splitlines()
        assert len(s) == len(e) == len(c), (len(s), len(e), len(c))
        kd = ky = bd = kacti = fazla = 0; kotu = []
        for a, b, d in zip(s, e, c):
            if b == "B":
                if d.startswith("B"): bd += 1
                else: fazla += 1; kotu.append(("beklenen B, verilen K", a, d))
            else:
                if d.startswith("B"): kacti += 1; kotu.append(("beklenen K, verilen B", a, d + "   | beklenen " + b[2:]))
                elif d.endswith(" = " + b[2:]): kd += 1
                else: ky += 1; kotu.append(("YANLIS K", a, d + "   | beklenen " + b[2:]))
        print(f"sual {len(s)}  K dogru {kd}  yanlis K {ky + fazla} (deger yanlis {ky}, B olmaliydi {fazla})  B dogru {bd}  K olmaliydi ama B {kacti}")
        for k in kotu[:15]: print("  ", k[0], "|", k[1], "->", k[2])

main()
