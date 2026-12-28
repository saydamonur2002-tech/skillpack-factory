"""Offline wheel application environment for Category 02 package operations.

A caller selects a dedicated environment and wheelhouse. Exact wheel identities
and dependencies are validated before uv installs into a new generation. A
single state file atomically activates the complete generation; host Python and
system packages are never modified.
"""
import argparse
from contextlib import contextmanager
from email.parser import BytesParser
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess
import sys
import tempfile

from packaging.requirements import Requirement
from packaging.utils import parse_wheel_filename
from packaging.version import Version

from .localfiles import Workspace
from .vendor import normalize, wheel_files, MAX_BYTES

_NAME = re.compile(r"[a-z0-9-]{1,64}")
_VERSION = re.compile(r"(?:0|[1-9][0-9]{0,5})\.(?:0|[1-9][0-9]{0,5})\.(?:0|[1-9][0-9]{0,5})")
_SHA = re.compile(r"[0-9a-f]{64}")
_WHEEL = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.+-]*\.whl")


def _entry(record):
    if not isinstance(record, dict) or set(record) != {"name", "version", "wheel", "sha256"}:
        raise ValueError("invalid package record")
    name, version, wheel, digest = (record[key] for key in ("name", "version", "wheel", "sha256"))
    if (not all(isinstance(value, str) for value in (name, version, wheel, digest)) or
            not _NAME.fullmatch(name) or normalize(name) != name or not _VERSION.fullmatch(version)
            or not _WHEEL.fullmatch(wheel) or not _SHA.fullmatch(digest)):
        raise ValueError("invalid offline package identity")
    distribution_name, parsed_version, _, _ = parse_wheel_filename(wheel)
    if normalize(distribution_name) != name or parsed_version != Version(version):
        raise ValueError("wheel filename identity mismatch")
    return dict(record)


def _canonical(packages):
    return json.dumps(sorted(packages.values(), key=lambda entry: entry["name"]),
                      sort_keys=True, separators=(",", ":")).encode("utf-8")


def _generation(packages):
    return hashlib.sha256(_canonical(packages)).hexdigest()


