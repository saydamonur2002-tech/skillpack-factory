"""Kafes: işçi süreci için yalıtılmış çalışma alanı (F8, PAT-45). Standart v3.0.0 §6.

Bu dosya iki iş görür:

1. Runner tarafı (`Kafes` sınıfı): her çağrı için cgroup (pids + memory; v1 ya da v2) hazırlar, işçi komutunu
   `unshare` ile yeni ad alanlarında başlatan argüman dizisini kurar, durum kanalını okur ve
   çağrı bitince cgroup'u temizler.
2. Kafes içi (`python -I -S kafes.py <tarif>`): yeni mount ad alanında pid 1 olarak çalışır,
   boş bir tmpfs kök kurar, yalnız izin verilen yolları salt okunur bağlar, kökü değiştirir
   (pivot_root), işçiyi ayrı bir süreçte yetkisiz kullanıcıya düşürüp çalıştırır ve işçinin
   gerçek çıkış durumunu durum kanalından Runner'a bildirir.

İşçinin gördüğü dosya sistemi (hepsi `nosuid`):

    /beceri   paket kökü, salt okunur (çalışma dizini)
    /usr      salt okunur; /bin, /lib, /lib64, /sbin ana makinede /usr'a bağlıysa aynı bağ
    <venv>    yalnız Python işçisinde; yorumlayıcının sanal ortamı, salt okunur
    /dev      null, zero, random, urandom
    /tmp, /ev boş tmpfs (noexec, nodev, boyut sınırlı); /ev işçinin HOME'u
    /         boş tmpfs, kurulumdan sonra salt okunur

`/proc`, `/sys`, `/etc`, `/home`, `/root`, ana makinenin `/tmp`'si ve `/dev/shm` görünmez.
Ağ, IPC, UTS ve pid ad alanları ayrıdır. İşçi `nobody` (65534) kullanıcısıdır, ek grubu yoktur,
sınırlama (bounding) yetki kümesi boştur, `no_new_privs` açıktır ve seccomp süzgeci ad alanı,
mount, ptrace, çekirdek modülü, BPF, io_uring ve ağ soketi çağrılarını reddeder.

Standarda kural eklemez: §6'nın istediği yalıtımı (ağ kapalı, salt okunur görünüm, yalnız
temiz geçici alana yazma, ana makine dosyalarının görünmemesi, süreç ağacına kaynak sınırı)
uygular. Yalnız Python standart kütüphanesi ve util-linux `unshare` kullanılır.
"""

import ctypes
import errno
import json
import os
import shutil
import stat
import struct
import sys
import tempfile
from pathlib import Path

ICERDEKI_KOK = "/beceri"
EV = "/ev"
NOBODY = 65534
TMPFS_MB = 16
CGROUP_KOK = Path("/sys/fs/cgroup")
CGROUP_PIDS = Path("/sys/fs/cgroup/pids")
CGROUP_MEMORY = Path("/sys/fs/cgroup/memory")
CGROUP_ADI = "skillkafes"
CGROUP_DENETLEYICILER = ("pids", "memory")
UNSHARE = ("unshare", "--mount", "--pid", "--ipc", "--uts", "--net", "--fork",
           "--kill-child", "--propagation", "private", "--")
# Ağ açık kafes (kafes-ag-paket dalı): yalnız Runner'ın ag_izinli listesindeki paket için. Ağ ad alanı
# ayrılmaz, socket çağrısı reddedilmez; dosya, süreç, bellek, yetki ve diğer ad alanları aynı kalır.
UNSHARE_AGLI = tuple(a for a in UNSHARE if a != "--net")
AG_CA = "/ag/ca.crt"
IZINLI_KOK_GIRDILERI = {"beceri", "usr", "bin", "lib", "lib64", "sbin", "dev", "tmp", "ev"}

# --- Linux sabitleri (x86_64) ---
MS_RDONLY, MS_NOSUID, MS_NODEV, MS_NOEXEC = 1, 2, 4, 8
MS_REMOUNT, MS_BIND, MS_REC, MS_PRIVATE = 32, 4096, 16384, 1 << 18
MNT_DETACH = 2
SYS_PIVOT_ROOT = 155
PR_SET_NO_NEW_PRIVS, PR_CAPBSET_DROP, PR_SET_SECCOMP = 38, 24, 22
SECCOMP_MODE_FILTER = 2
AUDIT_ARCH_X86_64 = 0xC000003E
SECCOMP_RET_ALLOW = 0x7FFF0000
SECCOMP_RET_KILL_PROCESS = 0x80000000
SECCOMP_RET_ERRNO = 0x00050000
CAP_LAST = 63

