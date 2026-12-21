import json
import subprocess
import sys
from pathlib import Path

import pytest
import rfc8785

ROOT = Path(__file__).resolve().parent.parent
VECTORS = json.loads((ROOT / "tests/vectors.json").read_text(encoding="utf-8"))


@pytest.mark.parametrize("case", VECTORS, ids=[row["id"] for row in VECTORS])
def test_contract(case):
    completed = subprocess.run(
        [sys.executable, "-B", "tool/main.py"], cwd=ROOT,
        input=rfc8785.dumps(case["input"]), capture_output=True, timeout=10,
    )
    assert completed.returncode == case["expected_exit"]
    assert completed.stdout == rfc8785.dumps(case["expected"]) + b"\n"
