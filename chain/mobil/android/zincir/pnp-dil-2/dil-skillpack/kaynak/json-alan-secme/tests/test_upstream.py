"""Kaynak kıyası (Skillpack 3.0.0 §7.2.3): purejq'ya iletilebilen her vektör, ayrı süreçte doğrudan purejq çağrısıyla."""
import json
import subprocess
import sys
from pathlib import Path

import pytest

KOK = Path(__file__).resolve().parent.parent
VEKTORLER = {v["id"]: v for v in json.loads((KOK / "tests" / "vectors.json").read_text("utf-8"))}
SIFIR_ORTAM = {"PATH": "/usr/bin:/bin"}
SOZLESME = {"kapsam-disi", "tam-sayi-asim"}   # paketin kendi kuralları; purejq'da karşılığı yok


@pytest.fixture(scope="module")
def kaynak():
    r = subprocess.run([sys.executable, "-I", "-B", "references/upstream-oracle.py"], cwd=KOK, capture_output=True,
                       env=SIFIR_ORTAM, timeout=60)
    assert r.returncode == 0 and r.stderr == b""
    return json.loads(r.stdout)


def test_kapsam(kaynak):
    assert set(kaynak) == {k for k, v in VEKTORLER.items() if v["case"] != "invalid"} - SOZLESME


@pytest.mark.parametrize("kimlik", sorted(k for k, v in VEKTORLER.items() if v["case"] != "invalid" and k not in SOZLESME))
def test_kaynakla_ayni(kaynak, kimlik):
    v = VEKTORLER[kimlik]
    r = subprocess.run([sys.executable, "-B", "tool/main.py"], input=json.dumps(v["input"]).encode("utf-8"), cwd=KOK,
                       capture_output=True, env=SIFIR_ORTAM, timeout=10)
    assert r.returncode == 0
    assert json.loads(r.stdout) == {"ok": True, "result": kaynak[kimlik]} == v["expected"]
