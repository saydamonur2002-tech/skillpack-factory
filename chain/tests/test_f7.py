"""F7 testleri: ekosistem adaptörleri ve iki çalışma ortamında ortak sözleşme (PAT-19).

İkinci ortam DENEYSEL ve Standart v3.0.0 dışıdır: C ile yazılmış, kütüphanesiz, statik
linux-x86_64 ELF (sales-monthly-total-c). Python başvurusu sales-monthly-total 0.1.1'dir.

Çalıştırma (chain/ dizininden):
    SKILLCHAIN_WORKER_PYTHON=<python3.12 ortamı> <aynı python> tests/test_f7.py
"""

import hashlib
import io
import json
import os
import platform
import random
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from fractions import Fraction
from pathlib import Path

CHAIN = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(CHAIN))

from skillchain.adapters import NATIVE_ELF, PYTHON, elf_problems  # noqa: E402
from skillchain.execute import run_plan  # noqa: E402
from skillchain.runner import Catalog, Environment, Runner, RunnerError  # noqa: E402
from skillchain.validate import load_plan, validate_plan  # noqa: E402

WORKER_PYTHON = os.environ.get("SKILLCHAIN_WORKER_PYTHON", sys.executable)
DENEYSEL = CHAIN / "catalog-deneysel"
C_ARCHIVE = DENEYSEL / "sales-monthly-total-c-0.1.1.zip"
PY_ARCHIVE = CHAIN / "catalog" / "sales-monthly-total-0.1.1.zip"
PLAN = CHAIN / "plans" / "satis-aylik-xlsx.plan.json"
KARMA = CHAIN / "plans" / "satis-aylik-xlsx-karma.plan.json"
FIXTURE = CHAIN / "fixture" / "sales.csv"
SOURCE = CHAIN / "ekosistem" / "c" / "sales-monthly-total-c"
ON_X86 = platform.machine() == "x86_64"


def sha(data):
    return hashlib.sha256(data).hexdigest()


C_SHA = sha(C_ARCHIVE.read_bytes())
PY_SHA = sha(PY_ARCHIVE.read_bytes())
C_ID = ("sales-monthly-total-c", "0.1.1", C_SHA)
PY_ID = ("sales-monthly-total", "0.1.1", PY_SHA)


def extract(archive, directory):
    with zipfile.ZipFile(archive) as zf:
        zf.extractall(directory)
    return Path(directory) / Path(zipfile.ZipFile(archive).namelist()[0]).parts[0]


class Workers:
    """İki başvuru işçisini doğrudan (runner ön denetimi olmadan) çalıştırır."""

    def __init__(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="f7-")
        self.py_root = extract(PY_ARCHIVE, Path(self.tmp.name) / "py")
        self.c_root = extract(C_ARCHIVE, Path(self.tmp.name) / "c")
        os.chmod(self.c_root / "tool/main", 0o555)
        self.env = {"PATH": "/usr/bin:/bin", "LANG": "C.UTF-8", "LC_ALL": "C.UTF-8", "PYTHONHASHSEED": "0", "TZ": "UTC"}

    def python(self, raw):
        p = subprocess.run([WORKER_PYTHON, "-B", "tool/main.py"], cwd=self.py_root, input=raw,
                           capture_output=True, env=self.env, timeout=30)
        return p.returncode, p.stdout

    def c(self, raw):
        p = subprocess.run([str(self.c_root / "tool/main")], cwd=self.c_root, input=raw,
                           capture_output=True, env=self.env, timeout=30)
        return p.returncode, p.stdout

    def close(self):
        self.tmp.cleanup()


