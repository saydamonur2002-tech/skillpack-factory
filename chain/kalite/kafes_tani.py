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
from skillchain.runner import Environment, _clean_env  # noqa: E402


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
    olcum = kullanim_denemesi(python)
    for ad, (tuttu, ayrinti) in olcum.items():
        print("ölçülüyor, sınırsız", ad, "TAMAM" if tuttu else "SORUN", ayrinti)
    if kafes.PLATFORM == "macos":
        yerel_program_teshisi()
    if kafes.PLATFORM == "macos" and (tutmayan or not ortam.last_isolation):
        macos_teshisi(python)
    return 0 if ortam.last_isolation and not tutmayan and all(t for t, _ in olcum.values()) else 1


BELLEK_YIYEN = r"""
import sys
parcalar = []
for _ in range(int(sys.argv[1])):
    b = bytearray(1 << 20)
    for i in range(0, len(b), 4096):
        b[i] = 1
    parcalar.append(b)
print("bitti")
"""

ISLEMCI_YIYEN = r"""
import time
son = time.process_time() + float(__import__("sys").argv[1])
while time.process_time() < son:
    pass
print("bitti")
"""


def _kafeste(python, kod, arg, limits, sure_s):
    """Kodu bu işletim sisteminin kafesinde koşar; durum, ihlaller ve ölçülen kullanım döner."""
    modul = kafes.platform_modulu()
    cage = modul.yeni(limits, python_yolu=python)
    once = None
    if os.name != "nt":
        import resource
        once = resource.getrusage(resource.RUSAGE_CHILDREN)
    try:
        komut = cage.hazirla([python, "-I", "-c", kod, *arg], _clean_env(kafes.EV))
        proc = cage.baslat(komut, limits, subprocess.DEVNULL, subprocess.PIPE)
        cage.baslatildi(proc)
        try:
            cikti, _ = proc.communicate(timeout=sure_s)
            zaman_asimi = False
        except subprocess.TimeoutExpired:
            cage.oldur()
            cikti, _ = proc.communicate()
            zaman_asimi = True
        kullanim = cage.kullanim()
        if kullanim is None and once is not None:  # macOS: süreç bittikten sonra çocukların kullanımı
            import resource
            from skillchain import kullanim as km
            ru = resource.getrusage(resource.RUSAGE_CHILDREN)
            kullanim = {"cpu_ms": round((ru.ru_utime + ru.ru_stime - once.ru_utime - once.ru_stime) * 1000),
                        "max_rss_kb": km.maxrss_kb(ru.ru_maxrss)}
        return {"durum": cage.durum(), "ihlaller": cage.ihlaller(), "zaman_asimi": zaman_asimi,
                "kullanim": kullanim, "cikti": cikti.decode("utf-8", "replace").strip()[-80:]}
    finally:
        cage.oldur()
        cage.temizle()


def yerel_program_teshisi():
    """macOS: Python olmayan bir program aynı kafes profiliyle (kök yalnız künye) açılabiliyor mu?

    Yalnız teşhis; Runner'a dokunmaz. Python açılışta kökün içeriğini okumak istediği için çöküyor
    (080e29c). Burada sistemin derlenmiş iki programı denenir: /bin/echo açılabiliyorsa kökü okuma
    ihtiyacı Python'dan gelir, macOS'un yükleyicisinden değil; /bin/ls / reddediliyorsa
    "kok_listelenemez" ölçütü Python olmayan bir işçi için tutar.
    """
    modul = kafes.platform_modulu()
    for ad, komut in (("echo", ["/bin/echo", "bitti"]), ("ls kök", ["/bin/ls", "/"])):
        cage = modul.yeni({"processes": 1})
        try:
            k = cage.hazirla(komut, _clean_env(kafes.EV))
            r = subprocess.run(k, stdin=subprocess.DEVNULL, capture_output=True, env=cage.env, cwd=cage.cwd,
                               preexec_fn=cage._hazirlik_isi({}), timeout=60)
            print(f"yerel program teşhisi {ad}: çıkış {r.returncode}, "
                  f"stdout {r.stdout.decode('utf-8', 'replace').strip()[-200:]!r}, "
                  f"stderr {r.stderr.decode('utf-8', 'replace').strip()[-300:]!r}")
        except (kafes.KafesHatasi, OSError, subprocess.TimeoutExpired) as exc:
            print(f"yerel program teşhisi {ad}: çalıştırılamadı ({exc!r})")
        finally:
            cage.temizle()
    g = subprocess.run(["log", "show", "--last", "2m", "--style", "compact",
                        "--predicate", 'sender == "Sandbox" OR eventMessage CONTAINS "deny("'],
                       capture_output=True, timeout=120)
    satirlar = [x for x in g.stdout.decode("utf-8", "replace").splitlines()
                if "deny" in x and ("echo(" in x or " ls(" in x)]
    print(f"yerel program teşhisi sandbox günlüğü ({len(satirlar)} ret satırı):")
    for x in satirlar[-30:]:
        print("  " + x[-400:])


