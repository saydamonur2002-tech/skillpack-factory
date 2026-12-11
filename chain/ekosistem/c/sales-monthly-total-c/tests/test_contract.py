"""Sözleşme testi: tests/vectors.json'daki her vektör tool/main ile çalıştırılır.

Yalnız Python standart kütüphanesi gerekir. Vektörlerde kayan sayı yoktur; bu yüzden sıralı
anahtar ve sıkı ayraçlı json.dumps çıktısı RFC 8785 JCS ile aynıdır.
"""

import json
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VECTORS = json.loads((ROOT / "tests/vectors.json").read_text(encoding="utf-8"))


def jcs(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


class Sozlesme(unittest.TestCase):
    def test_vektorler(self):
        for case in VECTORS:
            with self.subTest(case["id"]):
                done = subprocess.run([str(ROOT / "tool/main")], cwd=ROOT, input=jcs(case["input"]),
                                      capture_output=True, timeout=10)
                self.assertEqual(done.returncode, case["expected_exit"])
                self.assertEqual(done.stdout, jcs(case["expected"]) + b"\n")


if __name__ == "__main__":
    unittest.main()
