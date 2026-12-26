"""Ekosistem adaptörleri (F7, PAT-44/PAT-113).

Runner'ın çağrı sırası (§5.3) her ortamda aynıdır: paketi çöz, künyeyi ve şemaları doğrula,
girdiyi doğrula, tek işçi çalıştır, yanıtı doğrula. Ortama göre değişen yalnız üç şeydir:

1. künyenin `runtime` alanının nasıl denetlendiği,
2. işçi ortamının nasıl ölçüldüğü,
3. işçi komutu.

Adaptör paket künyesinden değil, paketin geldiği katalogdan seçilir: standart katalogdaki paket
yalnız Python adaptörüyle, deneysel katalogdaki paket yalnız yerel ELF adaptörüyle çalışır.
Böylece bir paket künyesini değiştirerek başka bir ortamı seçemez.

- `PythonAdapter`: Standart v3.0.0'ın kapsadığı tek ortam. Davranış F5/F6 ile aynıdır.
- `NativeElfAdapter`: DENEYSEL, standart dışı. Statik bağlanmış linux-x86_64 ELF giriş noktası.
  Künye Ek A'daki her alanı ve değeri taşır; tek sapma `runtime` nesnesidir
  (`python` yerine `native`). Bu, standarda eklenmiş bir kural değildir; v3.0.0 §1 bu ortamı
  kapsamaz ve bu paketler yayın kaydı alamaz.
"""

import os
import platform
import struct

from .errors import RunnerError
from . import vendor

ELF_ENTRY = "tool/main"
NATIVE_FORMAT = "elf64-x86_64-static"
MACHINES = {"x86_64": "linux-x86_64", "aarch64": "linux-aarch64"}
PT_INTERP = 3
PT_DYNAMIC = 2


class PythonAdapter:
    name = "python"
    experimental = False
    entry = "tool/main.py"
    python_view = True  # F8: kafeste /usr ve yorumlayıcının sanal ortamı salt okunur görünür

    def check_manifest(self, manifest, files):
        runtime = manifest.get("runtime") or {}
        if not isinstance(runtime.get("python"), str) or self.entry not in files:
            raise RunnerError("PACKAGE_REJECTED")
        try:
            for dep in vendor.dependencies(manifest, files):
                contents = vendor.wheel_files(files[dep["path"]], dep)
                vendor.verify_license(contents, dep, manifest, files.__getitem__)
        except (KeyError, TypeError, ValueError, vendor.zipfile.BadZipFile):
            raise RunnerError("PACKAGE_REJECTED") from None

    def check_environment(self, environment, package):
        return environment.check(package)

    def ready_copy(self, root, package):
        try:
            vendor.install(root, package.manifest)
        except (OSError, ValueError, KeyError, vendor.zipfile.BadZipFile):
            raise RunnerError("PACKAGE_REJECTED") from None

    def command(self, environment, package, root=None):
        # Çalışma dizini paket köküdür (kafeste salt okunur /beceri); komut §5.3 adım 4 ile aynı.
        return [environment.python, "-B", self.entry]

    def describe(self, package):
        return f"python-{package.manifest['runtime']['python']}"


def elf_problems(data, want_machine="x86_64"):
    """Statik ELF64 küçük-sonlu yürütülebilir mi? Sorun listesi döner (boşsa uygun)."""
    problems = []
    if len(data) < 64 or data[:4] != b"\x7fELF":
        return ["elf_magic"]
    if data[4] != 2:
        problems.append("elf_class")
    if data[5] != 1:
        problems.append("elf_endian")
    e_type, e_machine = struct.unpack_from("<HH", data, 16)
    if e_type not in (2, 3):  # ET_EXEC veya ET_DYN (statik PIE)
        problems.append("elf_type")
    if e_machine != {"x86_64": 62, "aarch64": 183}.get(want_machine):
        problems.append("elf_machine")
    e_phoff = struct.unpack_from("<Q", data, 32)[0]
    e_phentsize, e_phnum = struct.unpack_from("<HH", data, 54)
    if e_phentsize < 56 or e_phoff + e_phnum * e_phentsize > len(data):
        return problems + ["elf_phdr"]
    for k in range(e_phnum):
        p_type = struct.unpack_from("<I", data, e_phoff + k * e_phentsize)[0]
        if p_type == PT_INTERP:
            problems.append("dynamic_loader")
        if p_type == PT_DYNAMIC and e_type == 2:
            problems.append("dynamic_section")
    return problems


class NativeElfAdapter:
    name = "native-elf"
    experimental = True
    entry = ELF_ENTRY
    python_view = False  # F8: statik ikili; kafeste /usr bile görünmez

    def check_manifest(self, manifest, files):
        runtime = manifest.get("runtime") or {}
        native = runtime.get("native")
        if set(runtime) != {"native", "platform", "dependencies"} or not isinstance(native, dict):
            raise RunnerError("PACKAGE_REJECTED")
        if native.get("format") != NATIVE_FORMAT or native.get("entry") != self.entry:
            raise RunnerError("PACKAGE_REJECTED")
        if runtime.get("dependencies") != []:  # statik ikili: çalışma zamanı bağımlılığı yok
            raise RunnerError("PACKAGE_REJECTED")
        if runtime.get("platform") != "linux-x86_64":
            raise RunnerError("PACKAGE_REJECTED")
        source = (manifest.get("implementation") or {}).get("path")
        if self.entry not in files or source not in files:
            raise RunnerError("PACKAGE_REJECTED")
        if elf_problems(files[self.entry]):
            raise RunnerError("PACKAGE_REJECTED")

    def check_environment(self, environment, package):
        host = MACHINES.get(platform.machine())
        if host != package.manifest["runtime"]["platform"]:
            raise RunnerError("RUNNER_UNAVAILABLE")
        # Yalıtım ölçümü ortamdan bağımsızdır (aynı önek); Python yorumlayıcısı yalnız ölçüm aracıdır.
        return environment.check_isolation()

    def ready_copy(self, root, package):
        os.chmod(root / self.entry, 0o555)

    def command(self, environment, package, root=None):
        return [f"{root}/{self.entry}" if root else str(package.root / self.entry)]

    def describe(self, package):
        return f"native-elf-{package.manifest['runtime']['platform']}"


PYTHON = PythonAdapter()
NATIVE_ELF = NativeElfAdapter()
