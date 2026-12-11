"""F5 zincir testleri: plan şeması, bağlantı doğrulaması, tam koşu, hata sonrası durma.

Çalıştırma (depo kökünden):
    SKILLCHAIN_WORKER_PYTHON=<python3.12 ortamı> <aynı python> chain/tests/test_chain.py
"""

import csv
import glob
import hashlib
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

CHAIN = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(CHAIN))

from skillchain import xlsx_check  # noqa: E402
from skillchain.execute import run_plan  # noqa: E402
from skillchain.runner import Catalog, Environment, Runner  # noqa: E402
from skillchain.validate import load_plan, schema_problems, validate_plan  # noqa: E402

PLAN = CHAIN / "plans" / "satis-aylik-xlsx.plan.json"
FIXTURE = CHAIN / "fixture" / "sales.csv"
EXPECTED = CHAIN / "fixture" / "expected_monthly_totals.json"
WORKER_PYTHON = os.environ.get("SKILLCHAIN_WORKER_PYTHON", sys.executable)

# bozuk plan -> beklenen sorun kodu (şema seviyesindekiler PLAN_SCHEMA)
BROKEN = {
    "sema-ozet-kisa": "PLAN_SCHEMA",
    "sema-baglanti-bicimi": "PLAN_SCHEMA",
    "sema-bilinmeyen-alan": "PLAN_SCHEMA",
    "sema-dosya-adi-eksik": "PLAN_SCHEMA",
    "tur-uyumsuz": "TYPE_MISMATCH",
    "zorunlu-alan-eksik": "MISSING_FIELD",
    "parametre-gecersiz": "PARAM_INVALID",
    "bilinmeyen-girdi-alani": "UNKNOWN_TARGET",
    "sira-hatali": "STEP_ORDER",
    "dongu": "CYCLE",
    "olmayan-sonuc-alani": "UNKNOWN_FIELD",
    "olmayan-adim": "UNKNOWN_STEP",
    "bildirilmemis-girdi": "UNKNOWN_INPUT",
    "ozet-uyusmuyor": "PACKAGE_NOT_FOUND",
    "yinelenen-adim": "DUPLICATE_STEP",
    "girdi-turu-uyumsuz": "TYPE_MISMATCH",
    "parametre-baglanti-cakisiyor": "PARAM_BIND_CONFLICT",
}


def new_runner(test):
    runner = Runner(Catalog(), Environment(WORKER_PYTHON))
    test.addCleanup(runner.close)
    return runner


class FixtureTest(unittest.TestCase):
    def test_fixture_matches_pat123(self):
        self.assertEqual(hashlib.sha256(FIXTURE.read_bytes()).hexdigest(),
                         "2c7a63b17b13a1d5cbb050c335689e68a300ba428f219d95c37ea07d3f01ff2e")

    def test_expected_totals_independent(self):
        """Beklenen toplamlar tam sayı kuruşla, beceri kodu kullanılmadan yeniden hesaplanır."""
        totals = {}
        for row in csv.DictReader(io.StringIO(FIXTURE.read_text(encoding="utf-8"))):
            whole, _, frac = row["tutar"].lstrip("-").partition(".")
            kurus = int(whole) * 100 + int((frac + "00")[:2])
            totals[row["tarih"][:7]] = totals.get(row["tarih"][:7], 0) + (-kurus if row["tutar"].startswith("-") else kurus)
        fmt = lambda k: f"{'-' if k < 0 else ''}{abs(k) // 100}.{abs(k) % 100:02d}"
        expected = json.loads(EXPECTED.read_text(encoding="utf-8"))
        self.assertEqual([{"month": m, "total": fmt(t)} for m, t in sorted(totals.items())],
                         expected["monthly_totals"])
        self.assertEqual(fmt(sum(totals.values())), expected["grand_total"])


class PlanValidationTest(unittest.TestCase):
    def setUp(self):
        self.runner = new_runner(self)

    def test_good_plan_passes(self):
        self.assertEqual(validate_plan(load_plan(PLAN), self.runner.catalog), [])

    def test_every_broken_plan_is_rejected_before_run(self):
        files = sorted(glob.glob(str(CHAIN / "plans" / "bozuk" / "*.plan.json")))
        self.assertEqual(sorted(Path(f).name[:-10] for f in files), sorted(BROKEN))
        for path in files:
            name = Path(path).name[:-10]
            with self.subTest(plan=name):
                plan = load_plan(path)
                schema_level = bool(schema_problems(plan))
                self.assertEqual(schema_level, BROKEN[name] == "PLAN_SCHEMA")
                with tempfile.TemporaryDirectory() as out:
                    log = run_plan(plan, Path(path).read_bytes(),
                                   {"csv_text": FIXTURE.read_text(encoding="utf-8")}, self.runner, out)
                self.assertEqual(log["status"], "rejected")
                self.assertIn(BROKEN[name], {p["code"] for p in log["validation"]})
                self.assertTrue(all(p["reason"] for p in log["validation"]))
                self.assertEqual(log["steps"], [])
        self.assertEqual(self.runner.workers_started, 0)


