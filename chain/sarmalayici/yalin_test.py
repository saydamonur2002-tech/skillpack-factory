import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
CASES = json.loads((ROOT / "tests" / "vectors.json").read_text(encoding="utf-8"))


def yaz(deger):
    return json.dumps(deger, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


@pytest.mark.parametrize("case", CASES, ids=[case["id"] for case in CASES])
def test_vector(case):
    completed = subprocess.run([sys.executable, "-B", "tool/main.py"], cwd=ROOT, input=yaz(case["input"]),
                               capture_output=True, timeout=10)
    assert completed.returncode == case["expected_exit"]
    assert completed.stdout == yaz(case["expected"]) + b"\n"
