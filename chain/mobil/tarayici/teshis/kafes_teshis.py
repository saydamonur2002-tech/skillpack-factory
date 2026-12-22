"""Yalnız CI teşhisi (APK'ya girmez): Android kafesinin her parçasını ayrı ayrı dener, hangisinde düştüğünü yazar."""
import ctypes
import json
import os
import resource
import signal
import subprocess
import sys

from skillchain import kafes, kafes_android as ka, runner

PY = os.environ["SKILLCHAIN_WORKER_PYTHON"]
print("platform:", sys.platform, kafes.PLATFORM, os.uname().machine, "uid", os.getuid(), flush=True)
libc = ctypes.CDLL(None, use_errno=True)
prctl = libc.prctl
prctl.argtypes = [ctypes.c_int, ctypes.c_ulong, ctypes.c_ulong, ctypes.c_ulong, ctypes.c_ulong]


def suzgec_kur(yalniz=None):
    bayt, n = ka.seccomp_programi(yalniz=yalniz)
    tampon = ctypes.create_string_buffer(bayt, len(bayt))
    fprog = ka._SockFprog(n, ctypes.addressof(tampon))

    def uygula():
        _ = tampon
        if prctl(38, 1, 0, 0, 0) != 0:
            os._exit(126)
        if prctl(22, 2, ctypes.addressof(fprog), 0, 0) != 0:
            os._exit(125)
    return uygula


def dene(ad, komut, on=None, env=None):
    try:
        p = subprocess.run(komut, stdin=subprocess.DEVNULL, capture_output=True, timeout=30, preexec_fn=on, env=env)
        print(f"{ad}: çıkış {p.returncode} stdout {p.stdout[:200]!r} stderr {p.stderr[-400:]!r}", flush=True)
    except Exception as hata:
        print(f"{ad}: {type(hata).__name__}: {hata}", flush=True)


temiz = dict(runner._clean_env("/nonexistent"), LD_LIBRARY_PATH=os.environ["LD_LIBRARY_PATH"],
             PYTHONHOME=os.environ["PYTHONHOME"])
P = [PY, "-c", "import sys,socket,ctypes,resource,importlib.metadata;print(sys.version_info[:3])"]
dene("1 PYTHONHOME ile", P, env=temiz)
dene("2 -I (pyvenv.cfg)", [PY, "-I", "-c", "import sys;print(sys.prefix, sys.path)"], env=runner._clean_env("/nonexistent"))
dene("3 boş süzgeç, sh", ["/system/bin/sh", "-c", "echo x"], on=suzgec_kur(set()), env=temiz)
dene("4 tam süzgeç, sh", ["/system/bin/sh", "-c", "echo x"], on=suzgec_kur(), env=temiz)
dene("5 boş süzgeç, python", [PY, "-c", "print(1)"], on=suzgec_kur(set()), env=temiz)
dene("6 tam süzgeç, python", [PY, "-c", "print(1)"], on=suzgec_kur(), env=temiz)
for ad in sorted(ka.MIMARILER[os.uname().machine][1]):
    try:
        p = subprocess.run([PY, "-c", "print(1)"], stdin=subprocess.DEVNULL, capture_output=True, timeout=30,
                           preexec_fn=suzgec_kur({ad}), env=temiz)
        if p.returncode != 0 or p.stdout.strip() != b"1":
            print(f"TEK {ad}: çıkış {p.returncode} stderr {p.stderr[-300:]!r}", flush=True)
    except Exception as hata:
        print(f"TEK {ad}: {type(hata).__name__}: {hata}", flush=True)
print("tek tek deneme bitti", flush=True)
ortam = runner.Environment(PY)
try:
    print("ölçüm:", json.dumps(ortam.check_isolation(), sort_keys=True))
except Exception as hata:
    print("ölçüm düştü:", repr(hata))
print("son_olcum:", json.dumps(ortam.son_olcum, ensure_ascii=False, sort_keys=True))
