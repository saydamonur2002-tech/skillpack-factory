"""Yalnız CI denemesi (APK'ya girmez): bag/ornekler altındaki bütün örnekleri yürütücüyle, boş hafızayla koşar.

Kullanım: python3 -B ornekleri_kos.py <katalog> <bag klasörü> <boş hafıza klasörü>
Her örnek için bir satır yazar: ad, durum (gecti / bilmiyorum), çıktının ilk 80 karakteri. Sonda yalıtım ölçümünün
sonuçları ve çalıştırıcı çağrılarının sayısı. Telefondaki satırlar teshis/ornek-sonuclari.txt ile (Linux x86_64'te
aynı yürütücüyle üretildi; durumlar bag/bagla.sh'ın sonuçlarıyla aynı) karşılaştırılır.
"""
import json
import os
import sys
from pathlib import Path

import yurutucu

katalog, bag, hafiza = sys.argv[1:4]
y = yurutucu.Yurutucu(katalog, hafiza, os.environ.get("SKILLCHAIN_WORKER_PYTHON") or sys.executable)
try:
    for dosya in sorted((Path(bag) / "ornekler").glob("*.json")):
        k = y.ornek_kos(dosya.stem, json.loads(dosya.read_text(encoding="utf-8")))
        print(dosya.stem, k["durum"], json.dumps(k.get("deger"), ensure_ascii=False, sort_keys=True)[:80], flush=True)
finally:
    y.kapat()
print("# yalıtım:", json.dumps(y.ortam.last_isolation, sort_keys=True), file=sys.stderr)
print("# çağrı:", len(y.cagrilar), "başarısız:", [(c["paket"], c["cikis"], c["hata"], c["neden"]) for c in y.cagrilar if c["cikis"] != 0],
      "en uzun ms:", max(c["ms"] for c in y.cagrilar), file=sys.stderr)
