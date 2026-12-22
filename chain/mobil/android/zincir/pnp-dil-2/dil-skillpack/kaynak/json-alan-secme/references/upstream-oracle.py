"""skillpack-json-alan-secme 0.1.0 kaynak kıyası (upstream oracle).

purejq'yu doğrudan çağırır: her ifade için `purejq.compile(tanimlar + " " + ifade).run(veri)` üretecinin ilk
çıktısı, `purejq.encode` ile yazılıp geri okunur. Beceri kodu kullanılmaz.
Çalıştırma (paket kökünden): python -I references/upstream-oracle.py
Çıktı: {"<vektör kimliği>": {"sonuclar": [...]}, ...} (anahtarlar sıralı, boşluksuz, sonda satır sonu).
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "upstream" / "src"))
import purejq  # noqa: E402

GIRDILER = json.loads(r"""{"ornek-alan":{"ifadeler":[".ad"],"veri":{"ad":"kitap","sayi":3}},"tanimli":{"ifadeler":[".iz | tekil","say(.iz[])"],"tanimlar":"def tekil: unique; def say(f): [f] | length;","veri":{"iz":["a","b","a"]}}}""")


def calistir(girdi):
    tanimlar = girdi.get("tanimlar", "")
    sonuclar = []
    for ifade in girdi["ifadeler"]:
        ciktilar = purejq.compile(f"{tanimlar} {ifade}" if tanimlar else ifade).run(girdi["veri"])
        ilk = next(iter(ciktilar), None)
        sonuclar.append({"durum": "deger", "deger": json.loads(purejq.encode(ilk))})
    return {"sonuclar": sonuclar}


def main():
    assert purejq.__version__ == "0.3.1", purejq.__version__
    sonuc = {kimlik: calistir(GIRDILER[kimlik]) for kimlik in sorted(GIRDILER)}
    sys.stdout.write(json.dumps(sonuc, sort_keys=True, separators=(",", ":"), ensure_ascii=True) + "\n")


if __name__ == "__main__":
    main()