def edge_cases():
    """Unicode, sayı, tarih ve iç içelik kenar durumları (PAT-121)."""
    T = b'{"currency":"TRY","sales_rows":%s}'
    row = lambda d, a: T % json.dumps([{"date": d, "amount": a}]).encode()
    out = {
        "bos": b"", "bom": b'\xef\xbb\xbf{}', "fazla-veri": b"{} x", "iki-deger": b"{}{}",
        "yinelenen-anahtar": b'{"a":1,"a":2}', "kacisli-yinelenen": b'{"a":1,"\\u0061":2}',
        "sondaki-virgul": b"[1,]", "nan": b"NaN", "sonsuz": b'{"a":Infinity}', "onde-sifir": b'{"a":01}',
        "int-2^53-1": b'{"a":9007199254740991}', "int-2^53": b'{"a":9007199254740992}',
        "float-tasma": b'{"a":1e400}', "float-sifir": b'{"a":1e-400}', "uzun-int": b'{"a":1' + b"0" * 5000 + b"}",
        "tek-vekil": b'{"a":"\\ud800"}', "dusuk-vekil": b'{"a":"\\udc00"}', "vekil-cift": b'{"a":"\\ud83d\\ude00"}',
        "ham-denetim": b'{"a":"\x01"}', "gecersiz-utf8": b'{"a":"\xc3\x28"}', "utf8-vekil": b'{"a":"\xed\xa0\x80"}',
        "asiri-uzun-utf8": b'{"a":"\xc0\xaf"}', "utf8-ust-sinir": b'{"a":"\xf4\x90\x80\x80"}',
        "bosluklu": b'\t\n\r {"currency":"TRY","sales_rows":[]} \n', "nul-sonda": b'{"currency":"TRY","sales_rows":[]}\x00',
        "bos-satir": T % b"[]", "kucuk-para": b'{"currency":"try","sales_rows":[]}',
        "para-lf": b'{"currency":"TRY\\n","sales_rows":[]}', "para-iki-lf": b'{"currency":"TRY\\n\\n","sales_rows":[]}',
        "para-kacisli": b'{"currency":"\\u0054RY","sales_rows":[]}', "para-unicode": b'{"currency":"T\xc3\x9cR","sales_rows":[]}',
        "fazla-alan": b'{"currency":"TRY","sales_rows":[],"x":null}', "satir-null": T % b"[null]",
        "tutar-sayi": T % b'[{"date":"2026-01-01","amount":1}]',
        "boyut-siniri": T % b"[]" + b" " * (65536 - len(T % b"[]")), "boyut-asimi": T % b"[]" + b" " * (65537 - len(T % b"[]")),
        "cok-satir": T % json.dumps([{"date": "2026-01-01", "amount": "9" * 24 + ".99999999"}] * 900).encode(),
    }
    for a in ["0", "-0", "-0.00", "1.5", "1.", "1.123456789", "1e3", "1" * 24, "1" * 25, "-" + "9" * 24,
              "100\n", "100\n\n", " 100", "١", "0.10", "-0.10"]:
        out[f"tutar:{a!r}"] = row("2026-01-01", a)
    for d in ["2024-02-29", "2023-02-29", "0000-01-01", "0001-01-01", "9999-12-31", "2024-13-01", "2024-04-31",
              "2024-01-00", "2024-01-01\n", "1900-02-29", "2000-02-29"]:
        out[f"tarih:{d!r}"] = row(d, "1")
    # İkili64 eşikleri: sinirlar.h'deki iki sayı ve hemen yanları.
    m, z = 2 ** 1024 - 2 ** 970, Fraction(1, 2 ** 1075)
    lits = [str(m) + ".0", str(m - 1) + ".9999999999", str(m) + ".0000000001", "1.7976931348623157e308",
            "1.7976931348623159e308", "2.4703282292062327e-324", "2.4703282292062328e-324", "0e999999999"]
    q = z * 10 ** 1080
    lits += ["0." + str(q.numerator // q.denominator + k).rjust(1080, "0") for k in (0, 1)]
    lits += ["0." + "0" * 323 + str(5 ** 1075)]
    for lit in lits + ["-" + x for x in lits]:
        b = lit.encode()
        out[f"float:{lit[:24]}"] = b'{"a":' + b + b"}"
        for n in (995, 996, 20000):
            out[f"float-d{n}:{lit[:24]}"] = b"[" * n + b + b"]" * n
    # İç içelik: 0.1.0'da Python yığın sınırına denk gelen eski eşiğin çevresi ve çok daha derini.
    leaves = [b"1", b"true", b'"x"', b'"a\\"b"', b"1.5", b"-1.5", b"-0.0", b"[]", b"{}", b'{"k":1}', b'{"k\\"":1}']
    for leaf in leaves:
        for n in (994, 995, 996, 997, 5000, 30000):
            out[f"dizi-d{n}:{leaf.decode()}"] = b"[" * n + leaf + b"]" * n
            out[f"nesne-d{n}:{leaf.decode()}"] = b'{"q\\"":' * n + leaf + b"}" * n
    # Kök dizi biçimleri (0.1.0'da kodek içe aktarımı eşiği kaydırıyordu; artık eşik yok).
    shapes = {
        "once-bos-nesne": lambda n: b"[{}," + b"[" * n + b'{"k":1}' + b"]" * n + b"]",
        "once-dolu-nesne": lambda n: b'[{"a":1},' + b"[" * n + b'{"k":1}' + b"]" * n + b"]",
        "derin-sonra-sig": lambda n: b"[" + b"[" * n + b'{"k":1}' + b"]" * n + b',{"a":1}]',
        "karisik-yol": lambda n: b"[1," + b"[2," * n + b'{"k":1}' + b"]" * n + b"]",
        "ic-ice-nesne": lambda n: b"[" * n + b'{"k":{"k":{"k":1}}}' + b"]" * n,
    }
    for name, shape in shapes.items():
        for n in (982, 983, 984, 985, 993, 994, 995, 9000):
            out[f"{name}-{n}"] = shape(n)
    # Desen sonu: ECMA-262'de '$' sondaki LF'den önce tutmaz.
    for cur in ("TRY", "TRY\n", "TRY\n\n", "\nTRY", "TRY\r", "TRY\u2028"):
        out[f"para:{cur!r}"] = (b'{"currency":' + json.dumps(cur).encode()
                                + b',"sales_rows":[{"date":"2026-01-01","amount":"1"}]}')
    for amt in ("100", "100\n", "-1.5\n"):
        out[f"tutar:{amt!r}"] = row("2026-01-01", amt)
    return out


def random_cases(seed=20261211, count=150):
    rnd = random.Random(seed)
    pieces = [b"{", b"}", b"[", b"]", b",", b":", b'"a"', b'"currency"', b'"TRY"', b'"sales_rows"', b'"date"',
              b'"amount"', b'"2026-01-05"', b'"1.5"', b"1", b"-0.0", b"true", b"null", b" ", b'"\\ud800"']
    for _ in range(count):
        yield b"".join(rnd.choice(pieces) for _ in range(rnd.randint(1, 14)))
    for _ in range(count):
        rows = []
        for _ in range(rnd.randint(0, 8)):
            amount = str(rnd.randint(0, 10 ** rnd.randint(0, 25)))
            if rnd.random() < 0.3:
                amount = "-" + amount
            if rnd.random() < 0.6:
                amount += "." + str(rnd.randint(0, 10 ** rnd.randint(1, 9) - 1)).zfill(rnd.randint(1, 9))
            rows.append({"date": "%04d-%02d-%02d" % (rnd.choice([1, 2000, 2023, 2024, 9999]), rnd.randint(0, 13),
                                                      rnd.randint(0, 32)), "amount": amount})
        yield b'{"currency":"TRY","sales_rows":%s}' % json.dumps(rows).encode()


@unittest.skipUnless(ON_X86, "C paketi linux-x86_64 içindir")
class AdapterTest(unittest.TestCase):
    """PAT-113: adaptör seçimi katalogdan gelir; künye bir ortamı kendisi seçemez."""

    def test_adapter_by_catalog(self):
        catalog = Catalog(deneysel=DENEYSEL)
        self.assertIs(catalog.resolve(*C_ID).adapter, NATIVE_ELF)
        self.assertIs(catalog.resolve(*PY_ID).adapter, PYTHON)

    def test_native_off_by_default(self):
        with self.assertRaises(RunnerError) as ctx:
            Catalog().resolve(*C_ID)
        self.assertEqual(ctx.exception.code, "PACKAGE_NOT_FOUND")

    def test_native_package_in_standard_catalog_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            shutil.copy(C_ARCHIVE, tmp)
            with self.assertRaises(RunnerError) as ctx:
                Catalog(tmp).resolve(*C_ID)
            self.assertEqual(ctx.exception.code, "PACKAGE_REJECTED")

    def test_python_package_in_experimental_catalog_rejected(self):
        with tempfile.TemporaryDirectory() as std, tempfile.TemporaryDirectory() as dene:
            shutil.copy(PY_ARCHIVE, dene)
            with self.assertRaises(RunnerError) as ctx:
                Catalog(std, deneysel=dene).resolve(*PY_ID)
            self.assertEqual(ctx.exception.code, "PACKAGE_REJECTED")

    def test_missing_experimental_dir(self):
        with self.assertRaises(RunnerError) as ctx:
            Catalog(deneysel=CHAIN / "olmayan-dizin")
        self.assertEqual(ctx.exception.code, "RUNNER_UNAVAILABLE")

    def test_manifest_runtime_checked(self):
        with zipfile.ZipFile(C_ARCHIVE) as zf:
            manifest = json.loads(zf.read("sales-monthly-total-c/manifest.json"))
            files = {n.split("/", 1)[1]: zf.read(n) for n in zf.namelist()}
        NATIVE_ELF.check_manifest(manifest, files)
        bad = [
            dict(manifest, runtime=dict(manifest["runtime"], python="3.12.14")),
            dict(manifest, runtime=dict(manifest["runtime"], dependencies=[{"name": "x"}])),
            dict(manifest, runtime=dict(manifest["runtime"], native=dict(manifest["runtime"]["native"], entry="tool/x"))),
            dict(manifest, runtime=dict(manifest["runtime"], platform="linux-aarch64")),
        ]
        for m in bad:
            with self.assertRaises(RunnerError):
                NATIVE_ELF.check_manifest(m, files)
        with self.assertRaises(RunnerError):
            NATIVE_ELF.check_manifest(manifest, dict(files, **{"tool/main": b"#!/bin/sh\necho\n"}))
        with self.assertRaises(RunnerError):
            PYTHON.check_manifest(manifest, files)

    def test_elf_check(self):
        with zipfile.ZipFile(C_ARCHIVE) as zf:
            self.assertEqual(elf_problems(zf.read("sales-monthly-total-c/tool/main")), [])
        self.assertEqual(elf_problems(b"garbage" * 20), ["elf_magic"])
        dynamic = Path("/bin/ls").read_bytes()
        self.assertIn("dynamic_loader", elf_problems(dynamic))

    def test_runtime_recorded_per_call(self):
        runner = Runner(Catalog(deneysel=DENEYSEL), Environment(WORKER_PYTHON))
        self.addCleanup(runner.close)
        raw = b'{"currency":"TRY","sales_rows":[{"amount":"0.1","date":"2026-01-01"}]}'
        runner.call(*C_ID, raw)
        self.assertEqual(runner.last_call["runtime"], "native-elf-linux-x86_64")
        runner.call(*PY_ID, raw)
        self.assertTrue(runner.last_call["runtime"].startswith("python-3."))


@unittest.skipUnless(ON_X86, "C paketi linux-x86_64 içindir")
class ParityTest(unittest.TestCase):
    """PAT-118 / PAT-121: aynı girdiye iki ortam aynı çıkış kodu ve aynı baytları verir."""

    @classmethod
    def setUpClass(cls):
        cls.w = Workers()

    @classmethod
    def tearDownClass(cls):
        cls.w.close()

    def test_shared_vectors_through_runner(self):
        """Paketlerdeki ortak fixture vektörleri, runner üzerinden iki ortamda."""
        with zipfile.ZipFile(C_ARCHIVE) as zf:
            vectors = json.loads(zf.read("sales-monthly-total-c/tests/vectors.json"))
        with zipfile.ZipFile(PY_ARCHIVE) as zf:
            self.assertEqual(vectors, json.loads(zf.read("sales-monthly-total/tests/vectors.json")))
        runner = Runner(Catalog(deneysel=DENEYSEL), Environment(WORKER_PYTHON))
        self.addCleanup(runner.close)
        for case in vectors:
            raw = json.dumps(case["input"], ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
            with self.subTest(case["id"]):
                c, p = runner.call(*C_ID, raw), runner.call(*PY_ID, raw)
                self.assertEqual(c, p)
                self.assertEqual(c[0], case["expected_exit"])

    def test_edge_cases_identical(self):
        for name, raw in edge_cases().items():
            with self.subTest(name):
                self.assertEqual(self.w.c(raw), self.w.python(raw))

    def test_random_inputs_identical(self):
        for k, raw in enumerate(random_cases()):
            with self.subTest(k=k):
                self.assertEqual(self.w.c(raw), self.w.python(raw))

    def test_standard_rules_applied(self):
        """§5.1 desenler ECMA-262 anlamıyla; §5.2 derin ama geçerli JSON INVALID_INPUT'tur."""
        lf = b'{"currency":"TRY\\n","sales_rows":[{"date":"2026-01-01","amount":"100\\n"}]}'
        deep = b'{"currency":' + b"[" * 30000 + b"]" * 30000 + b',"sales_rows":[]}'
        broken = b"[" * 30000 + b"]" * 29999
        for raw, expected in ((lf, "INVALID_INPUT"), (deep, "INVALID_INPUT"), (broken, "INVALID_JSON")):
            for run in (self.w.c, self.w.python):
                code, body = run(raw)
                self.assertEqual(code, 2)
                self.assertEqual(json.loads(body)["error"]["code"], expected)


class BuildTest(unittest.TestCase):
    """Derleme kanıtı: sabitler yeniden hesaplanır, ikili yeniden üretilebilir."""

    def test_float_limits_header(self):
        text = (SOURCE / "tool" / "sinirlar.h").read_text(encoding="utf-8")

        def literal(name):
            body = text.split(f"{name}[] =", 1)[1].split(";", 1)[0]
            return "".join(re.findall(r'"([0-9]*)"', body))

        m = str(2 ** 1024 - 2 ** 970)
        self.assertEqual(literal("TASMA_RAKAM"), m)
        self.assertIn(f"#define TASMA_US {len(m)}", text)

    def test_no_third_party_code(self):
        source = (SOURCE / "tool" / "main.c").read_text(encoding="utf-8")
        self.assertNotIn("#include <", source)
        with zipfile.ZipFile(C_ARCHIVE) as zf:
            manifest = json.loads(zf.read("sales-monthly-total-c/manifest.json"))
        self.assertEqual(manifest["license"], {"first_party": "MIT", "components": []})
        self.assertIn("-nostdlib", manifest["runtime"]["native"]["toolchain"]["flags"])

    @unittest.skipUnless(ON_X86 and shutil.which("gcc"), "gcc ve x86_64 gerekir")
    def test_reproducible_archive(self):
        with zipfile.ZipFile(C_ARCHIVE) as zf:
            want = json.loads(zf.read("sales-monthly-total-c/manifest.json"))["runtime"]["native"]["toolchain"]["version"]
        have = subprocess.run(["gcc", "-dumpfullversion"], capture_output=True, text=True).stdout.strip()
        if have != want:
            self.skipTest(f"gcc {have}, künye {want}")
        done = subprocess.run([sys.executable, str(CHAIN / "ekosistem/c/paketle.py"), "--denetle"],
                              capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        self.assertTrue(json.loads(done.stdout)["ayni"])


@unittest.skipUnless(ON_X86, "C paketi linux-x86_64 içindir")
class MixedChainTest(unittest.TestCase):
    """PAT-19 çıktısı: iki ortamdaki beceriler ortak sözleşmeyle tek zincirde."""

    def run_chain(self, plan_path, deneysel):
        runner = Runner(Catalog(deneysel=deneysel), Environment(WORKER_PYTHON))
        self.addCleanup(runner.close)
        out = tempfile.mkdtemp(prefix="f7-zincir-")
        self.addCleanup(shutil.rmtree, out)
        log = run_plan(load_plan(plan_path), plan_path.read_bytes(),
                       {"csv_text": FIXTURE.read_text(encoding="utf-8")}, runner, out)
        return log, Path(out)

    def test_mixed_plan_needs_experimental_catalog(self):
        codes = {p.code for p in validate_plan(load_plan(KARMA), Catalog())}
        self.assertEqual(validate_plan(load_plan(KARMA), Catalog(deneysel=DENEYSEL)), [])
        self.assertIn("PACKAGE_NOT_FOUND", codes)

    def test_mixed_chain_matches_python_chain(self):
        karma, karma_out = self.run_chain(KARMA, DENEYSEL)
        python, python_out = self.run_chain(PLAN, DENEYSEL)
        self.assertEqual(karma["status"], "completed")
        self.assertEqual(python["status"], "completed")
        self.assertEqual([s["runtime"] for s in karma["steps"]],
                         [python["steps"][0]["runtime"], "native-elf-linux-x86_64", python["steps"][2]["runtime"]])
        for a, b in zip(karma["steps"], python["steps"]):
            self.assertEqual((a["request_sha256"], a["response_sha256"]), (b["request_sha256"], b["response_sha256"]))
        for name in ("aylik-satis.xlsx", "aylik_toplamlar.json"):
            self.assertEqual((karma_out / name).read_bytes(), (python_out / name).read_bytes())


if __name__ == "__main__":
    unittest.main()
