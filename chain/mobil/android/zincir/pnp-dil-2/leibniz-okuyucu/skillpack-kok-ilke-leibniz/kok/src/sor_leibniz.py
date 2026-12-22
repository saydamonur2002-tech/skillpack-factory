#!/usr/bin/env python3
# sor_leibniz.py: sor_leibniz.c'nin derlemesiz karsiligi (22 Ara 2026). Kurallar, hafiza dosyalari, komut satiri ve
# cikti ayni; satir satir C kaynagindan aktarildi, yorumlar ve SECIM notlari icin sor_leibniz.c'ye bakilir.
# Yalnizca Python standart kitapligi; butun islem bayt ve tam sayi uzerinde (C'deki sabit tampon boylari dahil).
#   python3 sor_leibniz.py <sozluk.txt> <ilke.txt>                 < sualler   (okur)
#   python3 sor_leibniz.py <sozluk.txt> <ilke.txt> donut <0|1>      < sual      (0/1 donut ilkeye yazar)
#   python3 sor_leibniz.py <sozluk.txt> <ilke.txt> test <tablo>                (tabloyla sinar)
#   python3 sor_leibniz.py <sozluk.txt> x [oyunlar]                            (sozluk ozeti)
#   python3 sor_leibniz.py kumeler <ilke.txt> <liste> < sualler
#        liste satiri "<cikti dosyasi><TAB><sozluk dosyasi>"; her satir icin ayri surec (fork) ilk bicimdeki okumayi
#        yapar, ciktisini o dosyaya yazar. Yorumlayici bir kez baslar; okuma kurali ayni islevdir.
import os
import re
import sys

M64 = (1 << 64) - 1
AZAMI = 4096
OYUN_AZAMI = 1024
P_HEPSI, P_BOLUM, P_KALAN, P_ENBUYUK, P_ENKUCUK = range(5)
P_AD = [b"", b"bolum", b"kalan", b"enbuyuk", b"enkucuk"]
IS_BOLME, IS_EBOB, IS_CARPAN = 0, 1, 2
IS_AD = [b"bolme", b"ebob", b"carpan"]
TURETILDI, ANTINOMI, KAPSAM_DISI = 0, 1, 2
DUYGU_AD = [b"vurgu", b"soru", b"tereddut", b"saskinlik"]
ADAY_PARCA = [[P_HEPSI, P_BOLUM, P_KALAN], [P_HEPSI, -1, -1], [P_HEPSI, P_ENBUYUK, P_ENKUCUK]]
DOGRU_PUAN, YANLIS_PUAN = 11, 10
BOSLUK = b" \t\n\v\f\r"


class Cikis(Exception):
    def __init__(self, kod):
        self.kod = kod


# ---------- C kitapligi karsiliklari ----------
def cdizi(b, i=0):
    """b icinde i'den ilk 0 bayta kadar (C dizgisi)."""
    j = b.find(b"\0", i)
    return bytes(b[i:]) if j < 0 else bytes(b[i:j])


def kes(b, boy):
    """snprintf(hedef, boy, ...): en cok boy-1 bayt."""
    return b[:boy - 1] if len(b) >= boy else b


class Dosya:
    """fgets: satir sonuna ya da boy-1 bayta kadar okur; dizgi ilk 0 baytta biter."""
    def __init__(self, veri):
        self.v, self.i = veri, 0

    def fgets(self, boy):
        if self.i >= len(self.v):
            return None
        j = self.v.find(b"\n", self.i, self.i + boy - 1)
        j = min(self.i + boy - 1, len(self.v)) if j < 0 else j + 1
        s = self.v[self.i:j]
        self.i = j
        return cdizi(s)


def sscanf(s, bicim):
    """Kullanilan bicimler icin sscanf. (donusum sayisi, degerler, %n degerleri) verir."""
    i, n, deg, yer, adet, k = 0, len(s), [], [], 0, 0
    while k < len(bicim):
        f = bicim[k]
        if f == " ":
            while i < n and s[i] in BOSLUK:
                i += 1
            k += 1
            continue
        if f != "%":
            if i >= n or s[i] != ord(f):
                break
            i += 1
            k += 1
            continue
        k += 1
        en = 0
        while bicim[k].isdigit():
            en = en * 10 + int(bicim[k])
            k += 1
        t = bicim[k]
        k += 1
        if t == "n":
            yer.append(i)
            continue
        if t == "c":
            if i >= n:
                break
            deg.append(s[i])
            i += 1
            adet += 1
            continue
        while i < n and s[i] in BOSLUK:
            i += 1
        if i >= n:
            break
        if t == "s":
            j = i
            while j < n and s[j] not in BOSLUK and j - i < en:
                j += 1
            deg.append(bytes(s[i:j]))
            i = j
            adet += 1
            continue
        eksi, j = False, i                       # 'u': unsigned long, 'd': long
        if s[j] in b"+-":
            eksi = s[j] == 0x2D
            j += 1
        b = j
        while j < n and 0x30 <= s[j] <= 0x39:
            j += 1
        if j == b:
            break
        v = int(s[b:j])
        if t == "u":
            v = M64 if v > M64 else ((-v) & M64 if eksi else v)
        else:
            v = -v if eksi else v
            v = max(-(1 << 63), min((1 << 63) - 1, v))
        deg.append(v)
        i = j
        adet += 1
    return adet, deg, yer


def strtok(b, ayrac):
    return [t for t in b.split(ayrac) if t]


# ---------- sual.h: duzle (kucuk harfe indirme) ----------
DUZ_SON = re.compile(rb"[\n\0]")
DUZ_BIRIM = re.compile(rb"[A-Z]|\xC3[\x87\x96\x9C\xB7]|\xC4[\x9E\xB0]|\xC5\x9E|\xE2\x80\x99|\xE2\x88\x92")
DUZ_KARSILIK = {b"\xC3\x87": b"\xC3\xA7", b"\xC3\x96": b"\xC3\xB6", b"\xC3\x9C": b"\xC3\xBC", b"\xC3\xB7": b"/", b"\xC4\x9E": b"\xC4\x9F",
                b"\xC4\xB0": b"i", b"\xC5\x9E": b"\xC5\x9F", b"\xE2\x80\x99": b"'", b"\xE2\x88\x92": b"-"}
for _h in range(0x41, 0x5B):
    DUZ_KARSILIK[bytes((_h,))] = bytes((_h + 32,))


def duzle(g, azami):
    k = DUZ_SON.search(g)
    if k:
        g = g[:k.start()]
    if len(g) + 3 < azami:      # tampon dolmaz: C dongusu soldan saga ayni birimleri degistirir
        return DUZ_BIRIM.sub(lambda e: DUZ_KARSILIK[e.group()], g)
    c = bytearray()
    g = g + b"\0\0\0"
    p = 0
    while g[p] and g[p] != 0x0A and len(c) + 3 < azami:
        a, b1, b2 = g[p], g[p + 1], g[p + 2]
        if 0x41 <= a <= 0x5A:
            c.append(a + 32)
        elif a == 0xC3 and b1 in (0x87, 0x96, 0x9C):
            c += bytes((0xC3, b1 + 0x20)); p += 1
        elif a == 0xC4 and b1 == 0x9E:
            c += b"\xC4\x9F"; p += 1
        elif a == 0xC5 and b1 == 0x9E:
            c += b"\xC5\x9F"; p += 1
        elif a == 0xC4 and b1 == 0xB0:
            c.append(0x69); p += 1
        elif a == 0xC3 and b1 == 0xB7:
            c.append(0x2F); p += 1
        elif a == 0xE2 and b1 == 0x80 and b2 == 0x99:
            c.append(0x27); p += 2
        elif a == 0xE2 and b1 == 0x88 and b2 == 0x92:
            c.append(0x2D); p += 2
        else:
            c.append(a)
        p += 1
    return bytes(c)