class PackageEnvironment:
    """Dedicated owner-controlled environment; each mutation activates a generation."""

    def __init__(self, root, wheelhouse, uv=None):
        self.root = Path(root).resolve(strict=True)
        self.wheelhouse = Path(wheelhouse).resolve(strict=True)
        if (not self.root.is_dir() or not self.wheelhouse.is_dir()
                or self.root.is_relative_to(self.wheelhouse) or self.wheelhouse.is_relative_to(self.root)):
            raise ValueError("environment and wheelhouse must be separate directories")
        info = self.root.stat()
        if info.st_uid != os.geteuid() or info.st_mode & 0o022:
            raise ValueError("environment must be owner-controlled")
        self.uv = str(Path(uv or shutil.which("uv") or "").resolve(strict=True))
        if not Path(self.uv).is_file():
            raise ValueError("uv executable unavailable")
        self.generations = self.root / "generations"
        self.generations.mkdir(mode=0o700, exist_ok=True)
        if self.generations.is_symlink() or not self.generations.is_dir():
            raise ValueError("invalid environment generation directory")
        generation_info = self.generations.stat()
        if generation_info.st_uid != os.geteuid() or generation_info.st_mode & 0o022:
            raise ValueError("generation directory must be owner-controlled")
        self.state = self.root / "state.json"

    @contextmanager
    def _locked(self):
        fd = os.open(self.root / ".lock", os.O_RDWR | os.O_CREAT | os.O_CLOEXEC | os.O_NOFOLLOW, 0o600)
        try:
            info = os.fstat(fd)
            if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1 or info.st_uid != os.geteuid():
                raise ValueError("invalid environment lock")
            fcntl.flock(fd, fcntl.LOCK_EX)
            yield
        finally:
            os.close(fd)

    def _load(self):
        if self.state.is_symlink():
            raise ValueError("invalid state file")
        if not self.state.exists():
            return {}
        if not self.state.is_file() or self.state.stat().st_nlink != 1:
            raise ValueError("invalid state file")
        value = json.loads(self.state.read_bytes())
        if (not isinstance(value, dict) or set(value) != {"format", "generation", "packages"}
                or value["format"] != "skillpack-package-environment/1" or not isinstance(value["packages"], list)):
            raise ValueError("invalid package state")
        records = [_entry(record) for record in value["packages"]]
        packages = {record["name"]: record for record in records}
        if len(packages) != len(records) or value["generation"] != _generation(packages):
            raise ValueError("package state identity mismatch")
        if not self._installed(value["generation"]):
            raise ValueError("active package generation missing")
        return packages

    @staticmethod
    def _inventory(site):
        inventory = {}
        for path in sorted(site.rglob("*")):
            info = path.lstat()
            if stat.S_ISDIR(info.st_mode):
                continue
            if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
                raise ValueError("non-regular installed package entry")
            with path.open("rb") as source:
                inventory[path.relative_to(site).as_posix()] = hashlib.file_digest(source, "sha256").hexdigest()
        return inventory

    def _installed(self, generation):
        folder = self.generations / generation
        site, inventory = folder / "site", folder / "inventory.json"
        if (not folder.is_dir() or folder.is_symlink() or not site.is_dir() or site.is_symlink()
                or not inventory.is_file() or inventory.is_symlink()):
            return False
        return json.loads(inventory.read_bytes()) == self._inventory(site)

    def _result(self, packages):
        return {"generation": _generation(packages) if self._installed(_generation(packages)) else None,
                "packages": [{"name": record["name"], "version": record["version"]}
                             for record in sorted(packages.values(), key=lambda entry: entry["name"])]}

    def list(self):
        with self._locked():
            return self._result(self._load())

    def _stage(self, packages, folder):
        wheel_dir = folder / "wheels"
        wheel_dir.mkdir()
        metadata = []
        paths = []
        with Workspace(self.wheelhouse) as wheelhouse:
            for name, record in sorted(packages.items()):
                with wheelhouse.open_file(record["wheel"]) as source:
                    if os.fstat(source.fileno()).st_size > MAX_BYTES:
                        raise ValueError("wheel exceeds size limit")
                    data = source.read(MAX_BYTES + 1)
                if len(data) > MAX_BYTES:
                    raise ValueError("wheel exceeds size limit")
                contents = wheel_files(data, record)
                meta = BytesParser().parsebytes(next(value for path, value in contents.items() if path.endswith(".dist-info/METADATA")))
                metadata.append(meta)
                path = wheel_dir / record["wheel"]
                path.write_bytes(data)
                paths.append(str(path))
        for meta in metadata:
            for value in meta.get_all("Requires-Dist", []):
                requirement = Requirement(value)
                if requirement.marker is not None and not requirement.marker.evaluate({"extra": ""}):
                    continue
                dependency = packages.get(normalize(requirement.name))
                if (requirement.url or dependency is None or requirement.extras
                        or not requirement.specifier.contains(dependency["version"], prereleases=True)):
                    raise ValueError("wheel dependency lock incomplete or incompatible")
        return paths

    def _activate(self, packages):
        generation = _generation(packages)
        destination = self.generations / generation
        if destination.exists() and not self._installed(generation):
            raise ValueError("invalid existing generation")
        if not destination.exists():
            with tempfile.TemporaryDirectory(prefix=".stage-", dir=self.generations) as temporary:
                stage = Path(temporary)
                wheel_paths = self._stage(packages, stage)
                site = stage / "site"
                site.mkdir()
                if wheel_paths:
                    env = {"PATH": os.environ.get("PATH", ""), "LANG": "C.UTF-8",
                           "UV_CACHE_DIR": str(stage / "cache"), "TMPDIR": str(stage)}
                    command = [self.uv, "pip", "install", "--offline", "--no-config", "--no-cache", "--no-index",
                               "--no-deps", "--no-build", "--no-python-downloads", "--link-mode", "copy", "--target", str(site),
                               "--python", sys.executable, *wheel_paths]
                    subprocess.run(command, env=env, check=True, capture_output=True, timeout=180)
                # Publish only installed files, not the staging wheels. Wheel
                # identities remain in the active state and the original wheelhouse.
                final = stage / "generation"
                final.mkdir()
                (final / "inventory.json").write_text(json.dumps(self._inventory(site), sort_keys=True) + "\n", encoding="utf-8")
                site.rename(final / "site")
                final.rename(destination)
        value = {"format": "skillpack-package-environment/1", "generation": generation,
                 "packages": json.loads(_canonical(packages))}
        with tempfile.NamedTemporaryFile(dir=self.root, prefix=".state-", delete=False) as output:
            temporary = Path(output.name)
            try:
                output.write(json.dumps(value, sort_keys=True).encode("utf-8") + b"\n")
                output.flush()
                os.fsync(output.fileno())
                os.replace(temporary, self.state)
                fd = os.open(self.root, os.O_RDONLY | os.O_DIRECTORY | os.O_CLOEXEC)
                try:
                    os.fsync(fd)
                finally:
                    os.close(fd)
            finally:
                temporary.unlink(missing_ok=True)
        return self._result(packages)

    def install(self, records):
        """Install or update exact wheel identities in the managed environment."""
        if not isinstance(records, list) or not 1 <= len(records) <= 100:
            raise ValueError("invalid package install request")
        entries = [_entry(record) for record in records]
        additions = {record["name"]: record for record in entries}
        if len(entries) != len(additions):
            raise ValueError("duplicate package request")
        with self._locked():
            current = self._load()
            desired = {**current, **additions}
            if len(desired) > 100:
                raise ValueError("too many managed packages")
            return self._activate(desired)

    def remove(self, names):
        """Remove named packages from the active generation, preserving rollback copies."""
        if (not isinstance(names, list) or not 1 <= len(names) <= 100
                or any(not isinstance(name, str) or not _NAME.fullmatch(name) for name in names)
                or len(set(names)) != len(names)):
            raise ValueError("invalid package removal request")
        with self._locked():
            current = self._load()
            desired = {name: record for name, record in current.items() if name not in names}
            return self._activate(desired)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--environment", type=Path, required=True)
    parser.add_argument("--wheelhouse", type=Path, required=True)
    parser.add_argument("--uv", type=Path)
    parser.add_argument("operation", choices=["package-install", "package-remove", "package-list"])
    args = parser.parse_args(argv)
    try:
        request = json.load(sys.stdin)
        if not isinstance(request, dict):
            raise ValueError("invalid package request")
        environment = PackageEnvironment(args.environment, args.wheelhouse, args.uv)
        if args.operation == "package-install" and set(request) == {"packages"}:
            result = environment.install(request["packages"])
        elif args.operation == "package-remove" and set(request) == {"names"}:
            result = environment.remove(request["names"])
        elif args.operation == "package-list" and not request:
            result = environment.list()
        else:
            raise ValueError("invalid package request fields")
    except (ValueError, OSError, KeyError, TypeError, subprocess.SubprocessError):
        print('{"ok":false,"error":"operation_failed"}')
        return 2
    print(json.dumps({"ok": True, "result": result}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
