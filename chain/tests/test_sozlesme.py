"""Uygunluk düzeltmesi testleri: ortak sözleşme katmanı (skillchain/sozlesme.py) ve 0.1.1 paketleri.

- §5.1: `pattern` ECMA-262 (u bayrağı) anlamıyla; Python re farkı ('$' sondaki LF'den önce) kapalı.
- §5.2/§6: JSON iç içeliği Python yığınına bağlı değil; derin ama geçerli JSON şemaya gider.
- Paket sarmalayıcısı sozlesme.py'yi aynen taşır; `perform` 0.1.0'daki baytlarla aynıdır.

Çalıştırma (chain/ dizininden):
    SKILLCHAIN_WORKER_PYTHON=<python3.12 ortamı> <aynı python> tests/test_sozlesme.py
"""

import hashlib
import json
import os
import random
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

CHAIN = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(CHAIN))

import rfc8785  # noqa: E402

from skillchain.runner import Catalog, Environment, Runner, RunnerError, parse_json_bytes  # noqa: E402
from skillchain.sozlesme import desenleri_denetle, ecma_derle, gecerli_mi, jcs, json_coz  # noqa: E402

WORKER_PYTHON = os.environ.get("SKILLCHAIN_WORKER_PYTHON", sys.executable)
CATALOG = CHAIN / "catalog"
PACKAGES = ("sales-csv-read", "sales-monthly-total", "sales-xlsx-write", "csv-select-columns")
NODE = json.loads((CHAIN / "tests" / "veri" / "ecma_node.json").read_text(encoding="utf-8"))


def reference_loads(text):
    def unique(pairs):
        out = {}
        for key, value in pairs:
            if key in out:
                raise ValueError("dup")
            out[key] = value
        return out

    def constant(value):
        raise ValueError(value)

    return json.loads(text, object_pairs_hook=unique, parse_constant=constant)


def outcome(function, value):
    try:
        return "ok", function(value)
    except ValueError:
        return "err", None


