"""Kaynak baytlarını bağımsız yerden (GitHub commit nesneleri, PyPI) alır ve kaynak.json özetleriyle karşılaştırır.

Kullanım: python kaynak.py [--yaz]
  --yaz verilirse kaynak/ altına yazar ve boş özetleri doldurur; verilmezse yalnız karşılaştırır.
"""
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

BURASI = Path(__file__).resolve().parent
kayit = json.loads((BURASI / "kaynak.json").read_text())
yaz = "--yaz" in sys.argv
tamam = True


def denetle(ad, veri, beklenen, hedef):
    global tamam
    ozet = hashlib.sha256(veri).hexdigest()
    durum = "ayni" if ozet == beklenen else "FARKLI"
    if yaz:
        hedef.parent.mkdir(parents=True, exist_ok=True)
        hedef.write_bytes(veri)
    elif ozet != beklenen or hedef.read_bytes() != veri:
        durum, tamam = "FARKLI", False
    print(f"{durum}  {ozet}  {ad}")
    return ozet


with tempfile.TemporaryDirectory() as gecici:
    g = kayit["grist-core"]
    git = ["git", "-C", gecici]
    subprocess.run([*git, "init", "-q"], check=True)
    subprocess.run([*git, "fetch", "-q", "--depth", "1", g["repository"], g["commit"]], check=True)
    alinan = subprocess.run([*git, "rev-parse", "FETCH_HEAD"], check=True, capture_output=True, text=True).stdout.strip()
    assert alinan == g["commit"], alinan
    for yol, beklenen in g["files"].items():
        veri = subprocess.run([*git, "cat-file", "blob", f"{alinan}:{yol}"], check=True, capture_output=True).stdout
        g["files"][yol] = denetle(yol, veri, beklenen, BURASI / "kaynak/grist-core" / yol)
    for dosya, beklenen in kayit["pypi"].items():
        ad, surum = dosya.split("-")[:2]
        subprocess.run([sys.executable, "-m", "pip", "download", "-q", "--no-deps", "--only-binary=:all:",
                        "-d", gecici, f"{ad}=={surum}"], check=True)
        denetle(dosya, (Path(gecici) / dosya).read_bytes(), beklenen, BURASI / "kaynak/pypi" / dosya)

if yaz:
    (BURASI / "kaynak.json").write_text(json.dumps(kayit, indent=2) + "\n")
sys.exit(0 if tamam else 1)