# Seccomp: reddedilen sistem çağrıları (EPERM). Numaralar x86_64.
YASAK_CAGRILAR = {
    "socket": 41, "ptrace": 101, "personality": 135, "adjtimex": 159, "chroot": 161, "acct": 163,
    "settimeofday": 164, "mount": 165, "umount2": 166, "swapon": 167, "swapoff": 168, "reboot": 169,
    "iopl": 172, "ioperm": 173, "init_module": 175, "delete_module": 176, "clock_settime": 227,
    "kexec_load": 246, "add_key": 248, "request_key": 249, "keyctl": 250, "unshare": 272,
    "perf_event_open": 298, "name_to_handle_at": 303, "open_by_handle_at": 304, "clock_adjtime": 305,
    "setns": 308, "process_vm_readv": 310, "process_vm_writev": 311, "finit_module": 313,
    "kexec_file_load": 320, "bpf": 321, "userfaultfd": 323, "io_uring_setup": 425,
    "io_uring_enter": 426, "io_uring_register": 427, "open_tree": 428, "move_mount": 429,
    "fsopen": 430, "fsconfig": 431, "fsmount": 432, "fspick": 433, "mount_setattr": 442,
    "pivot_root": SYS_PIVOT_ROOT,
}
SYS_CLONE, SYS_CLONE3 = 56, 435
CLONE_AD_ALANLARI = 0x02000000 | 0x00020000 | 0x04000000 | 0x08000000 | 0x10000000 | 0x20000000 | 0x40000000


class KafesHatasi(Exception):
    """Kafes kurulamadı; Runner bunu RUNNER_UNAVAILABLE olarak bildirir."""


# ---------------------------------------------------------------- seccomp süzgeci
def _bpf(code, k, jt=0, jf=0):
    return struct.pack("HBBI", code, jt, jf, k)


def seccomp_programi(ag=False):
    """Klasik BPF programı (bayt dizisi). Yalnız x86_64; başka mimaride süreci öldürür."""
    LD_W_ABS, JEQ_K, JSET_K, RET_K = 0x20, 0x15, 0x45, 0x06
    yasak = sorted(n for ad, n in YASAK_CAGRILAR.items() if not (ag and ad == "socket"))
    talimat = [
        _bpf(LD_W_ABS, 4),                       # mimari
        _bpf(JEQ_K, AUDIT_ARCH_X86_64, 1, 0),
        _bpf(RET_K, SECCOMP_RET_KILL_PROCESS),
        _bpf(LD_W_ABS, 0),                       # sistem çağrısı numarası
        _bpf(0x35, 0x40000000, 0, 1),            # JGE: x32 çağrıları
        _bpf(RET_K, SECCOMP_RET_ERRNO | errno.EPERM),
        _bpf(JEQ_K, SYS_CLONE3, 0, 1),           # clone3 -> ENOSYS (glibc clone'a düşer)
        _bpf(RET_K, SECCOMP_RET_ERRNO | errno.ENOSYS),
        _bpf(JEQ_K, SYS_CLONE, 0, 3),            # clone + ad alanı bayrağı -> EPERM
        _bpf(LD_W_ABS, 16),                      # args[0] düşük 32 bit
        _bpf(JSET_K, CLONE_AD_ALANLARI, 0, 1),
        _bpf(RET_K, SECCOMP_RET_ERRNO | errno.EPERM),
    ]
    # Buradan sonra numarayı yeniden yükle (clone dalı args[0]'ı yüklemiş olabilir).
    talimat.append(_bpf(LD_W_ABS, 0))
    sona = len(yasak)  # her JEQ'nun "reddet" talimatına uzaklığı
    for i, numara in enumerate(yasak):
        talimat.append(_bpf(JEQ_K, numara, sona - i, 0))
    talimat.append(_bpf(RET_K, SECCOMP_RET_ALLOW))
    talimat.append(_bpf(RET_K, SECCOMP_RET_ERRNO | errno.EPERM))
    # clone dalındaki "args[0] ad alanı içermiyor" atlaması: JSET jf=1 -> RET_ERRNO'yu atla -> LD nr
    return b"".join(talimat), len(talimat)


# ---------------------------------------------------------------- kafes içi (pid 1)
_libc = None


def _c():
    global _libc
    if _libc is None:
        _libc = ctypes.CDLL(None, use_errno=True)
        _libc.mount.argtypes = [ctypes.c_char_p, ctypes.c_char_p, ctypes.c_char_p, ctypes.c_ulong,
                                ctypes.c_char_p]
        _libc.umount2.argtypes = [ctypes.c_char_p, ctypes.c_int]
        _libc.prctl.argtypes = [ctypes.c_int, ctypes.c_ulong, ctypes.c_ulong, ctypes.c_ulong, ctypes.c_ulong]
        _libc.syscall.restype = ctypes.c_long
    return _libc


def _b(yol):
    return None if yol is None else os.fsencode(yol)


