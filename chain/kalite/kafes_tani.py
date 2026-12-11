"""Kafes tanısı: Runner'ın ölçüm koşusunu (check_isolation) adım adım yapar ve neyin tutmadığını yazar.

`doktor` yalnız RUNNER_UNAVAILABLE gösterir; bu betik nedenini söyler: cgroup sürümü, kafes kurulumu,
kafes içinden gelen durum bildirimi ve 19 ölçümden tutmayanlar.

    sudo $PY kalite/kafes_tani.py --python $PY      # chain/ içinden
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path, PurePosixPath

CHAIN = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(CHAIN))

from skillchain import kafes  # noqa: E402
from skillchain.runner import _clean_env  # noqa: E402


def platform_tanisi(python):
    """macOS / Windows: Runner'ın ölçüm koşusu; kafesin durum bildirimi ve tutmayan ölçümler."""
    from skillchain.runner import Environment, RunnerError
    for ad, tamam, ayrinti, _ in kafes.platform_modulu().on_kosullar():
        print("ön koşul", ad, "TAMAM" if tamam else "SORUN", ayrinti)
    ortam = Environment(python)
    try:
        bilgi = ortam.check_isolation()
        print("ölçüm geçti; python", bilgi.get("python"))
    except RunnerError as e:
        print("ölçüm geçmedi:", e)
    print("kafes:", json.dumps(ortam.son_olcum, ensure_ascii=False)[:3000])
    tutmayan = sorted(k for k, v in ortam.last_isolation.items() if not v)
    print("ölçümler:", json.dumps(ortam.last_isolation, sort_keys=True))
    print("tutmayan ölçümler:", ", ".join(tutmayan) if tutmayan else ("yok" if ortam.last_isolation else "ölçüm yok"))
    return 0 if ortam.last_isolation and not tutmayan else 1


def _utf8_cikis():
    """Windows'ta borulu çıktı cp1252 olabiliyor; Türkçe metin için UTF-8'e geç."""
    for akis in (sys.stdout, sys.stderr):
        if (getattr(akis, "encoding", "") or "").lower().replace("-", "") != "utf8":
            try:
                akis.reconfigure(encoding="utf-8")
            except (AttributeError, ValueError):
                pass


def main(argv=None):
    _utf8_cikis()
    p = argparse.ArgumentParser()
    p.add_argument("--python", required=True)
    a = p.parse_args(argv)
    print("platform:", kafes.PLATFORM)
    if kafes.PLATFORM != "linux":
        return platform_tanisi(a.python)
    print("cgroup_surumu:", kafes.cgroup_surumu())
    print("cgroup_ust:", [str(x) for x in kafes.cgroup_ust_dizinleri()])
    for f in ("cgroup.controllers", "cgroup.subtree_control"):
        try:
            print(f, ":", (kafes.CGROUP_KOK / f).read_text().strip())
        except OSError as e:
            print(f, ": okunamadı", type(e).__name__)
    print("kendi cgroup'um:", Path("/proc/self/cgroup").read_text().strip())
    d = tempfile.mkdtemp(prefix=f"kafes-{os.getpid()}-isaret-")
    os.chmod(d, 0o755)
    isaret = Path(d) / "isaret"
    isaret.write_bytes(os.urandom(16))
    isaret.chmod(0o644)
    paket = Path(d) / "paket"
    paket.mkdir(mode=0o755)
    (paket / "ornek").write_bytes(b"x")
    onekler = kafes.python_onekleri(a.python)
    print("python önekleri:", onekler)
    linkler = kafes.python_linkleri(a.python, onekler)
    print("python linkleri:", linkler)
    izinli = sorted(kafes.IZINLI_KOK_GIRDILERI | {PurePosixPath(x).parts[1] for x in onekler}
                    | {PurePosixPath(x).parts[1] for x, _ in linkler})
    arg = json.dumps({"deps": [], "isaret": str(isaret), "izinli_kok": izinli})
    k = kafes.Kafes({"processes": 1, "memory_bytes": 268435456}, python_yolu=a.python, paket_koku=paket)
    try:
        try:
            komut = k.hazirla([a.python, "-I", "-c", kafes.OLCUM_PROGRAMI, arg], _clean_env(kafes.EV))
        except kafes.KafesHatasi as e:
            print("HAZIRLIK HATASI:", e)
            return 1
        print("cgroup:", [str(x) for x in k.cgroup], "sürüm", k.cgroup_surum)
        for yol in k.cgroup:
            for f in ("pids.max", "memory.max", "memory.swap.max", "memory.limit_in_bytes"):
                if (yol / f).exists():
                    print(" ", f, "=", (yol / f).read_text().strip())
        proc = subprocess.Popen(komut, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                pass_fds=(k.durum_w,), start_new_session=True)
        k.baslatildi()
        out, err = proc.communicate(timeout=60)
        print("unshare çıkış:", proc.returncode)
        print("stderr:", err.decode("utf-8", "replace")[-2000:])
        print("durum:", k.durum())
        print("ihlaller:", k.ihlaller())
        try:
            info = json.loads(out)
        except ValueError:
            print("stdout JSON değil:", out[-2000:])
            return 1
        yal = info.get("yalitim") or {}
        print("tutmayan ölçümler:", sorted(x for x, v in yal.items() if not v) or "yok")
        print("ölçüm sayısı:", len(yal), "uid:", info.get("uid"), "net:", info.get("net"))
        return 0 if yal and all(yal.values()) else 1
    finally:
        k.temizle()
        shutil.rmtree(d, ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(main())
