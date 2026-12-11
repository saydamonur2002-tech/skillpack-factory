"""F6 testleri: koşu kimliği ve olay günlüğü, adım raporu, hata sınıfları, iptal,
yeniden deneme sınırları ve gizli veri maskeleme.

Çalıştırma (depo kökünden):
    SKILLCHAIN_WORKER_PYTHON=<python3.12 ortamı> <aynı python> chain/tests/test_f6.py
"""

import hashlib
import json
import os
import shutil
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path

CHAIN = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(CHAIN))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import testpack  # noqa: E402
from skillchain import redact, report  # noqa: E402
from skillchain.execute import GUIDANCE, run_plan  # noqa: E402
from skillchain.runner import SKILL_MESSAGES, Catalog, Environment, Runner, skill_error  # noqa: E402
from skillchain.validate import load_plan, schema_problems, validate_plan  # noqa: E402

PLAN = CHAIN / "plans" / "satis-aylik-xlsx.plan.json"
FIXTURE = CHAIN / "fixture" / "sales.csv"
WORKER_PYTHON = os.environ.get("SKILLCHAIN_WORKER_PYTHON", sys.executable)
SECRET = "sk-test-GIZLI-0123456789abcdefABCDEF"
EMAIL = "ayse.yilmaz@example.com"


def _bytes(plan):
    return json.dumps(plan, ensure_ascii=False).encode("utf-8")


class TestCatalogMixin:
    def setUp(self):
        self._dir = tempfile.TemporaryDirectory()
        self.addCleanup(self._dir.cleanup)
        _, self.sha = testpack.build(self._dir.name)
        self.runner = Runner(Catalog(self._dir.name), Environment(WORKER_PYTHON))
        self.addCleanup(self.runner.close)

    def run_test_plan(self, plan, inputs=None, **kw):
        out = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, out, True)
        log = run_plan(plan, _bytes(plan), inputs or {}, self.runner, out, **kw)
        return log, Path(out)


class TraceTest(unittest.TestCase):
    """PAT-41 / PAT-119 / PAT-117: kimlik, olaylar, adım özeti."""

    def run_sales(self, csv_text):
        runner = Runner(Catalog(), Environment(WORKER_PYTHON))
        self.addCleanup(runner.close)
        with tempfile.TemporaryDirectory() as out:
            return run_plan(load_plan(PLAN), PLAN.read_bytes(), {"csv_text": csv_text}, runner, out)

    def test_all_events_share_run_id(self):
        log = self.run_sales(FIXTURE.read_text(encoding="utf-8"))
        self.assertEqual(log["status"], "completed")
        self.assertRegex(log["run_id"], r"^run-[0-9]{8}T[0-9]{6}Z-[0-9a-f]{8}$")
        events = log["events"]
        self.assertEqual({e["run_id"] for e in events}, {log["run_id"]})
        self.assertEqual([e["seq"] for e in events], list(range(1, len(events) + 1)))
        self.assertEqual(events[0]["event"], "run_started")
        self.assertEqual(events[-1]["event"], "run_finished")
        self.assertEqual([e["at"] for e in events], sorted(e["at"] for e in events))
        started = [e for e in events if e["event"] == "step_started"]
        self.assertEqual([(e["step"], e["skill"], e["skill_version"]) for e in started],
                         [("oku", "sales-csv-read", "0.1.0"), ("topla", "sales-monthly-total", "0.1.0"),
                          ("yaz", "sales-xlsx-write", "0.1.0")])
        finished = [e for e in events if e["event"] == "step_finished"]
        self.assertEqual([e["status"] for e in finished], ["basarili"] * 3)
        for step in log["steps"]:
            self.assertLessEqual(step["started_at"], step["finished_at"])
            self.assertIsInstance(step["wall_ms"], int)

    def test_two_runs_have_different_ids(self):
        a = self.run_sales(FIXTURE.read_text(encoding="utf-8"))
        b = self.run_sales(FIXTURE.read_text(encoding="utf-8"))
        self.assertNotEqual(a["run_id"], b["run_id"])

    def test_report_names_failed_step(self):
        bad = FIXTURE.read_text(encoding="utf-8").replace("2026-02-28", "2026-02-30")
        log = self.run_sales(bad)
        rep = log["report"]
        self.assertEqual(rep["failed_step"], "oku")
        self.assertEqual(rep["counts"], {"basarili": 0, "basarisiz": 1, "atlandi": 2, "iptal": 0})
        self.assertEqual([r["status"] for r in rep["steps"]], ["basarisiz", "atlandi", "atlandi"])
        self.assertIsInstance(rep["total_wall_ms"], int)
        self.assertEqual(log["failure"]["step"], "oku")
        self.assertEqual(log["failure"]["error_class"], "girdi")
        self.assertEqual(log["failure"]["run_id"], log["run_id"])
        skipped = [e["step"] for e in log["events"] if e["event"] == "step_skipped"]
        self.assertEqual(skipped, ["topla", "yaz"])
        text = report.render(log)
        self.assertIn("Başarısız nokta: oku", text)
        self.assertIn("INVALID_INPUT (girdi", text)
        self.assertIn(log["run_id"], text)

    def test_rejected_plan_report_skips_all(self):
        path = CHAIN / "plans" / "bozuk" / "tur-uyumsuz.plan.json"
        runner = Runner(Catalog(), Environment(WORKER_PYTHON))
        self.addCleanup(runner.close)
        with tempfile.TemporaryDirectory() as out:
            log = run_plan(load_plan(path), path.read_bytes(), {"csv_text": "x"}, runner, out)
        self.assertEqual(log["status"], "rejected")
        self.assertEqual(log["report"]["counts"]["atlandi"], 3)
        self.assertEqual(log["failure"]["error_class"], "plan")
        self.assertEqual(runner.workers_started, 0)