# ---------- kok_beceri.h (muhurlu cekirdek; URET -> DOGRULA -> KAPI aynen) ----------
class Sonuc:
    __slots__ = ("durum", "adet", "c", "carpan")

    def __init__(self):
        self.durum, self.adet, self.c, self.carpan = TURETILDI, 0, [0, 0, 0, 0], []


def bolme_uret(x, d):
    bolum = kalan = 0
    for i in range(63, -1, -1):
        tasma = kalan >> 63
        kalan = ((kalan << 1) & M64) | ((x >> i) & 1)
        if tasma or kalan >= d:
            kalan = (kalan - d) & M64
            bolum |= 1 << i
    return bolum, kalan


def bolme_dogrula(x, d, q, r):
    return r < d and q * d + r == x


def ebob_uret(a, b):
    r0, r1, s0, s1, t0, t1 = a, b, 1, 0, 0, 1
    while r1 != 0:
        q, r = bolme_uret(r0, r1)
        r0, r1 = r1, r
        s0, s1 = s1, s0 - q * s1
        t0, t1 = t1, t0 - q * t1
    return r0, s0, t0


def ebob_dogrula(a, b, g, s, t):
    if g == 0:
        return False
    return a % g == 0 and b % g == 0 and s * a + t * b == g


def carpan_uret(x):
    c = []
    while (x & 1) == 0:
        c.append(2); x >>= 1
    p = 3
    while p * p <= x:
        while x % p == 0:
            c.append(p); x //= p
        p += 2
    if x > 1:
        c.append(x)
    return c


def us_mod(t, u, m):
    s = 1
    t %= m
    while u:
        if u & 1:
            s = s * t % m
        t = t * t % m
        u >>= 1
    return s


def asal_mi(n):
    if n < 2:
        return False
    if n in (2, 7, 61):
        return True
    if (n & 1) == 0:
        return False
    d, r = n - 1, 0
    while (d & 1) == 0:
        d >>= 1; r += 1
    for taban in (2, 7, 61):
        y = us_mod(taban, d, n)
        if y == 1 or y == n - 1:
            continue
        gecti = False
        for _ in range(1, r):
            y = y * y % n
            if y == n - 1:
                gecti = True
                break
        if not gecti:
            return False
    return True


def carpan_dogrula(x, c):
    if len(c) == 0 or len(c) > 32:
        return False
    carpim = 1
    for i, v in enumerate(c):
        if not asal_mi(v) or (i and v < c[i - 1]):
            return False
        carpim *= v
        if carpim > 0xFFFFFFFF:
            return False
    return carpim == x


def kok_beceri(is_, a, b):
    s = Sonuc()
    if is_ == IS_BOLME:
        if b == 0:
            s.durum = KAPSAM_DISI; return s
        q, r = bolme_uret(a, b)
        if not bolme_dogrula(a, b, q, r):
            s.durum = ANTINOMI; return s
        s.c[0], s.c[1] = q, r
    elif is_ == IS_EBOB:
        if (a == 0 and b == 0) or (a >> 32) or (b >> 32):
            s.durum = KAPSAM_DISI; return s
        g, x, y = ebob_uret(a, b)
        if not ebob_dogrula(a, b, g, x, y):
            s.durum = ANTINOMI; return s
        s.c[0], s.c[1], s.c[2] = g, x & M64, y & M64
    else:
        if a < 2 or (a >> 32):
            s.durum = KAPSAM_DISI; return s
        c = carpan_uret(a)
        if not carpan_dogrula(a, c):
            s.durum = ANTINOMI; return s
        s.adet, s.carpan = len(c), c
    return s


# ---------- sor_leibniz.c ----------
class Giris:
    __slots__ = ("dil", "ifade", "n", "oz", "engel", "tur", "parca", "kavram")

    def __init__(self):
        self.dil, self.ifade, self.n, self.oz, self.engel, self.tur, self.parca, self.kavram = b"", b"", 0, 0, 0, 0, 0, b""


class Rol:
    __slots__ = ("dil", "rol", "yer", "ifade", "n")


class Oyun:
    __slots__ = ("dil", "sekil", "anlam", "ornek", "uretilen", "ek")


R = []; NEGATIF = 0
G = []; GIZLI = 0; METIN = None
OZ_AD = []; OZ_ASAL = []
IS_ETIKET = [0, 0, 0]
BITISIK = []
ON = []; NO = []
OZ_EKSI = OZ_ARTI = 0; KUME = b""
ONAYLI = 1
OY = []; OK_ = []; ORNEK_TOP = ORNEK_RET = ORNEK_KAPSAM = 0
OYUN_DIL = []
AG = []; ILKE = []; KISA_N = 0
KAZ_A = KAZ_B = 0; KAZ_P = KAZ_IS = 0
CIKTI = []


def yaz(b):
    CIKTI.append(b)


def ozellik(ad):
    for i in range(len(OZ_AD)):
        if OZ_AD[i] == ad:
            return OZ_ASAL[i]
    return 0


def bitisik_mi(dil):
    return dil in BITISIK


def kn(m, i):
    """UTF-8 kod noktasi; m'nin sonunda en az uc 0 bayt bulunur. (kod, uzunluk)"""
    a = m[i]
    if a < 0x80:
        return a, 1
    if (a & 0xE0) == 0xC0 and m[i + 1]:
        return ((a & 0x1F) << 6) | (m[i + 1] & 0x3F), 2
    if (a & 0xF0) == 0xE0 and m[i + 1] and m[i + 2]:
        return ((a & 0x0F) << 12) | ((m[i + 1] & 0x3F) << 6) | (m[i + 2] & 0x3F), 3
    if (a & 0xF8) == 0xF0 and m[i + 1] and m[i + 2] and m[i + 3]:
        return ((a & 0x07) << 18) | ((m[i + 1] & 0x3F) << 12) | ((m[i + 2] & 0x3F) << 6) | (m[i + 3] & 0x3F), 4
    return a, 1


RAKAM_BAS = (0x30, 0x660, 0x6F0, 0x966, 0x9E6, 0xE50)


def rakam(c):
    for b in RAKAM_BAS:
        if b <= c <= b + 9:
            return c - b
    return -1


def imi(c):
    if c < 0x80:
        return not ((0x61 <= c <= 0x7A) or (0x41 <= c <= 0x5A)) and rakam(c) < 0
    return (c == 0xA0 or c == 0x60C or c == 0x61B or c == 0x61F or c == 0x964 or c == 0x965 or c == 0x2019
            or 0x2000 <= c <= 0x206F or 0x3000 <= c <= 0x303F or 0xFF01 <= c <= 0xFF0F
            or 0xFF1A <= c <= 0xFF20 or c == 0x37E or c == 0x387)


def harf(c):
    return not imi(c) and rakam(c) < 0


def onceki(m, i):
    if i == 0:
        return 0x20
    j = i - 1
    while j > 0 and (m[j] & 0xC0) == 0x80:
        j -= 1
    return kn(m, j)[0]