def macos_teshisi(python):
    """macOS: kafes kodla çıkarsa sandbox-exec'in kendi hata iletisini göster (koşu kaydı stderr'i atar).

    Üç deneme: izinli profil kök olarak, izinli profil nobody olarak, gerçek kafes profili nobody olarak.
    """
    modul = kafes.platform_modulu()
    izinli = "(version 1)\n(allow default)\n"
    cage = modul.yeni({"processes": 1}, python_yolu=python)
    try:
        komut = cage.hazirla([python, "-I", "-c", "print('bitti')"], _clean_env(kafes.EV))
        denemeler = [("izinli profil, kök", [modul.SANDBOX_EXEC, "-p", izinli, python, "-I", "-c", "print('bitti')"], None),
                     ("izinli profil, nobody", [modul.SANDBOX_EXEC, "-p", izinli, python, "-I", "-c", "print('bitti')"],
                      cage._hazirlik_isi({})),
                     ("kafes profili, nobody", komut, cage._hazirlik_isi({}))]
        for ad, k, hazirlik in denemeler:
            r = subprocess.run(k, stdin=subprocess.DEVNULL, capture_output=True, env=cage.env, cwd=cage.cwd,
                               preexec_fn=hazirlik, timeout=60)
            print(f"teşhis {ad}: çıkış {r.returncode}, stdout {r.stdout.decode('utf-8', 'replace').strip()[-200:]!r}, "
                  f"stderr {r.stderr.decode('utf-8', 'replace').strip()[-1500:]!r}")
        print("teşhis profil:")
        print(cage.profil)
        # Ölçüm programının kendisi kafeste: koşu kaydı stderr'i attığı için hatayı burada izle.
        # Runner'ın ölçümüyle aynı hazırlık: işaret dosyası, okunur boş paket, gerçek argüman.
        isaret_dizini = tempfile.mkdtemp(prefix=f"kafes-{os.getpid()}-isaret-", dir=kafes.gecici_taban())
        os.chmod(isaret_dizini, 0o711)  # runner._probe_platform ile aynı
        isaret = Path(isaret_dizini) / "isaret"
        isaret.write_bytes(os.urandom(16))
        bos_paket = Path(isaret_dizini) / "paket"
        bos_paket.mkdir()
        (bos_paket / "ornek").write_bytes(b"x")
        modul.paket_hazirla(bos_paket)
        arg = modul.olcum_argumani(python, bos_paket, isaret, [], {})
        kapi, kapilar = Environment._yerel_kapilar(bos_paket)
        arg.update(yerel_port=kapi["yerel_port"], unix_kapi=str((bos_paket / "kapi").resolve()))
        arg = json.dumps(arg)
        sarmal = ("import sys, traceback\nsys.argv = ['olcum', sys.argv[1]]\n"
                  "try:\n    exec(compile(sys.stdin.read(), 'olcum', 'exec'), {'__name__': '__main__'})\n"
                  "except BaseException:\n    traceback.print_exc()\n    sys.exit(3)\n")
        paketli = modul.yeni({"processes": 1}, python_yolu=python, paket_koku=bos_paket)
        try:
            k = paketli.hazirla([python, "-I", "-c", sarmal, arg], _clean_env(kafes.EV))
            r = subprocess.run(k, input=modul.OLCUM_PROGRAMI.encode(), capture_output=True, env=paketli.env,
                               cwd=paketli.cwd, preexec_fn=paketli._hazirlik_isi({}), timeout=120)
        finally:
            paketli.temizle()
            for kp in kapilar:
                kp.close()
            shutil.rmtree(isaret_dizini, ignore_errors=True)
        print(f"teşhis ölçüm programı: çıkış {r.returncode}")
        print("  stdout: " + r.stdout.decode("utf-8", "replace").strip()[-3000:])
        print("  stderr: " + r.stderr.decode("utf-8", "replace").strip()[-3000:])
        # Hangi izin eksik: kafes profiline tek tek bir izin ekleyip dene (yalnız teşhis; kafes değişmez).
        for ek in ("(allow file-read-metadata)", "(allow file-read*)", "(allow file-map-executable)",
                   "(allow mach-lookup)", "(allow ipc-posix-shm*)", "(allow sysctl*)", "(allow process-info*)",
                   "(allow file-write*)", "(allow file-ioctl)", "(allow iokit-open)", "(allow system*)",
                   "(allow user-preference-read)", "(allow signal)", "(allow process-exec)", "(allow process-fork)"):
            k = list(komut)
            i = k.index("-p") + 1
            k[i] = k[i] + ek + "\n"
            r = subprocess.run(k, stdin=subprocess.DEVNULL, capture_output=True, env=cage.env, cwd=cage.cwd,
                               preexec_fn=cage._hazirlik_isi({}), timeout=60)
            print(f"teşhis ek {ek}: çıkış {r.returncode}, stdout {r.stdout.decode('utf-8', 'replace').strip()[-80:]!r}, "
                  f"stderr {r.stderr.decode('utf-8', 'replace').strip()[-300:]!r}")
        # Seatbelt'in reddettiği işlem ve yol sistem günlüğündedir.
        g = subprocess.run(["log", "show", "--last", "2m", "--style", "compact",
                            "--predicate", 'sender == "Sandbox" OR eventMessage CONTAINS "deny("'],
                           capture_output=True, timeout=120)
        satirlar = [x for x in g.stdout.decode("utf-8", "replace").splitlines()
                    if "deny" in x and ("python" in x or "sandbox-exec" in x)]
        print(f"teşhis sandbox günlüğü ({len(satirlar)} ret satırı):")
        for x in satirlar[-30:]:
            print("  " + x[-400:])
    finally:
        cage.temizle()


