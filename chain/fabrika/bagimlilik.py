"""Sabitlenmiş wheel'leri üretim sırasında indirir; çalışma sırasında ağ kullanılmaz."""

import argparse
import hashlib
import json
import os
import re
import zipfile
from email.parser import BytesParser
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from skillchain import vendor


def wheel_al(dependency, cache, *, offline=False, catalog_dir=None):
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
    # Katalogda önceden doğrulanmış, özellikle yerel türetilmiş dağıtımlar
    # bulunabilir. Yalnız kilitteki tam özete sahip wheel yeniden kullanılır.
    catalog_dir = Path(catalog_dir) if catalog_dir is not None else Path(__file__).resolve().parents[1] / "catalog"
    archives = sorted(catalog_dir.glob("*.zip")) if dependency.get("path") else []
    for archive in archives:
        with zipfile.ZipFile(archive) as bundle:
            members = [item for item in bundle.infolist() if item.filename.endswith(f"/vendor/{filename}")
                       and len(item.filename.split("/")) == 3 and item.file_size <= vendor.MAX_BYTES]
            for member in members:
                data = bundle.read(member)
                if hashlib.sha256(data).hexdigest() != dependency["sha256"]:
                    continue
                vendor.wheel_files(data, dependency)
                cache.mkdir(parents=True, exist_ok=True)
                with tempfile.TemporaryDirectory(prefix="wheel-", dir=cache) as tmp:
                    recovered = Path(tmp) / filename
                    recovered.write_bytes(data)
                    os.replace(recovered, path)
                return data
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
        meta = vendor.verify_license(contents, dep, manifest, files.__getitem__)
        for value in meta.get_all("Requires-Dist", []):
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


def kesfet(requirement, cache, offline=False, constraints=None):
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
        if constraints is not None:
            command.extend(["--constraint", str(constraints)])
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


def kilit_uret(candidates, cache, license_dir):
    """Seçilen işlevin çözümlenmiş wheel kümesinden doğrulanmış EK_BAGIMLILIK kayıtları üret."""
    cache, license_dir = Path(cache), Path(license_dir)
    records, texts = [], {}
    canonical = {s.casefold(): s for s in vendor.ALLOWED_LICENSES}
    for dep in candidates:
        contents = vendor.wheel_files((cache / dep["distribution"]).read_bytes(), dep)
        meta, evidence = vendor.wheel_license_evidence(contents)
        # Açık SPDX beyanı izinli dal üretmiyorsa tahminle başka lisansa çevrilmez.
        declared = meta.get("License-Expression") or meta.get("License")
        if (declared and (meta.get("License-Expression") or re.fullmatch(r"[A-Za-z0-9.+-]+-\d[\w.+-]*", declared.strip()))
                and not vendor._license_choices(vendor._license_tokens(declared))):
            raise vendor.LicenseError(f"{dep['name']}: izin dışı lisans: {declared}")
        expression, recognized = vendor.wheel_license_expression(meta, evidence.values())
        choices = vendor._license_choices(vendor._license_tokens(expression))
        # Yalnız tam metinle desteklenen izinli dallar arasından deterministik seçim.
        verified = [sorted(canonical[s] for s in choice) for choice in choices
                    if set(canonical[s] for s in choice) <= recognized]
        if not evidence or not verified:
            raise vendor.LicenseError(f"{dep['name']}: izinli lisans dalının tam metni doğrulanamadı ({expression})")
        effective = min(verified, key=lambda branch: (len(branch), branch))
        names = []
        for index, (path, data) in enumerate(sorted(evidence.items())):
            name = f"{dep['name']}-{dep['version']}-{index}-{Path(path).name}"
            names.append(name)
            texts[name] = data
        records.append({"ad": dep["name"], "surum": dep["version"], "dagitim": dep["distribution"],
                        "sha256": dep["sha256"], "spdx": effective[0], "effective_spdx": effective,
                        "declared_expression": expression, "hak_sahibi": meta.get("Author") or dep["name"] + " contributors",
                        "lisans_dosyalari": names})
    # Önce tüm bileşenler doğrulanır; başarısız çözüm kısmi lisans dosyası yazmaz.
    for name, data in texts.items():
        path = license_dir / name
        if path.exists() and path.read_bytes() != data:
            raise ValueError(f"sabit lisans dosyası farklı: {name}")
    license_dir.mkdir(parents=True, exist_ok=True)
    for name, data in texts.items():
        (license_dir / name).write_bytes(data)
    return records


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("komut", choices=["ortam", "kesfet"])
    parser.add_argument("paket", nargs="?", help="keşif için kesin sürüm: paket==sürüm")
    parser.add_argument("--vendor-dir", type=Path, default=Path(__file__).resolve().parent / ".wheelhouse")
    parser.add_argument("--offline", action="store_true")
    parser.add_argument("--constraints", type=Path, help="sabit geçişli bağımlılık sürümlerini içeren pip constraint dosyası")
    parser.add_argument("--kilit", action="store_true", help="izinli wheel kayıtlarını ve tam lisans dosyalarını üret")
    parser.add_argument("--lisans-dir", type=Path, default=Path(__file__).resolve().parent / "lisanslar")
    args = parser.parse_args()
    if args.komut == "ortam":
        ortam(args.vendor_dir, args.offline)
    elif args.paket:
        candidates = kesfet(args.paket, args.vendor_dir, args.offline, args.constraints)
        if args.kilit:
            candidates = kilit_uret(candidates, args.vendor_dir, args.lisans_dir)
        print(json.dumps(candidates, ensure_ascii=False, indent=2))
    else:
        parser.error("kesfet için paket==sürüm gerekli")