def sekil_cikar(m, n, skn):
    """m: sonunda 0 baytlar olan tampon. (sekil, sayilar, ekler, tas) verir."""
    sk = bytearray(); sayi = []; ek = []; tas = 0
    i = 0
    while i < n:
        c, u = kn(m, i)
        if c == 0x20 or c == 0x09:
            i += u; continue
        if len(sk) and len(sk) + 1 < skn:
            sk.append(0x20)
        if rakam(c) >= 0:
            v = 0; t = 0
            while i < n:
                c, u = kn(m, i); d = rakam(c)
                if d < 0:
                    break
                if v > (M64 - d) // 10:
                    t = 1
                v = (v * 10 + d) & M64; i += u
            e = bytearray()
            if i + 1 < n and m[i] == 0x27 and harf(kn(m, i + 1)[0]):
                i += 1
                while i < n:
                    c, u = kn(m, i)
                    if not harf(c):
                        break
                    if len(e) + u < 16:
                        e += m[i:i + u]
                    i += u
            if len(sayi) < 8 and not t:
                sayi.append(v); ek.append(bytes(e))
            else:
                tas = 1
            tk = b"#'" if e else b"#"
            if len(sk) + len(tk) < skn:
                sk += tk
        elif harf(c):
            while i < n:
                c, u = kn(m, i)
                if harf(c):
                    if len(sk) + u < skn:
                        sk += m[i:i + u]
                    i += u; continue
                if m[i] == 0x27 and i + 1 < n and harf(kn(m, i + 1)[0]):
                    if len(sk) + 1 < skn:
                        sk.append(0x27)
                    i += 1; continue
                break
        else:
            j = i; ue = us = nk = el = 0
            while j < n:
                if m[j] == 0x21: ue += 1
                elif m[j] == 0x3F: us += 1
                elif m[j] == 0x2E: nk += 1
                elif j + 2 < n and m[j] == 0xE2 and m[j + 1] == 0x80 and m[j + 2] == 0xA6:
                    el += 1; j += 3; continue
                else:
                    break
                j += 1
            if j > i:
                sayi_ici = (not ue and not us and not el and nk == 1 and i > 0 and j < n
                            and rakam(onceki(m, i)) >= 0 and rakam(kn(m, j)[0]) >= 0)
                k = j
                while k < n and (m[k] == 0x20 or m[k] == 0x09):
                    k += 1
                duygu = ue or us > 1 or el or nk >= 3
                if not sayi_ici and (duygu or k >= n):
                    if len(sk) and sk[-1] == 0x20:
                        sk.pop()
                    i = j; continue
                for t in range(i, j):
                    if t > i and len(sk) + 1 < skn:
                        sk.append(0x20)
                    if len(sk) + 1 < skn:
                        sk.append(m[t])
                i = j; continue
            if len(sk) + u < skn:
                sk += m[i:i + u]
            i += u
    return bytes(sk), sayi, ek, tas


def degerler(is_, parca, s, on):
    if is_ == IS_BOLME and parca == P_BOLUM: o = b"%d" % s.c[0]
    elif is_ == IS_BOLME and parca == P_KALAN: o = b"%d" % s.c[1]
    elif is_ == IS_BOLME: o = b"%d %d" % (s.c[0], s.c[1])
    elif is_ == IS_EBOB: o = b"%d" % s.c[0]
    elif parca == P_ENBUYUK: o = b"%d" % s.carpan[s.adet - 1]
    elif parca == P_ENKUCUK: o = b"%d" % s.carpan[0]
    else: o = b" ".join(b"%d" % v for v in s.carpan)
    return kes(o, on)


def oyun_ornek(dil, cevap, sual):
    global ORNEK_TOP, ORNEK_RET, ORNEK_KAPSAM
    ORNEK_TOP += 1
    m = duzle(sual, 4096); n = len(m)
    sk, sayi, ek, tas = sekil_cikar(m + b"\0\0\0\0", n, 640); ns = len(sayi)
    bit = 0; sira = [0] * 5; turetti = 0
    if not tas and ns in (1, 2):
        for is_ in range(3):
            if (is_ == IS_CARPAN) != (ns == 1):
                continue
            for r in range(2 if is_ == IS_BOLME else 1):
                a = sayi[0]; b = sayi[1] if ns == 2 else 0
                if r:
                    a, b = b, a
                s = kok_beceri(is_, a, b)
                if s.durum != TURETILDI:
                    continue
                turetti = 1
                for q in range(3):
                    p = ADAY_PARCA[is_][q]
                    if p < 0:
                        continue
                    if degerler(is_, p, s, 512) == cevap:
                        bit |= 1 << (is_ * 5 + p)
                        if is_ == IS_BOLME:
                            sira[p] |= 1 << r
    if not bit and not turetti:
        ORNEK_KAPSAM += 1; return
    if not bit:
        ORNEK_RET += 1
    g = -1
    for i in range(len(OY)):
        if OY[i].dil == dil and OY[i].sekil == sk:
            g = i
    if g < 0:
        if len(OY) >= OYUN_AZAMI:
            return
        o = Oyun(); o.dil = dil[:7]; o.sekil = sk; o.anlam = 0xFFFFFFFF; o.ornek = 0; o.uretilen = 0; o.ek = []
        g = len(OY); OY.append(o)
    OY[g].anlam &= bit; OY[g].ornek += 1; OY[g].uretilen += 1 if bit else 0
    if len(OK_) < 4096:
        OK_.append((g, ek[0], ek[1] if ns == 2 else b"", sira))


def oyun_ek_koy(o, yuva, ek, rol):
    for e in o.ek:
        if e[0] == yuva and e[1] == ek:
            if e[2] != rol:
                e[2] = -2
            return
    if len(o.ek) < 64:
        o.ek.append([yuva, ek, rol])


def oyun_rol(o, yuva, ek):
    for e in o.ek:
        if e[0] == yuva and e[1] == ek:
            return e[2]
    return -1


def oyun_hazirla():
    for g, ek0, ek1, sira in OK_:
        o = OY[g]; s = 0
        for p in range(5):
            if o.anlam & (1 << (IS_BOLME * 5 + p)):
                s |= sira[p]
        if s != 1 and s != 2:
            continue
        oyun_ek_koy(o, 0, ek0, 0 if s == 1 else 1); oyun_ek_koy(o, 1, ek1, 1 if s == 1 else 0)
    for o in OY:
        if o.anlam:
            if o.dil not in OYUN_DIL and len(OYUN_DIL) < 16:
                OYUN_DIL.append(o.dil)


def ac(yol):
    try:
        with open(yol, "rb") as f:
            return f.read()
    except OSError:
        return None


def ozellik_carp(oz, liste):
    for t in strtok(liste, b","):
        q = ozellik(t)
        if q and oz % q:
            oz = (oz * q) & M64
    return oz


SATIR_SON = re.compile(rb"[\r\n]")
# "soz <dil> <ozellikler> <ifade>" satirinin duz bicimi (tek bosluklu, dil en cok 7, ozellik listesi en cok 63, ifade en cok
# 159 bayt): sscanf("%7s %63s %n") bu satirda tam bu uc parcayi verir. Baska her bicim asagidaki genel yola duser.
SOZ_DUZ = re.compile(rb"soz (\S{1,7}) (\S{1,63}) (\S.{0,158})", re.S)


def satirlar(veri, boy):
    """fgets(boy) + satir sonu kesme. Kisa satirli, 0 ve CR baytsiz dosyada dogrudan bolme ayni sonucu verir."""
    if b"\0" not in veri and b"\r" not in veri:
        p = veri.split(b"\n")
        if not p[-1]:
            p.pop()
        if not p or max(map(len, p)) < boy - 1:
            return p
    f = Dosya(veri); p = []
    while True:
        s = f.fgets(boy)
        if s is None:
            return p
        k = SATIR_SON.search(s)
        p.append(s[:k.start()] if k else s)