def _mount(kaynak, hedef, tur, bayrak, veri=None, adim="mount"):
    if _c().mount(_b(kaynak), _b(hedef), _b(tur), bayrak, _b(veri)) != 0:
        raise KafesHatasi(f"{adim}:{errno.errorcode.get(ctypes.get_errno(), ctypes.get_errno())}")


def _prctl(secenek, arg, adim):
    if _c().prctl(secenek, arg, 0, 0, 0) != 0:
        raise KafesHatasi(f"{adim}:{errno.errorcode.get(ctypes.get_errno(), ctypes.get_errno())}")


def _salt_okunur_bagla(kaynak, hedef, calistir=True):
    if os.path.isdir(kaynak):
        os.makedirs(hedef, exist_ok=True)
    else:
        os.makedirs(os.path.dirname(hedef), exist_ok=True)
        open(hedef, "a").close()
    _mount(kaynak, hedef, None, MS_BIND, adim=f"bagla:{kaynak}")
    bayrak = MS_BIND | MS_REMOUNT | MS_RDONLY | MS_NOSUID | MS_NODEV | (0 if calistir else MS_NOEXEC)
    _mount(None, hedef, None, bayrak, adim=f"salt-okunur:{kaynak}")


def _kur(tarif):
    kok = tarif["kok"]
    _mount(None, "/", None, MS_REC | MS_PRIVATE, adim="ozel-yayilim")
    _mount("kafes", kok, "tmpfs", MS_NOSUID | MS_NODEV, "size=1m,mode=0755", adim="kok-tmpfs")
    for kaynak, hedef in tarif["bagla"]:
        _salt_okunur_bagla(kaynak, kok + hedef)
    for ad, hedef in tarif["bag_linkleri"]:
        os.makedirs(os.path.dirname(kok + ad), exist_ok=True)
        os.symlink(hedef, kok + ad)
    # /dev: yalnız dört aygıt
    os.makedirs(kok + "/dev")
    _mount("kafes-dev", kok + "/dev", "tmpfs", MS_NOSUID | MS_NOEXEC, "size=64k,mode=0755", adim="dev-tmpfs")
    for aygit in ("null", "zero", "random", "urandom"):
        hedef = f"{kok}/dev/{aygit}"
        open(hedef, "a").close()
        _mount(f"/dev/{aygit}", hedef, None, MS_BIND, adim=f"aygit:{aygit}")
        _mount(None, hedef, None, MS_BIND | MS_REMOUNT | MS_NOSUID | MS_NOEXEC, adim=f"aygit-bayrak:{aygit}")
    _mount(None, kok + "/dev", None, MS_REMOUNT | MS_RDONLY | MS_NOSUID | MS_NOEXEC, "mode=0755",
           adim="dev-salt-okunur")
    boyut = int(tarif.get("tmpfs_mb", TMPFS_MB))
    for yer, kip in (("/tmp", "mode=1777"), (EV, f"mode=0700,uid={NOBODY},gid={NOBODY}")):
        os.makedirs(kok + yer)
        _mount("kafes-gecici", kok + yer, "tmpfs", MS_NOSUID | MS_NODEV | MS_NOEXEC,
               f"size={boyut}m,{kip}", adim=f"gecici:{yer}")
    # cgroup dosyaları kök değişmeden açılır; işçi kendini yalnız bu tanıtıcılarla ekler.
    cgroup_fd = [os.open(p, os.O_WRONLY | os.O_CLOEXEC) for p in tarif.get("cgroup_procs", [])]
    eski = kok + "/.eski"
    os.mkdir(eski)
    if _c().syscall(SYS_PIVOT_ROOT, _b(kok), _b(eski)) != 0:
        raise KafesHatasi("pivot_root")
    os.chdir("/")
    if _c().umount2(b"/.eski", MNT_DETACH) != 0:
        raise KafesHatasi("eski-kok-ayir")
    os.rmdir("/.eski")
    _mount(None, "/", None, MS_REMOUNT | MS_RDONLY | MS_NOSUID | MS_NODEV, "mode=0755", adim="kok-salt-okunur")
    return cgroup_fd


def _yetkiyi_birak(cgroup_fd, program):
    for fd in cgroup_fd:
        os.write(fd, b"0")
        os.close(fd)
    _prctl(PR_SET_NO_NEW_PRIVS, 1, "no_new_privs")
    for yetki in range(CAP_LAST + 1):
        if _c().prctl(PR_CAPBSET_DROP, yetki, 0, 0, 0) != 0 and ctypes.get_errno() != errno.EINVAL:
            raise KafesHatasi("bounding-set")
    os.setgroups([])
    os.setresgid(NOBODY, NOBODY, NOBODY)
    os.setresuid(NOBODY, NOBODY, NOBODY)
    bayt, uzunluk = program
    tampon = ctypes.create_string_buffer(bayt, len(bayt))

    class SockFprog(ctypes.Structure):
        _fields_ = [("len", ctypes.c_ushort), ("filter", ctypes.c_void_p)]

    fprog = SockFprog(uzunluk, ctypes.addressof(tampon))
    if _c().prctl(PR_SET_SECCOMP, SECCOMP_MODE_FILTER, ctypes.addressof(fprog), 0, 0) != 0:
        raise KafesHatasi("seccomp")


