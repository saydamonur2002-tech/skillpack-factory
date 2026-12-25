"""kanit/runner-N.txt ham çıktısını paket başına özetler. Kullanım: python ozet.py kanit/runner-1.txt"""
import re
import sys

satir = re.compile(r"(\S+): cikis=(\d+) isci=(\d) neden=(\S+) dogrudan_ayni=(\w+) beklenen_cikis=(\d)")
paket, sayim, tutmayan = None, {}, []
for s in open(sys.argv[1], encoding="utf-8"):
    if s.startswith("paket="):
        paket = s.split()[0][6:]
        sayim[paket] = [0, 0]
    elif not s.startswith("yalitim="):
        m = satir.match(s)
        tamam = bool(m) and m.group(2) == m.group(6) and m.group(5) == "True"
        sayim[paket][0] += 1
        sayim[paket][1] += tamam
        if not tamam:
            tutmayan.append(f"{paket} {s.strip()[:200]}")
gecen = [p for p, (n, t) in sayim.items() if n == t]
print(f"paket={len(sayim)} cagri={sum(n for n, _ in sayim.values())} beklenen_yanit={sum(t for _, t in sayim.values())} "
      f"hepsi_tutan_paket={len(gecen)}")
print("\n".join(tutmayan))
