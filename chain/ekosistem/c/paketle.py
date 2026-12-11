"""sales-monthly-total-c paketini kurar (F7, DENEYSEL, Standart v3.0.0 dışı).

Kullanım (chain/ dizininden):
    python ekosistem/c/paketle.py            # catalog-deneysel/ altına arşivi yazar
    python ekosistem/c/paketle.py --denetle  # yeniden kurar, kayıtlı arşivle bayt bayt karşılaştırır

Adımlar:
1. tool/main.c iki ayrı geçici dizinde aynı bayraklarla derlenir; iki ikili aynı değilse durur.
2. Şemalar, vektörler, LICENSE ve beklenen sonuçlar Python paketinin arşivinden bayt bayt alınır.
3. Künye Python paketinin künyesinden türetilir. Ek A'dan tek sapma `runtime` nesnesidir:
   `python` yerine `native` (biçim, giriş, kaynak dosyaları, derleyici ve bayraklar).
4. Arşiv §9.1 gibi yazılır: sıralı yollar, ZIP_STORED, 1980-01-01, 0100644, create_system 3.

Ek kurulum gerekmez: gcc ve Python standart kütüphanesi yeter.
"""

import argparse
import hashlib
import io
import json
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHAIN = HERE.parent.parent
SOURCE = HERE / "sales-monthly-total-c"
PY_ARCHIVE = CHAIN / "catalog" / "sales-monthly-total-0.1.1.zip"
PY_NAME = "sales-monthly-total"
OUT_DIR = CHAIN / "catalog-deneysel"
NAME = "sales-monthly-total-c"
VERSION = "0.1.1"
PRODUCER_VERSION = "0.1.1"

COMPILER = "gcc"
FLAGS = [
    "-std=c11", "-O2", "-Wall", "-Wextra", "-Werror",
    "-ffreestanding", "-fno-builtin", "-fno-stack-protector", "-fno-asynchronous-unwind-tables",
    "-fcf-protection=none", "-fno-pie", "-no-pie", "-nostdlib", "-static", "-s",
    "-Wl,--build-id=none", "-ffile-prefix-map=SRC=.",
]
C_SOURCES = ["tool/main.c", "tool/sinirlar.h"]
FROM_PYTHON = ["LICENSE", "references/expected-results.md", "schema/input.schema.json",
               "schema/output.schema.json", "tests/vectors.json"]
OWN = ["NOTICE", "SKILL.md", "SOURCE.md", "TEACHING.md", "tests/test_contract.py", *C_SOURCES]


def jcs(value):
    """Künye JCS gösterimi: yalnız ASCII anahtarlar ve kayan sayısız değerler için json.dumps ile aynı."""
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8") + b"\n"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def compiler_version():
    out = subprocess.run([COMPILER, "-dumpfullversion"], capture_output=True, text=True, check=True)
    return out.stdout.strip()


def build_once():
    with tempfile.TemporaryDirectory(prefix="paketle-") as tmp:
        work = Path(tmp)
        for rel in C_SOURCES:
            (work / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(SOURCE / rel, work / rel)
        flags = [f.replace("SRC", str(work)) for f in FLAGS]
        subprocess.run([COMPILER, *flags, "-o", "tool/main", "tool/main.c"], cwd=work, check=True)
        return (work / "tool/main").read_bytes()


def build_binary():
    first, second = build_once(), build_once()
    if first != second:
        raise SystemExit("İki derleme farklı ikili verdi; paket kurulmadı.")
    return first


def python_files():
    with zipfile.ZipFile(PY_ARCHIVE) as zf:
        manifest = json.loads(zf.read(f"{PY_NAME}/manifest.json"))
        files = {rel: zf.read(f"{PY_NAME}/{rel}") for rel in FROM_PYTHON}
    return manifest, files


def assemble():
    py_manifest, files = python_files()
    for rel in OWN:
        files[rel] = (SOURCE / rel).read_bytes()
    files["tool/main"] = build_binary()
    manifest = dict(py_manifest)
    manifest.update({
        "name": NAME,
        "version": VERSION,
        "implementation": {"kind": "original", "path": "tool/main.c", "symbol": "islev"},
        "source": None,
        "license": {"first_party": "MIT", "components": []},
        "runtime": {
            "native": {
                "format": "elf64-x86_64-static",
                "entry": "tool/main",
                "sources": C_SOURCES,
                "toolchain": {"compiler": COMPILER, "version": compiler_version(),
                              "flags": [f.replace("SRC", "<derleme dizini>") for f in FLAGS]},
            },
            "platform": "linux-x86_64",
            "dependencies": [],
        },
        "denetim": {"producer_version": PRODUCER_VERSION, "validator_version": PRODUCER_VERSION},
        "files_sha256": {rel: sha(data) for rel, data in sorted(files.items())},
    })
    files["manifest.json"] = jcs(manifest)
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_STORED) as zf:
        for rel in sorted(files):
            info = zipfile.ZipInfo(f"{NAME}/{rel}", date_time=(1980, 1, 1, 0, 0, 0))
            info.external_attr = 0o100644 << 16
            info.create_system = 3
            zf.writestr(info, files[rel])
    return buf.getvalue(), manifest


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--denetle", action="store_true", help="kayıtlı arşivle karşılaştır, yazma")
    args = parser.parse_args(argv)
    data, manifest = assemble()
    target = OUT_DIR / f"{NAME}-{VERSION}.zip"
    if args.denetle:
        same = target.is_file() and target.read_bytes() == data
        print(json.dumps({"arsiv": target.name, "ayni": same, "sha256": sha(data),
                          "tool_main_sha256": manifest["files_sha256"]["tool/main"]}, ensure_ascii=False))
        return 0 if same else 1
    OUT_DIR.mkdir(exist_ok=True)
    target.write_bytes(data)
    print(json.dumps({"arsiv": target.name, "sha256": sha(data),
                      "tool_main_sha256": manifest["files_sha256"]["tool/main"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
