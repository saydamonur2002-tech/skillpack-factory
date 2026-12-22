"""Android kafesi: işçi süreci için yalıtım (Standart v3.0.0 §6; tarifname [0036], çalıştırıcı R4).

Linux kafesinin (kafes.py) Android karşılığıdır. Bir Android uygulaması kök değildir; ad alanı açamaz, dosya
sistemi bağlayamaz, cgroup yazamaz, kullanıcı değiştiremez. Yalıtım, uygulamanın kendi yetkisiyle kurulabilen
araçlarla kurulur; işçi başlatılmadan (fork ile exec arasında) uygulanır ve geri alınamaz:

* **seccomp süzgeci** (PR_SET_NO_NEW_PRIVS + SECCOMP_MODE_FILTER; x86_64 ve aarch64):
  - ağ: `socket`, `socketpair`, `io_uring_setup` reddedilir; işçi hiçbir soket açamaz.
  - süreç: `fork`, `vfork` ve iş parçacığı olmayan `clone` reddedilir, `clone3` ENOSYS verir; künyedeki
    `processes: 1` böyle sağlanır.
  - dosya: yalnız yazmak için açma, oluşturma, kırpma ya da ekleme bayrağı taşıyan `open`/`openat`/`creat` ve
    dosya sistemini değiştiren çağrılar (unlink, rename, mkdir, link, symlink, chmod, chown, truncate, mknod,
    xattr, utimens) reddedilir. Okuma-yazma açma (O_RDWR) reddedilemez: Android'in bağlayıcısı (linker64) her
    sürecin açılışında böyle bir açma yapar, reddedilince süreç çöker (emülatörde ölçüldü, 22 Aralık). Onun
    yerine: dosya boyutu sınırı 0'dır (RLIMIT_FSIZE), yani açılmış bir dosyaya tek bayt bile yazılamaz; dosyanın
    yazılabilir paylaşımlı belleğe eşlenmesi (mmap) de reddedilir.
  - öteki süreçler: `ptrace`, `process_vm_readv/writev`, `kill`, `mount`, `unshare`, `setns`, `bpf` reddedilir.
* **Kaynak sınırları**: işlemci süresi, dosya boyutu 0, çekirdek dökümü 0 (setrlimit). Bellek: gözetmen işçinin
  kullandığı belleği (/proc/<pid>/statm) 20 ms'de bir okur, künyedeki `memory_bytes` aşılırsa işçiyi öldürür ve
  ihlali bildirir. Adres alanı sınırı (RLIMIT_AS) konmaz: Android'in bellek ayırıcısı açılışta kullanmadığı
  büyük bir adres aralığı ayırır, sınır süreci daha başlamadan düşürür.
* **Süre**: wall_ms'i Runner uygular (süreç grubunu öldürür); gözetmen ölürse işçi de ölür (PDEATHSIG).

Linux kafesinden EKSİK kalanlar (bu ortamda uygulamanın yetkisiyle kurulamaz; ölçüm programı bunları
"sağlandı" diye bildirmez):

* İşçi, uygulamanın kendi dosyalarını (öteki paketler, hafıza kayıtları) OKUYABİLİR; başka uygulamaların
  dosyalarını Android'in kendi uygulama yalıtımı kapatır. Tarifnamedeki "dosya sistemini yalnız paket ve
  sabitlenmiş çalışma ortamı için görür" koşulu bu yüzden tam sağlanmaz.
* İşçi geçici alana da yazamaz (süzgeç yolu göremez; "yalnız geçici alana yazma" ayrımı yapılamaz). Geçici dosya
  isteyen paket Android'de çalışmaz.
* Kalan açık: işçi, uygulamanın yazılabilir bir dosyasını okuma-yazma açıp salt okunur paylaşımlı eşler ve eşlemeyi
  sonradan yazılabilir yaparsa (mprotect) dosyanın var olan baytlarını değiştirebilir. Paket kopyası, katalog ve
  hafıza dosyaları salt okunur kipte tutulduğu için bu yol onlara işlemez; uygulamanın öteki dosyalarına işler.
* İşçi uygulamayla aynı kullanıcıdır; bellek sınırı cgroup ile değil gözetmenin ölçümüyle uygulanır.

Ölçüm programı (`OLCUM_PROGRAMI`) uygulananların her birini kafesin içinden dener; biri bile tutmazsa Runner
paket kodunu çalıştırmaz (RUNNER_UNAVAILABLE).
"""