def gn():
    return len(G) + GIZLI


def sozluk_yukle(yol, veri=None):
    global ONAYLI, NEGATIF, GIZLI
    if veri is None:
        veri = ac(yol)
    if veri is None:
        sys.stderr.buffer.write(b"sozluk acilamadi: %s\n" % yol); raise Cikis(2)
    ilk = 1
    for s in satirlar(veri, 2048):
        if not s or s[0] == 0x23:
            continue
        if ilk:
            if s != b"onaylandi":
                ONAYLI = 0
            ilk = 0; continue
        if s[0] == 0x73:
            e = SOZ_DUZ.fullmatch(s)
            if e:
                if gn() < AZAMI:
                    ifade = duzle(e.group(3), 160)
                    if METIN is not None and ifade not in METIN:
                        GIZLI += 1      # hicbir sualde gecmeyen ifade okumayi etkilemez; yalniz sayilir (AZAMI siniri icin)
                    else:
                        g = Giris(); g.dil = e.group(1); g.oz = ozellik_carp(1, e.group(2)); g.ifade = ifade; g.n = len(ifade)
                        G.append(g)
                continue
        a, d, _ = sscanf(s, "ozellik %23s %u") if s[0] == 0x6F else (0, None, None)
        if a == 2 and len(OZ_AD) < 64:
            OZ_AD.append(d[0]); OZ_ASAL.append(d[1]); continue
        if s.startswith(b"is "):
            a, d, y = sscanf(s[3:], "%15s %n")
            if a == 1:
                for k in range(3):
                    if d[0] == IS_AD[k]:
                        e = 1
                        for t in strtok(s[3 + y[0]:], b" "):
                            q = ozellik(t)
                            if q:
                                e = (e * q) & M64
                        IS_ETIKET[k] = e
                continue
        if s.startswith(b"ornek "):
            t = s.find(b"\t")
            a, d, y = sscanf(s[6:], "%7s %n")
            if t < 0 or a != 1:
                continue
            oyun_ornek(d[0], cdizi(s[:t] + b"\0" + s[t + 1:], 6 + y[0]), s[t + 1:])
            continue
        a, d, _ = sscanf(s, "bitisik %7s") if s[0] == 0x62 else (0, None, None)
        if a == 1 and len(BITISIK) < 32:
            BITISIK.append(d[0]); continue
        a, d, _ = sscanf(s, "negatif %c") if s[0] == 0x6E else (0, None, None)
        if a == 1:
            NEGATIF = d[0]; continue
        if s.startswith(b"rol ") and len(R) < 512:
            a, d, y = sscanf(s[4:], "%7s %15s %15s %n")
            if a != 3:
                continue
            r = Rol(); r.dil = d[0]
            r.rol = 1 if d[1] == b"bolen" else 0
            r.yer = 0 if d[2] == b"sonek" else 1 if d[2] == b"once" else 2
            b = s[4 + y[0]:]
            if len(b) >= 64:
                continue
            r.ifade = duzle(b, 64); r.n = len(r.ifade)
            if r.n:
                R.append(r)
            continue
        if s.startswith(b"oneri "):
            a, d, y = sscanf(s[6:], "%15s %7s %n")
            dg = -1
            if a == 2:
                for x in range(4):
                    if d[0] == DUYGU_AD[x]:
                        dg = x
            if dg >= 0:
                if len(NO) < 32:
                    NO.append((dg, d[1], kes(s[6 + y[0]:], 400)))
                continue
            if a == 2 and len(ON) < 64:
                ON.append((1 if d[0] == b"olumlu" else 0, d[1], kes(s[6 + y[0]:], 400)))
            continue
        if s.startswith(b"oznel ") and gn() < AZAMI:
            a, d, y = sscanf(s[6:], "%7s %15s %n")
            if a != 2:
                continue
            g = Giris(); g.dil = d[0]; g.tur = 5; g.oz = 1; g.kavram = kes(d[1], 24)
            b = s[6 + y[0]:]
            if len(b) >= 160:
                continue
            g.ifade = duzle(b, 160); g.n = len(g.ifade)
            if g.n:
                G.append(g)
            continue
        if (s.startswith(b"alansoz ") or s.startswith(b"nesne ")) and gn() < AZAMI:
            g = Giris()
            if s[0] == 0x61:
                a, d, y = sscanf(s[8:], "%7s %63s %23s %n")
                if a != 3:
                    continue
                g.dil = d[0]; g.kavram = d[2]
                g.tur = 2 if g.kavram != b"notr" else 3; g.oz = 1; n = y[0] + 8
            else:
                a, d, y = sscanf(s[6:], "%7s %63s %63s %n")
                if a != 3:
                    continue
                g.dil = d[0]; g.tur = 4; g.oz = 1; n = y[0] + 6
                if d[1] != b"-":
                    g.oz = ozellik_carp(g.oz, d[1])
                for k in range(1, 5):
                    if d[2] == P_AD[k]:
                        g.parca = k
                if not g.parca:
                    continue
            b = s[n:]
            if len(b) >= 160:
                continue
            g.ifade = duzle(b, 160); g.n = len(g.ifade)
            if g.n:
                G.append(g)
            continue
        if (s.startswith(b"soz ") or s.startswith(b"engel ")) and gn() < AZAMI:
            eng = 1 if s[0] == 0x65 else 0
            r = s[6:] if eng else s[4:]
            g = Giris(); g.engel = eng
            if eng:
                a, d, y = sscanf(r, "%7s %n")
                if a != 1:
                    continue
                g.dil = d[0]
            else:
                a, d, y = sscanf(r, "%7s %63s %n")
                if a != 2:
                    continue
                g.dil = d[0]; g.oz = ozellik_carp(1, d[1])
            b = r[y[0]:]
            if len(b) >= 160:
                continue
            g.ifade = duzle(b, 160); g.n = len(g.ifade)
            if g.n:
                G.append(g)


# ---------- ILKE ----------
def ilke_yukle(yol):
    veri = ac(yol)
    if veri is None:
        return
    f = Dosya(veri)
    while True:
        s = f.fgets(256)
        if s is None:
            break
        a, d, _ = sscanf(s, "agirlik %63s %d %d")
        if a == 3 and len(AG) < AZAMI:
            AG.append([d[0], d[1], d[2]])


def ilkede(k):
    return k in ILKE


def ilke_yeniden():
    global KISA_N
    del ILKE[:]; KISA_N = 0
    for k, d, y in AG:
        if y > d and len(ILKE) < AZAMI:
            ILKE.append(k)
    i = 0
    while i < len(ILKE):
        q = ILKE[i].find(b",sira=0")
        if q >= 0:
            obur = ILKE[i][:-1] + b"1"
            for j in range(len(ILKE)):
                if ILKE[j] == obur:
                    ILKE[i] = ILKE[i][:q]
                    del ILKE[j]; KISA_N += 1
                    if j < i:
                        i -= 1
                    break
        i += 1


