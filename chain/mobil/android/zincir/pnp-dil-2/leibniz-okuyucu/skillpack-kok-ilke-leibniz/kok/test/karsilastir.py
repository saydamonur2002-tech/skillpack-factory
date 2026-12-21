"""C cekirdegini bagimsiz Python hakemiyle karsilastirir (divmod, math.gcd, ayri carpanlara ayirma)."""
import math, random, subprocess, sys
r = random.Random(2012); g = []
for _ in range(12000):
    g.append((0, r.getrandbits(r.randrange(1, 65)), r.getrandbits(r.randrange(1, 65))))
    k = r.getrandbits(r.randrange(1, 17)) + 1
    g.append((1, (r.getrandbits(r.randrange(1, 17)) * k) & 0xFFFFFFFF, (r.getrandbits(r.randrange(1, 17)) * k) & 0xFFFFFFFF))
    g.append((2, r.getrandbits(r.randrange(2, 33)), 0))
M = 2**64 - 1
g += [(0, M, 1), (0, M, M), (0, M, M - 1), (0, 0, 5), (0, 5, 0), (0, 0, 0), (0, M, 2**63), (0, 2**63, M), (0, 7, 2**63 + 1),
      (1, 0, 0), (1, 0, 9), (1, 9, 0), (1, 2**32 - 1, 2**32 - 1), (1, 2**32 - 1, 2**32 - 2), (1, 2**32, 4), (1, 1, 1),
      (2, 0, 0), (2, 1, 0), (2, 2, 0), (2, 2**32 - 1, 0), (2, 4294967291, 0), (2, 2**31, 0), (2, 65521 * 65521, 0), (2, 2**32, 0)]
cikti = subprocess.run([sys.argv[1], "oku"], input="\n".join("%d %d %d" % t for t in g), capture_output=True, text=True).stdout.splitlines()
def carpanlar(x):
    c, p = [], 2
    while p * p <= x:
        while x % p == 0: c.append(p); x //= p
        p += 1
    return c + ([x] if x > 1 else [])
fark = 0; say = {}
for (is_, a, b), satir in zip(g, cikti):
    v = list(map(int, satir.split())); say[v[0]] = say.get(v[0], 0) + 1
    if is_ == 0: bek = [2] if b == 0 else [0, *divmod(a, b)]; ok = v == bek
    elif is_ == 1:
        if (a == 0 and b == 0) or a >> 32 or b >> 32: ok = v == [2]
        else: ok = v[0] == 0 and v[1] == math.gcd(a, b) and v[2] * a + v[3] * b == v[1]
    else: ok = v == ([2] if a < 2 or a >> 32 else [0, *carpanlar(a)])
    fark += not ok
print({"girdi": len(g), "satir": len(cikti), "durum_sayilari": say, "python_ile_fark": fark})