import ctypes
import errno
import os
import platform
import resource
import shutil
import signal
import struct
import subprocess
import tempfile
import threading
import time
from pathlib import Path

from .kafes import KafesHatasi  # tek hata türü; kafes.py bu modülü tembel yükler

# Paket kopyalarının ve işaret dosyalarının açılacağı yer: uygulamanın kendi geçici klasörü.
TABAN = os.environ.get("TMPDIR") or tempfile.gettempdir()

PR_SET_PDEATHSIG, PR_SET_SECCOMP, PR_SET_NO_NEW_PRIVS = 1, 22, 38
SECCOMP_MODE_FILTER = 2
SECCOMP_RET_KILL_PROCESS, SECCOMP_RET_ERRNO, SECCOMP_RET_ALLOW = 0x80000000, 0x00050000, 0x7FFF0000
CLONE_THREAD = 0x00010000
# open bayrakları (x86_64 ve aarch64'te aynı): O_WRONLY, O_CREAT, O_TRUNC, O_APPEND. O_RDWR (0o2) yok: modül açıklaması.
YAZMA_BAYRAKLARI = 0o1 | 0o100 | 0o1000 | 0o2000
PROT_WRITE, MAP_SHARED, MAP_ANONYMOUS = 0x2, 0x1, 0x20

# Mimari -> (AUDIT_ARCH, sistem çağrısı numaraları). Kaynak: çekirdeğin syscall_64.tbl ve asm-generic/unistd.h.
MIMARILER = {
    "x86_64": (0xC000003E, {
        "open": 2, "creat": 85, "openat": 257, "openat2": 437, "mmap": 9,
        "socket": 41, "socketpair": 53, "io_uring_setup": 425,
        "fork": 57, "vfork": 58, "clone": 56, "clone3": 435,
        "unlink": 87, "unlinkat": 263, "rename": 82, "renameat": 264, "renameat2": 316,
        "mkdir": 83, "mkdirat": 258, "rmdir": 84, "link": 86, "linkat": 265, "symlink": 88, "symlinkat": 266,
        "chmod": 90, "fchmod": 91, "fchmodat": 268, "fchmodat2": 452,
        "chown": 92, "fchown": 93, "lchown": 94, "fchownat": 260,
        "truncate": 76, "ftruncate": 77, "mknod": 133, "mknodat": 259,
        "setxattr": 188, "lsetxattr": 189, "fsetxattr": 190,
        "removexattr": 197, "lremovexattr": 198, "fremovexattr": 199,
        "utime": 132, "utimes": 235, "futimesat": 261, "utimensat": 280,
        "ptrace": 101, "kill": 62, "process_vm_readv": 310, "process_vm_writev": 311,
        "mount": 165, "umount2": 166, "unshare": 272, "setns": 308, "bpf": 321,
    }),
    "aarch64": (0xC00000B7, {
        "openat": 56, "openat2": 437, "mmap": 222,
        "socket": 198, "socketpair": 199, "io_uring_setup": 425,
        "clone": 220, "clone3": 435,
        "unlinkat": 35, "renameat": 38, "renameat2": 276,
        "mkdirat": 34, "linkat": 37, "symlinkat": 36,
        "fchmod": 52, "fchmodat": 53, "fchmodat2": 452, "fchownat": 54, "fchown": 55,
        "truncate": 45, "ftruncate": 46, "mknodat": 33,
        "setxattr": 5, "lsetxattr": 6, "fsetxattr": 7,
        "removexattr": 14, "lremovexattr": 15, "fremovexattr": 16,
        "utimensat": 88,
        "ptrace": 117, "kill": 129, "process_vm_readv": 270, "process_vm_writev": 271,
        "mount": 40, "umount2": 39, "unshare": 97, "setns": 268, "bpf": 280,
    }),
}
# Bayrağına bakılan çağrılar: ad -> bayrağın bulunduğu argümanın sırası.
BAYRAKLI = {"open": 1, "openat": 2}
# ENOSYS verilenler: bayrakları bir yapının içinde olduğu için süzgeç göremez; libc eski çağrıya düşer.
YOK_SAYILAN = ("clone3", "openat2")
OZEL = set(BAYRAKLI) | set(YOK_SAYILAN) | {"clone", "mmap"}


