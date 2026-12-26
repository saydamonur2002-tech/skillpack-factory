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


FIXTURE_LICENSE = b"Fixture MIT license text for deterministic tests.\n"


def fixture(extra=None, requires=None, license_expression="MIT", license_text=FIXTURE_LICENSE):
    data = io.BytesIO()
    with zipfile.ZipFile(data, "w") as z:
        z.writestr("fixture_dep/__init__.py", "answer = 42\n")
        metadata = f"Name: fixture-dep\nVersion: 1.0\nLicense-Expression: {license_expression}\n"
        if requires:
            metadata += f"Requires-Dist: {requires}\n"
        z.writestr("fixture_dep-1.0.dist-info/METADATA", metadata)
        z.writestr("fixture_dep-1.0.dist-info/licenses/LICENSE", license_text)
        if extra:
            z.writestr(extra, "bad")
    wheel = data.getvalue()
    path = "vendor/fixture_dep-1.0-py3-none-any.whl"
    digest = hashlib.sha256(wheel).hexdigest()
    dep = {"name": "fixture-dep", "version": "1.0", "distribution": path.split("/")[1],
           "sha256": digest, "path": path, "scope": "runtime", "component_id": "fixture-dep"}
    manifest = {"runtime": {"python": "3.12.14", "dependencies": [dep]},
                "license": {"components": [{"id": "fixture-dep", "scope": "skill",
                                             "declared_expression": "MIT",
                                             "effective_spdx": ["MIT"], "paths": [path], "texts": ["licenses/test"]}]},
                "files_sha256": {path: digest, "licenses/test": hashlib.sha256(license_text).hexdigest()}}
    return manifest, dep, wheel