class ChainRunTest(unittest.TestCase):
    def run_chain(self, csv_text, out):
        runner = new_runner(self)
        log = run_plan(load_plan(PLAN), PLAN.read_bytes(), {"csv_text": csv_text}, runner, out)
        return log, runner

    def test_full_run_matches_expected(self):
        with tempfile.TemporaryDirectory() as out:
            log, runner = self.run_chain(FIXTURE.read_text(encoding="utf-8"), out)
            self.assertEqual(log["status"], "completed", log)
            self.assertEqual([s["id"] for s in log["steps"]], ["oku", "topla", "yaz"])
            self.assertTrue(all(s["ok"] and s["exit_code"] == 0 for s in log["steps"]))
            self.assertEqual(runner.workers_started, 3)
            self.assertEqual(xlsx_check.check(Path(out) / "aylik-satis.xlsx", EXPECTED), [])
            totals = json.loads((Path(out) / "aylik_toplamlar.json").read_text(encoding="utf-8"))
            expected = json.loads(EXPECTED.read_text(encoding="utf-8"))
            self.assertEqual(totals, [dict(r, currency="TRY") for r in expected["monthly_totals"]])
            first = (Path(out) / "aylik-satis.xlsx").read_bytes()
        with tempfile.TemporaryDirectory() as out:  # §6: aynı girdi, bayt düzeyinde aynı sonuç
            log, _ = self.run_chain(FIXTURE.read_text(encoding="utf-8"), out)
            self.assertEqual((Path(out) / "aylik-satis.xlsx").read_bytes(), first)

    def test_stops_after_error(self):
        bad = FIXTURE.read_text(encoding="utf-8").replace("2026-02-28", "2026-02-30")
        with tempfile.TemporaryDirectory() as out:
            log, runner = self.run_chain(bad, out)
            self.assertEqual(log["status"], "stopped")
            self.assertEqual(log["stopped_at"], "oku")
            self.assertEqual(log["steps"][0]["error_code"], "INVALID_INPUT")
            self.assertEqual(log["steps"][0]["exit_code"], 2)
            self.assertEqual(log["not_run"], ["topla", "yaz"])
            self.assertEqual(runner.workers_started, 1)
            self.assertFalse((Path(out) / "aylik-satis.xlsx").exists())

    def test_missing_start_input_runs_nothing(self):
        runner = new_runner(self)
        with tempfile.TemporaryDirectory() as out:
            log = run_plan(load_plan(PLAN), PLAN.read_bytes(), {}, runner, out)
        self.assertEqual(log["status"], "missing_input")
        self.assertEqual(runner.workers_started, 0)

    def test_log_holds_no_business_data(self):
        with tempfile.TemporaryDirectory() as out:
            log, _ = self.run_chain(FIXTURE.read_text(encoding="utf-8"), out)
        text = json.dumps(log, ensure_ascii=False)
        for secret in ("999999.99", "1000000.00", "tarih", "2026-04"):
            self.assertNotIn(secret, text)


class RunnerContractTest(unittest.TestCase):
    """§7.4'ün zincirin dayandığı parçaları: işçi açılmadan reddedilen çağrılar."""

    def setUp(self):
        self.runner = new_runner(self)
        step = load_plan(PLAN)["steps"][1]["skill"]
        self.ident = (step["name"], step["version"], step["archive_sha256"])

    def test_input_errors_open_no_worker(self):
        cases = [(b"{", "INVALID_JSON"), (b'{"currency":"TRY"}', "INVALID_INPUT"),
                 (b'{"a":1,"a":2}', "INVALID_JSON"), (b" " * 65537, "INPUT_TOO_LARGE")]
        for raw, code in cases:
            with self.subTest(code=code):
                exit_code, body = self.runner.call(*self.ident, raw)
                self.assertEqual(exit_code, 2)
                self.assertEqual(json.loads(body)["error"]["code"], code)
        self.assertEqual(self.runner.workers_started, 0)

    def test_unknown_package_is_runner_error(self):
        exit_code, body = self.runner.call(self.ident[0], self.ident[1], "0" * 64, b"{}")
        self.assertEqual((exit_code, json.loads(body)["error"]["code"]), (4, "PACKAGE_NOT_FOUND"))
        self.assertEqual(self.runner.workers_started, 0)


if __name__ == "__main__":
    unittest.main()
