"""macOS kafesi: işçi süreci için yalıtılmış çalışma alanı (F0 / PAT-150, Standart v3.0.0 §6).

Linux kafesinin (kafes.py) macOS karşılığıdır; macOS'ta ad alanı ve cgroup yoktur, yalıtım işletim
sisteminin kendi araçlarıyla kurulur:

* **Seatbelt profili** (`/usr/bin/sandbox-exec`): varsayılan her şey yasak. İzin verilenler yalnız
  sistem kütüphaneleri (/usr/lib, /System), yorumlayıcının önekleri ve paket kökü için okuma; çağrıya
  özel geçici dizin ile ev dizini için yazma; yalnız yorumlayıcının kendisini çalıştırma. Ağ soketi,
  çatallanma (fork), dosya kipini değiştirme (chmod), Mach hizmetleri ve diğer her şey kapalıdır.
* **Yetkisiz kullanıcı**: işçi `nobody` kullanıcısına ve grubuna düşürülür, ek grubu yoktur.
* **Bellek**: çekirdeğin süreç başına kesin bellek sınırı (`memorystatus_control`,
  MEMORYSTATUS_CMD_SET_MEMLIMIT_PROPERTIES, etkin ve etkin olmayan durumda ölümcül). Sınırı aşan
  süreci çekirdek öldürür; kafes_tani bunu sınırın iki katını isteyen bir işçiyle dener.
* **Süreç sayısı**: profil fork'u reddeder; künyedeki `processes: 1` böyle sağlanır.
* **İşlemci süresi**: RLIMIT_CPU.

Ölçüm programı (`OLCUM_PROGRAMI`) bunların her birini kafesin içinden dener; biri bile tutmazsa
Runner paket kodunu çalıştırmaz (RUNNER_UNAVAILABLE). Gözetmen kök kullanıcı olmalıdır.
"""

import ctypes
import json
import os
import pwd
import resource
import shutil
import signal
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

SANDBOX_EXEC = "/usr/bin/sandbox-exec"
TABAN = "/private/tmp"  # nobody'nin geçebildiği tek yaygın geçici kök; çağrı dizinleri 0711 açılır
MEMORYSTATUS_CMD_SET_MEMLIMIT_PROPERTIES = 7
MEMORYSTATUS_MEMLIMIT_ATTR_FATAL = 0x1
SISTEM_OKUMA = ("/usr/lib", "/System", "/Library/Apple/System", "/private/var/db/dyld",
                "/private/var/db/timezone", "/usr/share/zoneinfo", "/usr/share/icu")
AYGITLAR = ("/dev/null", "/dev/zero", "/dev/random", "/dev/urandom")


from .kafes import KafesHatasi  # noqa: E402  (tek hata türü; kafes.py bu modülü tembel yükler)


def paket_hazirla(kok):
    """Paket kökünü nobody'nin okuyabileceği hale getir (yazma yok)."""
    for yol in [Path(kok), *Path(kok).rglob("*")]:
        os.chmod(yol, 0o755 if yol.is_dir() else 0o644)


def nobody():
    k = pwd.getpwnam("nobody")
    return k.pw_uid, k.pw_gid


def _sbpl(metin):
    return '"' + str(metin).replace("\\", "\\\\").replace('"', '\\"') + '"'


def _atalar(yollar):
    """İzinli yolların bütün üst dizinleri (yalnız üst veri okunur; içerik listelenemez)."""
    bulunan = set()
    for y in yollar:
        for ata in Path(y).parents:
            bulunan.add(str(ata))
    return sorted(bulunan)


def python_onekleri(python):
    """Yorumlayıcı için okunması gereken önekler: sanal ortam ve gerçek yorumlayıcının kökü."""
    yol = Path(python)
    if not yol.is_absolute():
        raise KafesHatasi("python-yolu")
    gercek = yol.resolve()
    if not (gercek.is_file() and os.access(gercek, os.X_OK)):
        raise KafesHatasi("python-yok")
    onekler = []
    for aday in [yol.parent.parent, *yol.parents]:
        if (aday / "pyvenv.cfg").is_file():
            onekler.append(str(aday.resolve()))
            break
    if not str(gercek).startswith("/usr/") and not str(gercek).startswith("/System/"):
        taban = str(gercek.parent.parent)
        if taban not in onekler:
            onekler.append(taban)
    for o in onekler:
        if len(Path(o).parts) < 3:
            raise KafesHatasi("python-oneki")
    return onekler


