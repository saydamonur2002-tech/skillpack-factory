"""Sözleşme testleri: vektörleri gerçek CLI üzerinde çalıştırır (Skillpack 3.0.0 §7)."""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

KOK = Path(__file__).resolve().parent.parent
VEKTORLER = json.loads((KOK / "tests" / "vectors.json").read_text("utf-8"))
SIFIR_ORTAM = {"PATH": "/usr/bin:/bin"}


def kanonik(v):
    return (json.dumps(v, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")


def cagir(ham, kok=KOK, ortam=None):
    r = subprocess.run([sys.executable, "-B", "tool/main.py"], input=ham, cwd=kok,
                       capture_output=True, env=ortam or SIFIR_ORTAM, timeout=10)
    return r.returncode, r.stdout


def hata(kod):
    mesaj = {"INPUT_TOO_LARGE": "Girdi boyut sınırını aştı.",
             "INVALID_JSON": "Girdi geçerli JSON değil.",
             "INVALID_INPUT": "Girdi koşulları karşılanmadı."}[kod]
    return kanonik({"ok": False, "error": {"code": kod, "message": mesaj}})


@pytest.mark.parametrize("v", VEKTORLER, ids=[v["id"] for v in VEKTORLER])
def test_vektor(v):
    kod, cikti = cagir(json.dumps(v["input"], ensure_ascii=False).encode("utf-8"))
    assert kod == v["expected_exit"]
    assert cikti == kanonik(v["expected"])


ILK = next(v for v in VEKTORLER if v["case"] == "typical")
ILK_HAM = json.dumps(ILK["input"], ensure_ascii=False).encode("utf-8")


@pytest.mark.parametrize("ham,kod", [
    (b"", "INVALID_JSON"),
    (b"{", "INVALID_JSON"),
    (b"\xff\xfe", "INVALID_JSON"),
    (b"\xef\xbb\xbf" + ILK_HAM, "INVALID_JSON"),
    (b'{"a":1,"a":2}', "INVALID_JSON"),
    (b'{"a":NaN}', "INVALID_JSON"),
    (b'{"a":9007199254740992}', "INVALID_JSON"),
    (ILK_HAM + b" " + ILK_HAM, "INVALID_JSON"),
    (b"[]", "INVALID_INPUT"),
    (b'"metin"', "INVALID_INPUT"),
], ids=["bos", "bozuk", "utf8", "bom", "cift-anahtar", "nan", "buyuk-tamsayi",
        "iki-belge", "kok-dizi", "kok-dize"])
def test_json_protokolu(ham, kod):
    assert cagir(ham) == (2, hata(kod))


def test_sinirda_65536_bayt_kabul():
    ham = ILK_HAM + b" " * (65536 - len(ILK_HAM))
    assert len(ham) == 65536
    assert cagir(ham) == (ILK["expected_exit"], kanonik(ILK["expected"]))


def test_sinir_asimi_65537_bayt():
    ham = ILK_HAM + b" " * (65537 - len(ILK_HAM))
    assert cagir(ham) == (2, hata("INPUT_TOO_LARGE"))


def test_tekrarlanabilirlik(tmp_path):
    """Farklı anahtar sırası, geçici yol, saat dilimi, yerel ayar ve hash tohumu."""
    kopya = tmp_path / KOK.name
    shutil.copytree(KOK, kopya, ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache"))
    ters = dict(reversed(list(ILK["input"].items())))
    ortam = dict(SIFIR_ORTAM, TZ="Asia/Tokyo", LC_ALL="C.UTF-8", PYTHONHASHSEED="12345")
    birinci = cagir(ILK_HAM)
    ikinci = cagir(json.dumps(ters, ensure_ascii=False).encode("utf-8"), kok=kopya, ortam=ortam)
    assert birinci == ikinci == (ILK["expected_exit"], kanonik(ILK["expected"]))
    gecersiz = next((v for v in VEKTORLER if v["case"] == "invalid"), None)
    if gecersiz:
        ham = json.dumps(gecersiz["input"], ensure_ascii=False).encode("utf-8")
        assert cagir(ham) == cagir(ham, kok=kopya, ortam=ortam)


