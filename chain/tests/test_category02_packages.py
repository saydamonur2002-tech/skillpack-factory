"""Offline uv package environment tests with synthetic wheel fixtures."""
import base64
import csv
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import zipfile

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from skillchain.localpackages import PackageEnvironment


def wheel(root, name, version, requirements=()):
    module = name.replace("-", "_")
    info = f"{module}-{version}.dist-info"
    metadata = f"Metadata-Version: 2.1\nName: {name}\nVersion: {version}\n"
    metadata += "".join(f"Requires-Dist: {item}\n" for item in requirements)
    files = {f"{module}/__init__.py": f'VERSION = "{version}"\n'.encode(),
             f"{info}/METADATA": (metadata + "\n").encode(),
             f"{info}/WHEEL": b"Wheel-Version: 1.0\nGenerator: synthetic-fixture\nRoot-Is-Purelib: true\nTag: py3-none-any\n"}
    buffer = io.StringIO()
    writer = csv.writer(buffer, lineterminator="\n")
    for path, data in sorted(files.items()):
        digest = base64.urlsafe_b64encode(hashlib.sha256(data).digest()).decode().rstrip("=")
        writer.writerow((path, "sha256=" + digest, len(data)))
    writer.writerow((f"{info}/RECORD", "", ""))
    files[f"{info}/RECORD"] = buffer.getvalue().encode()
    filename = f"{module}-{version}-py3-none-any.whl"
    archive = root / filename
    with zipfile.ZipFile(archive, "w") as bundle:
        for path, data in sorted(files.items()):
            bundle.writestr(zipfile.ZipInfo(path, (2020, 1, 1, 0, 0, 0)), data)
    return {"name": name, "version": version, "wheel": filename,
            "sha256": hashlib.sha256(archive.read_bytes()).hexdigest()}


def fixture(root):
    packages, wheels = root / "packages", root / "wheels"
    packages.mkdir(mode=0o700)
    wheels.mkdir(mode=0o700)
    dep = wheel(wheels, "fixture-dep", "1.0.0")
    app = wheel(wheels, "fixture-app", "1.0.0", ["fixture-dep>=1.0.0"])
    update = wheel(wheels, "fixture-app", "1.1.0", ["fixture-dep>=1.0.0"])
    return packages, wheels, dep, app, update


def check_site(environment, state, module, version):
    site = environment.generations / state["generation"] / "site"
    env = {"PATH": os.environ.get("PATH", ""), "LANG": "C.UTF-8", "PYTHONPATH": str(site)}
    result = subprocess.run([sys.executable, "-B", "-S", "-c", f"import {module}; print({module}.VERSION)"],
                            capture_output=True, text=True, env=env, check=True)
    assert result.stdout.strip() == version


def test_install_update_remove_and_rollback_generation(tmp_path):
    root, wheels, dep, app, update = fixture(tmp_path)
    environment = PackageEnvironment(root, wheels)
    assert environment.list() == {"generation": None, "packages": []}
    with pytest.raises(ValueError, match="dependency"):
        environment.install([app])
    assert environment.list()["packages"] == []
    first = environment.install([dep, app])
    assert first["packages"] == [{"name": "fixture-app", "version": "1.0.0"}, {"name": "fixture-dep", "version": "1.0.0"}]
    check_site(environment, first, "fixture_app", "1.0.0")
    assert environment.install([app]) == first
    second = environment.install([update])
    assert second["generation"] != first["generation"]
    check_site(environment, second, "fixture_app", "1.1.0")
    check_site(environment, first, "fixture_app", "1.0.0")
    with pytest.raises(ValueError, match="dependency"):
        environment.remove(["fixture-dep"])
    assert environment.list() == second
    third = environment.remove(["fixture-app", "fixture-dep"])
    assert third["packages"] == []
    assert not list((environment.generations / third["generation"] / "site").iterdir())
    assert environment.remove(["fixture-app"]) == third


def test_tampered_wheel_and_installed_generation(tmp_path):
    root, wheels, dep, _, _ = fixture(tmp_path)
    environment = PackageEnvironment(root, wheels)
    invalid = {**dep, "sha256": "0" * 64}
    with pytest.raises(ValueError, match="wheel"):
        environment.install([invalid])
    assert environment.list()["packages"] == []
    state = environment.install([dep])
    site = environment.generations / state["generation"] / "site"
    (site / "fixture_dep/__init__.py").write_text("VERSION = 'tampered'\n")
    with pytest.raises(ValueError, match="generation"):
        environment.list()


def test_package_cli_install(tmp_path):
    root, wheels, dep, _, _ = fixture(tmp_path)
    env = {"PATH": os.environ.get("PATH", ""), "LANG": "C.UTF-8", "PYTHONPATH": str(Path(__file__).resolve().parents[1])}
    command = [sys.executable, "-m", "skillchain.localpackages", "--environment", str(root),
               "--wheelhouse", str(wheels), "package-install"]
    result = subprocess.run(command, input=json.dumps({"packages": [dep]}), text=True,
                            capture_output=True, env=env, check=True)
    assert json.loads(result.stdout)["result"]["packages"] == [{"name": "fixture-dep", "version": "1.0.0"}]


def test_format_skill_pins_match_catalog():
    from skillchain.localformats import _PINS
    catalog = Path(__file__).resolve().parents[1] / "catalog"
    for name, expected in _PINS.items():
        data = (catalog / f"{name}-0.1.0.zip").read_bytes()
        assert hashlib.sha256(data).hexdigest() == expected, name