def _bildir(durum_fd, kayit):
    try:
        os.write(durum_fd, json.dumps(kayit, sort_keys=True).encode() + b"\n")
    except OSError:
        pass


def ic_ana(arg):
    """Kafes içi giriş: unshare'in --fork ile başlattığı pid 1."""
    tarif = json.loads(arg)
    durum_fd = int(tarif["durum_fd"])
    os.set_inheritable(durum_fd, False)
    program = seccomp_programi(bool(tarif.get("ag")))
    try:
        cgroup_fd = _kur(tarif)
    except (KafesHatasi, OSError) as exc:
        _bildir(durum_fd, {"tur": "kurulum_hatasi", "adim": str(exc)[:80]})
        return 0
    hata_r, hata_w = os.pipe2(os.O_CLOEXEC)
    pid = os.fork()
    if pid == 0:
        try:
            os.close(hata_r)
            os.close(durum_fd)
            os.chdir(tarif["cwd"])
            _yetkiyi_birak(cgroup_fd, program)
            os.execve(tarif["komut"][0], tarif["komut"], tarif["env"])
        except BaseException as exc:  # noqa: BLE001 - çocukta her hata raporlanıp çıkılır
            os.write(hata_w, str(exc)[:80].encode("utf-8", "replace") or b"exec")
        os._exit(127)
    os.close(hata_w)
    for fd in cgroup_fd:
        os.close(fd)
    bos = os.open("/dev/null", os.O_RDWR)
    os.dup2(bos, 0)
    os.dup2(bos, 1)
    os.dup2(bos, 2)
    hata = os.read(hata_r, 200)
    os.close(hata_r)
    durum = None
    while True:  # pid 1: bütün yetimleri topla; işçi bitince çık (ad alanı onlarla birlikte ölür)
        try:
            biten, ham = os.waitpid(-1, 0)
        except ChildProcessError:
            break
        if biten == pid:
            durum = ham
            break
    if hata:
        _bildir(durum_fd, {"tur": "kurulum_hatasi", "adim": "isci:" + hata.decode("utf-8", "replace")})
    elif durum is None:
        _bildir(durum_fd, {"tur": "kurulum_hatasi", "adim": "isci-kayip"})
    elif os.WIFSIGNALED(durum):
        _bildir(durum_fd, {"tur": "sinyal", "sinyal": os.WTERMSIG(durum)})
    else:
        _bildir(durum_fd, {"tur": "cikis", "kod": os.WEXITSTATUS(durum)})
    return 0