def ilke_yaz(yol):
    gec = kes(yol + b".yeni", 1024)
    o = [b"# ilke: koordinattaki yanlislar. Yalnizca donut yazar (0: yanlis +10, 1: dogru +11; dogru>yanlis ise ilkeden silinir).\n"]
    for k, d, y in AG:
        o.append(b"agirlik %s %d %d\n" % (k, d, y))
    kv = 0
    for i in range(len(ILKE)):
        q = ILKE[i].find(b",sira=")
        if q < 0:
            continue
        on = ILKE[i][:q]
        adet = 0; ilk = -1
        for j in range(len(ILKE)):
            if ILKE[j][:len(on)] == on and ILKE[j][len(on):len(on) + 1] == b",":
                adet += 1
                if ilk < 0:
                    ilk = j
        if adet >= 2 and ilk == i:
            kv += 1; o.append(b"kavram k%d %s\n" % (kv, on))
    for k in ILKE:
        o.append(b"ilke %s\n" % k)
    try:
        with open(gec, "wb") as f:
            f.write(b"".join(o))
    except OSError:
        sys.stderr.buffer.write(b"ilke yazilamadi: %s\n" % yol); raise Cikis(2)
    try:
        os.rename(gec, yol)
    except OSError:
        pass


# ---------- OKU ----------
def sinirda(g, m, n, i, j):
    return bitisik_mi(g.dil) or (not harf(onceki(m, i)) and (j >= n or not harf(kn(m, j)[0])))