class ErrorClassTest(TestCatalogMixin, unittest.TestCase):
    """PAT-43 / PAT-112: zaman aşımı, bozuk çıktı, süreç çökmesi, kullanıcı iptali."""

    def assert_stopped(self, log, code, error_class, cause, run_status="stopped"):
        self.assertEqual(log["status"], run_status)
        self.assertEqual(log["stopped_at"], "birinci")
        first = log["steps"][0]
        self.assertEqual(first["error_code"], code)
        self.assertEqual(first["error_class"], error_class)
        self.assertEqual(first["cause"], cause)
        self.assertEqual(log["not_run"], ["ikinci"])
        self.assertEqual(log["report"]["steps"][1]["status"], "atlandi")
        self.assertEqual(log["failure"]["guidance"], GUIDANCE[error_class])
        self.assertTrue(log["failure"]["cause_text"])
        self.assertEqual(log["outputs"], [])

    def test_timeout(self):
        t0 = time.monotonic()
        log, out = self.run_test_plan(testpack.plan(self.sha, "sleep"))
        self.assertLess(time.monotonic() - t0, 10)
        self.assert_stopped(log, "TIMEOUT", "sure", "wall_timeout")
        self.assertEqual(log["steps"][0]["exit_code"], 3)
        self.assertEqual(log["steps"][0]["attempts"][0]["wall_limit_ms"], 1500)
        self.assertEqual(list(out.iterdir()), [])

    def test_malformed_output(self):
        log, _ = self.run_test_plan(testpack.plan(self.sha, "garbage"))
        self.assert_stopped(log, "INTERNAL_ERROR", "beceri", "malformed_output")
        self.assertEqual(log["steps"][0]["exit_code"], 3)

    def test_process_crash(self):
        log, _ = self.run_test_plan(testpack.plan(self.sha, "crash"))
        self.assert_stopped(log, "INTERNAL_ERROR", "beceri", "worker_crashed")
        self.assertEqual(log["steps"][0]["attempts"][0]["worker_signal"], "SIGABRT")

    def test_silent_exit(self):
        log, _ = self.run_test_plan(testpack.plan(self.sha, "silent"))
        self.assert_stopped(log, "INTERNAL_ERROR", "beceri", "empty_output")
        self.assertEqual(log["steps"][0]["attempts"][0]["worker_exit"], 1)

    def test_user_cancel(self):
        cancel = threading.Event()
        timer = threading.Timer(0.3, cancel.set)
        timer.start()
        self.addCleanup(timer.cancel)
        t0 = time.monotonic()
        log, out = self.run_test_plan(testpack.plan(self.sha, "sleep"), cancel=cancel)
        self.assertLess(time.monotonic() - t0, 1.4)  # süre sınırından (1.5 sn) önce durdu
        self.assert_stopped(log, "CANCELLED", "iptal", "cancelled", run_status="cancelled")
        self.assertEqual(log["steps"][0]["status"], "iptal")
        self.assertEqual(self.runner.workers_started, 1)
        self.assertEqual(list(out.iterdir()), [])

    def test_cancel_before_start_opens_no_worker(self):
        cancel = threading.Event()
        cancel.set()
        log, _ = self.run_test_plan(testpack.plan(self.sha, "ok"), cancel=cancel)
        self.assertEqual(log["status"], "cancelled")
        self.assertEqual(log["steps"][0]["cause"], "cancelled_before_start")
        self.assertEqual(self.runner.workers_started, 0)

    def test_protocol_bodies_are_fixed_texts(self):
        """Dört hata için runner'ın verdiği gövde Standart §5.2'deki sabit metindir."""
        ident = (testpack.NAME, testpack.VERSION, self.sha)
        for mode, code in (("sleep", "TIMEOUT"), ("garbage", "INTERNAL_ERROR"), ("crash", "INTERNAL_ERROR")):
            with self.subTest(mode=mode):
                exit_code, body = self.runner.call(*ident, json.dumps({"mode": mode}).encode())
                self.assertEqual((exit_code, body), skill_error(code))
                self.assertEqual(json.loads(body)["error"]["message"], SKILL_MESSAGES[code])

    def test_success_path(self):
        log, out = self.run_test_plan(testpack.plan(self.sha, "ok"))
        self.assertEqual(log["status"], "completed")
        self.assertEqual(json.loads((out / "sonuc.json").read_text(encoding="utf-8")), "tamam")


