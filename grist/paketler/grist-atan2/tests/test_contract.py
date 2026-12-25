"""Vektörleri ve çağrı sözleşmesini gerçek CLI üzerinde sınar: python -B tool/main.py"""
import hashlib
import importlib.util
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

sys.dont_write_bytecode = True
KOK = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(KOK / "vendor/rfc8785-0.1.4-py3-none-any.whl")]
import rfc8785  # noqa: E402

VEKTORLER = json.loads((KOK / "tests/vectors.json").read_bytes())
KUNYE = json.loads((KOK / "manifest.json").read_bytes())
ILETI = {
    "INPUT_TOO_LARGE": "Girdi boyut sınırını aştı.",
    "INVALID_JSON": "Girdi geçerli JSON değil.",
    "INVALID_INPUT": "Girdi koşulları karşılanmadı.",
}
ILK = next(v for v in VEKTORLER if v["expected_exit"] == 0)
GECERLI = rfc8785.dumps(ILK["input"])
BASARI = (0, rfc8785.dumps(ILK["expected"]) + b"\n")


def cagir(ham, kok=KOK, **ortam):
    surec = subprocess.run([sys.executable, "-B", "tool/main.py"], input=ham, cwd=kok, capture_output=True,
                           env={"PATH": "/usr/bin:/bin", **ortam}, timeout=10)
    return surec.returncode, surec.stdout


def hata(kod):
    return 2, rfc8785.dumps({"ok": False, "error": {"code": kod, "message": ILETI[kod]}}) + b"\n"


@pytest.mark.parametrize("v", VEKTORLER, ids=lambda v: v["id"])
def test_vektor(v):
    assert cagir(rfc8785.dumps(v["input"])) == (v["expected_exit"], rfc8785.dumps(v["expected"]) + b"\n")


def test_vektor_kapsami():
    kapsanan = {(v["case"], k) for v in VEKTORLER for k in v["covers"]}
    for durum, alan in (("typical", "input_partitions"), ("boundary", "boundaries"), ("edge", "known_edge_cases")):
        assert {k for d, k in kapsanan if d == durum} == set(KUNYE[alan])


@pytest.mark.parametrize("ham, kod", [
    (b"", "INVALID_JSON"),
    (b"{", "INVALID_JSON"),
    (b'{"a":"\xff"}', "INVALID_JSON"),
    (b"\xef\xbb\xbf" + GECERLI, "INVALID_JSON"),
    (b'{"a":1,"a":2}', "INVALID_JSON"),
    (GECERLI + GECERLI, "INVALID_JSON"),
    (b'{"a":9007199254740992}', "INVALID_JSON"),
    (b'{"a":1e999}', "INVALID_JSON"),
    (b"[" * 65536, "INVALID_JSON"),
    (b"[1]", "INVALID_INPUT"),
    (b"[" * 32768 + b"]" * 32768, "INVALID_INPUT"),
    (GECERLI + b" " * (65537 - len(GECERLI)), "INPUT_TOO_LARGE"),
], ids=["bos", "bozuk-json", "bozuk-utf8", "bom", "cift-anahtar", "iki-belge", "buyuk-tamsayi", "sonsuz-sayi",
        "kapanmamis-derin", "kok-dizi", "derin-dizi", "65537-bayt"])
def test_json_cagri_hatalari(ham, kod):
    assert cagir(ham) == hata(kod)


def test_65536_bayt_kabul_edilir():
    assert cagir(GECERLI + b" " * (65536 - len(GECERLI))) == BASARI


def test_tekrarlanabilirlik(tmp_path):
    tekrar = [v for v in VEKTORLER if v["case"] == "typical"] + [v for v in VEKTORLER if v["case"] == "invalid"][:1]
    for v in tekrar:
        ham = rfc8785.dumps(v["input"])
        assert cagir(ham) == cagir(ham) == (v["expected_exit"], rfc8785.dumps(v["expected"]) + b"\n")
    ters = json.dumps(dict(reversed(list(ILK["input"].items()))), ensure_ascii=False).encode()
    assert cagir(ters) == BASARI
    kopya = tmp_path / "baska-yol" / KOK.name
    shutil.copytree(KOK, kopya, ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache"))
    assert cagir(GECERLI, kopya) == BASARI
    assert cagir(GECERLI, TZ="Asia/Tokyo", LC_ALL="tr_TR.UTF-8", LANG="tr_TR.UTF-8") == BASARI
    assert cagir(GECERLI, PYTHONHASHSEED="1") == cagir(GECERLI, PYTHONHASHSEED="987654") == BASARI


def test_gercek_sembol():
    tanim = importlib.util.spec_from_file_location("paket_main", KOK / "tool/main.py")
    modul = importlib.util.module_from_spec(tanim)
    tanim.loader.exec_module(modul)
    islev = modul._sembol()
    yol = "references/upstream/" + KUNYE["source"]["entry_path"]
    assert islev.__name__ == KUNYE["source"]["symbol"] and islev.__code__.co_filename == yol
    ozet = {d["package_path"]: d["sha256"] for d in KUNYE["source"]["files"]}[yol]
    assert hashlib.sha256((KOK / yol).read_bytes()).hexdigest() == ozet
    assert rfc8785.dumps(modul.run(islev, ILK["input"])) == rfc8785.dumps(ILK["expected"]["result"])