def oku_ic(ham):
    """(cevap, satir, koord) verir."""
    global OZ_EKSI, OZ_ARTI, KUME, KAZ_A, KAZ_B, KAZ_P, KAZ_IS
    md = duzle(ham, 4096); n = len(md); m = md + b"\0\0\0\0"
    ort = bytearray(n + 1)
    sayi = []; sbas = []; sson = []; sek = []; fazla = 0; negatif = 0
    i = 0
    while i < n:
        c, u = kn(m, i)
        if rakam(c) < 0:
            i += u; continue
        if NEGATIF and i > 0 and m[i - 1] == NEGATIF and (i < 2 or rakam(onceki(m, i - 1)) < 0):
            negatif = 1
        v = 0; tas = 0; bas = i
        while i < n:
            c, u = kn(m, i); d = rakam(c)
            if d < 0:
                break
            if v > (M64 - d) // 10:
                tas = 1
            v = (v * 10 + d) & M64
            ort[i:i + u] = b"\1" * u; i += u
        son = i
        if i < n and m[i] == 0x27:
            while i < n:
                c, u = kn(m, i)
                if c != 0x27 and not harf(c):
                    break
                ort[i:i + u] = b"\1" * u; i += u
        if len(sayi) < 8 and not tas:
            sbas.append(bas); sson.append(son); sek.append(i); sayi.append(v)
        else:
            fazla = 1
    sn = len(sayi)
    L = 1; engel = 0; parca = 0; parca_cak = 0; yabanci = b""; isdil = []
    kd = []; ko = []
    for g in G:
        p = md.find(g.ifade)
        while p >= 0:
            if sinirda(g, m, n, p, p + g.n):
                x = -1
                for k in range(len(kd)):
                    if kd[k] == g.dil:
                        x = k
                if x < 0 and len(kd) < 64:
                    x = len(kd); kd.append(g.dil); ko.append(0)
                if x >= 0:
                    ko[x] += g.n
            p = md.find(g.ifade, p + 1)
    KUME = b""; en = 0; eo = 0
    for k in range(len(kd)):
        o = 1 if kd[k] in OYUN_DIL else 0
        if ko[k] > en or (ko[k] == en and (o > eo or (o == eo and kd[k] < KUME))):
            en = ko[k]; eo = o; KUME = kd[k]
    m2 = bytearray(m)
    OZ_EKSI = OZ_ARTI = 0
    for g in G:
        if KUME and g.dil != KUME:
            continue
        p = md.find(g.ifade)
        while p >= 0:
            j = p + g.n
            if not any(ort[p:j]) and sinirda(g, m, n, p, j):
                ort[p:j] = b"\1" * g.n
                if g.engel:
                    engel = 1
                elif g.tur == 5:
                    if g.kavram == b"olumsuz": OZ_EKSI = 1
                    else: OZ_ARTI = 1
                    m2[p:j] = b" " * g.n
                elif g.tur == 2:
                    if not yabanci:
                        yabanci = g.kavram
                elif g.tur == 3:
                    pass
                else:
                    if g.tur == 4:
                        if parca and parca != g.parca:
                            parca_cak = 1
                        parca = g.parca
                    for q in OZ_ASAL:
                        if g.oz % q == 0 and L % q:
                            L = (L * q) & M64
                    if g.oz > 1 and len(isdil) < 4:
                        isdil.append(g.dil)
            p = md.find(g.ifade, p + 1)
    bilinmeyen = 0
    i = 0
    while i < n:
        c, u = kn(m, i)
        if not ort[i] and harf(c):
            bilinmeyen += 1
            while i < n:
                c, u = kn(m, i)
                if ort[i] or not harf(c):
                    break
                i += u
        else:
            i += u
    oyun_gerek = 0
    for d in isdil:
        if d in OYUN_DIL:
            oyun_gerek = 1
    sk, ys, yek, ytas = sekil_cikar(m2, n, 640); yn = len(ys)
    og = -1
    for g in range(len(OY)):
        if OY[g].sekil == sk and OY[g].dil == KUME:
            og = g; break
    if og < 0 and not KUME:
        for g in range(len(OY)):
            if OY[g].sekil == sk:
                og = g; KUME = OY[g].dil; break
    if og >= 0:
        o = OY[og]
        if not o.anlam:
            return 0, b"B %s | oyun=o%d L=%d" % (b"oyun-celiski" if o.uretilen else b"oyun-beceri-yok", og + 1, L), b""
        if ytas:
            return 0, b"B sayi-kapsam-disi | oyun=o%d" % (og + 1), b""
        ilk = b""; ilk_k = b""; ilk_is = -1; ilk_p = 0; kabul = 0; farkli = 0; takilan = 0; rolsorun = 0; aday = 0; ia = ib = 0
        yek0 = yek[0] if yn > 0 else b""; yek1 = yek[1] if yn > 1 else b""
        for is_ in range(3):
            for p in range(5):
                if not (o.anlam & (1 << (is_ * 5 + p))):
                    continue
                aday += 1; sira = 0
                if is_ == IS_BOLME:
                    r0 = oyun_rol(o, 0, yek0); r1 = oyun_rol(o, 1, yek1)
                    if r0 == -1 or r1 == -1:
                        rolsorun |= 1; continue
                    if r0 == -2 or r1 == -2 or r0 == r1:
                        rolsorun |= 2; continue
                    sira = 0 if r0 == 0 else 1
                k2 = b"oyun=o%d,sira=%d" % (og + 1, sira); k1 = b"oyun=o%d" % (og + 1)
                if ilkede(k2) or ilkede(k1):
                    takilan += 1; continue
                a1 = ys[0]; b1 = ys[1] if yn == 2 else 0
                if sira:
                    a1, b1 = b1, a1
                s = kok_beceri(is_, a1, b1)
                if s.durum != TURETILDI:
                    continue
                v = degerler(is_, p, s, 512)
                if not kabul:
                    ilk = v; ilk_k = k2; ilk_is = is_; ilk_p = p; ia = a1; ib = b1
                elif ilk != v:
                    farkli = 1
                kabul += 1
        if not kabul:
            if rolsorun & 2: st = b"B oyun-rol-celiski | oyun=o%d" % (og + 1)
            elif rolsorun: st = b"B oyun-ek-ogretilmedi | oyun=o%d ek=%s,%s" % (og + 1, yek0, yek1)
            elif takilan: st = b"B ilke-yanlis | oyun=o%d ilkede=%d" % (og + 1, takilan)
            else: st = b"B kapsam-disi | oyun=o%d" % (og + 1)
            return 0, st, b""
        if farkli:
            return 0, b"B oyun-belirsiz | oyun=o%d aday=%d" % (og + 1, kabul), b""
        e = IS_ETIKET[ilk_is]; ort_ = 0
        for q in OZ_ASAL:
            if e % q == 0 and L % q == 0:
                ort_ = 1
        if parca and ((ilk_is == IS_BOLME) == (parca == P_BOLUM or parca == P_KALAN)):
            ort_ = 1
        if yabanci:
            return 0, b"B icerik-celiski anlam=%s islev=%s | oyun=o%d L=%d" % (yabanci, IS_AD[ilk_is], og + 1, L), b""
        if not ort_:
            return 0, b"B icerik-eksik anlam-yok islev=%s | oyun=o%d L=%d" % (IS_AD[ilk_is], og + 1, L), b""
        if parca_cak:
            return 0, b"B nesne-celiski | oyun=o%d" % (og + 1), b""
        if parca and parca != ilk_p:
            return 0, b"B nesne-uymaz istenen=%s oyun=%s | oyun=o%d" % (P_AD[parca], P_AD[ilk_p] if ilk_p else b"hepsi", og + 1), b""
        KAZ_A = ia; KAZ_B = ib; KAZ_P = ilk_p; KAZ_IS = ilk_is
        if ilk_is == IS_BOLME:
            yans = b"yansima=%s:bolunen=%d,bolen=%d,nesne=%s" % (KUME, ia, ib, P_AD[ilk_p] if ilk_p else b"bolum+kalan")
        elif ilk_is == IS_EBOB:
            yans = b"yansima=%s:ebob(%d,%d)" % (KUME, ia, ib)
        else:
            yans = b"yansima=%s:asal-carpanlar(%d),nesne=%s" % (KUME, ia, P_AD[ilk_p] if ilk_p else b"hepsi")
        yans = kes(yans, 160)
        st = b"%c %s%s%s %s | %s L=%d aday=%d v0 adim=1 %s%s%s" % (
            b"K" if ONAYLI else b"Z", IS_AD[ilk_is], b"." if ilk_p else b"", P_AD[ilk_p], ilk, ilk_k, L, aday, yans,
            b" ilkede" if takilan else b"", b"" if ONAYLI else b" onay-bekliyor")
        return 1, st, ilk_k
    if engel:
        return 0, b"B engel | L=%d" % L, b""
    if negatif:
        return 0, b"B yapi-negatif | L=%d" % L, b""
    if yabanci:
        return 0, b"B alan-degisti %s | L=%d" % (yabanci, L), b""
    if parca_cak:
        return 0, b"B nesne-celiski | L=%d" % L, b""
    if oyun_gerek:
        return 0, b"B oyun-yok | L=%d" % L, b""
    isler = [k for k in range(3) if IS_ETIKET[k] > 1 and L % IS_ETIKET[k] == 0]
    if len(isler) == 0:
        return 0, b"B sual-taninmadi | L=%d" % L, b""
    if len(isler) > 1:
        return 0, b"B alan-celiski | L=%d" % L, b""
    sira_sabit = -1
    if isler[0] == IS_BOLME and sn == 2 and not fazla:
        kurali = 0
        for r in R:
            for d in isdil:
                if r.dil == d or r.dil == b"*":
                    kurali = 1
        if kurali:
            rol = [-1, -1]
            for x in range(2):
                for q in R:
                    if rol[x] >= 0:
                        break
                    if q.yer == 0:
                        e0 = sson[x]
                        if e0 < n and m[e0] == 0x27:
                            e0 += 1
                        if sek[x] - e0 == q.n and md[e0:e0 + q.n] == q.ifade:
                            rol[x] = q.rol
                    elif q.yer == 1:
                        e = sbas[x]
                        while e > 0 and m[e - 1] == 0x20:
                            e -= 1
                        if e >= q.n and md[e - q.n:e] == q.ifade and (e == q.n or not harf(onceki(m, e - q.n)) or not harf(q.ifade[0])):
                            rol[x] = q.rol
                    else:
                        e = sek[x]
                        while e < n and m[e] == 0x20:
                            e += 1
                        if e + q.n <= n and md[e:e + q.n] == q.ifade and (e + q.n == n or not harf(kn(m, e + q.n)[0]) or not harf(q.ifade[q.n - 1])):
                            rol[x] = q.rol
            if rol[0] < 0 or rol[1] < 0:
                return 0, b"B yapi-eksik | L=%d rol=%d,%d" % (L, rol[0], rol[1]), b""
            if rol[0] == rol[1]:
                return 0, b"B yapi-celiski | L=%d rol=%d,%d" % (L, rol[0], rol[1]), b""
            sira_sabit = 0 if rol[0] == 0 else 1
    kalan = [k for k in isler if sn == (1 if k == IS_CARPAN else 2) and not fazla]
    kn_ = len(kalan)
    if kn_ == 0:
        return 0, b"B sayi-eksik-ya-da-fazla | L=%d sayi=%d" % (L, sn), b""
    ad = []
    for k in kalan:
        for r in range(1 if k == IS_CARPAN else 2):
            if sira_sabit >= 0 and k == IS_BOLME and r != sira_sabit:
                continue
            ad.append((k, r))
    an = len(ad)
    for a in range(an):
        for b in range(a + 1, an):
            sa = sb = 0
            for q in OZ_ASAL:
                sa += IS_ETIKET[ad[a][0]] % q == 0; sb += IS_ETIKET[ad[b][0]] % q == 0
            if sb > sa or (sb == sa and ad[b][1] < ad[a][1]):
                ad[a], ad[b] = ad[b], ad[a]
    en_iyi = -1; en_adim = 1 << 30; adim_top = 0; takilan = 0; kaz = None; kc = None; koord = b""
    for v in range(4):
        for t in range(an):
            x = an - 1 - t if v in (1, 3) else t
            ci, cs = ad[x]
            if v >= 2 and ci != IS_CARPAN and sira_sabit < 0:
                cs = 1 - cs
            adim_top += 1
            if adim_top > 26:
                break
            k2 = b"L=%d,is=%s,sira=%d" % (L, IS_AD[ci], cs)
            k1 = b"L=%d,is=%s" % (L, IS_AD[ci])
            if ilkede(k2) or ilkede(k1):
                takilan += 1; continue
            a1 = sayi[0]; b1 = sayi[1] if sn == 2 else 0
            if cs == 1 and ci != IS_CARPAN:
                a1, b1 = b1, a1
            s = kok_beceri(ci, a1, b1)
            if s.durum != TURETILDI:
                continue
            if t + 1 < en_adim:
                en_adim = t + 1; en_iyi = v; kaz = s; kc = (ci, cs); koord = k2; KAZ_A = a1; KAZ_B = b1
            break
    if adim_top > 26 and en_iyi < 0:
        return 0, b"B bilmiyorum-26-adim | L=%d" % L, koord
    if en_iyi < 0:
        return 0, b"B %s | L=%d aday=%d ilkede=%d" % (b"ilke-yanlis" if takilan else b"kapsam-disi", L, an, takilan), koord
    ci = kc[0]
    kesin = ONAYLI and not bilinmeyen and kn_ == 1 and an == 1
    if parca and ((ci == IS_BOLME) != (parca == P_BOLUM or parca == P_KALAN)):
        return 0, b"B nesne-uymaz %s | %s" % (P_AD[parca], koord), koord
    st = b"%c %s%s%s" % (b"K" if kesin else b"Z", IS_AD[ci], b"." if parca else b"", P_AD[parca])
    if ci == IS_BOLME and parca == P_BOLUM: st += b" %d" % kaz.c[0]
    elif ci == IS_BOLME and parca == P_KALAN: st += b" %d" % kaz.c[1]
    elif ci == IS_BOLME: st += b" %d %d" % (kaz.c[0], kaz.c[1])
    elif ci == IS_EBOB: st += b" %d" % kaz.c[0]
    elif parca == P_ENBUYUK: st += b" %d" % kaz.carpan[kaz.adet - 1]
    elif parca == P_ENKUCUK: st += b" %d" % kaz.carpan[0]
    else:
        for c in kaz.carpan:
            st += b" %d" % c
    KAZ_P = parca; KAZ_IS = ci
    st += b" | %s aday=%d v%d adim=%d" % (koord, an, en_iyi, en_adim)
    if ci == IS_BOLME:
        st += b" yansima=%s:bolunen=%d,bolen=%d,nesne=%s" % (KUME, KAZ_A, KAZ_B, P_AD[parca] if parca else b"bolum+kalan")
    elif ci == IS_EBOB:
        st += b" yansima=%s:ebob(%d,%d)" % (KUME, KAZ_A, KAZ_B)
    else:
        st += b" yansima=%s:asal-carpanlar(%d),nesne=%s" % (KUME, KAZ_A, P_AD[parca] if parca else b"hepsi")
    if takilan: st += b" ilkede=%d" % takilan
    if not ONAYLI: st += b" onay-bekliyor"
    if bilinmeyen: st += b" bilinmeyen=%d" % bilinmeyen
    return 1, st, koord


