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
                if len(parts) < 3:
                    raise ValueError("desteklenmeyen wheel .data kurulumu")
                if parts[1] == "scripts" or (parts[1] == "data" and parts[2:4] == ["share", "man"]):
                    # Tam wheel özeti yukarıda denetlenir. Komut satırı giriş
                    # betikleri ve man sayfaları işçi import alanına kurulmaz.
                    continue
                if parts[1] not in ("purelib", "platlib"):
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


_LICENSE_NAMES = {
    **{name.casefold(): name for name in ALLOWED_LICENSES},
    "mit license": "MIT", "apache license 2.0": "Apache-2.0",
    "apache 2.0": "Apache-2.0", "isc license (iscl)": "ISC",
    "isc license": "ISC", "python software foundation license": "PSF-2.0",
    "bsd 2-clause license": "BSD-2-Clause", "bsd 3-clause license": "BSD-3-Clause",
}


class LicenseError(ValueError):
    """Dağıtımın lisans beyanı veya tam metin kanıtı tutarsız."""


def _license_tokens(expression):
    tokens = re.findall(r"[A-Za-z0-9.+-]+|[()]", expression)
    if not tokens or "".join(tokens) != re.sub(r"\s+", "", expression) or len(tokens) > 128:
        raise LicenseError("SPDX ifadesi geçersiz")
    return [token.upper() if token.upper() in ("AND", "OR") else token.casefold() for token in tokens]


def _license_choices(tokens):
    """İzinli SPDX dallarını hesapla; AND, OR ve parantez önceliğini koru."""
    position = 0
    allowed = {name.casefold() for name in ALLOWED_LICENSES}

    def atom():
        nonlocal position
        if position >= len(tokens):
            raise LicenseError("SPDX ifadesi eksik")
        token = tokens[position]
        position += 1
        if token == "(":
            choices = alternatives()
            if position >= len(tokens) or tokens[position] != ")":
                raise LicenseError("SPDX parantezi eksik")
            position += 1
            return choices
        if token in ("AND", "OR", ")"):
            raise LicenseError("SPDX lisans kimliği eksik")
        if position < len(tokens) and tokens[position] == "with":
            # İstisnalı bir dal izin listesinde yer almıyor. Diğer OR
            # dalları yine incelenebilir.
            position += 1
            if position >= len(tokens) or tokens[position] in ("AND", "OR", "(", ")"):
                raise LicenseError("SPDX istisna kimliği eksik")
            position += 1
            return set()
        return {frozenset([token])} if token in allowed else set()

    def combination():
        nonlocal position
        choices = atom()
        while position < len(tokens) and tokens[position] == "AND":
            position += 1
            right = atom()
            choices = {a | b for a in choices for b in right}
        return choices

    def alternatives():
        nonlocal position
        choices = combination()
        while position < len(tokens) and tokens[position] == "OR":
            position += 1
            choices |= combination()
        return choices

    result = alternatives()
    if position != len(tokens):
        raise LicenseError("desteklenmeyen SPDX ifadesi")
    return result


def _license_text_id(data):
    """Yaygın tam lisans metinlerindeki ayırt edici maddeleri tanır."""
    text = " ".join(data.decode("utf-8", "replace").casefold().replace("``", '"').replace("''", '"').split())
    if ("python software foundation license version 2" in text and
            "psf hereby grants licensee a nonexclusive, royalty-free" in text and
            "psf's license agreement and psf's notice of copyright" in text):
        return "PSF-2.0"
    if ("permission is hereby granted, free of charge" in text and
            'the software is provided "as is"' in text):
        return "MIT"
    if ("redistribution and use in source and binary forms" in text and
            "redistributions of source code must retain" in text and
            "redistributions in binary form must reproduce" in text):
        if "used to endorse or promote products" in text:
            return "BSD-3-Clause"
        return "BSD-2-Clause"
    if "apache license" in text and "version 2.0, january 2004" in text and "grant of patent license" in text:
        return "Apache-2.0"
    if ("permission to use, copy, modify, and/or distribute this software" in text and
            'the software is provided "as is"' in text):
        return "ISC"
    return None


def wheel_license_evidence(contents):
    """Wheel metadata'sı ile dağıtımın taşıdığı tam lisans dosyalarını döndür."""
    metadata_path, raw = next((p, v) for p, v in contents.items() if p.endswith(".dist-info/METADATA"))
    meta = BytesParser().parsebytes(raw)
    prefix = metadata_path.rsplit("/", 1)[0] + "/"
    wheel_licenses = {p: contents[p] for p in contents if p.startswith(prefix) and
                      ("/licenses/" in p or PurePosixPath(p).name.lower().startswith(("license", "licence", "copying")))}
    if not wheel_licenses:
        wheel_licenses = {p: v for p, v in contents.items() if "/" not in p and
                          p.lower().startswith(("license", "licence", "copying"))}
    return meta, wheel_licenses