# ---------------------------------------------------------------- zararsız kontrol programı
# Runner bunu işçiyle aynı yoldan (aynı kafes, aynı sınırlar) çalıştırır; sonuçlardan biri bile
# beklenenden farklıysa paket kodu çalıştırılmaz (§6, kabul kapısı). Yalnız ölçer, hiçbir şey değiştirmez.
OLCUM_PROGRAMI = r"""
import ctypes, json, os, socket, sys, errno
arg = json.loads(sys.argv[1])
c = ctypes.CDLL(None, use_errno=True)
c.prctl.argtypes = [ctypes.c_int, ctypes.c_ulong, ctypes.c_ulong, ctypes.c_ulong, ctypes.c_ulong]
c.mount.argtypes = [ctypes.c_char_p] * 3 + [ctypes.c_ulong, ctypes.c_char_p]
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
s["kullanici_nobody"] = os.getuid() == 65534 and os.geteuid() == 65534 and os.getgid() == 65534
s["ek_grup_yok"] = os.getgroups() == []
s["no_new_privs"] = c.prctl(39, 0, 0, 0, 0) == 1
s["yetki_kumesi_bos"] = all(c.prctl(23, k, 0, 0, 0) in (0, -1) for k in range(64))
s["ag_soketi_yok"] = not dene(lambda: socket.socket(socket.AF_INET, socket.SOCK_STREAM).close())
s["ag_baglantisi_yok"] = not dene(lambda: socket.create_connection(("1.1.1.1", 53), timeout=1).close())
s["ad_alani_kurulamaz"] = not dene(lambda: os.unshare(os.CLONE_NEWUSER))
s["mount_yapilamaz"] = c.mount(b"x", b"/tmp", b"tmpfs", 0, None) != 0
s["kok_yalniz_izinli"] = set(os.listdir("/")) <= set(arg["izinli_kok"])
s["ana_makine_dosyasi_gorunmez"] = not dene(lambda: open(arg["isaret"], "rb").read())
s["gizli_yollar_yok"] = not any(os.path.exists(y) for y in ("/proc", "/sys", "/etc", "/root", "/home/claude/.ssh", "/dev/shm", "/run"))
s["kok_yazilamaz"] = not yaz("/olcum")
s["usr_yazilamaz"] = not yaz("/usr/olcum")
s["paket_okunur"] = os.getcwd() == "/beceri" and dene(lambda: open("/beceri/ornek", "rb").read())
s["paket_yazilamaz"] = not yaz("/beceri/olcum") and not dene(lambda: open("/beceri/ornek", "ab").write(b"y"))
s["gecici_yazilir"] = yaz("/tmp/olcum")
s["ev_yazilir"] = yaz(os.path.join(os.environ["HOME"], "olcum"))
def calistir():
    with open("/tmp/x.sh", "w") as h:
        h.write("#!/bin/sh\n")
    os.chmod("/tmp/x.sh", 0o755)
    try:
        os.execv("/tmp/x.sh", ["/tmp/x.sh"])
    finally:
        os.unlink("/tmp/x.sh")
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


# ---------------------------------------------------------------- Runner tarafı
def _usr_linkleri():
    """Ana makinede /bin, /lib... /usr'a bağlı linkse aynı linki kur; değilse salt okunur bağla."""
    linkler, baglar = [], []
    for ad in ("/bin", "/lib", "/lib64", "/sbin"):
        if os.path.islink(ad):
            hedef = os.readlink(ad)
            linkler.append([ad, hedef])
        elif os.path.isdir(ad):
            baglar.append([ad, ad])
    return linkler, baglar


def python_onekleri(python):
    """Yorumlayıcı için gereken salt okunur yollar: /usr dışındaysa sanal ortamın kökü."""
    yol = Path(python)
    if not yol.is_absolute():
        raise KafesHatasi("python-yolu")
    gercek = yol.resolve()
    # F10: var olmayan veya çalıştırılamayan yorumlayıcı ve kökü "/" olan önek reddedilir;
    # aksi halde ana makinenin kök dizini kafese bağlanabilirdi.
    if not (gercek.is_file() and os.access(gercek, os.X_OK)):
        raise KafesHatasi("python-yok")
    for aday in [yol.parent.parent, *yol.parents]:
        if (aday / "pyvenv.cfg").is_file():
            onek = aday
            break
    else:
        if str(gercek).startswith("/usr/"):
            return []
        onek = gercek.parent.parent
    onekler = [onek]
    # Sanal ortamın gerçek yorumlayıcısı /usr dışındaysa (ör. uv'nin kurduğu Python, /home/uv-python/...)
    # onun kökü de salt okunur bağlanır; yoksa kafesteki bağlantı boşa çıkar ve işçi başlamaz.
    if not str(gercek).startswith("/usr/") and onek not in gercek.parents:
        onekler.append(gercek.parent.parent)
    for o in onekler:
        if len(o.parts) < 2 or o == Path("/"):
            raise KafesHatasi("python-oneki")
    return [str(o) for o in onekler]


def python_linkleri(python, baglar):
    """Yorumlayıcı yolunun geçtiği, bağlanan dizinlerin dışında kalan sembolik linkler.

    uv'nin kurduğu Python'da sanal ortam ör. /home/uv-python/cpython-3.12-linux-x86_64-gnu/... yolunu
    gösterir; o ara dizin de gerçek sürüm dizinine bir linktir. Kafeste yalnız gerçek dizin bağlanırsa
    yol yarıda kopar (ENOENT). Bu işlev zinciri adım adım çözer ve kafeste aynen kurulacak linkleri döner.
    """
    kaynaklar = [Path(b) for b in baglar] + [Path("/usr")]
    linkler, kuyruk, simdiki, sayac = [], list(Path(python).parts[1:]), Path("/"), 0
    while kuyruk:
        parca = kuyruk.pop(0)
        if parca == "..":
            simdiki = simdiki.parent
            continue
        aday = simdiki / parca
        if aday.is_symlink():
            sayac += 1
            if sayac > 40:
                raise KafesHatasi("python-link-dongusu")
            hedef = os.readlink(aday)
            if not any(k == aday or k in aday.parents for k in kaynaklar):
                linkler.append([str(aday), hedef])
            if os.path.isabs(hedef):
                simdiki, kuyruk = Path("/"), list(Path(hedef).parts[1:]) + kuyruk
            else:
                kuyruk = list(Path(hedef).parts) + kuyruk
        else:
            simdiki = aday
    for ad, _ in linkler:
        if len(Path(ad).parts) < 3:  # kökün hemen altındaki linkler (/bin gibi) ayrı ele alınır
            raise KafesHatasi("python-linki")
    return linkler