def noktalama_olc(ham):
    m = duzle(ham, 4096); n = len(m)
    say = [0, 0, 0, 0]; dizi = 0; soz = 0; soru_ilk = 0
    i = 0
    while i < n:
        if m[i] != 0x20 and (i == 0 or m[i - 1] == 0x20):
            soz += 1
        ue = us = nk = el = uz = 0; j = i
        while j < n:
            if m[j] == 0x21: ue += 1
            elif m[j] == 0x3F: us += 1
            elif m[j] == 0x2E: nk += 1
            elif j + 2 < n and m[j] == 0xE2 and m[j + 1] == 0x80 and m[j + 2] == 0xA6:
                el += 1; j += 3; uz += 1; continue
            else:
                break
            j += 1; uz += 1
        if not uz:
            i += 1; continue
        sayi_ici = nk == uz and i > 0 and j < n and 0x30 <= m[i - 1] <= 0x39 and 0x30 <= m[j] <= 0x39
        if not sayi_ici:
            if uz > dizi:
                dizi = uz
            if ue and us:
                say[3] += 1
            else:
                say[0] += ue
                if us:
                    say[1] += us if soru_ilk else us - 1
                    soru_ilk = 1
            say[2] += el + nk // 3
        i = j
    return say, dizi, soz


def oku(ham, sn_=2048):
    c, satir, koord = oku_ic(ham)
    satir = kes(satir, sn_)
    say, dizi, soz = noktalama_olc(ham)
    yuk = say[0] + say[1] + say[2] + say[3]
    if yuk and NO:
        ONCE = (3, 2, 0, 1); en = ONCE[0]
        for x in range(1, 4):
            if say[ONCE[x]] > say[en]:
                en = ONCE[x]
        cm = None
        for d, dl, cu in NO:
            if d == en and dl == KUME:
                cm = cu; break
        if cm is None:
            for d, dl, cu in NO:
                if d == en and dl == b"tr":
                    cm = cu; break
        satir = kes(satir + b"%s noktalama=vurgu:%d,soru:%d,tereddut:%d,saskinlik:%d dizi=%d yuk=%d/%d" % (
            b"" if b"|" in satir else b" |", say[0], say[1], say[2], say[3], dizi, yuk, soz), sn_)
        if cm is not None:
            o = bytearray(); p = 0
            while p < len(cm) and len(o) + 12 < 600:
                if cm.startswith(b"{sayi}", p): o += b"%d" % say[en]; p += 6
                elif cm.startswith(b"{dizi}", p): o += b"%d" % dizi; p += 6
                else: o.append(cm[p]); p += 1
            satir = kes(satir + b" oneri-noktalama(%s): %s" % (DUYGU_AD[en], bytes(o)), sn_)
    if OZ_EKSI or OZ_ARTI:
        arti = 0 if OZ_EKSI else 1; cm = None
        for a, dl, cu in ON:
            if a == arti and dl == KUME:
                cm = cu; break
        if cm is None:
            for a, dl, cu in ON:
                if a == arti and dl == b"tr":
                    cm = cu; break
        if cm is not None:
            satir = kes(satir + b"%s oneri-%s: %s" % (b"" if b"|" in satir else b" |", b"olumlu(suphe)" if arti else b"olumsuz(saglik)", cm), sn_)
    return c, satir, koord


