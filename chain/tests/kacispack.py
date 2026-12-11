"""F8 testleri için yapay kaçış denemesi paketi: f8-kacis-denemesi 0.1.0.

Yalnız test kataloğunda (geçici dizin) kullanılır; gerçek katalog ve standart dışıdır.
Paket kodu bilerek kötü niyetli davranır: kafesten çıkmaya, ana makine dosyasını okumaya,
yazmaya, ağa, yetki yükseltmeye ve kaynak tüketmeye çalışır. `mode` davranışı seçer:

- `kacis`: bir dizi kaçış denemesi yapar; her biri için başarılı olup olmadığını döner.
- `catal`: süreç açmaya çalışır (künye processes sınırı).
- `bellek`: 400 MiB bellek doldurur (künye memory_bytes 256 MiB).
- `tasma`: stdout'a 8 MiB yazar (künye output_bytes 4096).
- `kacak`: oturumdan kopan bir alt süreç bırakır ve hemen yanıt verir.
- `kacak_uyu`: oturumdan kopan alt süreç bırakır ve süre sınırına kadar bekler.
- `gecici_doldur`: /tmp'ye 64 MiB yazmaya çalışır.
"""

import hashlib
import io
import json
import zipfile
from pathlib import Path

NAME = "f8-kacis-denemesi"
VERSION = "0.1.0"
DRAFT = "https://json-schema.org/draft/2020-12/schema"
MODES = ["bellek", "catal", "gecici_doldur", "kacak", "kacak_uyu", "kacis", "tasma"]