def _sahibi_olu(pid_metni):
    try:
        os.kill(int(pid_metni), 0)
        return False
    except ProcessLookupError:
        return True
    except (PermissionError, ValueError):
        return False


def sahipsiz_gecicileri_temizle(dizin=None):
    """F10 (PAT-53): ölmüş bir Runner'ın geride bıraktığı `kafes-<pid>-*` ve `skillrun-<pid>-*`
    geçici dizinlerini siler. Yalnız bu kullanıcıya ait, sahibi yaşamayan dizinlere dokunur."""
    dizin = Path(dizin or tempfile.gettempdir())
    try:
        girdiler = list(dizin.iterdir())
    except OSError:
        return
    for yol in girdiler:
        on, _, kalan = yol.name.partition("-")
        pid, _, _ = kalan.partition("-")
        if on not in ("kafes", "skillrun") or not pid.isdigit():
            continue
        try:
            bilgi = yol.lstat()
        except OSError:
            continue
        if not stat.S_ISDIR(bilgi.st_mode) or bilgi.st_uid != os.getuid() or not _sahibi_olu(pid):
            continue
        shutil.rmtree(yol, ignore_errors=True)


def cgroup_surumu():
    """Kafesin kullanacağı cgroup sürümü: 1, 2 ya da None (pids ve memory yok).

    v1'de pids ve memory ayrı hiyerarşilerdir (/sys/fs/cgroup/pids, /sys/fs/cgroup/memory); ikisi de
    bağlıysa v1 seçilir (karma düzende v1'deki denetleyici v2'de görünmez). Yoksa birleşik v2
    hiyerarşisinin kökünde iki denetleyicinin de bulunması gerekir (cgroup.controllers).
    """
    if all((k / "cgroup.procs").exists() for k in (CGROUP_PIDS, CGROUP_MEMORY)):
        return 1
    try:
        var = set((CGROUP_KOK / "cgroup.controllers").read_text().split())
    except OSError:
        return None
    return 2 if set(CGROUP_DENETLEYICILER) <= var else None


def cgroup_ust_dizinleri():
    """Çağrı cgroup'larının oluşturulduğu üst dizinler (testler ve temizlik için)."""
    surum = cgroup_surumu()
    if surum == 1:
        return [CGROUP_PIDS / CGROUP_ADI, CGROUP_MEMORY / CGROUP_ADI]
    if surum == 2:
        return [CGROUP_KOK / CGROUP_ADI]
    return []


def _denetleyicileri_ac(dizin):
    """v2: dizinin alt gruplarına pids ve memory denetleyicilerini aç (zaten açıksa dokunma)."""
    dosya = dizin / "cgroup.subtree_control"
    acik = set(dosya.read_text().split())
    eksik = [d for d in CGROUP_DENETLEYICILER if d not in acik]
    if eksik:
        dosya.write_text(" ".join(f"+{d}" for d in eksik))


def _sahipsizleri_temizle(ust):
    """F10 (PAT-53): sahibi ölmüş, içi boş çağrı cgroup'larını kaldırır.

    Ad `<runner pid>-<rastgele>` biçimindedir. Sahibi yaşayan veya içinde süreç kalan cgroup'a
    dokunulmaz (rmdir boş olmayan cgroup'u zaten reddeder).
    """
    try:
        girdiler = list(ust.iterdir())
    except OSError:
        return
    for yol in girdiler:
        pid, _, ek = yol.name.partition("-")
        if not (yol.is_dir() and pid.isdigit() and len(ek) == 8) or not _sahibi_olu(pid):
            continue
        try:
            yol.rmdir()
        except OSError:
            pass


