"""F10 (PAT-53): kötü girdi ve dayanıklılık testleri.

Her test gerçek komut satırını (yürütücü veya Runner CLI) alt süreçte çalıştırır ve şunu ister:
hata kontrollüdür (iz/traceback yok, belgelenmiş kod ve çıkış), işçi gereksiz yere açılmaz,
yarım çıktı başarı gibi görünmez ve geride süreç kalmaz.

Çalıştırma (chain/ içinden):
    SKILLCHAIN_WORKER_PYTHON=$PY $PY tests/test_f10.py
"""

import json
import os
import signal
import subprocess
import sys
import tempfile
import time
import unittest
import zipfile
from pathlib import Path

CHAIN = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(CHAIN))
sys.path.insert(0, str(CHAIN / "tests"))

import testpack  # noqa: E402
from skillchain import kafes  # noqa: E402

PLAN = CHAIN / "plans" / "satis-aylik-xlsx.plan.json"
FIXTURE = CHAIN / "fixture" / "sales.csv"
CATALOG = CHAIN / "catalog"
WORKER_PYTHON = os.environ.get("SKILLCHAIN_WORKER_PYTHON", sys.executable)
# süreç listesi okunan cgroup üst dizini: v1'de pids hiyerarşisi, v2'de birleşik hiyerarşi
CGROUP_PIDS = (kafes.cgroup_ust_dizinleri() or [Path("/sys/fs/cgroup/pids/skillkafes")])[0]
GOLDEN_XLSX = "bc9bdcf2e178ad8f209e1c64287b199fbca1cc954cf0f5eed725d273ad60c4d5"
PKG = ("sales-csv-read", "0.1.1", "51db7266d444544c04264ab9b4dd6d9d08fbe6f1908c3f6d2bb5ece3f3f48a4b")


def _env():
    env = dict(os.environ, SKILLCHAIN_WORKER_PYTHON=WORKER_PYTHON, PYTHONDONTWRITEBYTECODE="1")
    env.pop("PYTHONPATH", None)
    return env