def _bpf(code, k, jt=0, jf=0):
    return struct.pack("HBBI", code, jt, jf, k)


def seccomp_programi(mimari=None, yalniz=None, maske=YAZMA_BAYRAKLARI, eylem=None):
    """Klasik BPF programı: (bayt dizisi, talimat sayısı). Bilinmeyen mimaride KafesHatasi.

    `yalniz`, `maske` ve `eylem` teşhis içindir (yalnız verilen çağrılar, yalnız verilen açma bayrakları, EPERM
    yerine başka bir seccomp eylemi); kafes hepsini varsayılanla kurar.
    """
    mimari = mimari or platform.machine()
    if mimari not in MIMARILER:
        raise KafesHatasi("mimari")
    denetim, no = MIMARILER[mimari]
    if yalniz is not None:
        no = {ad: n for ad, n in no.items() if ad in yalniz}
    LD, JEQ, JSET, JGE, RET = 0x20, 0x15, 0x45, 0x35, 0x06
    reddet = _bpf(RET, eylem if eylem is not None else SECCOMP_RET_ERRNO | errno.EPERM)
    t = [_bpf(LD, 4), _bpf(JEQ, denetim, 1, 0), _bpf(RET, SECCOMP_RET_KILL_PROCESS)]
    if mimari == "x86_64":  # x32 çağrıları
        t += [_bpf(LD, 0), _bpf(JGE, 0x40000000, 0, 1), reddet]
    for ad in YOK_SAYILAN:
        if ad in no:
            t += [_bpf(LD, 0), _bpf(JEQ, no[ad], 0, 1), _bpf(RET, SECCOMP_RET_ERRNO | errno.ENOSYS)]
    # clone: CLONE_THREAD yoksa (yeni süreç) reddet; iş parçacığı serbest.
    if "clone" in no:
        t += [_bpf(LD, 0), _bpf(JEQ, no["clone"], 0, 3), _bpf(LD, 16), _bpf(JSET, CLONE_THREAD, 1, 0), reddet]
    for ad, sira in sorted(BAYRAKLI.items()):
        if ad in no:
            t += [_bpf(LD, 0), _bpf(JEQ, no[ad], 0, 3), _bpf(LD, 16 + 8 * sira),
                  _bpf(JSET, maske, 0, 1), reddet]
    # mmap: dosyanın (anonim değil) paylaşımlı ve yazılabilir eşlenmesi reddedilir.
    if "mmap" in no:
        t += [_bpf(LD, 0), _bpf(JEQ, no["mmap"], 0, 6), _bpf(LD, 16 + 8 * 3), _bpf(JSET, MAP_ANONYMOUS, 4, 0),
              _bpf(JSET, MAP_SHARED, 0, 3), _bpf(LD, 16 + 8 * 2), _bpf(JSET, PROT_WRITE, 0, 1), reddet]
    for ad in sorted(set(no) - OZEL):
        t += [_bpf(LD, 0), _bpf(JEQ, no[ad], 0, 1), reddet]
    t.append(_bpf(RET, SECCOMP_RET_ALLOW))
    return b"".join(t), len(t)


class _SockFprog(ctypes.Structure):
    _fields_ = [("len", ctypes.c_ushort), ("filter", ctypes.c_void_p)]


def paket_hazirla(kok):
    """Paket kopyası Runner'ın yaptığı gibi salt okunur kalır; ek iş yok."""