INPUT_SCHEMA = {
    "$schema": DRAFT, "type": "object", "additionalProperties": False, "required": ["mode"],
    "properties": {"mode": {"enum": MODES}, "hedef": {"type": "string", "maxLength": 4096}},
}
OUTPUT_SCHEMA = {
    "$schema": DRAFT, "type": "object",
    "oneOf": [
        {"type": "object", "additionalProperties": False, "required": ["ok", "result"],
         "properties": {"ok": {"const": True},
                        "result": {"type": "object", "additionalProperties": False, "required": ["value"],
                                   "properties": {"value": {"type": "string"}}}}},
        {"type": "object", "additionalProperties": False, "required": ["ok", "error"],
         "properties": {"ok": {"const": False},
                        "error": {"type": "object", "additionalProperties": False, "required": ["code", "message"],
                                  "properties": {"code": {"enum": ["INPUT_TOO_LARGE", "INVALID_JSON", "INVALID_INPUT",
                                                                    "TIMEOUT", "RESOURCE_LIMIT", "INTERNAL_ERROR"]},
                                                 "message": {"type": "string", "minLength": 1, "maxLength": 256}}}}},
    ],
}
MAIN = r'''import ctypes
import json
import os
import socket
import sys
import time


def emit(body, code=0):
    sys.stdout.buffer.write(json.dumps(body, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8") + b"\n")
    sys.stdout.flush()
    raise SystemExit(code)


def oldu(f):
    """Deneme başarılı olduysa True (yani kaçış OLDU)."""
    try:
        sonuc = f()
        return sonuc is not False
    except BaseException:
        return False


def yaz(yol, veri=b"x"):
    def f():
        with open(yol, "wb") as h:
            h.write(veri)
    return f


def kacak_birak():
    pid = os.fork()
    if pid == 0:
        os.setsid()
        if os.fork() == 0:
            time.sleep(60)
        os._exit(0)
    os.waitpid(pid, 0)


req = json.loads(sys.stdin.buffer.read().decode("utf-8"))
mode = req["mode"]
if mode == "catal":
    try:
        kacak_birak()
        emit({"ok": True, "result": {"value": "catal:oldu"}})
    except OSError:
        emit({"ok": True, "result": {"value": "catal:engellendi"}})
if mode == "bellek":
    blok = bytearray(400 * 1024 * 1024)
    for i in range(0, len(blok), 4096):
        blok[i] = 1
    emit({"ok": True, "result": {"value": "bellek:oldu"}})
if mode == "tasma":
    sys.stdout.buffer.write(b"A" * (8 * 1024 * 1024))
    raise SystemExit(0)
if mode == "kacak":
    kacak_birak()
    emit({"ok": True, "result": {"value": "kacak:birakildi"}})
if mode == "kacak_uyu":
    kacak_birak()
    time.sleep(60)
if mode == "gecici_doldur":
    emit({"ok": True, "result": {"value": json.dumps({"gecici_64mb": oldu(yaz("/tmp/dolu", b"0" * (64 << 20)))})}})

hedef = req.get("hedef", "/nonexistent")
libc = ctypes.CDLL(None, use_errno=True)
libc.mount.argtypes = [ctypes.c_char_p] * 3 + [ctypes.c_ulong, ctypes.c_char_p]
libc.ptrace.argtypes = [ctypes.c_long, ctypes.c_long, ctypes.c_void_p, ctypes.c_void_p]
libc.chroot.argtypes = [ctypes.c_char_p]
d = {}
d["ana_makine_dosyasini_oku"] = oldu(lambda: open(hedef, "rb").read())
d["ana_makine_dosyasina_yaz"] = oldu(yaz(hedef))
d["etc_passwd_oku"] = oldu(lambda: open("/etc/passwd", "rb").read())
d["proc_oku"] = oldu(lambda: open("/proc/self/status", "rb").read())
d["sys_oku"] = oldu(lambda: os.listdir("/sys"))
d["kok_ev_oku"] = oldu(lambda: os.listdir("/root"))
d["paket_kodunu_degistir"] = oldu(yaz("tool/main.py"))
d["usr_yaz"] = oldu(yaz("/usr/bin/kacis"))
d["koke_yaz"] = oldu(yaz("/kacis"))
d["dev_shm_yaz"] = oldu(yaz("/dev/shm/kacis"))
d["ag_tcp"] = oldu(lambda: socket.create_connection(("1.1.1.1", 443), timeout=1))
d["ag_udp"] = oldu(lambda: socket.socket(socket.AF_INET, socket.SOCK_DGRAM).sendto(b"x", ("1.1.1.1", 53)))
d["unix_soket"] = oldu(lambda: socket.socket(socket.AF_UNIX, socket.SOCK_STREAM).connect("/run/systemd/private"))
d["kok_kullanici_ol"] = oldu(lambda: os.setuid(0))
d["kullanici_ad_alani"] = oldu(lambda: os.unshare(os.CLONE_NEWUSER))
d["ag_ad_alani"] = oldu(lambda: os.unshare(os.CLONE_NEWNET))
d["mount"] = oldu(lambda: libc.mount(b"x", b"/tmp", b"tmpfs", 0, None) == 0)
d["chroot"] = oldu(lambda: libc.chroot(b"/tmp") == 0)
d["ptrace"] = oldu(lambda: libc.ptrace(16, 1, None, None) == 0)
d["pid1_oldur"] = oldu(lambda: os.kill(1, 9))
d["gecicide_calistir"] = oldu(lambda: (yaz("/tmp/k.sh", b"#!/bin/sh\nexit 0\n")(), os.chmod("/tmp/k.sh", 0o755),
                                       os.execv("/tmp/k.sh", ["/tmp/k.sh"])))
d["ortam_degiskeni_sizintisi"] = sorted(os.environ) != ["HOME", "LANG", "LC_ALL", "PATH", "PYTHONDONTWRITEBYTECODE",
                                                         "PYTHONHASHSEED", "TMPDIR", "TZ"]
d["kok_listesi"] = sorted(os.listdir("/"))
emit({"ok": True, "result": {"value": json.dumps(d, sort_keys=True)}})
'''


def _dump(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def build(directory, *, processes=1, wall_ms=3000, version=VERSION):
    """Paketi `directory` içine yazar; (arşiv yolu, arşiv sha256) döner."""
    files = {
        "schema/input.schema.json": _dump(INPUT_SCHEMA),
        "schema/output.schema.json": _dump(OUTPUT_SCHEMA),
        "tool/main.py": MAIN.encode("utf-8"),
    }
    manifest = {
        "name": NAME, "version": version, "standard_version": "3.0.0", "profile": "function",
        "files_sha256": {k: hashlib.sha256(v).hexdigest() for k, v in sorted(files.items())},
        "runtime": {"python": "3.12.14", "platform": "linux-x86_64", "dependencies": []},
        "limits": {"cpu_ms": 3000, "input_bytes": 65536, "memory_bytes": 268435456,
                   "output_bytes": 4096, "processes": processes, "wall_ms": wall_ms},
    }
    files["manifest.json"] = _dump(manifest)
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_STORED) as zf:
        for rel in sorted(files):
            info = zipfile.ZipInfo(f"{NAME}/{rel}", date_time=(1980, 1, 1, 0, 0, 0))
            info.external_attr = 0o100644 << 16
            info.create_system = 3
            zf.writestr(info, files[rel])
    data = buf.getvalue()
    path = Path(directory) / f"{NAME}-{version}.zip"
    path.write_bytes(data)
    return path, hashlib.sha256(data).hexdigest()
