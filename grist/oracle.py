"""Vektörlerin beklenen değerlerini, sabit commit'teki gerçek sembolün ayrı süreçteki doğrudan çağrısından alır (§7.1).

Kullanım: python oracle.py <paket> --grist <commit çıkarımındaki sandbox/grist> --python <kaynak ortamının python'u> [--karsilastir]

Kaynak ortamı: commit'teki sandbox/requirements.txt kurulu Python 3.12. Betik paket kodunu çalıştırmaz. Şema özeti, şemanın pakete yazılan JCS biçiminden alınır.
--karsilastir verilirse tests/vectors.json yazılmaz; yeniden üretilen içerik var olanla karşılaştırılır.
"""
import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

BURASI = Path(__file__).resolve().parent
sys.path[:0] = [str(BURASI / "kaynak/pypi/rfc8785-0.1.4-py3-none-any.whl")]
import rfc8785  # noqa: E402

COCUK = """
import importlib, json, os, sys
sys.path.insert(0, ".")
islev = getattr(importlib.import_module(sys.argv[1]), sys.argv[2])
for args in json.load(sys.stdin):
    deger = islev(*args)
    print(json.dumps({"type": type(deger).__name__, "repr": repr(deger), "module": islev.__module__,
                      "file": os.path.relpath(islev.__code__.co_filename), "line": islev.__code__.co_firstlineno}))
"""
ILETI = "Girdi koşulları karşılanmadı."
SOZLESME = {
    "schema": ("SKILLPACK_STANDARDI v3.0.0 §5.2 INVALID_INPUT; schema/input.schema.json", "schema/input.schema.json"),
    "result": ("SKILLPACK_STANDARDI v3.0.0 §5.2: sonlu olmayan sonuçlar ve mutlak değeri 2^53-1'den büyük tamsayılar reddedilir", None),
}

p = argparse.ArgumentParser()
p.add_argument("paket")
p.add_argument("--grist", required=True)
p.add_argument("--python", required=True)
p.add_argument("--karsilastir", action="store_true")
a = p.parse_args()

dizin = BURASI / "paketler" / a.paket
kunye = json.loads((dizin / "manifest.json").read_text())
tanim = json.loads((dizin / "paket.json").read_text())["oracle"]
ornekler = json.loads((dizin / "ornekler.json").read_text())
kaynak = kunye["source"]
giris = next(d for d in kaynak["files"] if d["upstream_path"] == kaynak["entry_path"])
assert hashlib.sha256((Path(a.grist).parent.parent / kaynak["entry_path"]).read_bytes()).hexdigest() == giris["sha256"]

def args(o):
    """Girdi eşlemesi: çağrı argümanları. Şema dışı girdide gerçek sembol çağrılmaz."""
    deger = o["input"].get(tanim["args"])
    return deger if o["kind"] == "upstream" or o.get("rule") == "result" else None


cagrilan = [o for o in ornekler if args(o) is not None]
cikti = subprocess.run([a.python, "-I", "-c", COCUK, tanim["module"], tanim["symbol"]], cwd=a.grist, check=True,
                       input=json.dumps([args(o) for o in cagrilan]), capture_output=True, text=True).stdout
donenler = dict(zip((o["id"] for o in cagrilan), (json.loads(s) for s in cikti.splitlines())))
vektorler, kayit = [], []
for o in ornekler:
    d = donenler.get(o["id"])
    if o["kind"] == "upstream":
        beklenen, cikis = {"ok": True, "result": json.loads(d["repr"])}, 0
        oracle = {"kind": "upstream", "sha256": giris["sha256"],
                  "reference": f"{kaynak['repository']} commit {kaynak['commit']} {kaynak['entry_path']} {kaynak['symbol']}"}
    else:
        beklenen, cikis = {"ok": False, "error": {"code": "INVALID_INPUT", "message": ILETI}}, 2
        metin, dosya = SOZLESME[o["rule"]]
        oracle = {"kind": "contract", "reference": metin,
                  "sha256": hashlib.sha256(rfc8785.dumps(json.loads((dizin / dosya).read_bytes())) + b"\n").hexdigest() if dosya else None}
    vektorler.append({"id": o["id"], "case": o["case"], "covers": o["covers"], "input": o["input"],
                      "expected": beklenen, "expected_exit": cikis, "oracle": oracle})
    kayit.append({"id": o["id"], "kind": o["kind"], "upstream": d})

yeni = rfc8785.dumps(vektorler) + b"\n"
hedef = dizin / "tests/vectors.json"
print(json.dumps({"commit": kaynak["commit"], "symbol": f"{tanim['module']}.{tanim['symbol']}", "calls": kayit},
                 indent=1, ensure_ascii=False))
if a.karsilastir:
    ayni = hedef.read_bytes() == yeni
    print("KIYAS:", "ayni" if ayni else "FARKLI", hashlib.sha256(yeni).hexdigest())
    sys.exit(0 if ayni else 1)
hedef.write_bytes(yeni)
print("YAZILDI:", hashlib.sha256(yeni).hexdigest())
