"""sor_leibniz: derlenmis eski okuyucu (sor_leibniz.c) ile derlemesiz okuyucuyu (sor_leibniz.py) ayni girdilerle kosar;
cikti, cikis kodu, hata satiri ve ilke dosyasi bayt bayt ayni olmali.

  python3 leibniz_kiyas.py <eski ikili> <sor_leibniz.py> <paket klasoru> <MASSIVE klasoru | -> <bos gecici klasor> [kisa]

Girdiler: arsivdeki gercek sualler (1.000.000 satirlik dosya dahil), test ve donut kipleri, sozluk ozeti, bozulmus
sualler, bozulmus hafiza ve ilke dosyalari, MASSIVE kume dosyalari, "kumeler" kipi. "kisa": ayni bolumler, daha az tur.
Rastgele secimler sabit tohumludur (20261222). Paketin calistiricisindan: sh calistir.sh leibniz-kiyas [kisa]
"""
import os, random, shutil, subprocess, sys, glob
ESKI, YENI, K, MASSIVE, T = sys.argv[1:6]
KISA = sys.argv[6:7] == ["kisa"]
H = K + "/hafiza/leibniz"
say = {"kosu": 0, "fark": 0, "bayt": 0}
def kos(prog, args, girdi, ilke=None):
    wd = T + "/w"; shutil.rmtree(wd, ignore_errors=True); os.makedirs(wd)
    a = list(args)
    if ilke is not None:
        open(wd + "/ilke.txt", "wb").write(ilke); a = [x.replace("@ILKE", wd + "/ilke.txt") for x in a]
    p = subprocess.run(prog + a, input=girdi, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    son = open(wd + "/ilke.txt", "rb").read() if os.path.exists(wd + "/ilke.txt") else None
    return p.returncode, p.stdout, p.stderr.replace(wd.encode(), b"W"), son, sorted(os.listdir(wd))
def kiyas(ad, args, girdi=b"", ilke=None):
    e = kos([ESKI], args, girdi, ilke); y = kos([sys.executable, YENI], args, girdi, ilke)
    say["kosu"] += 1; say["bayt"] += len(e[1])
    if e != y:
        say["fark"] += 1
        if say["fark"] <= 5:
            print("FARK", ad, args, e[0], y[0], e[2][:200], y[2][:200])
            el, yl = e[1].split(b"\n"), y[1].split(b"\n"); gl = girdi.split(b"\n")
            for i in range(max(len(el), len(yl))):
                if (el[i:i+1] != yl[i:i+1]):
                    print("  girdi:", gl[i:i+1], "\n  eski :", el[i:i+1], "\n  yeni :", yl[i:i+1]); break
            if e[3] != y[3]: print("  ilke dosyasi farkli")
    return e
A = K + "/hafiza/test_sonuclari_arsivi/leibniz"
SOZ = H + "/sozluk.txt"
def oku(y):
    import gzip
    return (gzip.open(y).read() if y.endswith(".gz") else open(y, "rb").read())
rg = random.Random(20261222)
# 1) gercek sualler, okuma kipi
gercek = []
for y in [A + "/sualler.txt"] + glob.glob(A + "/test_2026-12-19_1015_tum_kurallar/leibniz_sorular*.txt"):
    v = oku(y); kiyas("oku:" + os.path.basename(y), [SOZ, "@ILKE"], v, b""); gercek += v.split(b"\n")
m1 = oku(A + "/test_2026-12-19_1015_tum_kurallar/leibniz_1m.txt.gz").split(b"\n")
print("1m dosyasi satir:", len(m1)); sys.stdout.flush()
m1 = [s.split(b"\t")[0] for s in m1]
if KISA: m1 = rg.sample(m1, 60000)
for i in range(0, len(m1), 50000):
    kiyas("oku:1m:%d" % i, [SOZ, "@ILKE"], b"\n".join(m1[i:i + 50000]) + b"\n", b"")
gercek += rg.sample(m1, 3000)
ornek = [s.split(b"\t", 1)[1] for s in oku(H + "/ornek.txt").split(b"\n") if s.startswith(b"ornek ") and b"\t" in s]
kiyas("oku:ornek", [SOZ, "@ILKE"], b"\n".join(ornek) + b"\n", b""); gercek += ornek
print("gercek:", say); sys.stdout.flush()
# 2) test ve donut kipleri, arsivdeki tablo ve ilke dosyalariyla
for tb in glob.glob(A + "/**/*.tsv", recursive=True):
    for ilke in [b""] + [oku(y) for y in glob.glob(A + "/sohbet_440/ilke_tur*.txt")]:
        kiyas("test:" + os.path.basename(tb), [SOZ, "@ILKE", "test", tb], b"", ilke)
tab = [s for s in oku(A + "/sohbet_440/sohbet_440.tsv").split(b"\n") if b"\t" in s]
ilke = b""
for i in range(60 if KISA else 400):
    s = rg.choice(tab).split(b"\t")[0]; d = rg.choice(["0", "0", "1", "2", ""])
    e = kiyas("donut", [SOZ, "@ILKE", "donut", d], s + b"\n", ilke)
    if e[3] is not None: ilke = e[3]
kiyas("donut-cok", [SOZ, "@ILKE", "donut", "0"], b"\n".join(t.split(b"\t")[0] for t in tab[:300]) + b"\n", ilke)
kiyas("ilkeli-oku", [SOZ, "@ILKE"], b"\n".join(t.split(b"\t")[0] for t in tab) + b"\n", ilke)
for a in (["x"], ["x", "oyunlar"], [], ["yok.txt", "x"], ["yok.txt", "@ILKE"]):
    kiyas("ozet", ([SOZ] if a[:1] != ["yok.txt"] else []) + a, b"")
kiyas("ilkesiz", [SOZ, "/yok/ilke.txt"], b"12'yi 5'e b\xc3\xb6l\n"); kiyas("tablosuz", [SOZ, "@ILKE", "test", "/yok"], b"", b"")
kiyas("ilke-yazilamaz", [SOZ, "/yok/ilke.txt", "donut", "0"], b"12'yi 5'e b\xc3\xb6l\n100 b\xc3\xb6l\xc3\xbc 7\n")
print("kipler:", say); sys.stdout.flush()
# 3) bozulmus sualler
parca = [b"!", b"?", b"...", b"\xe2\x80\xa6", b"?!", b" ", b"  ", b"\t", b"'", b"\xe2\x80\x99", b"-", b"\xe2\x88\x92", b"\xc3\xb7", b"/", b".", b",", b"0", b"7",
         b"18446744073709551615", b"18446744073709551616", b"4294967296", b"4294967295", b"\xd9\xa3\xd9\xa4", b"\xe0\xa5\xa7\xe0\xa5\xa8", b"\xdb\xb5", b"\xe0\xb9\x95",
         b"3.069", b"1.000.000", b"'e", b"'yi", b"'ye b\xc3\xb6l", b"\xc4\xb0", b"I", b"\xc3\x87", b"\xc5\x9e", b"\xc4\x9e", b"\xc3\x9c", b"\xc3\x96", b"\r", b"\x00", b"\xff", b"\xc3", b"\xe2\x80",
         b"\xf0\x9f\x98\x80", b"\xe3\x80\x82", b"\xef\xbc\x9f", b"\xd8\x9f", b"\xc2\xa0", b"yorgunum", b"mutluyum", b"kalan", b"b\xc3\xb6l\xc3\xbcm", b"en b\xc3\xbcy\xc3\xbck", b"topla", b"ka\xc3\xa7", b"x" * 700, b"9" * 30]
soz_sozcuk = []
for y in glob.glob(H + "/*.txt"):
    for s in oku(y).split(b"\n"):
        t = s.split(b" ")
        if len(t) > 3 and not s.startswith(b"#"): soz_sozcuk.append(b" ".join(t[3:])); soz_sozcuk.append(b" ".join(t[2:])); soz_sozcuk.append(t[-1])
def boz(s):
    s = bytearray(s)
    for _ in range(rg.randint(1, 4)):
        k = rg.random(); i = rg.randint(0, len(s))
        if k < 0.35: s[i:i] = rg.choice(parca)
        elif k < 0.55: s[i:i] = b" " + rg.choice(soz_sozcuk) + b" "
        elif k < 0.7 and s: del s[i:i + rg.randint(1, 4)]
        elif k < 0.8: s[i:i] = str(rg.choice([0, 1, 2, 12, 97, 360, 1 << 31, (1 << 32) - 1, 1 << 32, rg.getrandbits(rg.randint(1, 64))])).encode()
        elif k < 0.9: s = s + b" " + rg.choice(gercek)
        else: s = bytearray(bytes(s).upper() if rg.random() < 0.5 else bytes(s).swapcase())
    return bytes(s).replace(b"\n", b" ")
for tur in range(6 if KISA else 60):
    g = b"\n".join(boz(rg.choice(gercek)) for _ in range(2500)) + rg.choice([b"\n", b"", b"\r\n"])
    kiyas("boz:%d" % tur, [SOZ, "@ILKE"], g, ilke if tur % 3 == 0 else b"")
kiyas("uzun", [SOZ, "@ILKE"], b"\n".join(rg.choice(gercek) * rg.choice([1, 40, 200, 900]) for _ in range(400)) + b"\n", b"")
kiyas("rastgele", [SOZ, "@ILKE"], bytes(rg.getrandbits(8) for _ in range(300000)), b"")
print("bozuk sual:", say); sys.stdout.flush()
# 4) bozulmus hafiza: sozluk klasorunun kopyasinda satirlar bozulur
hs = {os.path.basename(y): oku(y).split(b"\n") for y in glob.glob(H + "/*.txt")}
ek = [b"ozellik x 0", b"ozellik sifir 1", b"ozellik uzunozellikadiyirmidortbayttanuzun 101", b"ozellik -eksi -3", b"ozellikbitisik 103", b"negatif -", b"negatif", b"bitisik tr",
      b"bitisik uzundiladi", b"soz uzundiladi bolme,ebob x", b"engel tr", b"soz tr", b"soz tr bolme", b"is bolme", b"is", b"is  ebob  bolme  carpan", b"ornek tr", b"ornek tr\t",
      b"ornek tr \t12 b\xc3\xb6l 5", b"ornek uzundiladi 2 2\t4 b\xc3\xb6l 2", b"rol * bolen once /", b"rol tr bolunen sonra " + b"y" * 70, b"oneri soru tr {sayi} {dizi} {sayi}" + b"z" * 500,
      b"oneri olumlu zz", b"oznel tr olumlu", b"oznel tr olumsuz " + b"k" * 170, b"alansoz tr alan kavram", b"alansoz tr alan notr x", b"nesne tr - kalan", b"nesne tr bolme,yok yokparca x",
      b"nesne tr - enbuyuk en iri", b"onaylandi", b"\x00soz tr bolme gizli", b"soz tr bolme a\x00b", b"q" * 5000, b"soz tr bolme " + b"w" * 2040 + b" son", b"soz tr bolme AyR\xc4\xb0 \xc3\x87\xc4\x9e"]
hd = T + "/h"
for tur in range(15 if KISA else 150):
    shutil.rmtree(hd, ignore_errors=True); os.makedirs(hd)
    for ad, sat in hs.items():
        sat = list(sat)
        for _ in range(rg.randint(0, 12)):
            k = rg.random(); i = rg.randint(0, len(sat) - 1)
            if k < 0.3: sat.insert(i, rg.choice(ek))
            elif k < 0.5: sat[i] = boz(sat[i])
            elif k < 0.6: del sat[i]
            elif k < 0.75: sat.insert(i, sat[rg.randint(0, len(sat) - 1)])
            elif k < 0.85: sat[i] = sat[i].replace(b" ", rg.choice([b"  ", b"\t", b" \t "]), rg.randint(1, 3))
            else: sat[i] = sat[i] + rg.choice([b"\r", b" ", b"  x", b"\t"])
        if rg.random() < 0.1 and ad != "sozluk.txt": continue
        open(hd + "/" + ad, "wb").write(b"\n".join(sat) + (b"" if rg.random() < 0.2 else b"\n"))
    kiyas("hafiza-x:%d" % tur, [hd + "/sozluk.txt", "x", "oyunlar"], b"")
    g = b"\n".join(rg.choice(gercek) if rg.random() < 0.6 else boz(rg.choice(gercek)) for _ in range(600)) + b"\n"
    kiyas("hafiza-oku:%d" % tur, [hd + "/sozluk.txt", "@ILKE"], g, ilke if tur % 2 else b"")
    kiyas("hafiza-test:%d" % tur, [hd + "/sozluk.txt", "@ILKE", "test", A + "/sohbet_440/sohbet_440.tsv"], b"", b"")
print("bozuk hafiza:", say); sys.stdout.flush()
# 5) bozuk ilke dosyalari
for tur in range(8 if KISA else 60):
    sat = ilke.split(b"\n")
    for _ in range(rg.randint(1, 8)):
        k = rg.random(); i = rg.randint(0, len(sat) - 1)
        if k < 0.4: sat.insert(i, rg.choice([b"agirlik L=2,is=bolme,sira=0 0 10", b"agirlik L=2,is=bolme,sira=1 0 20", b"agirlik L=2,is=bolme 5 99999999999999999999", b"agirlik x -5 -3", b"agirlik",
                                               b"agirlik oyun=o3,sira=0 0 10", b"agirlik oyun=o3,sira=1 0 10", b"agirlik a,sira=0b1 0 5", b"agirlik a,sira=0,sira=0 0 5", b"agirlik a,sira=0,sira=1 0 5", b"ilke bosuna", b"agirlik " + b"k" * 80 + b" 1 2", b"a" * 600]))
        elif k < 0.7: sat[i] = boz(sat[i])
        else: sat.insert(i, sat[rg.randint(0, len(sat) - 1)])
    il = b"\n".join(sat)
    kiyas("ilke-oku:%d" % tur, [SOZ, "@ILKE"], b"\n".join(t.split(b"\t")[0] for t in tab[:400]) + b"\n", il)
    kiyas("ilke-donut:%d" % tur, [SOZ, "@ILKE", "donut", str(tur % 2)], b"\n".join(rg.choice(tab).split(b"\t")[0] for _ in range(30)) + b"\n", il)
print("bozuk ilke:", say); sys.stdout.flush()
# 6) kume hafizasi (MASSIVE): her dilden kume dosyalari, kendi sozcukleri ve bozulmuslariyla
if MASSIVE != "-":
    for dil in sorted(d for d in os.listdir(MASSIVE) if os.path.isdir(MASSIVE + "/" + d)):
        ds = sorted(glob.glob(MASSIVE + "/" + dil + "/[0-9]*.txt"))
        for y in ([ds[0], ds[-1]] + rg.sample(ds, min(len(ds), 4)) if dil != "tr" or KISA else ds):
            w = [s.split(b" ", 3)[-1] for s in oku(y).split(b"\n") if s.startswith(b"soz ")] + [s.split(b" ")[1] for s in oku(y).split(b"\n") if s.startswith(b"ozellik ")]
            g = w + [boz(rg.choice(w)) for _ in range(30)] + rg.sample(gercek, 10)
            kiyas("kume:" + y[-16:], [y, "@ILKE"], b"\n".join(g) + b"\n", b"")
        kiyas("kume-x:" + dil, [ds[0], "x", "oyunlar"], b"")
    print("kumeler:", say)
# 7) "kumeler" kipi: tek yorumlayici + dosya basina surec; her dosyanin ciktisi derlenmis okuyucununkiyle ayni olmali
if MASSIVE != "-":
    kd = T + "/kumeler"; butun = sorted(glob.glob(MASSIVE + "/*/[0-9]*.txt"))
    for tur in range(5 if KISA else 40):
        shutil.rmtree(kd, ignore_errors=True); os.makedirs(kd + "/s"); os.makedirs(kd + "/c")
        dosyalar = rg.sample(butun, 12)
        for n in range(6):                                   # bozulmus, birlestirilmis (4096 sinirini asan), CR'li, 0 baytli dosyalar
            sat = oku(rg.choice(butun)).split(b"\n")
            if n == 0: sat = sat + [s for y in rg.sample(butun, 2) for s in oku(y).split(b"\n") if s.startswith(b"soz ")]
            for _ in range(rg.randint(0, 25)):
                k = rg.random(); j = rg.randint(0, len(sat) - 1)
                if k < 0.3: sat[j] = boz(sat[j])
                elif k < 0.5: sat[j] = sat[j].replace(b" ", rg.choice([b"  ", b"\t"]), 1)
                elif k < 0.6: sat[j] = sat[j] + rg.choice([b"\r", b" ", b"\x00x"])
                elif k < 0.8: sat.insert(j, rg.choice([b"soz tr a,b " + b"u" * rg.choice([155, 156, 157, 158, 159, 160]), b"soz uzundiladi a x", b"soz tr " + b"o" * 64 + b" x", b"engel tr a", b"oznel tr olumsuz a", b"bitisik tr", b"soz tr yokozellik a"]))
                else: sat.insert(j, sat[rg.randint(0, len(sat) - 1)])
            y = kd + "/s/b%d.txt" % n; open(y, "wb").write(b"\n".join(sat)); dosyalar.append(y)
        w = []
        for y in rg.sample(dosyalar, 6):
            w += rg.sample([s.split(b" ", 3)[-1] for s in oku(y).split(b"\n") if s.startswith(b"soz ") and s.count(b" ") >= 3] or [b"a"], 8)
        g = b"\n".join(w + [boz(rg.choice(w)) for _ in range(20)] + rg.sample(gercek, 5) + [b"a b c " * 800]) + rg.choice([b"\n", b""])
        open(kd + "/liste", "wb").write(b"".join(b"%s/c/%d\t%s\n" % (kd.encode(), n, y.encode()) for n, y in enumerate(dosyalar)))
        open(kd + "/ilke", "wb").write(b"")
        p = subprocess.run([sys.executable, YENI, "kumeler", kd + "/ilke", kd + "/liste"], input=g, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        olen = 0                                             # eski okuyucu olduyse (ozellik 0: sifira bolme) kumeler 1 ile cikar
        for n, y in enumerate(dosyalar):
            e = subprocess.run([ESKI, y, kd + "/ilke"], input=g, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            say["kosu"] += 1; say["bayt"] += len(e.stdout); olen += e.returncode != 0
            if e.stdout != oku(kd + "/c/%d" % n):
                say["fark"] += 1; print("FARK kumeler", tur, y, e.returncode, p.returncode, p.stderr[:300])
        if p.stdout or p.returncode != (1 if olen else 0):
            say["fark"] += 1; print("FARK kumeler cikis", tur, olen, p.returncode, p.stderr[:300])
    print("kumeler kipi:", say)
print("SONUC", "AYNI" if say["fark"] == 0 else "FARKLI", say)
sys.exit(1 if say["fark"] else 0)
