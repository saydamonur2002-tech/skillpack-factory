"""macOS kafesi: işçi süreci için yalıtılmış çalışma alanı (F0 / PAT-150, Standart v3.0.0 §6).

Linux kafesinin (kafes.py) macOS karşılığıdır; macOS'ta ad alanı ve cgroup yoktur, yalıtım işletim
sisteminin kendi araçlarıyla kurulur:

* **Seatbelt profili** (`/usr/bin/sandbox-exec`): varsayılan her şey yasak. İzin verilenler yalnız
  sistem kütüphaneleri (/usr/lib, /System), yorumlayıcının önekleri ve paket kökü için okuma; çağrıya
  özel geçici dizin ile ev dizini için yazma; yalnız yorumlayıcının kendisini çalıştırma. Ağ soketi,
  çatallanma (fork), dosya kipini değiştirme (chmod), Mach hizmetleri ve diğer her şey kapalıdır.
  macOS istisnası (`kok_adlari_gorunur`): kökteki adlar okunabilir, çünkü macOS'un yükleyicisi her
  programı açarken kökü okur. Kökün altındaki dizinlerin içi kapalı kalır (App Sandbox ile aynı yaklaşım).
* **Yetkisiz kullanıcı**: işçi `nobody` kullanıcısına ve grubuna düşürülür, ek grubu yoktur.
* **Süreç sayısı**: profil fork'u reddeder; künyedeki `processes: 1` böyle sağlanır.
* **Bellek ve işlemci**: sınır konmaz, ölçülür (Sydm'nin kararı, 11 Aralık: "bellek ve işlemciyi takip
  et ag kesmeyi de"). Runner işçinin işlemci süresini ve en yüksek belleğini wait4 ile okuyup koşu
  kaydına yazar. Süre aşımı (wall_ms) yine işçiyi durdurur; sonuç dönmezse çağrı TIMEOUT olur.

Ölçüm programı (`OLCUM_PROGRAMI`) bunların her birini kafesin içinden dener; biri bile tutmazsa
Runner paket kodunu çalıştırmaz (RUNNER_UNAVAILABLE). Gözetmen kök kullanıcı olmalıdır.
"""

import json
import os
import pwd
import resource
import shutil
import signal
import subprocess
import sys
import tempfile
from pathlib import Path

SANDBOX_EXEC = "/usr/bin/sandbox-exec"
TABAN = "/private/tmp"  # nobody'nin geçebildiği tek yaygın geçici kök; çağrı dizinleri 0711 açılır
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


def yol_zinciri(yol):
    """Bir yolu çözerken geçilen bütün sembolik linkler ve son gerçek yol.

    uv'nin sanal ortamındaki python, sürüm dizinine değil ara bir linke (ör. /opt/uv-python/
    cpython-3.12-macos-aarch64-none) gider. Seatbelt exec sırasında yolun her adımını denetler; yalnız son
    gerçek yola izin verilirse execvp EPERM ile düşer (sandbox-exec 71). Linux kafesindeki python_linkleri
    ile aynı çözüm: zinciri adım adım çöz, her linke izin ver.
    """
    linkler, kuyruk, simdiki, sayac = [], list(Path(yol).parts[1:]), Path("/"), 0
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
            linkler.append(str(aday))
            hedef = os.readlink(aday)
            if os.path.isabs(hedef):
                simdiki, kuyruk = Path("/"), list(Path(hedef).parts[1:]) + kuyruk
            else:
                kuyruk = list(Path(hedef).parts) + kuyruk
        else:
            simdiki = aday
    return linkler, str(simdiki)


