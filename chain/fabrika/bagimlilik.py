"""Sabitlenmiş wheel'leri üretim sırasında indirir; çalışma sırasında ağ kullanılmaz."""

import argparse
import hashlib
import json
import os
import zipfile
from email.parser import BytesParser
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from skillchain import vendor


def wheel_al(dependency, cache, *, offline=False):
    """Künye için seçilen tek dağıtımı al. Özet değiştirilmez, kaynak kod derlenmez."""
    filename = dependency["distribution"]
    if Path(filename).name != filename or not filename.endswith(".whl"):
        raise ValueError("yalnız sabitlenmiş wheel dağıtımı destekleniyor")
    cache = Path(cache)
    path = cache / filename
    if path.is_file():
        data = path.read_bytes()
        if hashlib.sha256(data).hexdigest() == dependency["sha256"]:
            vendor.wheel_files(data, dependency)
            return data
        if offline:
            raise ValueError(f"çevrimdışı wheel özeti farklı: {filename}")
    if offline:
        raise ValueError(f"çevrimdışı wheel eksik: {filename}")
    cache.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="wheel-", dir=cache) as tmp:
        tmp = Path(tmp)
        req = tmp / "requirements.txt"
        req.write_text(f"{dependency['name']}=={dependency['version']} --hash=sha256:{dependency['sha256']}\n")
        subprocess.run([sys.executable, "-m", "pip", "download", "--disable-pip-version-check", "--no-deps",
                        "--only-binary=:all:", "--require-hashes", "--dest", str(tmp), "-r", str(req)], check=True)
        wheel = tmp / filename
        if not wheel.is_file():
            raise ValueError(f"istenen wheel bulunamadı: {filename}")
        data = wheel.read_bytes()
        vendor.wheel_files(data, dependency)
        os.replace(wheel, path)
        return data


def kilidi_denetle(manifest, files):
    """Wheel metadata'sındaki geçişli gereksinimleri beyan edilen kilitle karşılaştır."""
    try:
        from packaging.requirements import Requirement
        from packaging.tags import sys_tags
        from packaging.utils import parse_wheel_filename
    except ImportError:
        from pip._vendor.packaging.requirements import Requirement
        from pip._vendor.packaging.tags import sys_tags
        from pip._vendor.packaging.utils import parse_wheel_filename

    all_deps = {vendor.normalize(d["name"]): d for d in manifest["runtime"]["dependencies"]}
    compatible = set(sys_tags())
    for dep in vendor.dependencies(manifest, files):
        _, _, _, tags = parse_wheel_filename(dep["distribution"])
        if not compatible.intersection(tags):
            raise ValueError(f"{dep['name']}: wheel üretim hedefiyle uyumsuz")
        contents = vendor.wheel_files(files[dep["path"]], dep)
        metadata = next(v for p, v in contents.items() if p.endswith(".dist-info/METADATA"))
        for value in BytesParser().parsebytes(metadata).get_all("Requires-Dist", []):
            req = Requirement(value)
            if req.marker is not None and not req.marker.evaluate({"extra": ""}):
                continue
            locked = all_deps.get(vendor.normalize(req.name))
            if (req.url or locked is None or not req.specifier.contains(locked["version"], prereleases=True)
                    or (dep["scope"] == "runtime" and locked["scope"] != "runtime")):
                raise ValueError(f"{dep['name']}: geçişli bağımlılık kilitte eksik/uyumsuz: {req}")


def ortam(cache, offline=False):
    """Ortak fabrika ve test ortamını mevcut temel künyenin sabit wheel'lerinden kur."""
    base = Path(__file__).resolve().parents[1] / "catalog" / "sales-csv-read-0.1.1.zip"
    with zipfile.ZipFile(base) as z:
        manifest = json.loads(z.read("sales-csv-read/manifest.json"))
    deps = manifest["runtime"]["dependencies"]
    cache = Path(cache).resolve()
    for dep in deps:
        wheel_al(dep, cache, offline=offline)
    with tempfile.TemporaryDirectory(prefix="ortam-") as tmp:
        req = Path(tmp) / "requirements.txt"
        req.write_text("".join(f"{d['name']}=={d['version']} --hash=sha256:{d['sha256']}\n" for d in deps))
        subprocess.run([sys.executable, "-m", "pip", "install", "--disable-pip-version-check", "--no-index",
                        "--no-deps", "--require-hashes", "--force-reinstall", "--find-links", str(cache), "-r", str(req)], check=True)


def kesfet(requirement, cache, offline=False):
    """Geçişli wheel adaylarını çözer; lisans onayı veya standart kabulü üretmez."""
    try:
        from packaging.requirements import Requirement
        from packaging.utils import parse_wheel_filename
    except ImportError:
        from pip._vendor.packaging.requirements import Requirement
        from pip._vendor.packaging.utils import parse_wheel_filename
    req = Requirement(requirement)
    specs = list(req.specifier)
    if req.url or req.marker or len(specs) != 1 or specs[0].operator != "==" or "*" in specs[0].version:
        raise ValueError("keşif başlangıcı kesin sürüm olmalı: paket==sürüm")
    cache = Path(cache).resolve()
    cache.mkdir(parents=True, exist_ok=True)
    candidates = []
    with tempfile.TemporaryDirectory(prefix="kesif-", dir=cache) as tmp:
        command = [sys.executable, "-m", "pip", "download", "--disable-pip-version-check", "--only-binary=:all:",
                   "--dest", tmp, "--find-links", str(cache)]
        if offline:
            command.append("--no-index")
        subprocess.run([*command, str(req)], check=True, stdout=sys.stderr)
        for path in sorted(Path(tmp).glob("*.whl")):
            name, version, _, _ = parse_wheel_filename(path.name)
            data = path.read_bytes()
            dep = {"name": name, "version": str(version), "distribution": path.name,
                   "sha256": hashlib.sha256(data).hexdigest()}
            contents = vendor.wheel_files(data, dep)
            metadata = next(v for p, v in contents.items() if p.endswith(".dist-info/METADATA"))
            meta = BytesParser().parsebytes(metadata)
            licenses = sorted(p for p in contents if ".dist-info/" in p and
                              ("/licenses/" in p or Path(p).name.lower().startswith(("license", "copying", "notice"))))
            candidates.append({**dep, "license_expression": meta.get("License-Expression"),
                               "license_metadata": meta.get("License"), "license_files": licenses,
                               "requires_dist": meta.get_all("Requires-Dist", [])})
            destination = cache / path.name
            if destination.exists() and destination.read_bytes() != data:
                raise ValueError(f"önbellekte farklı dağıtım var: {path.name}")
            if not destination.exists():
                os.replace(path, destination)
    return candidates


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("komut", choices=["ortam", "kesfet"])
    parser.add_argument("paket", nargs="?", help="keşif için kesin sürüm: paket==sürüm")
    parser.add_argument("--vendor-dir", type=Path, default=Path(__file__).resolve().parent / ".wheelhouse")
    parser.add_argument("--offline", action="store_true")
    args = parser.parse_args()
    if args.komut == "ortam":
        ortam(args.vendor_dir, args.offline)
    elif args.paket:
        print(json.dumps(kesfet(args.paket, args.vendor_dir, args.offline), ensure_ascii=False, indent=2))
    else:
        parser.error("kesfet için paket==sürüm gerekli")