class VendorTests(unittest.TestCase):
    def test_offline_package_local_import(self):
        manifest, dep, data = fixture()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / dep["path"]
            path.parent.mkdir()
            path.write_bytes(data)
            (root / "licenses").mkdir()
            (root / "licenses/test").write_bytes(FIXTURE_LICENSE)
            site = vendor.install(root, manifest)
            result = subprocess.run([sys.executable, "-S", "-B", "-c", "import fixture_dep; print(fixture_dep.answer)"],
                                    env={**os.environ, "PYTHONPATH": str(site)}, capture_output=True, check=True)
            self.assertEqual(result.stdout, b"42\n")
            self.assertEqual(path.read_bytes(), data)

    def test_wheel_entry_scripts_are_not_installed(self):
        _, dep, data = fixture("fixture_dep-1.0.data/scripts/isympy")
        files = vendor.wheel_files(data, dep)
        self.assertIn("fixture_dep/__init__.py", files)
        self.assertNotIn("isympy", files)
        self.assertNotIn("fixture_dep-1.0.data/scripts/isympy", files)
        _, dep, data = fixture("fixture_dep-1.0.data/data/share/man/man1/example.1")
        self.assertNotIn("example.1", vendor.wheel_files(data, dep))
        _, dep, data = fixture("fixture_dep-1.0.data/data/unknown")
        with self.assertRaises(ValueError):
            vendor.wheel_files(data, dep)

    def test_recognize_psf_full_license_markers(self):
        text = (b"PYTHON SOFTWARE FOUNDATION LICENSE VERSION 2\n"
                b"PSF hereby grants Licensee a nonexclusive, royalty-free license.\n"
                b"Retain PSF's License Agreement and PSF's notice of copyright.")
        self.assertEqual(vendor._license_text_id(text), "PSF-2.0")
        self.assertIsNone(vendor._license_text_id(b"Python Software Foundation License Version 2"))

    def test_binary_bundle_license_incompatible(self):
        text = (b"Binary wheels\n-------------\n"
                b"The binary wheels contain bundled libraries.\n"
                b"**iconv**: LGPL 2.1\n")
        _, dep, data = fixture(license_expression="BSD-3-Clause", license_text=text)
        metadata, licenses = vendor.wheel_license_evidence(vendor.wheel_files(data, dep))
        with self.assertRaises(vendor.LicenseError):
            vendor.wheel_license_expression(metadata, licenses.values())

    def test_bundled_component_requires_matching_license_evidence(self):
        manifest, dep, data = fixture()
        component = {"id": "bundled-ffi", "scope": "skill", "declared_expression": "MIT",
                     "effective_spdx": ["MIT"], "paths": [dep["path"]], "texts": ["licenses/ffi"]}
        manifest["license"]["components"].append(component)
        texts = {"licenses/test": FIXTURE_LICENSE,
                 "licenses/ffi": b"Permission is hereby granted, free of charge. THE SOFTWARE IS PROVIDED ``AS IS''."}
        contents = vendor.wheel_files(data, dep)
        vendor.verify_license(contents, dep, manifest, texts.__getitem__)
        texts["licenses/ffi"] = b"MIT declaration only"
        with self.assertRaises(vendor.LicenseError):
            vendor.verify_license(contents, dep, manifest, texts.__getitem__)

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
        files = {dep["path"]: data, "licenses/test": FIXTURE_LICENSE}
        with self.assertRaisesRegex(ValueError, "other-dep"):
            kilidi_denetle(manifest, files)
        manifest["runtime"]["dependencies"].append({"name": "other-dep", "version": "2.1", "scope": "runtime", "path": None})
        kilidi_denetle(manifest, files)

    def test_wheel_license_matches_declaration_and_text(self):
        manifest, dep, data = fixture(license_expression="BSD-3-Clause")
        contents = vendor.wheel_files(data, dep)
        with self.assertRaisesRegex(vendor.LicenseError, "uyuşmuyor"):
            vendor.verify_license(contents, dep, manifest, lambda _: FIXTURE_LICENSE)
        component = manifest["license"]["components"][0]
        component.update(declared_expression="BSD-3-Clause", effective_spdx=["BSD-3-Clause"])
        vendor.verify_license(contents, dep, manifest, lambda _: FIXTURE_LICENSE)
        with self.assertRaisesRegex(vendor.LicenseError, "metni"):
            vendor.verify_license(contents, dep, manifest, lambda _: b"altered")
        bsd = (CHAIN / "fabrika/lisanslar/pypdf-6.17.0-LICENSE").read_bytes()
        manifest, dep, data = fixture(license_expression="MIT", license_text=bsd)
        with self.assertRaisesRegex(vendor.LicenseError, "çelişiyor"):
            vendor.verify_license(vendor.wheel_files(data, dep), dep, manifest, lambda _: bsd)

    def test_compound_license_requires_real_branch(self):
        manifest, dep, data = fixture(license_expression="(MIT OR GPL-3.0-only) AND ISC")
        component = manifest["license"]["components"][0]
        component.update(declared_expression="(MIT OR GPL-3.0-only) AND ISC", effective_spdx=["MIT", "ISC"])
        contents = vendor.wheel_files(data, dep)
        vendor.verify_license(contents, dep, manifest, lambda _: FIXTURE_LICENSE)
        component["effective_spdx"] = ["MIT"]
        with self.assertRaises(vendor.LicenseError):
            vendor.verify_license(contents, dep, manifest, lambda _: FIXTURE_LICENSE)

    def test_factory_merges_same_base_dependency(self):
        sys.path.insert(0, str(CHAIN / "fabrika"))
        from uret import _merge_dependency
        manifest, dep, _ = fixture()
        new_component = manifest["license"]["components"][0].copy()
        old_dep = dict(dep, path=None, scope="test")
        old_component = dict(new_component, scope="environment", paths=[], texts=[])
        manifest["runtime"]["dependencies"] = [old_dep]
        manifest["license"]["components"] = [old_component]
        _merge_dependency(manifest, dep, new_component)
        self.assertEqual(manifest["runtime"]["dependencies"], [dep])
        self.assertEqual(manifest["license"]["components"], [new_component])
        manifest["runtime"]["dependencies"] = [dict(old_dep, version="2.0")]
        manifest["license"]["components"] = [old_component]
        with self.assertRaisesRegex(ValueError, "temel kilitle"):
            _merge_dependency(manifest, dep, new_component)

    def test_python_secret_scanner_distinguishes_calls_and_literals(self):
        sys.path.insert(0, str(CHAIN / "kalite"))
        from kapi import Kapi
        gate = Kapi()
        gate._sir_tara(b"password = " + b'unicodedata.normalize("NFKC", password)\n', "fixture.py")
        self.assertEqual(gate.bulgular, [])
        gate._sir_tara(b'password = "' + b"thisisafakedummyvalue" + b'"\n', "fixture.py")
        self.assertEqual(len(gate.bulgular), 1)
        self.assertEqual(gate.bulgular[0]["onem"], "yuksek")

    def test_offline_cache_recovers_only_sha_matched_catalog_wheel(self):
        from fabrika.bagimlilik import wheel_al
        _, dep, data = fixture()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            catalog = root / "catalog"
            catalog.mkdir()
            with zipfile.ZipFile(catalog / "bad-0.1.0.zip", "w") as archive:
                archive.writestr("bad/" + dep["path"], data + b"tampered")
            with self.assertRaisesRegex(ValueError, "çevrimdışı wheel eksik"):
                wheel_al(dep, root / "cache", offline=True, catalog_dir=catalog)
            with zipfile.ZipFile(catalog / "good-0.1.0.zip", "w") as archive:
                archive.writestr("good/" + dep["path"], data)
            self.assertEqual(wheel_al(dep, root / "cache", offline=True, catalog_dir=catalog), data)
            self.assertEqual((root / "cache" / dep["distribution"]).read_bytes(), data)

    def test_factory_automatic_license_lock_and_forbidden_license(self):
        from fabrika.bagimlilik import kilit_uret
        from fabrika.uret import LICENSE
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _, dep, data = fixture(license_text=LICENSE.encode())
            (root / dep["distribution"]).write_bytes(data)
            locks = kilit_uret([dep], root, root / "licenses")
            self.assertEqual(locks[0]["effective_spdx"], ["MIT"])
            self.assertEqual((root / "licenses" / locks[0]["lisans_dosyalari"][0]).read_bytes(), LICENSE.encode())
            _, blocked, blocked_data = fixture(license_expression="MPL-2.0")
            (root / blocked["distribution"]).write_bytes(blocked_data)
            with self.assertRaisesRegex(vendor.LicenseError, "MPL-2.0"):
                kilit_uret([blocked], root, root / "rejected")
            self.assertFalse((root / "rejected").exists())

    def test_legacy_license_fallback_retains_text_evidence(self):
        from email.parser import BytesParser
        from fabrika.uret import LICENSE
        meta = BytesParser().parsebytes(b"Name: fixture-dep\n")
        expression, texts = vendor.wheel_license_expression(meta, [LICENSE.encode()])
        self.assertEqual((expression, texts), ("MIT", {"MIT"}))

    def test_source_component_evidence_and_generic_source_document(self):
        from fabrika import uret
        definition = uret.tanim_yukle("pdf-dondur")
        upstream = definition.UPSTREAM
        definition.UPSTREAM = {**upstream, "component": {"id": "source-example", "spdx": "BSD-3-Clause",
                                "hak_sahibi": "Upstream contributors"},
                               "oracle_environment": "separate upstream oracle environment"}
        _, files = uret.files(definition.AD, tanim=definition)
        prefix = definition.AD + "/"
        manifest = json.loads(files[prefix + "manifest.json"])
        component = next(c for c in manifest["license"]["components"] if c["id"] == "source-example")
        self.assertIn("tool/main.py", component["paths"])
        self.assertTrue(all(path.startswith("licenses/") for path in component["texts"]))
        self.assertIn(b"separate upstream oracle environment", files[prefix + "SOURCE.md"])
        self.assertIn(b"source-example", files[prefix + "NOTICE"])
        definition.UPSTREAM["component"]["spdx"] = "MPL-2.0"
        with self.assertRaisesRegex(ValueError, "kaynak lisansı"):
            uret.files(definition.AD, tanim=definition)

    def test_verified_attribution_does_not_exempt_secrets_or_unrelated_email(self):
        sys.path.insert(0, str(CHAIN / "kalite"))
        from kapi import Kapi
        gate = Kapi()
        email = b"person" + b"@fixture.invalid"
        gate._sir_tara(b"Author-email: Contributor <" + email + b">\n", "verified/METADATA", attribution="metadata")
        self.assertFalse(gate.bulgular)
        self.assertEqual(gate.taranan["upstream_atif_eposta"], 1)
        gate._sir_tara(b"Author-email: Contributor <" + email + b">\n", "unverified/METADATA")
        gate._sir_tara(b"Customer: " + email + b"\n", "verified/METADATA", attribution="metadata")
        gate._sir_tara(b"Copyright Contributor <" + email + b">\n" + b"ghp_" + b"Z" * 36,
                       "verified/LICENSE", attribution="license")
        self.assertEqual([b["onem"] for b in gate.bulgular], ["orta", "orta", "kritik"])

    def test_ecma_schema_loaded_by_runner(self):
        path = CHAIN / "catalog/text-slugify-0.1.0.zip"
        package = Catalog(path.parent).resolve("text-slugify", "0.1.0",
                                               hashlib.sha256(path.read_bytes()).hexdigest())
        self.assertEqual(package.name, "text-slugify")
        from skillchain.runner import sema_denetle
        with self.assertRaises((ValueError, __import__("jsonschema").SchemaError)):
            sema_denetle({"type": "string", "pattern": "["})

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
            files[f"{NAME}/licenses/test"] = FIXTURE_LICENSE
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
