"""Yalnız CI denemesi (APK'ya girmez): sohbet planını on iki mesajla, boş hafıza ve boş oturumla koşar.

Kullanım: python3 -B sohbet_kos.py <katalog> <bag klasörü> <boş çalışma klasörü>
Her mesaj için bir satır: mesaj, cevap tümcesi, tur, biten adım, izdeki paket sayısı, Leibniz okuyucusunun o turdaki
çıktılarının özeti (sha256'nın ilk 16 hanesi; okuyucu çalışmadıysa "-"). Telefondaki satırlar
teshis/sohbet-sonuclari.txt ile karşılaştırılır (Linux x86_64'te aynı betikle üretildi; orada cevaplar, planın
ifadelerini jq 1.7 programıyla hesaplayan sürümün cevaplarıyla aynıydı).
"""
import hashlib
import json
import os
import sys
import time
from pathlib import Path

import sohbet
import yurutucu

katalog, bag, calisma = sys.argv[1:4]
MESAJLAR = ["merhaba", "dosyayı sil", "onu sildin mi", "bugün çok yorgunum", "raporu anlat", "dosyayı silmeyi anlat",
            "kitabı oku", "zephyr ne demek", "kitap nedir", "ben Ali", "teşekkürler", "3 elma aldım", "mekaniği anlat"]
(Path(calisma) / "hafiza").mkdir(parents=True, exist_ok=True)
y = yurutucu.Yurutucu(katalog, str(Path(calisma) / "hafiza"), os.environ.get("SKILLCHAIN_WORKER_PYTHON") or sys.executable)
n = 0
try:
    sureler = []
    for mesaj in MESAJLAR:
        t0 = time.monotonic()
        c = sohbet.tur(y, katalog, bag, Path(calisma) / "oturum" / "deneme.json", "-", mesaj)
        sureler.append(round(time.monotonic() - t0, 2))
        print("# süre", mesaj, ":", sureler[-1], "sn", file=sys.stderr)
        kayit = sorted((Path(calisma) / "oturum" / "deneme.json.kayit").glob("*.jsonl"))
        lz = [k["cikti_sha256"] for k in map(json.loads, kayit[-1].read_text(encoding="utf-8").splitlines())
              if k.get("paket") == "leibniz-kimlik.sh"] if kayit else []
        lz = hashlib.sha256(" ".join(lz).encode()).hexdigest()[:16] if lz else "-"
        print(f"{mesaj} => {sohbet.metin(c)} | {c.get('tur')} | {c.get('adim')} | {len(c.get('iz') or [])} | {lz}", flush=True)
        print("# iz", mesaj, ":", " ".join(i["paket"].replace("skillpack-dil-", "") for i in c.get("iz") or []), file=sys.stderr)
        print("# başarısız", mesaj, ":", [(k["paket"], k["cikis"], k["hata"], k["neden"]) for k in y.cagrilar[n:] if k["cikis"] != 0],
              file=sys.stderr)
        n = len(y.cagrilar)
finally:
    y.kapat()
okuyucu = Path(bag).parent.parent / "leibniz-okuyucu" / "skillpack-kok-ilke-leibniz" / "kok" / "src" / "sor_leibniz.py"
print("# leibniz okuyucusu (derlemesiz):", okuyucu, "var" if okuyucu.is_file() else "YOK", file=sys.stderr)
ifade = [c for c in y.cagrilar if c["rol"] == "ifade"]
import subprocess
py = os.environ.get("SKILLCHAIN_WORKER_PYTHON") or sys.executable
def baslatma(kod):
    t0 = time.monotonic()
    for _ in range(5):
        subprocess.run([py, "-B", "-c", kod], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return round((time.monotonic() - t0) * 200)
print("# yorumlayıcı başlatma ms: boş", baslatma("pass"), "| json, re, hashlib, unicodedata içe alınca",
      baslatma("import json, re, hashlib, unicodedata"), file=sys.stderr)
roller = {}
for c in y.cagrilar:
    roller.setdefault(c["rol"], []).append(c["ms"])
print("# rol başına çağrı ve ortalama ms:", {r: (len(v), round(sum(v) / len(v))) for r, v in roller.items()}, file=sys.stderr)
print("# mesaj süreleri (sn):", sureler, "toplam:", round(sum(sureler), 1), "en uzun:", max(sureler),
      "kullanılmayan öngörü çağrısı:", getattr(y, "atilan", 0), file=sys.stderr)
print("# çağrı:", len(y.cagrilar), "ifade çağrısı:", len(ifade), "başarısız ifade:", sum(1 for c in ifade if c["cikis"] != 0),
      "en uzun ms:", max(c["ms"] for c in y.cagrilar), "toplam ms:", sum(c["ms"] for c in y.cagrilar), file=sys.stderr)