class RetryTest(TestCatalogMixin, unittest.TestCase):
    """PAT-114: yeniden deneme varsayılan kapalı, sınırlı ve yan etkiyi çoğaltmıyor."""

    def test_retry_is_off_by_default(self):
        log, _ = self.run_test_plan(testpack.plan(self.sha, "sleep"))
        self.assertEqual(len(log["steps"][0]["attempts"]), 1)
        self.assertEqual(self.runner.workers_started, 1)

    def test_retry_bounded(self):
        plan = testpack.plan(self.sha, "sleep", retry={"max_attempts": 2, "on": ["TIMEOUT"]})
        log, out = self.run_test_plan(plan)
        attempts = log["steps"][0]["attempts"]
        self.assertEqual([a["attempt"] for a in attempts], [1, 2])
        self.assertEqual({a["error_code"] for a in attempts}, {"TIMEOUT"})
        self.assertEqual(self.runner.workers_started, 2)
        retried = [e for e in log["events"] if e.get("will_retry")]
        self.assertEqual(len(retried), 1)
        self.assertEqual(list(out.iterdir()), [])

    def test_input_error_never_retried(self):
        plan = testpack.plan(self.sha, "invalid", retry={"max_attempts": 3, "on": ["TIMEOUT", "INTERNAL_ERROR"]})
        log, _ = self.run_test_plan(plan)
        self.assertEqual(log["steps"][0]["error_code"], "INVALID_INPUT")
        self.assertEqual(log["steps"][0]["exit_code"], 2)
        self.assertEqual(len(log["steps"][0]["attempts"]), 1)

    def test_retry_limits_in_plan_schema(self):
        for retry in ({"max_attempts": 4, "on": ["TIMEOUT"]}, {"max_attempts": 2, "on": ["INVALID_INPUT"]},
                      {"max_attempts": 2, "on": []}):
            with self.subTest(retry=retry):
                plan = testpack.plan(self.sha, "ok", retry=retry)
                self.assertTrue(schema_problems(plan))
                self.assertTrue(validate_plan(plan, self.runner.catalog))
        self.assertEqual(validate_plan(testpack.plan(self.sha, "ok", retry={"max_attempts": 3, "on": ["TIMEOUT"]}),
                                       self.runner.catalog), [])

    def test_retry_does_not_repeat_side_effects(self):
        """Geçici hata sonrası ikinci deneme başarılı: önceki adım tekrar çalışmaz, çıktı bir kez yazılır."""
        real = self.runner

        class FlakyRunner:
            catalog = real.catalog

            def __init__(self):
                self.calls = []
                self.last_call = {}

            def call(self, name, version, sha, raw, cancel=None):
                self.calls.append(json.loads(raw)["mode"])
                if len(self.calls) == 1:
                    self.last_call = {"cause": "wall_timeout", "wall_limit_ms": 1500}
                    return skill_error("TIMEOUT")
                code, body = real.call(name, version, sha, raw, cancel=cancel)
                self.last_call = real.last_call
                return code, body

        flaky = FlakyRunner()
        plan = testpack.plan(self.sha, "ok", retry={"max_attempts": 3, "on": ["TIMEOUT"]})
        with tempfile.TemporaryDirectory() as out:
            log = run_plan(plan, _bytes(plan), {}, flaky, out)
            files = sorted(p.name for p in Path(out).iterdir())
        self.assertEqual(log["status"], "completed")
        self.assertEqual(flaky.calls, ["ok", "ok", "ok"])  # birinci x2, ikinci x1
        self.assertEqual([a.get("error_code") for a in log["steps"][0]["attempts"]], ["TIMEOUT", None])
        self.assertEqual(len(log["steps"][1]["attempts"]), 1)
        self.assertEqual(files, ["sonuc.json"])
        self.assertEqual(sum(1 for e in log["events"] if e["event"] == "output_written"), 1)