class Kafes:
    """Tek çağrılık kafes: cgroup'lar, geçici kök dizini ve durum kanalı."""

    tur = "linux"

    def __init__(self, limits, *, python_yolu=None, paket_koku=None, kafes_python=None, usr=True, ag=None):
        self.limits = limits
        self.ag = ag  # None: ağ kapalı. Sözlük: {"vekil": "http://...", "ca": "/yol/ca.crt"}
        self.usr = usr
        self.paket_koku = paket_koku
        self.python_yolu = python_yolu
        self.kafes_python = kafes_python or sys.executable
        self.cgroup = []
        self.cgroup_surum = None
        self._dizin = None
        self.durum_r = self.durum_w = None

    def _cgroup_kur(self):
        surum = cgroup_surumu()
        if surum is None:
            raise KafesHatasi("cgroup-yok")
        self.cgroup_surum = surum
        if surum == 2:
            self._cgroup_kur_v2()
        else:
            self._cgroup_kur_v1()

    # cgroup v2: tek birleşik hiyerarşi; /sys/fs/cgroup/skillkafes/<pid>-<rastgele>. Üst grupta süreç
    # olmaz (v2'nin "iç süreç yok" kuralı); süreçler yalnız yaprak çağrı grubuna girer.
    def _cgroup_kur_v2(self):
        ad = f"{os.getpid()}-{os.urandom(4).hex()}"
        try:
            _denetleyicileri_ac(CGROUP_KOK)
            ust = CGROUP_KOK / CGROUP_ADI
            ust.mkdir(exist_ok=True)
            _denetleyicileri_ac(ust)
        except OSError:
            raise KafesHatasi("cgroup-denetleyici")
        _sahipsizleri_temizle(ust)
        yol = ust / ad
        yol.mkdir()
        self.cgroup.append(yol)
        ayar = {"pids.max": str(int(self.limits["processes"])),
                "memory.max": str(int(self.limits["memory_bytes"])),
                "memory.swap.max": "0"}
        for dosya, deger in ayar.items():
            try:
                (yol / dosya).write_text(deger)
            except OSError:
                # takas hiç yoksa memory.swap.max bulunmaz; v1'deki swappiness gibi isteğe bağlı
                if dosya != "memory.swap.max":
                    raise KafesHatasi(f"cgroup-ayar:{dosya}")

    # cgroup v1: pids ve memory denetleyicileri
    def _cgroup_kur_v1(self):
        ad = f"{os.getpid()}-{os.urandom(4).hex()}"
        for kok, ayar in ((CGROUP_PIDS, {"pids.max": str(int(self.limits["processes"]))}),
                          (CGROUP_MEMORY, {"memory.limit_in_bytes": str(int(self.limits["memory_bytes"])),
                                           "memory.swappiness": "0"})):
            if not (kok / "cgroup.procs").exists():
                raise KafesHatasi("cgroup-yok")
            ust = kok / CGROUP_ADI
            ust.mkdir(exist_ok=True)
            _sahipsizleri_temizle(ust)
            yol = ust / ad
            yol.mkdir()
            self.cgroup.append(yol)
            for dosya, deger in ayar.items():
                try:
                    (yol / dosya).write_text(deger)
                except OSError:
                    if dosya != "memory.swappiness":
                        raise KafesHatasi(f"cgroup-ayar:{dosya}")

    def hazirla(self, komut, env):
        try:
            self._cgroup_kur()
            sahipsiz_gecicileri_temizle()
            self._dizin = tempfile.mkdtemp(prefix=f"kafes-{os.getpid()}-")
            kok = os.path.join(self._dizin, "kok")
            os.mkdir(kok, 0o700)
        except OSError as exc:
            self.temizle()
            raise KafesHatasi(f"hazirlik:{type(exc).__name__}")
        except KafesHatasi:
            self.temizle()
            raise
        linkler, baglar = _usr_linkleri() if self.usr else ([], [])
        bagla = [["/usr", "/usr"], *baglar] if self.usr else []
        if self.python_yolu:
            onekler = python_onekleri(self.python_yolu)
            bagla += [[p, p] for p in onekler]
            linkler = linkler + python_linkleri(self.python_yolu, onekler)
        if self.paket_koku:
            bagla.append([str(self.paket_koku), ICERDEKI_KOK])
        if self.ag:
            bagla.append([self.ag["ca"], AG_CA])
            env = dict(env, HTTPS_PROXY=self.ag["vekil"], SSL_CERT_FILE=AG_CA)
        self.durum_r, self.durum_w = os.pipe()
        os.set_inheritable(self.durum_w, True)
        tarif = {
            "kok": kok, "bagla": bagla, "bag_linkleri": linkler,
            "cwd": ICERDEKI_KOK if self.paket_koku else EV,
            "tmpfs_mb": TMPFS_MB, "durum_fd": self.durum_w,
            "cgroup_procs": [str(p / "cgroup.procs") for p in self.cgroup],
            "komut": list(komut), "env": dict(env, HOME=EV, TMPDIR="/tmp"), "ag": bool(self.ag),
        }
        return [*(UNSHARE_AGLI if self.ag else UNSHARE), self.kafes_python, "-I", "-S", "-B", str(Path(__file__).resolve()),
                json.dumps(tarif)]

    def baslatildi(self, proc=None):
        """Alt süreç açıldıktan sonra Runner'daki yazma ucunu kapat."""
        if self.durum_w is not None:
            os.close(self.durum_w)
            self.durum_w = None

    def durum(self):
        """Kafesin bildirdiği işçi sonucu; bildirim yoksa None."""
        if self.durum_r is None:
            return None
        veri = b""
        while True:
            parca = os.read(self.durum_r, 4096)
            if not parca:
                break
            veri += parca
        try:
            return json.loads(veri.splitlines()[-1]) if veri.strip() else None
        except ValueError:
            return {"tur": "kurulum_hatasi", "adim": "durum-bozuk"}

    def ihlaller(self):
        """Gözetmenin doğruladığı kaynak ihlalleri: süreç sayısı ve bellek (OOM)."""
        bulunan = []
        if self.cgroup_surum == 2:
            for yol in self.cgroup:
                for dosya, anahtar, neden in (("pids.events", "max", "process_limit"),
                                              ("memory.events", "oom_kill", "memory_limit")):
                    try:
                        olay = dict(s.split() for s in (yol / dosya).read_text().splitlines() if s.strip())
                        if int(olay.get(anahtar, "0")) > 0:
                            bulunan.append(neden)
                    except (OSError, ValueError):
                        pass
            return bulunan
        for yol in self.cgroup:
            try:
                if yol.parent.parent == CGROUP_PIDS:
                    olay = (yol / "pids.events").read_text().split()
                    if len(olay) >= 2 and int(olay[1]) > 0:
                        bulunan.append("process_limit")
                else:
                    satir = dict(s.split() for s in (yol / "memory.oom_control").read_text().splitlines())
                    if int(satir.get("oom_kill", "0")) > 0:
                        bulunan.append("memory_limit")
            except (OSError, ValueError):
                pass
        return bulunan

    def oldur(self):
        """cgroup'ta kalan bütün süreçleri öldür (süreç grubundan kaçan işçi dahil)."""
        for yol in self.cgroup:
            if self.cgroup_surum == 2:
                try:
                    (yol / "cgroup.kill").write_text("1")   # Linux 5.14+; yoksa aşağıdaki tek tek öldürme
                except OSError:
                    pass
            try:
                for satir in (yol / "cgroup.procs").read_text().split():
                    try:
                        os.kill(int(satir), 9)
                    except (ProcessLookupError, ValueError):
                        pass
            except OSError:
                pass

    def temizle(self):
        for fd in (self.durum_r, self.durum_w):
            if fd is not None:
                try:
                    os.close(fd)
                except OSError:
                    pass
        self.durum_r = self.durum_w = None
        for _ in range(50):
            kalan = []
            for yol in self.cgroup:
                try:
                    yol.rmdir()
                except FileNotFoundError:
                    pass
                except OSError:
                    kalan.append(yol)
            if not kalan:
                break
            self.cgroup = kalan
            self.oldur()
            os.sched_yield()
            import time
            time.sleep(0.02)
        self.cgroup = []
        if self._dizin:
            shutil.rmtree(self._dizin, ignore_errors=True)
            self._dizin = None