def ana(argv, girdi):
    """argv: bayt dizileri (argv[0] program adi). girdi: stdin'i veren islev. Cikis kodunu verir; cikti CIKTI'da."""
    argc = len(argv)
    if argc < 3:
        sys.stderr.buffer.write(b"kullanim: sor_leibniz <sozluk.txt> <ilke.txt> [donut 0|1] | <sozluk.txt> x\n"); return 1
    sozluk_yukle(argv[1])
    k = argv[1].rfind(b"/") + 1
    for ad in (b"yapi.txt", b"ornek.txt", b"alan.txt", b"iliski.txt", b"oznel.txt", b"noktalama.txt"):
        yol = kes(argv[1][:k] + ad, 1024)
        veri = ac(yol)
        if veri is not None:
            sozluk_yukle(yol, veri)
    G.sort(key=lambda g: (-g.n, g.ifade))
    oyun_hazirla()
    if argv[2] == b"x":
        diller = []; cak = 0; eng = 0
        for i in range(len(G)):
            if G[i].dil not in diller and len(diller) < 128:
                diller.append(G[i].dil)
            eng += G[i].engel
            j = i + 1
            while j < len(G) and G[j].n == G[i].n:
                if G[i].ifade == G[j].ifade and (G[i].oz != G[j].oz or G[i].engel != G[j].engel):
                    yaz(b"cakisma: \"%s\" %s/%s\n" % (G[i].ifade, G[i].dil, G[j].dil)); cak += 1
                j += 1
        yaz(b"sozluk %s, ozellik %d, dil %d, ifade %d (engel %d), cakisma %d, is etiketi bolme=%d ebob=%d carpan=%d\n" % (
            b"onaylandi" if ONAYLI else b"onay-bekliyor", len(OZ_AD), len(diller), len(G), eng, cak, IS_ETIKET[0], IS_ETIKET[1], IS_ETIKET[2]))
        cel = ekn = bey = 0
        for o in OY:
            cel += 1 if (not o.anlam and o.uretilen) else 0; bey += 0 if o.uretilen else 1; ekn += len(o.ek)
        yaz(b"oyun %d (ornek %d, kokun baska cevap urettigi ornek %d, kokun kapsami disindaki ornek %d; anlami celisen oyun %d, kokte becerisi olmayan oyun %d; ogrenilen ek-rol %d), oyun dili:" % (
            len(OY), ORNEK_TOP, ORNEK_RET, ORNEK_KAPSAM, cel, bey, ekn))
        for d in OYUN_DIL:
            yaz(b" %s" % d)
        yaz(b"\n")
        if argc > 3 and argv[3] == b"oyunlar":
            for g, o in enumerate(OY):
                yaz(b"o%d %s ornek=%d anlam=" % (g + 1, o.dil, o.ornek))
                v = 0
                for is_ in range(3):
                    for p in range(5):
                        if o.anlam & (1 << (is_ * 5 + p)):
                            yaz(b"%s%s%s%s" % (b"," if v else b"", IS_AD[is_], b"." if p else b"", P_AD[p])); v += 1
                if not v:
                    yaz(b"CELISKI" if o.uretilen else b"BECERI-YOK")
                for yuva, ek, rol in o.ek:
                    yaz(b" [%d:%s=%s]" % (yuva, ek if ek else b"-", b"bolunen" if rol == 0 else b"bolen" if rol == 1 else b"celiski"))
                yaz(b"  | %s\n" % o.sekil)
        return 0
    ilke_yukle(argv[2]); ilke_yeniden()
    donut = -2
    if argc >= 5 and argv[3] == b"donut":
        donut = 1 if argv[4][:1] == b"1" else 0 if argv[4][:1] == b"0" else -1
    if donut == -1:
        sys.stderr.buffer.write(b"donut 0 ya da 1 olmali\n"); return 1
    tablo = None
    if argc >= 5 and argv[3] == b"test":
        veri = ac(argv[4])
        if veri is None:
            sys.stderr.buffer.write(b"tablo acilamadi\n"); return 2
        tablo = Dosya(veri); donut = 2
    OT_K = []; OT_C = []; soz = 0; sohbet = 1
    t_dogru = t_yanlis = t_bil = t_bilyanlis = t_uyum = 0
    bek = b""
    stdin = None
    if donut == 2:
        yaz(b"--- sohbet %d\n" % sohbet)
    while True:
        if tablo is not None:
            t = tablo.fgets(4400)
            if t is None:
                break
            for i, c in enumerate(t):
                if c == 0x0D or c == 0x0A:
                    t = t[:i]; break
            sek = t.find(b"\t")
            if sek < 0:
                continue
            ham = kes(t[:sek] + b"\n", 4096); bek = kes(t[sek + 1:], 256)
        else:
            if stdin is None:
                stdin = Dosya(girdi())
            ham = stdin.fgets(4096)
            if ham is None:
                break
        ws = sum(1 for w in ham.replace(b"\t", b" ").replace(b"\n", b" ").split(b" ") if w)
        if soz + ws > 440:
            soz = 0; del OT_K[:]; del OT_C[:]; sohbet += 1
            if donut == 2:
                yaz(b"--- sohbet %d\n" % sohbet)
        soz += ws
        cevap, satir, koord = oku(ham)
        if cevap:
            anahtar = kes(b"is=%s,p=%d,%d,%d" % (IS_AD[KAZ_IS], KAZ_P, KAZ_A, KAZ_B), 96)
            govde = kes(satir[2:].split(b"|", 1)[0], 160)
            bul = -1
            for i in range(len(OT_K)):
                if OT_K[i] == anahtar:
                    bul = i
            if bul >= 0 and OT_C[bul] != govde:
                satir = kes(b"B uyumsuz | sohbette once: %s" % OT_C[bul], 2048); cevap = 0; t_uyum += 1
            elif bul < 0 and len(OT_K) < 512:
                OT_K.append(anahtar); OT_C.append(govde)
        if donut == -2:
            yaz(satir + b"\n"); continue
        dn = donut
        if donut == 2:
            ham_sual = ham.split(b"\n", 1)[0]
            if not cevap:
                if bek == b"-": t_bil += 1
                else: t_bilyanlis += 1
                yaz(b"%s\t%s\tbeklenen=%s\n" % (ham_sual, satir, bek)); continue
            govde = kes(satir[2:].split(b"|", 1)[0], 160).rstrip(b" ")
            dn = 1 if (bek != b"-" and govde == bek) else 0
            if dn: t_dogru += 1
            else: t_yanlis += 1
            yaz(b"%s\t%s\tbeklenen=%s\tdonut=%d\n" % (ham_sual, satir, bek, dn))
        if not koord:
            yaz(b"donut yok (koordinat yok): %s\n" % satir); continue
        a = -1
        for i in range(len(AG)):
            if AG[i][0] == koord:
                a = i
        if dn == 1:
            if a < 0:
                if donut != 2:
                    yaz(b"dogru, kayit yok: %s\n" % koord)
                continue
            AG[a][1] += DOGRU_PUAN
        else:
            if a < 0 and len(AG) < AZAMI:
                a = len(AG); AG.append([koord, 0, 0])
            AG[a][2] += YANLIS_PUAN
        ilke_yeniden()
        if donut != 2:
            yaz(b"%s: %s dogru=%d yanlis=%d %s\n" % (b"dogru" if dn else b"yanlis", koord, AG[a][1], AG[a][2], b"ilkede" if ilkede(koord) else b"ilkede degil"))
        ilke_yaz(argv[2])
    if donut == 2:
        yaz(b"OZET sohbet %d, cevap dogru %d, cevap YANLIS %d, bilmiyorum (beklenen bilmiyorum) %d, bilmiyorum (cevap vardi) %d, uyumsuz %d, ilke yanlis %d (kisa %d), agirlik %d\n" % (
            sohbet, t_dogru, t_yanlis, t_bil, t_bilyanlis, t_uyum, len(ILKE), KISA_N, len(AG)))
    return 0


def kos(argv, girdi, cikti):
    """Bir calisma: ciktiyi (hata ile cikista da, o ana kadar yazilani) cikti'ya yazar, cikis kodunu verir."""
    try:
        kod = ana(argv, girdi)
    except Cikis as c:
        kod = c.kod
    except ZeroDivisionError:
        # "ozellik <ad> 0" satiri: C programi sifira bolmede SIGFPE ile olur; tamponda kalan cikti yazilmaz.
        import signal
        b = b"".join(CIKTI); cikti.write(b[:len(b) - len(b) % 4096]); cikti.flush()
        signal.signal(signal.SIGFPE, signal.SIG_DFL); os.kill(os.getpid(), signal.SIGFPE)
    cikti.write(b"".join(CIKTI)); cikti.flush()
    return kod


def kumeler(argv):
    """kumeler <ilke> <liste>: listedeki her sozluk dosyasi icin ayri surec; her biri ayni sualleri okur."""
    global METIN
    sualler = sys.stdin.buffer.read()
    with open(argv[3], "rb") as f:
        isler = [s.split(b"\t", 1) for s in f.read().split(b"\n") if b"\t" in s]
    f = Dosya(sualler); m = []          # okumanin gorecegi tumceler (fgets parcalari, duzlenmis)
    while True:
        s = f.fgets(4096)
        if s is None:
            break
        m.append(duzle(s, 4096))
    METIN = b"\n".join(m)
    cocuk = set(); kod = 0; azami = max(2, os.cpu_count() or 2) * 2

    def bekle():
        nonlocal kod
        pid, durum = os.wait()
        cocuk.discard(pid)
        if durum:
            kod = 1
    for hedef, sozluk in isler:
        if len(cocuk) >= azami:
            bekle()
        pid = os.fork()
        if pid == 0:
            k = 70
            try:
                with open(hedef, "wb") as c:
                    k = kos([argv[0], sozluk, argv[2]], lambda: sualler, c)
            finally:
                os._exit(k)
        cocuk.add(pid)
    while cocuk:
        bekle()
    return kod


if __name__ == "__main__":
    A = [os.fsencode(a) for a in sys.argv]
    if len(A) == 4 and A[1] == b"kumeler":
        sys.exit(kumeler(A))
    sys.exit(kos(A, lambda: sys.stdin.buffer.read(), sys.stdout.buffer))