def kullanim_denemesi(python):
    """macOS ve Windows'ta sınır yoktur (Sydm, 11 Aralık); bellek ve işlemci ölçülür.

    Künyedeki sınırın iki katı bellek (128 MB, sınır 64 MB) ve 1,5 s işlemci isteyen işçiler sonuna kadar
    çalışmalı (sınır yok) ve ölçülen kullanım istenene yakın olmalı (ölçüm doğru).
    """
    limits = {"processes": 1, "memory_bytes": 64 << 20, "cpu_ms": 500}
    sonuc = {}
    r = _kafeste(python, BELLEK_YIYEN, ["128"], limits, 60)
    k = r.get("kullanim") or {}
    sonuc["bellek"] = (r["cikti"] == "bitti" and r["durum"] == {"tur": "cikis", "kod": 0}
                       and k.get("max_rss_kb", 0) >= 120 * 1024, json.dumps(r, ensure_ascii=False))
    r = _kafeste(python, ISLEMCI_YIYEN, ["1.5"], limits, 60)
    k = r.get("kullanim") or {}
    sonuc["islemci"] = (r["cikti"] == "bitti" and r["durum"] == {"tur": "cikis", "kod": 0}
                        and k.get("cpu_ms", 0) >= 1400, json.dumps(r, ensure_ascii=False))
    return sonuc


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
    kapi, _kapilar = Environment._yerel_kapilar(paket)  # Runner'ın ölçümüyle aynı yerel kapılar (süreç bitince kapanır)
    arg = json.dumps({"deps": [], "isaret": str(isaret), "izinli_kok": izinli,
                      "yerel_port": kapi["yerel_port"], "unix_kapi": f"{kafes.ICERDEKI_KOK}/kapi"})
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