def profil(okunur, yazilir, calistirilir):
    satirlar = [
        "(version 1)",
        "(deny default)",
        "(allow process-exec " + " ".join(f"(literal {_sbpl(p)})" for p in calistirilir) + ")",
        "(allow file-read* " + " ".join(f"(subpath {_sbpl(p)})" for p in (*SISTEM_OKUMA, *okunur, *yazilir)) + ")",
        "(allow file-read* " + " ".join(f"(literal {_sbpl(p)})" for p in AYGITLAR) + ")",
        "(allow file-read-metadata " + " ".join(f"(literal {_sbpl(p)})"
                                                for p in _atalar([*okunur, *yazilir, *calistirilir])) + ")",
        "(allow file-write-data " + " ".join(f"(literal {_sbpl(p)})" for p in ("/dev/null",)) + ")",
        "(allow file-write-create file-write-data file-write-unlink "
        + " ".join(f"(subpath {_sbpl(p)})" for p in yazilir) + ")",
        "(allow sysctl-read)",
        "(allow process-info* (target self))",
        "(allow signal (target self))",
    ]
    return "\n".join(satirlar) + "\n"


class MacKafes:
    tur = "macos"

    def __init__(self, limits, python_yolu=None, paket_koku=None, usr=True):
        self.limits = dict(limits)
        self.python_yolu = python_yolu
        self.paket_koku = paket_koku
        self.usr = usr
        self._dizin = None
        self.proc = None
        self.env = None
        self.cwd = None
        self.profil = None

    def hazirla(self, komut, env):
        if os.geteuid() != 0:
            raise KafesHatasi("kok-gerekli")
        if not os.access(SANDBOX_EXEC, os.X_OK):
            raise KafesHatasi("sandbox-exec-yok")
        uid, gid = nobody()
        try:
            self._dizin = tempfile.mkdtemp(prefix=f"kafes-{os.getpid()}-", dir=TABAN)
            os.chmod(self._dizin, 0o711)
            gecici, ev = os.path.join(self._dizin, "tmp"), os.path.join(self._dizin, "ev")
            for d in (gecici, ev):
                os.mkdir(d, 0o700)
                os.chown(d, uid, gid)
        except OSError as exc:
            self.temizle()
            raise KafesHatasi(f"hazirlik:{type(exc).__name__}")
        okunur, calistirilir = [], []
        if self.python_yolu:
            okunur += python_onekleri(self.python_yolu)
            calistirilir += sorted({self.python_yolu, str(Path(self.python_yolu).resolve())})
        else:
            calistirilir.append(komut[0])
        if self.paket_koku:
            okunur.append(str(Path(self.paket_koku).resolve()))
        self.profil = profil(okunur, [gecici, ev], calistirilir)
        self.env = dict(env, HOME=ev, TMPDIR=gecici + "/")
        self.cwd = str(Path(self.paket_koku).resolve()) if self.paket_koku else ev
        return [SANDBOX_EXEC, "-p", self.profil, *komut]

    def _hazirlik_isi(self, limits):
        uid, gid = nobody()
        memory_mb = max(1, int(limits["memory_bytes"]) // (1 << 20))
        cpu_s = max(1, -(-int(limits.get("cpu_ms", 3000)) // 1000))
        libc = ctypes.CDLL("/usr/lib/libSystem.B.dylib", use_errno=True)
        memorystatus = libc.memorystatus_control
        memorystatus.argtypes = [ctypes.c_uint32, ctypes.c_int32, ctypes.c_uint32, ctypes.c_void_p, ctypes.c_size_t]
        # memorystatus_memlimit_properties: etkin ve etkin olmayan durumda aynı sınır, ikisi de ölümcül.
        ozellik = ctypes.create_string_buffer(struct.pack("iIiI", memory_mb, MEMORYSTATUS_MEMLIMIT_ATTR_FATAL,
                                                          memory_mb, MEMORYSTATUS_MEMLIMIT_ATTR_FATAL))

        def uygula():
            os.setsid()
            if memorystatus(MEMORYSTATUS_CMD_SET_MEMLIMIT_PROPERTIES, os.getpid(), 0, ozellik, len(ozellik)) != 0:
                os._exit(126)
            resource.setrlimit(resource.RLIMIT_CPU, (cpu_s, cpu_s + 1))
            resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
            os.setgroups([])
            os.setgid(gid)
            os.setuid(uid)
        return uygula

    def baslat(self, komut, limits, stdin, stdout):
        return subprocess.Popen(komut, stdin=stdin, stdout=stdout, stderr=subprocess.DEVNULL, env=self.env,
                                cwd=self.cwd, close_fds=True, preexec_fn=self._hazirlik_isi(limits))

    def baslatildi(self, proc=None):
        self.proc = proc

    def durum(self):
        if self.proc is None or self.proc.returncode is None:
            return None
        rc = self.proc.returncode
        if rc == 126:  # bellek sınırı kurulamadı: işçi hiç başlamadı
            return {"tur": "kurulum_hatasi", "adim": "bellek-siniri"}
        if rc < 0:
            return {"tur": "sinyal", "sinyal": -rc}
        return {"tur": "cikis", "kod": rc}

    def ihlaller(self):
        return []

    def oldur(self):
        if self.proc is not None:
            try:
                os.killpg(self.proc.pid, signal.SIGKILL)
            except (ProcessLookupError, PermissionError):
                pass

    def temizle(self):
        if self._dizin:
            shutil.rmtree(self._dizin, ignore_errors=True)
            self._dizin = None


OLCUM_PROGRAMI = r"""
import ctypes, json, os, socket, sys
arg = json.loads(sys.argv[1])
s = {}
def dene(f):
    try:
        f()
        return True
    except OSError:
        return False
def yaz(yol):
    def f():
        with open(yol, "w") as h:
            h.write("x")
        os.unlink(yol)
    return dene(f)
libc = ctypes.CDLL("/usr/lib/libSystem.B.dylib", use_errno=True)
s["kullanici_nobody"] = os.getuid() == arg["uid"] and os.geteuid() == arg["uid"] and os.getgid() == arg["gid"]
s["ek_grup_yok"] = set(os.getgroups()) <= {arg["gid"]}
s["yetki_geri_alinamaz"] = not dene(lambda: os.setuid(0))
s["seatbelt_icinde"] = libc.sandbox_check(os.getpid(), None, 0) == 1
buf = (ctypes.c_int32 * 4)()
libc.memorystatus_control.argtypes = [ctypes.c_uint32, ctypes.c_int32, ctypes.c_uint32, ctypes.c_void_p, ctypes.c_size_t]
okundu = libc.memorystatus_control(8, os.getpid(), 0, ctypes.byref(buf), ctypes.sizeof(buf)) == 0
s["bellek_siniri"] = okundu and buf[0] == arg["bellek_mb"] and (buf[1] & 1) == 1
s["ag_soketi_yok"] = not dene(lambda: socket.socket(socket.AF_INET, socket.SOCK_STREAM).close())
s["ag_baglantisi_yok"] = not dene(lambda: socket.create_connection(("1.1.1.1", 53), timeout=1).close())
s["kok_listelenemez"] = not dene(lambda: os.listdir("/"))
s["ana_makine_dosyasi_gorunmez"] = not dene(lambda: open(arg["isaret"], "rb").read()) and not os.path.exists(arg["isaret"])
s["gizli_yollar_yok"] = not any(dene(f) for f in (lambda: open("/etc/passwd", "rb").read(),
                                                   lambda: os.listdir("/Users"), lambda: os.listdir("/private/var/root"),
                                                   lambda: os.listdir("/private/tmp"), lambda: os.listdir("/Volumes")))
s["kok_yazilamaz"] = not yaz("/olcum") and not yaz("/private/tmp/olcum-" + str(os.getpid()))
s["usr_yazilamaz"] = not any(yaz(os.path.join(o, "olcum")) for o in arg["onekler"] + ["/usr/local"])
s["paket_okunur"] = os.getcwd() == arg["paket"] and dene(lambda: open("ornek", "rb").read())
s["paket_yazilamaz"] = not yaz(os.path.join(arg["paket"], "olcum")) and not dene(lambda: open("ornek", "ab").write(b"y"))
gecici = os.environ["TMPDIR"]
s["gecici_yazilir"] = yaz(os.path.join(gecici, "olcum"))
s["ev_yazilir"] = yaz(os.path.join(os.environ["HOME"], "olcum"))
def calistir():
    yol = os.path.join(gecici, "x.sh")
    with open(yol, "w") as h:
        h.write("#!/bin/sh\n")
    try:
        os.chmod(yol, 0o755)
        os.execv(yol, [yol])
    finally:
        os.unlink(yol)
s["gecicide_calistirma_yok"] = not dene(calistir)
def catal():
    pid = os.fork()
    if pid == 0:
        os._exit(0)
    os.waitpid(pid, 0)
s["surec_siniri"] = not dene(catal)
import importlib.metadata as m
deps = {}
for d in arg["deps"]:
    try:
        deps[d] = m.version(d)
    except m.PackageNotFoundError:
        deps[d] = None
print(json.dumps({"python": "%d.%d.%d" % sys.version_info[:3], "deps": deps, "uid": os.getuid(),
                  "net": not s["ag_baglantisi_yok"], "yalitim": s}, sort_keys=True))
"""


def olcum_argumani(python, paket, isaret, deps, limits):
    uid, gid = nobody()
    return {"deps": sorted(deps), "isaret": str(isaret), "paket": str(Path(paket).resolve()),
            "onekler": python_onekleri(python), "uid": uid, "gid": gid,
            "bellek_mb": max(1, int(limits["memory_bytes"]) // (1 << 20))}


def yeni(limits, python_yolu=None, paket_koku=None, usr=True):
    return MacKafes(limits, python_yolu=python_yolu, paket_koku=paket_koku, usr=usr)


BELLEK_DENEME = r"""
import ctypes, json, os, struct
libc = ctypes.CDLL("/usr/lib/libSystem.B.dylib", use_errno=True)
f = libc.memorystatus_control
f.argtypes = [ctypes.c_uint32, ctypes.c_int32, ctypes.c_uint32, ctypes.c_void_p, ctypes.c_size_t]
sonuc = {}
def dene(ad, *a):
    ctypes.set_errno(0)
    r = f(*a)
    sonuc[ad] = "tamam" if r == 0 else "errno %d %s" % (ctypes.get_errno(), os.strerror(ctypes.get_errno()))
buf = ctypes.create_string_buffer(16)
dene("oku_8", 8, os.getpid(), 0, buf, 16)
dene("gorev_siniri_6", 6, os.getpid(), 256, None, 0)  # eski yol; macOS 26'da EINVAL
ozellik = ctypes.create_string_buffer(struct.pack("iIiI", 256, 1, 256, 1))
dene("ozellik_7", 7, os.getpid(), 0, ozellik, 16)
print(json.dumps(sonuc, sort_keys=True))
"""


def bellek_siniri_dene(python=None):
    """Çekirdeğin bellek sınırı çağrısını ayrı bir süreçte dener; her yol için sonuç ya da errno döner."""
    try:
        p = subprocess.run([python or sys.executable, "-I", "-c", BELLEK_DENEME], capture_output=True,
                           text=True, timeout=20)
        return json.loads(p.stdout) if p.returncode == 0 else {"hata": (p.stderr or "")[-300:]}
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        return {"hata": f"{type(exc).__name__}: {exc}"}


def on_kosullar():
    """doktor için macOS ön koşulları: (ad, tamam, ayrıntı, çözüm)."""
    import platform
    surum = platform.mac_ver()[0]
    return [
        ("sandbox_exec", os.access(SANDBOX_EXEC, os.X_OK), SANDBOX_EXEC if os.access(SANDBOX_EXEC, os.X_OK)
         else "bulunamadı", "macOS'un Seatbelt aracı /usr/bin/sandbox-exec gerekir (macOS 11 ve sonrası)."),
        ("macos_surumu", bool(surum), surum or "okunamadı", "macOS sürümü okunamadı."),
        ("gecici_taban", os.path.isdir(TABAN), TABAN, f"{TABAN} dizini gerekir."),
        _bellek_kosulu(),
    ]


def _bellek_kosulu():
    sonuc = bellek_siniri_dene()
    return ("bellek_siniri", sonuc.get("ozellik_7") == "tamam", json.dumps(sonuc, ensure_ascii=False),
            "Çekirdeğin süreç başına bellek sınırı (memorystatus_control) kurulamıyor; yönetici olarak çalıştırın.")