class Base(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory(prefix="f10-")
        self.tmp = Path(self._tmp.name)
        self.addCleanup(self._tmp.cleanup)

    def file(self, name, data):
        path = self.tmp / name
        path.write_bytes(data if isinstance(data, bytes) else data.encode("utf-8"))
        return path

    def execute(self, *args, plan=PLAN, out=None, worker_python=None, timeout=120):
        out = out or self.tmp / "out"
        cmd = [WORKER_PYTHON, "-m", "skillchain.execute", str(plan), *args, "--out", str(out),
               "--worker-python", worker_python or WORKER_PYTHON]
        proc = subprocess.run(cmd, cwd=CHAIN, env=_env(), capture_output=True, timeout=timeout)
        self.assertNotIn(b"Traceback", proc.stderr, proc.stderr[-400:])
        lines = proc.stdout.decode("utf-8").strip().splitlines()
        self.assertEqual(len(lines), 1, proc.stdout)
        return proc.returncode, json.loads(lines[0]), Path(out)

    def run_csv(self, data):
        return self.execute("--input", f"csv_text=@{self.file('girdi.csv', data)}")

    def log(self, out):
        return json.loads((out / "run-log.json").read_text(encoding="utf-8"))

    def assert_no_output_files(self, out):
        if out.exists():
            extra = sorted(p.name for p in out.iterdir() if p.name != "run-log.json")
            self.assertEqual(extra, [], "yarım veya başarısız koşu çıktı bırakmamalı")


class BozukCsv(Base):
    """Bozuk CSV gerçek zincirde ilk adımda kontrollü INVALID_INPUT ile durur; sonraki adımlar çalışmaz."""

    CASES = {
        "bos": b"",
        "bom": b"\xef\xbb\xbftarih,tutar\n2026-01-05,1.00\n",
        "fazla_sutun": b"tarih,tutar\n2026-01-05,1.00,fazla\n",
        "kapanmayan_tirnak": b'tarih,tutar\n"2026-01-05,1.00\n',
        "nan": b"tarih,tutar\n2026-01-05,NaN\n",
        "tasan_sayi": b"tarih,tutar\n2026-01-05,1e400\n",
        "nul_bayti": b"tarih,tutar\n2026-01-05,1.00\x00\n",
        "olmayan_tarih": b"tarih,tutar\n2026-02-30,1.00\n",
        "baslik_yanlis": b"date,amount\n2026-01-05,1.00\n",
        "ikili_veri": bytes(range(1, 128)) + b"\n",
    }

    def test_her_bozuk_csv_kontrollu_durur(self):
        for name, data in self.CASES.items():
            with self.subTest(name):
                code, summary, out = self.run_csv(data)
                self.assertEqual(code, 1)
                self.assertEqual(summary["status"], "stopped")
                self.assertEqual(summary["stopped_at"], "oku")
                self.assertEqual(summary["workers"], 1)
                log = self.log(out)
                self.assertEqual(log["failure"]["error_code"], "INVALID_INPUT")
                self.assertEqual(log["failure"]["error_class"], "girdi")
                durum = {s["step"]: s["status"] for s in log["report"]["steps"]}
                self.assertEqual(durum, {"oku": "basarisiz", "topla": "atlandi", "yaz": "atlandi"})
                self.assert_no_output_files(out)

    def test_utf8_olmayan_dosya_iz_vermez(self):
        code, summary, out = self.run_csv(b"tarih,tutar\n\xff\xfe,1\n")
        self.assertEqual(code, 2)
        self.assertEqual(summary, {"status": "cli_rejected",
                                   "problems": [{"code": "INPUT_NOT_UTF8", "where": "inputs.csv_text"}]})
        self.assertFalse(out.exists(), "işçi açılmadan reddedilen koşu çıktı dizini oluşturmaz")


class BozukPlanVeKomut(Base):
    def test_bozuk_plan_dosyalari(self):
        good = PLAN.read_bytes()
        cases = {
            "PLAN_INVALID_JSON": [b"{bozuk", b"\xef\xbb\xbf" + good, b"[]", b"",
                                  good.replace(b'"name": "satis-aylik-xlsx"',
                                               b'"name": "satis-aylik-xlsx", "name": "x"', 1),
                                  good + b"\n{}", good.replace(b'"plan_format"', b'"plan_format\xff"', 1)],
            "PLAN_TOO_LARGE": [b" " * (1 << 20) + good],
        }
        for code, variants in cases.items():
            for i, data in enumerate(variants):
                with self.subTest(code=code, i=i):
                    plan = self.file(f"plan{i}.json", data)
                    rc, summary, out = self.execute("--input", f"csv_text=@{FIXTURE}", plan=plan)
                    self.assertEqual(rc, 2)
                    self.assertEqual(summary["problems"], [{"code": code, "where": "plan"}])
                    self.assertFalse(out.exists())

    def test_olmayan_plan_ve_girdi_dosyasi(self):
        rc, summary, _ = self.execute("--input", f"csv_text=@{FIXTURE}", plan=self.tmp / "yok.json")
        self.assertEqual((rc, summary["problems"][0]["code"]), (2, "PLAN_NOT_FOUND"))
        rc, summary, _ = self.execute("--input", f"csv_text=@{self.tmp / 'yok.csv'}")
        self.assertEqual((rc, summary["problems"][0]["code"]), (2, "INPUT_FILE_NOT_FOUND"))

    def test_bicimsiz_ve_yinelenen_input_argumani(self):
        rc, summary, _ = self.execute("--input", "csv_text")
        self.assertEqual((rc, summary["problems"][0]["code"]), (2, "INPUT_ARGUMENT_INVALID"))
        rc, summary, _ = self.execute("--input", f"csv_text=@{FIXTURE}", "--input", "csv_text=x")
        self.assertEqual((rc, summary["problems"][0]["code"]), (2, "INPUT_DUPLICATE"))

    def test_planin_bildirmedigi_girdi_reddedilir(self):
        rc, summary, out = self.execute("--input", f"csv_text=@{FIXTURE}", "--input", "fazla=1")
        self.assertEqual((rc, summary["status"], summary["workers"]), (1, "missing_input", 0))
        self.assertEqual(self.log(out)["failure"]["error_code"], "UNKNOWN_START_INPUT")
        self.assert_no_output_files(out)

    def test_cikti_yolu_dosya_ise_kontrollu_hata(self):
        target = self.file("dosya", b"")
        rc, summary, _ = self.execute("--input", f"csv_text=@{FIXTURE}", out=target)
        self.assertEqual((rc, summary["status"]), (3, "log_write_failed"))
        self.assertEqual(target.read_bytes(), b"")


class AsiriBoyut(Base):
    def test_65537_bayti_asan_adim_istegi_isci_acmaz(self):
        rows = "".join(f"2026-01-{1 + i % 28:02d},{i}.00\n" for i in range(4000))
        code, summary, out = self.run_csv("tarih,tutar\n" + rows)
        self.assertEqual((code, summary["workers"]), (1, 0))
        self.assertEqual(self.log(out)["failure"]["error_code"], "INPUT_TOO_LARGE")

    def test_cok_buyuk_girdi_dosyasi_okunmadan_reddedilir(self):
        big = self.tmp / "buyuk.csv"
        with open(big, "wb") as fh:
            fh.truncate((1 << 24) + 1)
        rc, summary, _ = self.execute("--input", f"csv_text=@{big}")
        self.assertEqual((rc, summary["problems"][0]["code"]), (2, "INPUT_FILE_TOO_LARGE"))

    def test_runner_cli_sinir_65536_ve_65537(self):
        base = json.dumps({"csv_text": "tarih,tutar\n2026-01-05,1.00\n", "date_column": "tarih",
                           "amount_column": "tutar", "delimiter": ","}).encode()
        for size, want_code in ((65536, 0), (65537, 2)):
            raw = base[:-1] + b" " * (size - len(base)) + b"}"
            self.assertEqual(len(raw), size)
            proc = subprocess.run([WORKER_PYTHON, "-m", "skillchain.runner", "run", *PKG], input=raw,
                                  cwd=CHAIN, env=_env(), capture_output=True, timeout=60)
            self.assertEqual(proc.returncode, want_code, proc.stdout)
            if want_code:
                self.assertEqual(json.loads(proc.stdout)["error"]["code"], "INPUT_TOO_LARGE")


class BozukJsonRunner(Base):
    """Runner CLI: bozuk JSON çağrıları işçi açmadan §5.2 koduyla döner."""

    CASES = {
        b"": "INVALID_JSON", b"{": "INVALID_JSON", b"\xff": "INVALID_JSON", b"\xef\xbb\xbf{}": "INVALID_JSON",
        b'{"a":1,"a":2}': "INVALID_JSON", b"{} {}": "INVALID_JSON", b'{"x":NaN}': "INVALID_JSON",
        b"[]": "INVALID_INPUT", b"null": "INVALID_INPUT", b"{}": "INVALID_INPUT",
    }

    def test_bozuk_json_runner(self):
        for raw, code in self.CASES.items():
            with self.subTest(raw=raw):
                proc = subprocess.run([WORKER_PYTHON, "-m", "skillchain.runner", "run", *PKG], input=raw,
                                      cwd=CHAIN, env=_env(), capture_output=True, timeout=60)
                self.assertNotIn(b"Traceback", proc.stderr)
                self.assertEqual(proc.returncode, 2)
                self.assertEqual(json.loads(proc.stdout)["error"]["code"], code)


class EksikBagimlilikVeBozukPaket(Base):
    def test_isci_python_yok(self):
        rc, summary, out = self.execute("--input", f"csv_text=@{FIXTURE}", worker_python="/nonexistent/python")
        self.assertEqual((rc, summary["workers"]), (1, 0))
        self.assertEqual(self.log(out)["failure"]["error_code"], "RUNNER_UNAVAILABLE")

    def test_bagimliliklari_eksik_isci_ortami(self):
        venv = Path(tempfile.mkdtemp(prefix="f10-bos-venv-", dir="/home"))
        self.addCleanup(lambda: subprocess.run(["rm", "-rf", "--", str(venv)], check=False))
        subprocess.run([WORKER_PYTHON, "-I", "-m", "venv", "--without-pip", str(venv)], check=True,
                       capture_output=True)
        os.chmod(venv, 0o755)
        rc, summary, out = self.execute("--input", f"csv_text=@{FIXTURE}", worker_python=str(venv / "bin/python"))
        self.assertEqual((rc, summary["workers"]), (1, 0))
        failure = self.log(out)["failure"]
        self.assertEqual((failure["error_code"], failure["cause"]), ("RUNNER_UNAVAILABLE", "prepare_failed"))
        self.assert_no_output_files(out)

    def test_kesik_ve_degistirilmis_arsiv(self):
        for kind in ("kesik", "bayt"):
            with self.subTest(kind):
                cat = self.tmp / f"kat-{kind}"
                cat.mkdir()
                for src in CATALOG.glob("*-0.1.1.zip"):
                    (cat / src.name).write_bytes(src.read_bytes())
                target = cat / "sales-csv-read-0.1.1.zip"
                data = bytearray(target.read_bytes())
                if kind == "kesik":
                    data = data[:3000]
                else:
                    data[len(data) // 2] ^= 0x01
                target.write_bytes(bytes(data))
                rc, summary, out = self.execute("--catalog", str(cat), "--input", f"csv_text=@{FIXTURE}",
                                                out=self.tmp / f"out-{kind}")
                self.assertEqual((rc, summary["status"], summary["workers"]), (1, "rejected", 0))
                self.assertEqual(self.log(out)["validation"][0]["code"], "PACKAGE_NOT_FOUND")


def _procs_with(text):
    found = []
    for entry in Path("/proc").iterdir():
        if not entry.name.isdigit():
            continue
        try:
            stat = (entry / "stat").read_text()
            if stat.rsplit(")", 1)[1].split()[0] == "Z":
                continue
            if text in (entry / "cmdline").read_bytes().decode("utf-8", "replace"):
                found.append(int(entry.name))
        except OSError:
            continue
    return found


def _cgroup_procs(pid):
    procs = []
    for path in CGROUP_PIDS.glob(f"{pid}-*/cgroup.procs"):
        try:
            procs += path.read_text().split()
        except OSError:
            pass
    return procs


class YarimKalanSurec(Base):
    """Yürütücü adım sürerken ölürse işçi gözetmensiz kalmaz; sonraki koşu artıkları temizler."""

    def setUp(self):
        super().setUp()
        self.cat = self.tmp / "kat"
        self.cat.mkdir()
        _, sha = testpack.build(self.cat, wall_ms=9000)
        self.plan = self.file("uyku.plan.json", json.dumps(testpack.plan(sha, "sleep")))

    def _start(self):
        cmd = [WORKER_PYTHON, "-m", "skillchain.execute", str(self.plan), "--catalog", str(self.cat),
               "--out", str(self.tmp / "out"), "--worker-python", WORKER_PYTHON]
        proc = subprocess.Popen(cmd, cwd=CHAIN, env=_env(), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        self.addCleanup(lambda: proc.poll() is None and proc.kill())
        deadline = time.monotonic() + 8
        while time.monotonic() < deadline and not _cgroup_procs(proc.pid):
            time.sleep(0.05)
        self.assertTrue(_cgroup_procs(proc.pid), "işçi başlamadı")
        time.sleep(0.3)
        return proc

    def test_sigkill_sonrasi_isci_kalmaz_ve_artik_temizlenir(self):
        proc = self._start()
        epid = proc.pid
        proc.kill()
        proc.wait(timeout=10)
        deadline = time.monotonic() + 5
        while time.monotonic() < deadline and (_cgroup_procs(epid) or _procs_with(f"skillrun-{epid}-")):
            time.sleep(0.05)
        self.assertEqual(_cgroup_procs(epid), [], "gözetmeni ölen işçi yaşamaya devam etmemeli")
        self.assertEqual(_procs_with(f"skillrun-{epid}-"), [])
        self.assertFalse((self.tmp / "out" / "run-log.json").exists(), "yarım koşu başarı kaydı bırakmaz")
        # sonraki koşu ölü sahibin cgroup ve geçici dizinlerini kaldırır
        rc, summary, _ = self.execute("--input", f"csv_text=@{FIXTURE}", out=self.tmp / "sonraki")
        self.assertEqual((rc, summary["status"]), (0, "completed"))
        self.assertEqual(list(CGROUP_PIDS.glob(f"{epid}-*")), [])
        tmpdir = Path(tempfile.gettempdir())
        self.assertEqual(list(tmpdir.glob(f"kafes-{epid}-*")) + list(tmpdir.glob(f"skillrun-{epid}-*")), [])

    def test_sigterm_kontrollu_iptal(self):
        proc = self._start()
        proc.send_signal(signal.SIGTERM)
        stdout, stderr = proc.communicate(timeout=20)
        self.assertNotIn(b"Traceback", stderr)
        self.assertEqual(proc.returncode, 1)
        self.assertEqual(json.loads(stdout)["status"], "cancelled")
        log = self.log(self.tmp / "out")
        self.assertEqual(log["failure"]["error_class"], "iptal")
        self.assertEqual(_cgroup_procs(proc.pid), [])
        self.assert_no_output_files(self.tmp / "out")

    def test_zaman_asiminda_surec_agaci_kalmaz(self):
        cat = self.tmp / "kat-kisa"
        cat.mkdir()
        _, sha = testpack.build(cat, wall_ms=800)
        plan = self.file("kisa.plan.json", json.dumps(testpack.plan(sha, "sleep")))
        rc, summary, out = self.execute("--catalog", str(cat), plan=plan)
        self.assertEqual((rc, summary["status"], summary["workers"]), (1, "stopped", 1))
        self.assertEqual(self.log(out)["failure"]["error_code"], "TIMEOUT")
        self.assertEqual(list(CGROUP_PIDS.glob("*-*")) and [p for p in CGROUP_PIDS.glob("*-*")
                                                             if (p / "cgroup.procs").read_text().strip()], [])


class AltinCikti(Base):
    def test_normal_veri_altin_xlsx(self):
        rc, summary, out = self.execute("--input", f"csv_text=@{FIXTURE}")
        self.assertEqual((rc, summary["status"]), (0, "completed"))
        import hashlib
        self.assertEqual(hashlib.sha256((out / "aylik-satis.xlsx").read_bytes()).hexdigest(), GOLDEN_XLSX)
        with zipfile.ZipFile(out / "aylik-satis.xlsx") as zf:
            self.assertIsNone(zf.testzip())


if __name__ == "__main__":
    unittest.main()