class PatternTest(unittest.TestCase):
    def test_matches_node_ecma262(self):
        for pattern, text, expected in NODE["satirlar"]:
            with self.subTest(pattern=pattern, text=text):
                self.assertEqual(bool(ecma_derle(pattern).search(text)), expected)

    def test_trailing_lf_rejected_by_catalog_patterns(self):
        for pattern, good in ((r"^[A-Z]{3}$", "TRY"), (r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$", "2026-01-01"),
                              (r"^-?[0-9]{1,24}(\.[0-9]{1,8})?$", "100"),
                              (r"^[0-9]{4}-(0[1-9]|1[0-2])$", "2026-01")):
            self.assertTrue(gecerli_mi({"type": "string", "pattern": pattern}, good))
            self.assertFalse(gecerli_mi({"type": "string", "pattern": pattern}, good + "\n"))

    def test_pattern_properties_and_additional(self):
        schema = {"type": "object", "patternProperties": {"^a$": {"type": "integer"}}, "additionalProperties": False}
        self.assertTrue(gecerli_mi(schema, {"a": 1}))
        self.assertFalse(gecerli_mi(schema, {"a\n": 1}))
        self.assertFalse(gecerli_mi(schema, {"a": "x"}))
        self.assertFalse(gecerli_mi({"type": "object", "propertyNames": {"pattern": "^[a-z]+$"}}, {"ab\n": 1}))

    def test_unsupported_constructs_rejected_at_load(self):
        for pattern in (r"(a)\1", r"\p{L}", r"\k<x>", r"a{,3}", r"\a", r"[z-a]"):
            with self.subTest(pattern=pattern):
                with self.assertRaises(ValueError):
                    desenleri_denetle({"type": "string", "pattern": pattern})


class JsonTest(unittest.TestCase):
    def test_same_acceptance_as_json_loads(self):
        atoms = ['0', '-0', '1.5', '01', '1.', '1e5', '1e', '9007199254740992', '1e400', 'NaN', '-Infinity', 'true',
                 'tru', 'null', '"a"', '"\\ud800"', '"\\ud83d\\ude00"', '"\\x"', '"\t"', '[]', '{}', '[1,]', '{"a":1,}',
                 '{"a":1,"a":2}', '{"a" 1}', '﻿1', ' 1 ', '1 2', ']', '{', ' 1', '١']
        rnd = random.Random(20261211)

        def gen(depth=0):
            r = rnd.random()
            if depth > 4 or r < 0.4:
                return rnd.choice(atoms)
            if r < 0.7:
                return "[" + ",".join(gen(depth + 1) for _ in range(rnd.randint(0, 3))) + rnd.choice(["]", "", " ]"])
            return "{" + ",".join(rnd.choice(['"a"', '"b"', 'a']) + rnd.choice([":", " : ", ""]) + gen(depth + 1)
                                  for _ in range(rnd.randint(0, 3))) + rnd.choice(["}", ""])
        for _ in range(20000):
            text = gen()
            a, b = outcome(reference_loads, text), outcome(json_coz, text)
            self.assertEqual(a[0], b[0], text)
            if a[0] == "ok":
                self.assertEqual(json.dumps(a[1]), json.dumps(b[1]), text)
                self.assertEqual(outcome(rfc8785.dumps, a[1]), outcome(jcs, b[1]), text)

    def test_depth_independent_of_recursion_limit(self):
        deep = b'{"a":' + b"[" * 30000 + b"]" * 30000 + b"}"
        old = sys.getrecursionlimit()
        sys.setrecursionlimit(100)
        try:
            value = parse_json_bytes(deep)
            self.assertEqual(jcs(value), deep)
            self.assertFalse(gecerli_mi({"type": "object", "properties": {"a": {"type": "string"}}}, value))
        finally:
            sys.setrecursionlimit(old)
        with self.assertRaises(ValueError):
            parse_json_bytes(b"[" * 30000 + b"]" * 29999)


class RunnerTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.runner = Runner(Catalog(), Environment(WORKER_PYTHON))
        cls.ids = {}
        for name in PACKAGES:
            for version in ("0.1.0", "0.1.1"):
                data = (CATALOG / f"{name}-{version}.zip").read_bytes()
                cls.ids[name, version] = (name, version, hashlib.sha256(data).hexdigest())

    @classmethod
    def tearDownClass(cls):
        cls.runner.close()

    def call(self, name, version, raw):
        code, body = self.runner.call(*self.ids[name, version], raw)
        return code, json.loads(body)

    def test_trailing_lf_rejected_before_worker(self):
        raw = b'{"currency":"TRY\\n","sales_rows":[{"date":"2026-01-01","amount":"1"}]}'
        for version in ("0.1.0", "0.1.1"):
            started = self.runner.workers_started
            code, body = self.call("sales-monthly-total", version, raw)
            self.assertEqual((code, body["error"]["code"]), (2, "INVALID_INPUT"))
            self.assertEqual(self.runner.workers_started, started)

    def test_deep_valid_json_is_invalid_input(self):
        raw = b'{"currency":' + b"[" * 30000 + b"]" * 30000 + b',"sales_rows":[]}'
        code, body = self.call("sales-monthly-total", "0.1.1", raw)
        self.assertEqual((code, body["error"]["code"]), (2, "INVALID_INPUT"))


class PackageTest(unittest.TestCase):
    def members(self, name, version):
        with zipfile.ZipFile(CATALOG / f"{name}-{version}.zip") as zf:
            return {info.filename.split("/", 1)[1]: zf.read(info) for info in zf.infolist()}

    def test_only_wrapper_and_version_references_changed(self):
        shared = ((CHAIN / "skillchain" / "sozlesme.py").read_text(encoding="utf-8") + "\n\n"
                  + (CHAIN / "sarmalayici" / "ana.py").read_text(encoding="utf-8"))
        for name in PACKAGES:
            with self.subTest(name):
                old, new = self.members(name, "0.1.0"), self.members(name, "0.1.1")
                self.assertEqual(set(old), set(new))
                old_main, new_main = old["tool/main.py"].decode(), new["tool/main.py"].decode()
                cut = old_main.index("\nimport json\n") + 1
                self.assertEqual(new_main[:cut], old_main[:cut])  # perform bayt bayt aynı
                self.assertEqual(new_main[cut:], shared)
                changed = {rel for rel in old if old[rel] != new[rel]}
                self.assertEqual(changed, {"tool/main.py", "manifest.json", "TEACHING.md", "tests/vectors.json"})
                m_old, m_new = json.loads(old["manifest.json"]), json.loads(new["manifest.json"])
                m_old.pop("files_sha256"), m_new.pop("files_sha256")
                self.assertEqual(m_new.pop("version"), "0.1.1")
                m_old.pop("version")
                self.assertEqual(m_old, m_new)
                self.assertIn("Kural sürümü `0.1.1`.", new["TEACHING.md"].decode())

    def test_vectors_pass(self):
        for name in PACKAGES:
            root = CATALOG / f"{name}-0.1.1.zip"
            with self.subTest(name), zipfile.ZipFile(root) as zf:
                with tempfile.TemporaryDirectory() as tmp:
                    zf.extractall(tmp)
                    pkg = Path(tmp) / name
                    for case in json.loads((pkg / "tests/vectors.json").read_text(encoding="utf-8")):
                        done = subprocess.run([WORKER_PYTHON, "-B", "tool/main.py"], cwd=pkg, timeout=30,
                                              input=rfc8785.dumps(case["input"]), capture_output=True)
                        self.assertEqual(done.returncode, case["expected_exit"], case["id"])
                        self.assertEqual(done.stdout, rfc8785.dumps(case["expected"]) + b"\n", case["id"])

    def test_rebuild_is_reproducible(self):
        done = subprocess.run([sys.executable, str(CHAIN / "sarmalayici" / "yenile.py"), "--denetle"],
                              capture_output=True, text=True, timeout=120)
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)


if __name__ == "__main__":
    unittest.main()
