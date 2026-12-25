"""Paket içi wheel'leri kod çalıştırmadan doğrula ve özel çalışma dizinine aç."""

import hashlib
import io
import re
import stat
import zipfile
from email.parser import BytesParser
from pathlib import Path, PurePosixPath
from tempfile import TemporaryDirectory

SITE = ".vendor-site"
MAX_FILES = 20000
MAX_BYTES = 256 * 1024 * 1024
ALLOWED_LICENSES = {"MIT", "BSD-2-Clause", "BSD-3-Clause", "Apache-2.0", "ISC", "PSF-2.0", "Python-2.0"}


def normalize(name):
    return re.sub(r"[-_.]+", "-", name).lower()


def wheel_files(data, dependency):
    """Wheel arşivinin kurulum haritası; hiçbir giriş noktası veya .pth işletilmez."""
    if hashlib.sha256(data).hexdigest() != dependency["sha256"]:
        raise ValueError("wheel özeti uyuşmuyor")
    with zipfile.ZipFile(io.BytesIO(data)) as wheel:
        infos = wheel.infolist()
        if len(infos) > MAX_FILES or sum(i.file_size for i in infos) > MAX_BYTES:
            raise ValueError("wheel boyut/dosya sınırı aşıldı")
        result = {}
        installed = set()
        seen = set()
        for info in infos:
            name = info.filename.rstrip("/")
            parts = name.split("/")
            if (not name or any(p in ("", ".", "..") or "\\" in p or ":" in p for p in parts)
                    or info.flag_bits & 1 or name.casefold() in seen):
                raise ValueError("güvensiz veya yinelenen wheel yolu")
            seen.add(name.casefold())
            mode = (info.external_attr >> 16) & 0o170000
            if info.is_dir():
                if mode not in (0, stat.S_IFDIR):
                    raise ValueError("wheel özel dizin girdisi")
                continue
            if mode not in (0, stat.S_IFREG):
                raise ValueError("wheel normal dosya olmayan girdi")
            if parts[0].endswith(".data"):
                if len(parts) < 3 or parts[1] not in ("purelib", "platlib"):
                    raise ValueError("desteklenmeyen wheel .data kurulumu")
                parts = parts[2:]
            if (parts[-1].endswith((".pth", ".pyc")) or "__pycache__" in parts
                    or parts[0] in ("sitecustomize.py", "usercustomize.py", "sitecustomize", "usercustomize")):
                raise ValueError("wheel otomatik başlangıç veya bayt kodu içeriyor")
            path = "/".join(parts)
            if path.casefold() in installed:
                raise ValueError("wheel kurulum yolu çakışıyor")
            installed.add(path.casefold())
            result[path] = wheel.read(info)
    for name in result:
        if any(str(parent).casefold() in installed for parent in PurePosixPath(name).parents if str(parent) != "."):
            raise ValueError("wheel dosya ve dizin yolu çakışıyor")
    metadata = [v for p, v in result.items() if len(PurePosixPath(p).parts) == 2 and p.endswith(".dist-info/METADATA")]
    if len(metadata) != 1:
        raise ValueError("wheel METADATA eksik veya yinelenmiş")
    meta = BytesParser().parsebytes(metadata[0])
    if normalize(meta.get("Name", "")) != normalize(dependency["name"]) or meta.get("Version") != dependency["version"]:
        raise ValueError("wheel kimliği künyeyle uyuşmuyor")
    return result


def dependencies(manifest, files):
    """Künye, lisans ve envanter arasında gömülü dağıtımları bağla."""
    result = []
    names = set()
    components = {c["id"]: c for c in (manifest.get("license") or {}).get("components", [])}
    for dep in manifest.get("runtime", {}).get("dependencies", []):
        name = normalize(dep["name"])
        if name in names:
            raise ValueError("yinelenen bağımlılık")
        names.add(name)
        path = dep.get("path")
        if path is None:
            continue
        parts = path.split("/")
        if (len(parts) < 2 or parts[0] != "vendor" or parts[-1] != dep["distribution"]
                or not path.endswith(".whl") or any(not re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9._-]*", p)
                                                   or p.endswith(".") for p in parts)):
            raise ValueError("vendor dağıtım yolu geçersiz")
        component = components.get(dep["component_id"], {})
        licenses = set(component.get("effective_spdx", []))
        if (component.get("scope") != "skill" or not licenses or not licenses <= ALLOWED_LICENSES
                or path not in component.get("paths", []) or not component.get("texts")
                or not all(t in files for t in component["texts"])):
            raise ValueError("vendor lisans kaydı eksik veya izin dışı")
        if path not in files or manifest.get("files_sha256", {}).get(path) != dep["sha256"]:
            raise ValueError("vendor dağıtımı envanterde eksik veya özeti farklı")
        result.append(dep)
    declared = {d["path"] for d in result}
    if any(p.startswith("vendor/") and p.endswith(".whl") and p not in declared for p in files):
        raise ValueError("künyede bildirilmeyen vendor wheel")
    return result


def install(root, manifest, *, include_tests=False):
    """Yalnız doğrulanmış wheel'leri çalışma kopyasına aç. Paket kodunu içe aktarmaz."""
    files = manifest.get("files_sha256", {})
    deps = dependencies(manifest, files)
    selected = [d for d in deps if include_tests or d["scope"] == "runtime"]
    if not selected:
        return None
    target = root / SITE
    if target.exists():
        raise ValueError("vendor çalışma dizini zaten var")
    installed = set()
    with TemporaryDirectory(prefix="vendor-", dir=root) as temp:
        staged = Path(temp) / SITE
        staged.mkdir()
        for dep in selected:
            for path, data in wheel_files((root / dep["path"]).read_bytes(), dep).items():
                key = path.casefold()
                if key in installed:
                    raise ValueError("bağımlılıkların kurulum yolları çakışıyor")
                installed.add(key)
                output = staged / path
                output.parent.mkdir(parents=True, exist_ok=True)
                output.write_bytes(data)
        staged.rename(target)
    return target