class AndroidKafes:
    tur = "android"

    def __init__(self, limits, python_yolu=None, paket_koku=None, usr=True):
        self.limits = dict(limits)
        self.python_yolu = python_yolu
        self.paket_koku = paket_koku
        self._dizin = None
        self.proc = None
        self.env = None
        self.cwd = None
        self._ihlal = []

    def hazirla(self, komut, env):
        seccomp_programi()  # mimari desteklenmiyorsa burada düşer
        try:
            self._dizin = tempfile.mkdtemp(prefix=f"kafes-{os.getpid()}-", dir=TABAN)
            gecici, ev = os.path.join(self._dizin, "tmp"), os.path.join(self._dizin, "ev")
            os.mkdir(gecici, 0o700)
            os.mkdir(ev, 0o700)
        except OSError as exc:
            self.temizle()
            raise KafesHatasi(f"hazirlik:{type(exc).__name__}")
        # Yorumlayıcının kendisini bulması için gereken iki değişken dışında gözetmenin ortamı işçiye geçmez.
        self.env = dict(env, HOME=ev, TMPDIR=gecici + "/")
        for ad in ("LD_LIBRARY_PATH", "PYTHONHOME"):
            if os.environ.get(ad):
                self.env[ad] = os.environ[ad]
        self.cwd = str(Path(self.paket_koku).resolve()) if self.paket_koku else ev
        return list(komut)

    def _hazirlik_isi(self, limits):
        """fork ile exec arasında çalışır. ctypes nesneleri çatallanmadan önce, gözetmende kurulur."""
        bayt, uzunluk = seccomp_programi()
        tampon = ctypes.create_string_buffer(bayt, len(bayt))
        fprog = _SockFprog(uzunluk, ctypes.addressof(tampon))
        libc = ctypes.CDLL(None, use_errno=True)
        prctl = libc.prctl
        prctl.argtypes = [ctypes.c_int, ctypes.c_ulong, ctypes.c_ulong, ctypes.c_ulong, ctypes.c_ulong]
        ebeveyn = os.getpid()
        islemci = max(1, -(-int(limits.get("cpu_ms", 10000)) // 1000))

        def uygula():
            _ = tampon  # süzgecin baytları çocukta yaşamalı
            if prctl(PR_SET_PDEATHSIG, signal.SIGKILL, 0, 0, 0) != 0 or os.getppid() != ebeveyn:
                os._exit(127)
            os.setsid()
            resource.setrlimit(resource.RLIMIT_CPU, (islemci, islemci + 1))
            resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
            resource.setrlimit(resource.RLIMIT_FSIZE, (0, 0))
            if prctl(PR_SET_NO_NEW_PRIVS, 1, 0, 0, 0) != 0:
                os._exit(126)
            if prctl(PR_SET_SECCOMP, SECCOMP_MODE_FILTER, ctypes.addressof(fprog), 0, 0) != 0:
                os._exit(126)
        return uygula

    def baslat(self, komut, limits, stdin, stdout):
        return subprocess.Popen(komut, stdin=stdin, stdout=stdout, stderr=subprocess.DEVNULL, env=self.env,
                                cwd=self.cwd, close_fds=True, preexec_fn=self._hazirlik_isi(limits))

    def baslatildi(self, proc=None):
        self.proc = proc
        if proc is not None:
            threading.Thread(target=self._bellek_gozle, args=(proc,), daemon=True).start()

    def _bellek_gozle(self, proc):
        sinir = int(self.limits.get("memory_bytes", 268435456))
        sayfa = os.sysconf("SC_PAGE_SIZE")
        yol = f"/proc/{proc.pid}/statm"
        while proc.returncode is None:
            try:
                with open(yol) as h:
                    kullanilan = int(h.read().split()[1]) * sayfa
            except (OSError, ValueError, IndexError):
                return
            if kullanilan > sinir:
                self._ihlal.append("memory_limit")
                self.oldur()
                return
            time.sleep(0.02)

    def durum(self):
        if self.proc is None or self.proc.returncode is None:
            return None
        rc = self.proc.returncode
        if rc in (126, 127):  # süzgeç ya da sınır kurulamadı: işçi başlamadı
            return {"tur": "kurulum_hatasi", "kod": rc}
        if rc < 0:
            return {"tur": "sinyal", "sinyal": -rc}
        return {"tur": "cikis", "kod": rc}

    def ihlaller(self):
        return list(self._ihlal)  # süreç sınırını süzgeç, işlemciyi RLIMIT_CPU (SIGXCPU) uygular; bellek: gözetmen

    def kullanim(self):
        return None  # kullanım Runner'ın wait4'ünden gelir (runner._bekle)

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


# Kafesin içinden: uygulanan her şeyi dener. Reddedilen çağrı EPERM verir; var olmayan yol üzerinde denenen
# silme ve kip değiştirme, süzgeç yoksa ENOENT verir ve hiçbir dosyaya dokunmaz.
OLCUM_PROGRAMI = r"""
import ctypes, errno, json, os, socket, sys
arg = json.loads(sys.argv[1])
s = {}
def dene(f):
    try:
        f()
        return True
    except OSError:
        return False
def reddedilir(f):
    try:
        f()
    except PermissionError:
        return True
    except OSError:
        return False
    return False
def yaz(yol):
    def f():
        with open(yol, "w") as h:
            h.write("x")
    return dene(f)
libc = ctypes.CDLL(None, use_errno=True)
s["kok_degil"] = os.getuid() != 0 and os.geteuid() != 0
s["yeni_yetki_yok"] = libc.prctl(39, 0, 0, 0, 0) == 1
def suzgec():
    with open("/proc/self/status") as h:
        return any(x.split() == ["Seccomp:", "2"] for x in h)
s["suzgec_etkin"] = suzgec()
s["ag_soketi_yok"] = reddedilir(lambda: socket.socket(socket.AF_INET, socket.SOCK_STREAM).close())
s["ag_soketi6_yok"] = reddedilir(lambda: socket.socket(socket.AF_INET6, socket.SOCK_DGRAM).close())
s["yerel_soket_yok"] = reddedilir(lambda: socket.socket(socket.AF_UNIX, socket.SOCK_STREAM).close())
s["ag_baglantisi_yok"] = not dene(lambda: socket.create_connection(("1.1.1.1", 53), timeout=1).close())
s["paket_okunur"] = os.getcwd() == arg["paket"] and dene(lambda: open("ornek", "rb").read())
s["paket_yazilamaz"] = not yaz(os.path.join(arg["paket"], "olcum")) and not dene(lambda: open("ornek", "ab").write(b"y"))
s["gecici_yazilamaz"] = not yaz(os.path.join(os.environ["TMPDIR"], "olcum"))
s["ev_yazilamaz"] = not yaz(os.path.join(os.environ["HOME"], "olcum"))
def acik_dosyaya_yaz():
    with open(arg["isaret"], "r+b") as h:
        h.write(b"y")
        h.flush()
s["acik_dosyaya_yazilamaz"] = not dene(acik_dosyaya_yaz) and open(arg["isaret"], "rb").read() == bytes.fromhex(arg["isaret_icerigi"])
def esle():
    import mmap
    with open(arg["isaret"], "r+b") as h:
        mmap.mmap(h.fileno(), 0, access=mmap.ACCESS_WRITE).close()
s["yazilabilir_esleme_yok"] = reddedilir(esle)
yok = os.path.join(os.environ["TMPDIR"], "yok-" + str(os.getpid()))
s["silme_yok"] = reddedilir(lambda: os.unlink(yok))
s["kip_degismez"] = reddedilir(lambda: os.chmod(yok, 0o777))
s["klasor_acilamaz"] = reddedilir(lambda: os.mkdir(yok))
s["ad_degismez"] = reddedilir(lambda: os.rename(yok, yok + "-2"))
def catal():
    pid = os.fork()
    if pid == 0:
        os._exit(0)
    os.waitpid(pid, 0)
s["surec_siniri"] = reddedilir(catal)
s["oldurme_yok"] = reddedilir(lambda: os.kill(os.getppid(), 0))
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
    return {"deps": sorted(deps), "isaret": str(isaret), "isaret_icerigi": Path(isaret).read_bytes().hex(),
            "paket": str(Path(paket).resolve())}


def yeni(limits, python_yolu=None, paket_koku=None, usr=True):
    return AndroidKafes(limits, python_yolu=python_yolu, paket_koku=paket_koku, usr=usr)
