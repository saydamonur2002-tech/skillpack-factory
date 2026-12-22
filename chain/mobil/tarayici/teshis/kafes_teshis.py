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
bayt, n = ka.seccomp_programi()
tampon = ctypes.create_string_buffer(bayt, len(bayt))
fprog = ka._SockFprog(n, ctypes.addressof(tampon))


def dene(ad, komut, on=None, env=None):
    try:
        p = subprocess.run(komut, stdin=subprocess.DEVNULL, capture_output=True, timeout=30, preexec_fn=on, env=env)
        print(f"{ad}: çıkış {p.returncode} stdout {p.stdout[:200]!r} stderr {p.stderr[-400:]!r}", flush=True)
    except Exception as hata:
        print(f"{ad}: {type(hata).__name__}: {hata}", flush=True)


def suzgec():
    if prctl(38, 1, 0, 0, 0) != 0:
        os._exit(126)
    if prctl(22, 2, ctypes.addressof(fprog), 0, 0) != 0:
        os._exit(125)


temiz = dict(runner._clean_env("/nonexistent"), LD_LIBRARY_PATH=os.environ["LD_LIBRARY_PATH"],
             PYTHONHOME=os.environ["PYTHONHOME"])
P = [PY, "-I", "-c", "import sys,socket,ctypes,resource,importlib.metadata;print(sys.version_info[:3])"]
dene("1 yalın -I", P)
dene("2 temiz ortam -I", P, env=temiz)
dene("3 setsid", P, on=os.setsid, env=temiz)
dene("4 rlimit cpu", P, on=lambda: resource.setrlimit(resource.RLIMIT_CPU, (10, 11)), env=temiz)
dene("5 rlimit fsize 0", P, on=lambda: resource.setrlimit(resource.RLIMIT_FSIZE, (0, 0)), env=temiz)
dene("6 pdeathsig", P, on=lambda: prctl(1, signal.SIGKILL, 0, 0, 0), env=temiz)
dene("7 no_new_privs", P, on=lambda: prctl(38, 1, 0, 0, 0) and os._exit(126), env=temiz)
dene("8 süzgeç", P, on=suzgec, env=temiz)
dene("9 süzgeç, yalnız print", [PY, "-I", "-c", "print(1)"], on=suzgec, env=temiz)
ortam = runner.Environment(PY)
try:
    print("ölçüm:", json.dumps(ortam.check_isolation(), sort_keys=True))
except Exception as hata:
    print("ölçüm düştü:", repr(hata))
print("son_olcum:", json.dumps(ortam.son_olcum, ensure_ascii=False, sort_keys=True))
