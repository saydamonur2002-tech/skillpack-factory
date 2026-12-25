import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "vendor"))
import rfc8785  # noqa: E402

CASES = json.loads((ROOT / "tests" / "vectors.json").read_text(encoding="utf-8"))


@pytest.mark.parametrize("case", CASES, ids=[case["id"] for case in CASES])
def test_vector(case):
    completed = subprocess.run([sys.executable, "-B", "tool/main.py"], cwd=ROOT, input=rfc8785.dumps(case["input"]),
                               capture_output=True, timeout=10)
    assert completed.returncode == case["expected_exit"]
    assert completed.stdout == rfc8785.dumps(case["expected"]) + b"\n"