def _check_bundled_license_inventory(wheel_licenses):
    """Açıkça beyan edilen ikili wheel bileşenlerinde izin dışı lisansı yakala."""
    for raw in wheel_licenses:
        document = raw.decode("utf-8", "replace")
        section = re.search(r"(?im)^binary wheels\s*$", document)
        if not section:
            continue
        inventory = document[section.end():]
        if "bundled" not in inventory.casefold():
            continue
        for component, declaration in re.findall(r"(?m)^\*\*([^*]+)\*\*:\s*([^\n]+)", inventory):
            incompatible = re.match(r"(?i)^(?:[AL]?GPL|MPL|Zlib|CC-BY|unlicensed)(?:[\s.-]|$)", declaration)
            if incompatible:
                raise LicenseError(f"wheel içindeki {component}: izin dışı bileşen lisansı ({declaration})")


def wheel_license_expression(meta, wheel_licenses):
    wheel_licenses = list(wheel_licenses)
    _check_bundled_license_inventory(wheel_licenses)
    text_ids = {name for data in wheel_licenses if (name := _license_text_id(data))}
    expression = meta.get("License-Expression")
    if not expression:
        legacy = (meta.get("License") or "").strip().casefold()
        names = {_LICENSE_NAMES[legacy]} if legacy in _LICENSE_NAMES else set()
        for classifier in meta.get_all("Classifier", []):
            if classifier.startswith("License ::"):
                name = _LICENSE_NAMES.get(classifier.rsplit("::", 1)[-1].strip().casefold())
                if name:
                    names.add(name)
        if not names and (legacy in ("", "unknown", "bsd license", "bsd") or
                          any(legacy == data.decode("utf-8", "replace").strip().casefold()
                              for data in wheel_licenses)):
            names = set(text_ids)
        if len(names) != 1:
            raise LicenseError(f"{meta.get('Name')}: wheel lisans bildirimi belirsiz; doğrulama gerekli")
        expression = names.pop()
    return expression, text_ids


def verify_license(contents, dep, manifest, read_text):
    """Wheel metadata ve tam lisans baytlarını künye ile karşılaştır."""
    component = next(c for c in manifest["license"]["components"] if c["id"] == dep["component_id"])
    declared = component.get("declared_expression", "")
    effective = frozenset(s.casefold() for s in component["effective_spdx"])
    meta, wheel_licenses = wheel_license_evidence(contents)
    texts = {read_text(path) for path in component["texts"]}
    if not wheel_licenses or not set(wheel_licenses.values()) <= texts:
        raise LicenseError(f"{dep['name']}: dağıtımdaki tam lisans metni künyede bulunmuyor veya farklı")
    expression, text_ids = wheel_license_expression(meta, wheel_licenses.values())
    tokens = _license_tokens(expression)
    if tokens != _license_tokens(declared) or effective not in _license_choices(tokens):
        raise LicenseError(f"{dep['name']}: wheel lisansı {expression!r}, künye beyanı {declared!r} ile uyuşmuyor")
    if text_ids and effective.isdisjoint({name.casefold() for name in text_ids}):
        raise LicenseError(f"{dep['name']}: tanınan tam lisans metni etkin lisansla çelişiyor")
    for bundled in manifest["license"]["components"]:
        if bundled["id"] == component["id"] or dep.get("path") not in bundled.get("paths", ()):
            continue
        if bundled.get("scope") != "skill":
            raise LicenseError(f"{dep['name']}: gömülü bileşen kapsamı geçersiz")
        bundled_effective = frozenset(s.casefold() for s in bundled["effective_spdx"])
        bundled_tokens = _license_tokens(bundled["declared_expression"])
        evidence_ids = {name.casefold() for path in bundled["texts"]
                        if (name := _license_text_id(read_text(path)))}
        if bundled_effective not in _license_choices(bundled_tokens) or not bundled_effective <= evidence_ids:
            raise LicenseError(f"{dep['name']}: gömülü {bundled['id']} tam lisans kanıtı geçersiz")
    return meta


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
            contents = wheel_files((root / dep["path"]).read_bytes(), dep)
            verify_license(contents, dep, manifest, lambda path: (root / path).read_bytes())
            for path, data in contents.items():
                key = path.casefold()
                if key in installed:
                    raise ValueError("bağımlılıkların kurulum yolları çakışıyor")
                installed.add(key)
                output = staged / path
                output.parent.mkdir(parents=True, exist_ok=True)
                output.write_bytes(data)
        staged.rename(target)
    return target
