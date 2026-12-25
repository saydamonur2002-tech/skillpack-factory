"""Gömülü wheel, üretici önbelleği ve Runner kurulumunun regresyonları."""
import hashlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

CHAIN = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CHAIN))
from skillchain import vendor
from skillchain.runner import Catalog, Environment, Runner
from skillchain.sozlesme import jcs
from testpack import build, NAME, VERSION


def fixture(extra=None, requires=None):
    data = io.BytesIO()
    with zipfile.ZipFile(data, "w") as z:
        z.writestr("fixture_dep/__init__.py", "answer = 42\n")
        metadata = "Name: fixture-dep\nVersion: 1.0\n"
        if requires:
            metadata += f"Requires-Dist: {requires}\n"
        z.writestr("fixture_dep-1.0.dist-info/METADATA", metadata)
        if extra:
            z.writestr(extra, "bad")
    wheel = data.getvalue()
    path = "vendor/fixture_dep-1.0-py3-none-any.whl"
    digest = hashlib.sha256(wheel).hexdigest()
    dep = {"name": "fixture-dep", "version": "1.0", "distribution": path.split("/")[1],
           "sha256": digest, "path": path, "scope": "runtime", "component_id": "fixture-dep"}
    manifest = {"runtime": {"python": "3.12.14", "dependencies": [dep]},
                "license": {"components": [{"id": "fixture-dep", "scope": "skill",
                                             "effective_spdx": ["MIT"], "paths": [path], "texts": ["licenses/test"]}]},
                "files_sha256": {path: digest, "licenses/test": hashlib.sha256(b"license").hexdigest()}}
    return manifest, dep, wheel


class VendorTests(unittest.TestCase):
    def test_offline_package_local_import(self):
        manifest, dep, data = fixture()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / dep["path"]
            path.parent.mkdir()
            path.write_bytes(data)
            site = vendor.install(root, manifest)
            result = subprocess.run([sys.executable, "-S", "-B", "-c", "import fixture_dep; print(fixture_dep.answer)"],
                                    env={**os.environ, "PYTHONPATH": str(site)}, capture_output=True, check=True)
            self.assertEqual(result.stdout, b"42\n")
            self.assertEqual(path.read_bytes(), data)

    def test_hash_traversal_and_startup_rejected(self):
        for extra in ("../escape.py", "startup.pth"):
            _, dep, data = fixture(extra)
            with self.subTest(extra=extra), self.assertRaises(ValueError):
                vendor.wheel_files(data, dep)
        _, dep, data = fixture()
        with self.assertRaises(ValueError):
            vendor.wheel_files(data + b"tampered", dep)

    def test_manifest_license_and_inventory_required(self):
        manifest, dep, _ = fixture()
        self.assertEqual(vendor.dependencies(manifest, manifest["files_sha256"]), [dep])
        manifest["license"]["components"][0]["effective_spdx"] = ["GPL-3.0-only"]
        with self.assertRaises(ValueError):
            vendor.dependencies(manifest, manifest["files_sha256"])

    def test_transitive_lock_catches_missing_dependency(self):
        sys.path.insert(0, str(CHAIN / "fabrika"))
        from bagimlilik import kilidi_denetle
        manifest, dep, data = fixture(requires="other-dep>=2")
        files = {dep["path"]: data, "licenses/test": b"license"}
        with self.assertRaisesRegex(ValueError, "other-dep"):
            kilidi_denetle(manifest, files)
        manifest["runtime"]["dependencies"].append({"name": "other-dep", "version": "2.1", "scope": "runtime", "path": None})
        kilidi_denetle(manifest, files)

    def test_runner_prepares_vendor_archive(self):
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as tmp:
            path, _ = build(tmp)
            manifest, dep, data = fixture()
            with zipfile.ZipFile(path) as z:
                files = {name: z.read(name) for name in z.namelist()}
            original = json.loads(files.pop(f"{NAME}/manifest.json"))
            original["license"] = manifest["license"]
            original["runtime"]["dependencies"] = [dep]
            files[f"{NAME}/{dep['path']}"] = data
            files[f"{NAME}/licenses/test"] = b"license"
            main = f"{NAME}/tool/main.py"
            files[main] = b"from fixture_dep import answer\n" + files[main].replace(b'req.get("value", "tamam")', b'str(answer)')
            original["files_sha256"] = {p.split("/", 1)[1]: hashlib.sha256(v).hexdigest() for p, v in files.items()}
            files[f"{NAME}/manifest.json"] = jcs(original)
            with zipfile.ZipFile(path, "w") as z:
                for name, value in files.items():
                    z.writestr(name, value)
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            env = Environment(sys.executable)
            with Runner(Catalog(tmp), env) as runner, patch.object(env, "check"):
                package = runner.prepare(NAME, VERSION, digest)
                self.assertTrue((package.root / vendor.SITE / "fixture_dep/__init__.py").is_file())
                self.assertFalse((package.root / vendor.SITE / "fixture_dep/__init__.py").stat().st_mode & 0o222)
            if os.environ.get("SKILLCHAIN_VENDOR_CAGE_TEST") == "1":
                with Runner(Catalog(tmp), env) as runner:
                    code, output = runner.call(NAME, VERSION, digest, jcs({"mode": "ok"}))
                    self.assertEqual((code, output), (0, jcs({"ok": True, "result": {"value": "42"}}) + b"\n"))

    def test_environment_only_checks_external_dependencies(self):
        from unittest.mock import patch
        from types import SimpleNamespace
        manifest, _, _ = fixture()
        environment = Environment(sys.executable)
        with patch.object(environment, "_probe", return_value={"python": "3.12.14", "deps": {}}) as probe:
            environment.check(SimpleNamespace(manifest=manifest))
            probe.assert_called_once_with([])


if __name__ == "__main__":
    unittest.main()