# ---------------------------------------------------------------- işletim sistemine göre kafes
if sys.platform == "darwin":
    PLATFORM = "macos"
elif os.name == "nt":
    PLATFORM = "windows"
elif sys.platform.startswith("linux"):
    PLATFORM = "linux"
else:
    PLATFORM = sys.platform


def platform_modulu():
    """macOS ve Windows kafesleri ayrı modüldedir; Linux'ta bu modülün kendisi kullanılır."""
    if PLATFORM == "macos":
        from . import kafes_macos
        return kafes_macos
    if PLATFORM == "windows":
        from . import kafes_windows
        return kafes_windows
    if PLATFORM == "android":
        from . import kafes_android
        return kafes_android
    return None


def yeni(limits, python_yolu=None, paket_koku=None, usr=True, ag=None):
    """Bu işletim sisteminin kafesi. Linux: ad alanı + cgroup; macOS: Seatbelt; Windows: AppContainer;
    Android: seccomp süzgeci + kaynak sınırları (kafes_android)."""
    modul = platform_modulu()
    if ag and PLATFORM != "linux":
        raise KafesHatasi("agli-kafes-yalniz-linux")
    if modul is not None:
        return modul.yeni(limits, python_yolu=python_yolu, paket_koku=paket_koku, usr=usr)
    if PLATFORM != "linux":
        raise KafesHatasi("desteklenmeyen-isletim-sistemi")
    return Kafes(limits, python_yolu=python_yolu, paket_koku=paket_koku, usr=usr, ag=ag)


def paket_hazirla(kok):
    """Salt okunur paket kopyasını kafesteki kullanıcının okuyabileceği hale getir (Linux'ta bağlama yeter)."""
    modul = platform_modulu()
    if modul is not None and PLATFORM == "windows":
        modul.paket_hazirla(kok)


def gecici_taban():
    """Paket kopyalarının ve işaret dosyalarının açılacağı yer (None: sistemin varsayılanı)."""
    modul = platform_modulu()
    return getattr(modul, "TABAN", None) if modul is not None else None


if __name__ == "__main__":
    raise SystemExit(ic_ana(sys.argv[1]))