class PrivacyTest(TestCatalogMixin, unittest.TestCase):
    """PAT-48 / PAT-108 / PAT-110 ve F6 kabul kapısı: sırlar loglarda maskelenir."""

    def secret_inputs(self):
        return {"api_token": SECRET, "musteri_eposta": EMAIL, "not_metni": "herkese açık"}

    def forbidden(self):
        values = [SECRET, EMAIL]
        return values + [hashlib.sha256(v.encode()).hexdigest() for v in values] + [
            hashlib.sha256(json.dumps(v, ensure_ascii=False).encode()).hexdigest() for v in values]

    def assert_clean(self, text):
        for item in self.forbidden():
            self.assertNotIn(item, text)
        self.assertEqual(redact.find_leaks(text, [SECRET, EMAIL]), [])

    def test_secret_not_in_log_or_report(self):
        log, out = self.run_test_plan(testpack.plan(self.sha, "leak", secret=True), self.secret_inputs())
        self.assertEqual(log["status"], "completed")
        # iş çıktısı sırrı taşıyabilir (kullanıcının dosyası); kayıt taşımaz
        self.assertIn(SECRET, (out / "sonuc.json").read_text(encoding="utf-8"))
        text = json.dumps(log, ensure_ascii=False)
        self.assert_clean(text)
        self.assert_clean(report.render(log))
        self.assert_clean(report.render_events(log))
        self.assertEqual(log["inputs"]["api_token"], {"masked": True})
        self.assertEqual(log["inputs"]["musteri_eposta"], {"masked": True})
        self.assertIn("sha256", log["inputs"]["not_metni"])
        self.assertTrue(all(s.get("hashes_masked") for s in log["steps"]))
        self.assertTrue(all("request_sha256" not in s and "response_sha256" not in s for s in log["steps"]))
        self.assertEqual(log["outputs"][0].get("sha256_masked"), True)

    def test_secret_not_leaked_on_failure(self):
        plan = testpack.plan(self.sha, "crash", secret=True)
        log, _ = self.run_test_plan(plan, self.secret_inputs())
        self.assertEqual(log["status"], "stopped")
        text = json.dumps(log, ensure_ascii=False) + report.render(log)
        self.assert_clean(text)
        # teşhis için gereken alanlar duruyor (PAT-110)
        failure = log["failure"]
        for key in ("run_id", "step", "error_class", "error_code", "cause", "guidance"):
            self.assertIn(key, failure)

    def test_scrub_masks_patterns_and_exact_values(self):
        dirty = {
            "a": f"anahtar {SECRET} ve Bearer abcdefghijklmnop",
            "b": f"e-posta {EMAIL}, tel +90 532 123 45 67, TCKN 12345678901",
            "c": "IBAN TR33 0006 1005 1978 6457 8413 26, kart 4111 1111 1111 1111",
            "d": "ghp_" + "A" * 36 + " hf_" + "b" * 30 + " token=supersecretvalue",
            "e": "özel-değer-gizli-kelime",
            SECRET: "anahtar olarak da maskelenir",
        }
        clean = redact.scrub(dirty, ["özel-değer-gizli-kelime"])
        text = json.dumps(clean, ensure_ascii=False)
        for item in (SECRET, EMAIL, "532 123 45 67", "12345678901", "TR33", "4111 1111", "ghp_", "hf_bbbb",
                     "supersecretvalue", "abcdefghijklmnop", "özel-değer-gizli-kelime"):
            self.assertNotIn(item, text)
        self.assertEqual(redact.find_leaks(text), [])

    def test_scrub_keeps_diagnostics(self):
        keep = {"run_id": "run-20261211T071530Z-0a1b2c3d", "at": "2026-12-11T07:15:30.123Z",
                "sha": hashlib.sha256(b"x").hexdigest(), "wall_ms": 1500, "code": "INVALID_INPUT",
                "where": "steps[0] (oku)"}
        self.assertEqual(redact.scrub(keep), keep)

    def test_report_leak_check_cli(self):
        log, _ = self.run_test_plan(testpack.plan(self.sha, "leak", secret=True), self.secret_inputs())
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as fh:
            json.dump(log, fh, ensure_ascii=False)
        self.addCleanup(os.unlink, fh.name)
        self.assertEqual(report.main([fh.name, "--sizinti"]), 0)
        Path(fh.name).write_text(json.dumps({"x": EMAIL}), encoding="utf-8")
        self.assertEqual(report.main([fh.name, "--sizinti"]), 2)


if __name__ == "__main__":
    unittest.main()
