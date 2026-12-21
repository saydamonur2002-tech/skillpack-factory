"""Sözleşme testleri: vektörleri gerçek CLI üzerinde çalıştırır (Skillpack 3.0.0 §7).

Yalnız Python standart kitaplığı (unittest) kullanır; pakette dışarıdan kurulacak bağımlılık yoktur.
Koşu: paket kökünde  python3 -B -m unittest discover -s tests -v
Vektörler kayitli_yanitlar ile ağsız koşar.
"""
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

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


ILK = next(v for v in VEKTORLER if v["case"] == "typical")
ILK_HAM = json.dumps(ILK["input"], ensure_ascii=False).encode("utf-8")


class Sozlesme(unittest.TestCase):
    def test_vektorler(self):
        for v in VEKTORLER:
            with self.subTest(v["id"]):
                kod, cikti = cagir(json.dumps(v["input"], ensure_ascii=False).encode("utf-8"))
                self.assertEqual(kod, v["expected_exit"])
                self.assertEqual(cikti, kanonik(v["expected"]))

    def test_json_protokolu(self):
        for ham, kod in [(b"", "INVALID_JSON"), (b"{", "INVALID_JSON"), (b"\xff\xfe", "INVALID_JSON"),
                         (b"\xef\xbb\xbf" + ILK_HAM, "INVALID_JSON"), (b'{"a":1,"a":2}', "INVALID_JSON"),
                         (b'{"a":NaN}', "INVALID_JSON"), (b'{"a":9007199254740992}', "INVALID_JSON"),
                         (ILK_HAM + b" " + ILK_HAM, "INVALID_JSON"), (b"[]", "INVALID_INPUT"),
                         (b'"metin"', "INVALID_INPUT")]:
            with self.subTest(ham[:20]):
                self.assertEqual(cagir(ham), (2, hata(kod)))

    def test_sinirda_65536_bayt_kabul(self):
        ham = ILK_HAM + b" " * (65536 - len(ILK_HAM))
        self.assertEqual(cagir(ham), (ILK["expected_exit"], kanonik(ILK["expected"])))

    def test_sinir_asimi_65537_bayt(self):
        ham = ILK_HAM + b" " * (65537 - len(ILK_HAM))
        self.assertEqual(cagir(ham), (2, hata("INPUT_TOO_LARGE")))

    def test_tekrarlanabilirlik(self):
        """Farklı anahtar sırası, geçici yol, saat dilimi, yerel ayar ve hash tohumu."""
        with tempfile.TemporaryDirectory() as d:
            kopya = Path(d) / KOK.name
            shutil.copytree(KOK, kopya, ignore=shutil.ignore_patterns("__pycache__"))
            ters = dict(reversed(list(ILK["input"].items())))
            ortam = dict(SIFIR_ORTAM, TZ="Asia/Tokyo", LC_ALL="C.UTF-8", PYTHONHASHSEED="12345")
            birinci = cagir(ILK_HAM)
            ikinci = cagir(json.dumps(ters, ensure_ascii=False).encode("utf-8"), kok=kopya, ortam=ortam)
            self.assertEqual(birinci, ikinci)
            self.assertEqual(birinci, (ILK["expected_exit"], kanonik(ILK["expected"])))

    def test_kaynak_listesi_standart_satir(self):
        """Her kayıt satırı 2.048 baytı aşmaz ve alansoz türündedir; ilk satır onaylandi değildir (usta onayı yok)."""
        satirlar = (KOK / "assets" / "kaynak-katmanlari.txt").read_text("utf-8").split("\n")
        self.assertNotEqual(satirlar[0], "onaylandi")
        for s in satirlar:
            self.assertLessEqual(len(s.encode("utf-8")) + 1, 2048)
            if s and not s.startswith("#"):
                self.assertTrue(s.startswith("alansoz "))


if __name__ == "__main__":
    unittest.main()