def profil(okunur, yazilir, calistirilir):
    satirlar = [
        "(version 1)",
        "(deny default)",
        "(allow process-exec " + " ".join(f"(literal {_sbpl(p)})" for p in calistirilir) + ")",
        "(allow file-read* " + " ".join(f"(subpath {_sbpl(p)})" for p in (*SISTEM_OKUMA, *okunur, *yazilir)) + ")",
        "(allow file-read* " + " ".join(f"(literal {_sbpl(p)})" for p in AYGITLAR) + ")",
        # dyld, okunabilen kod dosyalarını (yorumlayıcı, sistem kitaplıkları, C eklentileri) yürütülebilir eşlemeli.
        "(allow file-map-executable " + " ".join(f"(subpath {_sbpl(p)})" for p in (*SISTEM_OKUMA, *okunur)) + ")",
        # macOS İSTİSNASI (kok_adlari_gorunur): kökün kendisi okunur, yani kökteki adlar listelenebilir; kökün
        # altındaki dizinlerin içi yine kapalıdır. macOS'un program yükleyicisi her programı açarken kökü okur:
        # yalnız künye izniyle python, /bin/echo ve /bin/ls açılışta SIGABRT ile düştü (080e29c, 1274603).
        # Apple'ın App Sandbox'ı da kökü okumaya izin verir, kullanıcı verisini kapatır. Beceri bir macOS
        # uygulaması gibi ele alınır (Onur, 13 Aralık). Yalnız (literal "/"): alt yollar kapsanmaz.
        "(allow file-read* (literal \"/\"))",
        # Çalıştırılan yollar ve zincirdeki linkler okunabilmeli: link okunamazsa exec yolu çözülemez (EPERM).
        "(allow file-read* " + " ".join(f"(literal {_sbpl(p)})" for p in calistirilir) + ")",
        "(allow file-read-metadata " + " ".join(f"(literal {_sbpl(p)})"
                                                for p in _atalar([*okunur, *yazilir, *calistirilir])) + ")",
        "(allow file-write-data " + " ".join(f"(literal {_sbpl(p)})" for p in ("/dev/null",)) + ")",
        "(allow file-write-create file-write-data file-write-unlink "
        + " ".join(f"(subpath {_sbpl(p)})" for p in yazilir) + ")",
        "(allow sysctl-read)",
        "(allow process-info* (target self))",
        "(allow signal (target self))",
        # Ağ kapalı: bağlantı ve dinleme yok (yerel_ag_yok, dinleme_yok, yerel_unix_soketi_yok ölçer). Soket açmak
        # tek başına ağ erişimi değildir; standart onu yasaklamaz (Onur, 13 Aralık).
        "(deny system-socket)",
        "(deny network*)",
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
            linkler, gercek = yol_zinciri(self.python_yolu)
            calistirilir += sorted({self.python_yolu, *linkler, gercek, str(Path(self.python_yolu).resolve())})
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

        def uygula():
            os.setsid()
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
        if rc < 0:
            return {"tur": "sinyal", "sinyal": -rc}
        return {"tur": "cikis", "kod": rc}

    def ihlaller(self):
        return []  # bellek ve işlemci sınırı yok; süreç sınırını Seatbelt profili kendisi uygular

    def kullanim(self):
        return None  # macOS'ta kullanım Runner'ın wait4'ünden gelir (runner._bekle)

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
def gruplar():
    # os.getgroups macOS'ta grup listesini opendirectoryd'den ister; kafeste o servis kapalı (EINVAL).
    # Çekirdeğin kendi listesi libc'nin düz getgroups'undan okunur (yalnız sistem çağrısı; syscall() değişken
    # argümanlı olduğu için arm64'te ctypes'la doğru çağrılamıyor).
    try:
        return set(os.getgroups())
    except OSError:
        tampon = (ctypes.c_uint32 * 64)()
        n = libc.getgroups(64, tampon)
        if n < 0:
            raise
        return set(tampon[:n])
s["ek_grup_yok"] = gruplar() <= {arg["gid"]}
s["yetki_geri_alinamaz"] = not dene(lambda: os.setuid(0))
s["seatbelt_icinde"] = libc.sandbox_check(os.getpid(), None, 0) == 1
# Ağ (§1 "ağ dinleyicisi bulunamaz", §6 "ağ erişimi kapalı"): soket açmak değil, sonuç ölçülür.
def bagla_tcp(adres):
    socket.create_connection(adres, timeout=1).close()
def dinle():
    k = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        k.bind(("127.0.0.1", 0))
        k.listen(1)
    finally:
        k.close()
def bagla_unix(yol):
    k = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    try:
        k.settimeout(1)
        k.connect(yol)
    finally:
        k.close()
s["ag_baglantisi_yok"] = not dene(lambda: bagla_tcp(("1.1.1.1", 53)))
s["yerel_ag_yok"] = not dene(lambda: bagla_tcp(("127.0.0.1", arg["yerel_port"])))
s["dinleme_yok"] = not dene(dinle)
s["yerel_unix_soketi_yok"] = not dene(lambda: bagla_unix(arg["unix_kapi"]))
# macOS istisnası (kok_adlari_gorunur): kökteki adlar görünebilir (yükleyici kökü okumadan program açılmıyor).
# Ölçülen: kökün altındaki, izin verilmemiş dizinlerin içi listelenemez.
s["kok_alti_listelenemez"] = not any(dene(lambda y=y: os.listdir(y)) for y in ("/Applications", "/Library", "/opt",
                                                                                "/private/etc", "/private/var"))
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
                  "net": not s["ag_baglantisi_yok"], "yalitim": s, "istisnalar": ["kok_adlari_gorunur"]},
                 sort_keys=True))
"""


def olcum_argumani(python, paket, isaret, deps, limits):
    uid, gid = nobody()
    return {"deps": sorted(deps), "isaret": str(isaret), "paket": str(Path(paket).resolve()),
            "onekler": python_onekleri(python), "uid": uid, "gid": gid}


def yeni(limits, python_yolu=None, paket_koku=None, usr=True):
    return MacKafes(limits, python_yolu=python_yolu, paket_koku=paket_koku, usr=usr)


def on_kosullar():
    """doktor için macOS ön koşulları: (ad, tamam, ayrıntı, çözüm)."""
    import platform
    surum = platform.mac_ver()[0]
    return [
        ("sandbox_exec", os.access(SANDBOX_EXEC, os.X_OK), SANDBOX_EXEC if os.access(SANDBOX_EXEC, os.X_OK)
         else "bulunamadı", "macOS'un Seatbelt aracı /usr/bin/sandbox-exec gerekir (macOS 11 ve sonrası)."),
        ("macos_surumu", bool(surum), surum or "okunamadı", "macOS sürümü okunamadı."),
        ("gecici_taban", os.path.isdir(TABAN), TABAN, f"{TABAN} dizini gerekir."),
    ]

