"""Yalnız CI denemesi (APK'ya girmez): sohbet planını on iki mesajla, boş hafıza ve boş oturumla koşar.

Kullanım: python3 -B sohbet_kos.py <katalog> <bag klasörü> <boş çalışma klasörü>
Her mesaj için bir satır: mesaj, cevap tümcesi, tur, biten adım, izdeki paket sayısı. Telefondaki satırlar
teshis/sohbet-sonuclari.txt ile karşılaştırılır (Linux x86_64'te aynı betikle üretildi; orada cevaplar, planın
ifadelerini jq 1.7 programıyla hesaplayan sürümün cevaplarıyla aynıydı).
"""
import json
import os
import sys
from pathlib import Path

import sohbet
import yurutucu

katalog, bag, calisma = sys.argv[1:4]
MESAJLAR = ["merhaba", "dosyayı sil", "onu sildin mi", "bugün çok yorgunum", "raporu anlat", "dosyayı silmeyi anlat",
            "kitabı oku", "zephyr ne demek", "kitap nedir", "ben Ali", "teşekkürler", "3 elma aldım"]
(Path(calisma) / "hafiza").mkdir(parents=True, exist_ok=True)
y = yurutucu.Yurutucu(katalog, str(Path(calisma) / "hafiza"), os.environ.get("SKILLCHAIN_WORKER_PYTHON") or sys.executable)
n = 0
try:
    for mesaj in MESAJLAR:
        c = sohbet.tur(y, katalog, bag, Path(calisma) / "oturum" / "deneme.json", "-", mesaj)
        print(f"{mesaj} => {sohbet.metin(c)} | {c.get('tur')} | {c.get('adim')} | {len(c.get('iz') or [])}", flush=True)
        print("# iz", mesaj, ":", " ".join(i["paket"].replace("skillpack-dil-", "") for i in c.get("iz") or []), file=sys.stderr)
        print("# başarısız", mesaj, ":", [(k["paket"], k["cikis"], k["hata"], k["neden"]) for k in y.cagrilar[n:] if k["cikis"] != 0],
              file=sys.stderr)
        n = len(y.cagrilar)
finally:
    y.kapat()
okuyucu = Path(bag).parent.parent / "leibniz-cikti" / "sor_leibniz"
print("# leibniz okuyucusu:", okuyucu, "var" if os.access(okuyucu, os.X_OK) else "YOK", file=sys.stderr)
ifade = [c for c in y.cagrilar if c["rol"] == "ifade"]
print("# çağrı:", len(y.cagrilar), "ifade çağrısı:", len(ifade), "başarısız ifade:", sum(1 for c in ifade if c["cikis"] != 0),
      "en uzun ms:", max(c["ms"] for c in y.cagrilar), "toplam ms:", sum(c["ms"] for c in y.cagrilar), file=sys.stderr)
