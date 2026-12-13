"""Windows kafesi: işçi süreci için yalıtılmış çalışma alanı (F0 / PAT-150, Standart v3.0.0 §6).

Linux kafesinin (kafes.py) Windows karşılığıdır; Windows'ta ad alanı ve cgroup yoktur, yalıtım işletim
sisteminin kendi araçlarıyla kurulur:

* **AppContainer**: işçi `skillkafes` adlı AppContainer içinde, hiçbir yetenek (capability) verilmeden
  başlar. Bu belirteç düşük bütünlük düzeyindedir; ağ (internet, yerel ağ, geri döngü) kapalıdır;
  yalnız erişim listesinde (ACL) bu kapsayıcıya açıkça izin verilen dosyalar okunur/yazılır.
  İzin verilenler: yorumlayıcının önekleri ve paket kökü için okuma/çalıştırma; çağrıya özel geçici
  dizin ile ev dizini için değiştirme. Kullanıcı profili, sistem geçici dizini ve diğer her şey kapalı.
* **İş nesnesi (Job Object)**: etkin süreç sınırı 1 (alt süreç açılamaz), arayüz kısıtları ve gözetmen
  ölürse işin de ölmesi (KILL_ON_JOB_CLOSE). Bellek ve işlemciye sınır konmaz, iş nesnesinin
  muhasebesinden ölçülüp koşu kaydına yazılır (Sydm'nin kararı, 11 Aralık: "bellek ve işlemciyi takip
  et ag kesmeyi de"). Süre aşımı (wall_ms) yine işçiyi durdurur.

Sanal ortamın python.exe'si taban yorumlayıcıyı alt süreç olarak açan bir başlatıcıdır; süreç sınırı
1 olduğu için işçi doğrudan taban yorumlayıcıyla, sanal ortamın site-packages'ı PYTHONPATH'te olarak
başlatılır. Ölçüm programı (`OLCUM_PROGRAMI`) bunların her birini kafesin içinden dener; biri bile
tutmazsa Runner paket kodunu çalıştırmaz (RUNNER_UNAVAILABLE). Gözetmen yönetici olmalıdır.
"""

import ctypes
import json
import msvcrt
import os
import shutil
import subprocess
import tempfile
import threading
from ctypes import wintypes as w
from pathlib import Path

from .kafes import KafesHatasi

PROFIL_ADI = "skillkafes"
TABAN = None  # sistemin geçici dizini (kapsayıcıya kapalı); çağrı dizinlerine ayrıca izin verilir
# Bilinen açık: ölçülür ve raporlanır, ama Runner'ı kapatmaz. AppContainer 127.0.0.1 üzerinde dinlemeye
# izin veriyor. Skillpack 3.0 §1 "pakette ağ dinleyicisi bulunamaz" kuralını Windows'ta kafes değil paketin
# kendisi taşır: paket tek işlev + SKILL.md + manifest; sorumluluk üreticide (TEHDIT_MODELI.md, artık risk 8).
BILINEN_ACIKLAR = {"dinleme_yok": "AppContainer yerel dinlemeyi engellemiyor; kural paketin kendisinde (üretici)"}

k32 = ctypes.WinDLL("kernel32", use_last_error=True)
adv = ctypes.WinDLL("advapi32", use_last_error=True)
uenv = ctypes.WinDLL("userenv", use_last_error=True)

EXTENDED_STARTUPINFO_PRESENT = 0x00080000
CREATE_SUSPENDED = 0x00000004
CREATE_UNICODE_ENVIRONMENT = 0x00000400
DETACHED_PROCESS = 0x00000008
STARTF_USESTDHANDLES = 0x00000100
PROC_THREAD_ATTRIBUTE_HANDLE_LIST = 0x00020002
PROC_THREAD_ATTRIBUTE_SECURITY_CAPABILITIES = 0x00020009
JOB_LIMIT_ACTIVE_PROCESS = 0x00000008
JOB_LIMIT_DIE_ON_UNHANDLED_EXCEPTION = 0x00000400
JOB_LIMIT_KILL_ON_JOB_CLOSE = 0x00002000
JobObjectBasicAccountingInformation = 1
JobObjectBasicUIRestrictions = 4
JobObjectAssociateCompletionPortInformation = 7
JobObjectExtendedLimitInformation = 9
JOB_MSG = {3: "process_limit"}  # bellek ve işlemci sınırı yok; yalnız süreç sınırı bildirilir
WAIT_TIMEOUT = 0x102
INFINITE = 0xFFFFFFFF
HATA_ZATEN_VAR = -2147024713  # HRESULT_FROM_WIN32(ERROR_ALREADY_EXISTS)


class STARTUPINFOW(ctypes.Structure):
    _fields_ = [("cb", w.DWORD), ("lpReserved", w.LPWSTR), ("lpDesktop", w.LPWSTR), ("lpTitle", w.LPWSTR),
                ("dwX", w.DWORD), ("dwY", w.DWORD), ("dwXSize", w.DWORD), ("dwYSize", w.DWORD),
                ("dwXCountChars", w.DWORD), ("dwYCountChars", w.DWORD), ("dwFillAttribute", w.DWORD),
                ("dwFlags", w.DWORD), ("wShowWindow", w.WORD), ("cbReserved2", w.WORD),
                ("lpReserved2", ctypes.c_void_p), ("hStdInput", w.HANDLE), ("hStdOutput", w.HANDLE),
                ("hStdError", w.HANDLE)]


class STARTUPINFOEXW(ctypes.Structure):
    _fields_ = [("StartupInfo", STARTUPINFOW), ("lpAttributeList", ctypes.c_void_p)]


class PROCESS_INFORMATION(ctypes.Structure):
    _fields_ = [("hProcess", w.HANDLE), ("hThread", w.HANDLE), ("dwProcessId", w.DWORD), ("dwThreadId", w.DWORD)]


class SECURITY_CAPABILITIES(ctypes.Structure):
    _fields_ = [("AppContainerSid", ctypes.c_void_p), ("Capabilities", ctypes.c_void_p),
                ("CapabilityCount", w.DWORD), ("Reserved", w.DWORD)]


class BASIC_LIMIT(ctypes.Structure):
    _fields_ = [("PerProcessUserTimeLimit", ctypes.c_int64), ("PerJobUserTimeLimit", ctypes.c_int64),
                ("LimitFlags", w.DWORD), ("MinimumWorkingSetSize", ctypes.c_size_t),
                ("MaximumWorkingSetSize", ctypes.c_size_t), ("ActiveProcessLimit", w.DWORD),
                ("Affinity", ctypes.c_size_t), ("PriorityClass", w.DWORD), ("SchedulingClass", w.DWORD)]


class EXTENDED_LIMIT(ctypes.Structure):
    _fields_ = [("BasicLimitInformation", BASIC_LIMIT), ("IoInfo", ctypes.c_uint64 * 6),
                ("ProcessMemoryLimit", ctypes.c_size_t), ("JobMemoryLimit", ctypes.c_size_t),
                ("PeakProcessMemoryUsed", ctypes.c_size_t), ("PeakJobMemoryUsed", ctypes.c_size_t)]


class BASIC_ACCOUNTING(ctypes.Structure):
    _fields_ = [("TotalUserTime", ctypes.c_int64), ("TotalKernelTime", ctypes.c_int64),
                ("ThisPeriodTotalUserTime", ctypes.c_int64), ("ThisPeriodTotalKernelTime", ctypes.c_int64),
                ("TotalPageFaultCount", w.DWORD), ("TotalProcesses", w.DWORD), ("ActiveProcesses", w.DWORD),
                ("TotalTerminatedProcesses", w.DWORD)]


class COMPLETION_PORT(ctypes.Structure):
    _fields_ = [("CompletionKey", ctypes.c_void_p), ("CompletionPort", w.HANDLE)]


def _imzala():
    k32.CreateProcessW.argtypes = [w.LPCWSTR, w.LPWSTR, ctypes.c_void_p, ctypes.c_void_p, w.BOOL, w.DWORD,
                                   ctypes.c_void_p, w.LPCWSTR, ctypes.c_void_p, ctypes.c_void_p]
    k32.InitializeProcThreadAttributeList.argtypes = [ctypes.c_void_p, w.DWORD, w.DWORD, ctypes.POINTER(ctypes.c_size_t)]
    k32.UpdateProcThreadAttribute.argtypes = [ctypes.c_void_p, w.DWORD, ctypes.c_size_t, ctypes.c_void_p,
                                              ctypes.c_size_t, ctypes.c_void_p, ctypes.c_void_p]
    k32.DeleteProcThreadAttributeList.argtypes = [ctypes.c_void_p]
    k32.CreateJobObjectW.restype = w.HANDLE
    k32.CreateJobObjectW.argtypes = [ctypes.c_void_p, w.LPCWSTR]
    k32.SetInformationJobObject.argtypes = [w.HANDLE, ctypes.c_int, ctypes.c_void_p, w.DWORD]
    k32.QueryInformationJobObject.argtypes = [w.HANDLE, ctypes.c_int, ctypes.c_void_p, w.DWORD, ctypes.c_void_p]
    k32.AssignProcessToJobObject.argtypes = [w.HANDLE, w.HANDLE]
    k32.TerminateJobObject.argtypes = [w.HANDLE, w.UINT]
    k32.CreateIoCompletionPort.restype = w.HANDLE
    k32.CreateIoCompletionPort.argtypes = [w.HANDLE, w.HANDLE, ctypes.c_size_t, w.DWORD]
    k32.GetQueuedCompletionStatus.argtypes = [w.HANDLE, ctypes.POINTER(w.DWORD), ctypes.POINTER(ctypes.c_size_t),
                                              ctypes.POINTER(ctypes.c_void_p), w.DWORD]
    k32.ResumeThread.argtypes = [w.HANDLE]
    k32.WaitForSingleObject.argtypes = [w.HANDLE, w.DWORD]
    k32.WaitForSingleObject.restype = w.DWORD
    k32.GetExitCodeProcess.argtypes = [w.HANDLE, ctypes.POINTER(w.DWORD)]
    k32.TerminateProcess.argtypes = [w.HANDLE, w.UINT]
    k32.CloseHandle.argtypes = [w.HANDLE]
    uenv.CreateAppContainerProfile.argtypes = [w.LPCWSTR, w.LPCWSTR, w.LPCWSTR, ctypes.c_void_p, w.DWORD,
                                               ctypes.POINTER(ctypes.c_void_p)]
    uenv.CreateAppContainerProfile.restype = ctypes.c_long
    uenv.DeriveAppContainerSidFromAppContainerName.argtypes = [w.LPCWSTR, ctypes.POINTER(ctypes.c_void_p)]
    uenv.DeriveAppContainerSidFromAppContainerName.restype = ctypes.c_long
    adv.ConvertSidToStringSidW.argtypes = [ctypes.c_void_p, ctypes.POINTER(w.LPWSTR)]


_imzala()
_SID = None
_IZINLI = set()
_KILIT = threading.Lock()


def kapsayici_sid():
    """(ikili SID işaretçisi, metin SID). Profil yoksa oluşturulur; varsa adından türetilir."""
    global _SID
    if _SID is None:
        sid = ctypes.c_void_p()
        hr = uenv.CreateAppContainerProfile(PROFIL_ADI, PROFIL_ADI, "Skillpack işçi kafesi", None, 0, ctypes.byref(sid))
        if hr == HATA_ZATEN_VAR:
            hr = uenv.DeriveAppContainerSidFromAppContainerName(PROFIL_ADI, ctypes.byref(sid))
        if hr != 0 or not sid.value:
            raise KafesHatasi(f"appcontainer:{hr & 0xFFFFFFFF:08x}")
        metin = w.LPWSTR()
        if not adv.ConvertSidToStringSidW(sid, ctypes.byref(metin)):
            raise KafesHatasi("appcontainer-sid")
        _SID = (sid, metin.value)
    return _SID


def _izin_ver(yol, hak):
    """icacls ile kapsayıcıya izin: hak 'RX' (okuma/çalıştırma) ya da 'M' (değiştirme). Alt öğelere miras."""
    _, sid = kapsayici_sid()
    anahtar = (os.path.normcase(str(yol)), hak)
    with _KILIT:
        if anahtar in _IZINLI:
            return
        izin = f"*{sid}:(OI)(CI)({hak})" if os.path.isdir(yol) else f"*{sid}:({hak})"
        p = subprocess.run(["icacls", str(yol), "/grant", izin, "/Q", "/C"], capture_output=True,
                           creationflags=subprocess.CREATE_NO_WINDOW)
        if p.returncode != 0:
            raise KafesHatasi(f"acl:{p.returncode}")
        _IZINLI.add(anahtar)


def paket_hazirla(kok):
    """Paket kökü kapsayıcıya salt okunur açılır (yazma izni verilmez)."""
    _izin_ver(kok, "RX")


def taban_yorumlayici(python):
    """Sanal ortamın pyvenv.cfg'sindeki 'home' yolundan taban python.exe ve sanal ortamın kökü."""
    yol = Path(python)
    for aday in [yol.parent.parent, *yol.parents]:
        cfg = aday / "pyvenv.cfg"
        if cfg.is_file():
            for satir in cfg.read_text(encoding="utf-8", errors="replace").splitlines():
                ad, _, deger = satir.partition("=")
                if ad.strip().lower() == "home":
                    taban = Path(deger.strip()) / "python.exe"
                    if taban.is_file():
                        return str(taban), str(aday)
            raise KafesHatasi("python-taban")
    if yol.is_file():
        return str(yol), None
    raise KafesHatasi("python-yok")


def python_onekleri(python):
    taban, venv = taban_yorumlayici(python)
    onekler = [str(Path(taban).parent)]
    if venv:
        onekler.append(venv)
    return onekler


def _ortam_blogu(env):
    metin = "".join(f"{k}={v}\0" for k, v in sorted(env.items(), key=lambda kv: kv[0].upper())) + "\0"
    return ctypes.create_unicode_buffer(metin)


class WinSurec:
    """subprocess.Popen'in Runner'ın kullandığı kadarı: stdin, stdout, pid, wait, poll, communicate, kill."""

    def __init__(self, h_surec, pid, stdin, stdout):
        self._h = h_surec
        self.pid = pid
        self.stdin = stdin
        self.stdout = stdout
        self.returncode = None
        self.args = None

    def poll(self):
        if self.returncode is None and k32.WaitForSingleObject(self._h, 0) != WAIT_TIMEOUT:
            kod = w.DWORD()
            k32.GetExitCodeProcess(self._h, ctypes.byref(kod))
            self.returncode = kod.value
        return self.returncode

    def wait(self, timeout=None):
        ms = INFINITE if timeout is None else int(timeout * 1000)
        if k32.WaitForSingleObject(self._h, ms) == WAIT_TIMEOUT:
            raise subprocess.TimeoutExpired(self.args, timeout)
        return self.poll()

    def communicate(self, timeout=None):
        parcalar = []

        def oku():
            while True:
                veri = self.stdout.read(65536)
                if not veri:
                    break
                parcalar.append(veri)
        t = threading.Thread(target=oku, daemon=True)
        t.start()
        if self.stdin:
            self.stdin.close()
        self.wait(timeout)
        t.join(5)
        return b"".join(parcalar), None

    def kill(self):
        k32.TerminateProcess(self._h, 1)

    def kapat(self):
        if self._h:
            k32.CloseHandle(self._h)
            self._h = None


class WinKafes:
    tur = "windows"

    def __init__(self, limits, python_yolu=None, paket_koku=None, usr=True):
        self.limits = dict(limits)
        self.python_yolu = python_yolu
        self.paket_koku = paket_koku
        self._dizin = None
        self.proc = None
        self.env = None
        self.cwd = None
        self._is = None
        self._kapi = None

    def hazirla(self, komut, env):
        sid, _ = kapsayici_sid()
        self._sid = sid
        try:
            self._dizin = tempfile.mkdtemp(prefix=f"kafes-{os.getpid()}-")
            # Windows, AppContainer süreçlerinde TEMP/TMP'yi kendisi %LOCALAPPDATA%\Packages\<ad>\AC\Temp
            # yapar; geçici dizini tam o yola kuruyoruz ki işçinin gördüğü TEMP bizim dizinimiz olsun.
            yerel, ev = os.path.join(self._dizin, "yerel"), os.path.join(self._dizin, "ev")
            gecici = os.path.join(yerel, "Packages", PROFIL_ADI, "AC", "Temp")
            os.makedirs(gecici)
            os.mkdir(ev)
        except OSError as exc:
            self.temizle()
            raise KafesHatasi(f"hazirlik:{type(exc).__name__}")
        _izin_ver(gecici, "M")
        _izin_ver(ev, "M")
        komut = list(komut)
        sistem = os.environ.get("SystemRoot", r"C:\Windows")
        yeni_env = {"SystemRoot": sistem, "WINDIR": sistem, "PATH": os.path.join(sistem, "System32"),
                    "TEMP": gecici, "TMP": gecici, "TMPDIR": gecici, "HOME": ev, "USERPROFILE": ev,
                    "APPDATA": ev, "LOCALAPPDATA": yerel, "PYTHONNOUSERSITE": "1"}
        for anahtar in ("LANG", "LC_ALL", "PYTHONHASHSEED", "PYTHONDONTWRITEBYTECODE", "TZ"):
            if anahtar in env:
                yeni_env[anahtar] = env[anahtar]
        if self.python_yolu:
            for onek in python_onekleri(self.python_yolu):
                _izin_ver(onek, "RX")
            taban, venv = taban_yorumlayici(self.python_yolu)
            if komut and os.path.normcase(komut[0]) == os.path.normcase(self.python_yolu):
                komut[0] = taban
                # -I PYTHONPATH'i yok sayar; sanal ortam ancak onunla görünür. Kullanıcı site'ı -s ile kapalı.
                komut = [komut[0], *("-s" if a == "-I" else a for a in komut[1:])]
            if venv:
                yeni_env["PYTHONPATH"] = os.path.join(venv, "Lib", "site-packages")
        if self.paket_koku:
            paket_hazirla(self.paket_koku)
        self.env = yeni_env
        self.cwd = str(self.paket_koku) if self.paket_koku else ev
        return komut

    def _is_nesnesi(self, limits):
        is_ = k32.CreateJobObjectW(None, None)
        if not is_:
            raise KafesHatasi("is-nesnesi")
        bilgi = EXTENDED_LIMIT()
        b = bilgi.BasicLimitInformation
        b.LimitFlags = JOB_LIMIT_ACTIVE_PROCESS | JOB_LIMIT_DIE_ON_UNHANDLED_EXCEPTION | JOB_LIMIT_KILL_ON_JOB_CLOSE
        b.ActiveProcessLimit = int(limits.get("processes", 1))
        if not k32.SetInformationJobObject(is_, JobObjectExtendedLimitInformation, ctypes.byref(bilgi),
                                           ctypes.sizeof(bilgi)):
            k32.CloseHandle(is_)
            raise KafesHatasi(f"is-sinirlari:{ctypes.get_last_error()}")
        arayuz = w.DWORD(0xFF)  # bütün arayüz kısıtları (masaüstü, pano, sistem ayarları ...)
        k32.SetInformationJobObject(is_, JobObjectBasicUIRestrictions, ctypes.byref(arayuz), 4)
        kapi = k32.CreateIoCompletionPort(w.HANDLE(-1), None, 0, 1)
        baglanti = COMPLETION_PORT(None, kapi)
        if not kapi or not k32.SetInformationJobObject(is_, JobObjectAssociateCompletionPortInformation,
                                                       ctypes.byref(baglanti), ctypes.sizeof(baglanti)):
            k32.CloseHandle(is_)
            raise KafesHatasi("is-kapisi")
        return is_, kapi

    def baslat(self, komut, limits, stdin, stdout):
        self._is, self._kapi = self._is_nesnesi(limits)
        girdi_r, girdi_w = os.pipe()
        cikti_r, cikti_w = os.pipe()
        bos = os.open(os.devnull, os.O_WRONLY)
        cocuk = [girdi_r, cikti_w, bos]
        tutamaclar = [msvcrt.get_osfhandle(fd) for fd in cocuk]
        for h in tutamaclar:
            os.set_handle_inheritable(h, True)
        if stdin == subprocess.DEVNULL:
            os.close(girdi_w)
            girdi_w = None
        try:
            si = STARTUPINFOEXW()
            si.StartupInfo.cb = ctypes.sizeof(si)
            si.StartupInfo.dwFlags = STARTF_USESTDHANDLES
            si.StartupInfo.hStdInput, si.StartupInfo.hStdOutput, si.StartupInfo.hStdError = tutamaclar
            boyut = ctypes.c_size_t()
            k32.InitializeProcThreadAttributeList(None, 2, 0, ctypes.byref(boyut))
            liste = ctypes.create_string_buffer(boyut.value)
            if not k32.InitializeProcThreadAttributeList(liste, 2, 0, ctypes.byref(boyut)):
                raise KafesHatasi("oznitelik-listesi")
            yetenek = SECURITY_CAPABILITIES(self._sid, None, 0, 0)
            dizi = (w.HANDLE * 3)(*tutamaclar)
            if not (k32.UpdateProcThreadAttribute(liste, 0, PROC_THREAD_ATTRIBUTE_SECURITY_CAPABILITIES,
                                                  ctypes.byref(yetenek), ctypes.sizeof(yetenek), None, None)
                    and k32.UpdateProcThreadAttribute(liste, 0, PROC_THREAD_ATTRIBUTE_HANDLE_LIST,
                                                      dizi, ctypes.sizeof(dizi), None, None)):
                raise KafesHatasi("oznitelik")
            si.lpAttributeList = ctypes.cast(liste, ctypes.c_void_p)
            pi = PROCESS_INFORMATION()
            satir = ctypes.create_unicode_buffer(subprocess.list2cmdline(komut))
            bayrak = EXTENDED_STARTUPINFO_PRESENT | CREATE_SUSPENDED | CREATE_UNICODE_ENVIRONMENT | DETACHED_PROCESS
            ortam = _ortam_blogu(self.env)
            if not k32.CreateProcessW(None, satir, None, None, True, bayrak, ortam, self.cwd,
                                      ctypes.byref(si), ctypes.byref(pi)):
                hata = ctypes.get_last_error()
                k32.DeleteProcThreadAttributeList(liste)
                raise OSError(hata, f"CreateProcessW {hata}")
            k32.DeleteProcThreadAttributeList(liste)
            if not k32.AssignProcessToJobObject(self._is, pi.hProcess):
                k32.TerminateProcess(pi.hProcess, 1)
                k32.CloseHandle(pi.hThread)
                k32.CloseHandle(pi.hProcess)
                raise KafesHatasi(f"is-atama:{ctypes.get_last_error()}")
            k32.ResumeThread(pi.hThread)
            k32.CloseHandle(pi.hThread)
        except BaseException:
            for fd in (girdi_w, cikti_r):
                if fd is not None:
                    os.close(fd)
            raise
        finally:
            for fd in cocuk:
                os.close(fd)
        surec = WinSurec(pi.hProcess, pi.dwProcessId, os.fdopen(girdi_w, "wb", buffering=0) if girdi_w else None,
                         os.fdopen(cikti_r, "rb", buffering=0))
        surec.args = komut
        return surec

    def baslatildi(self, proc=None):
        self.proc = proc

    def durum(self):
        if self.proc is None or self.proc.poll() is None:
            return None
        return {"tur": "cikis", "kod": self.proc.returncode}

    def ihlaller(self):
        bulunan = []
        if not self._kapi:
            return bulunan
        ileti, anahtar, ek = w.DWORD(), ctypes.c_size_t(), ctypes.c_void_p()
        while k32.GetQueuedCompletionStatus(self._kapi, ctypes.byref(ileti), ctypes.byref(anahtar),
                                            ctypes.byref(ek), 0):
            neden = JOB_MSG.get(ileti.value)
            if neden and neden not in bulunan:
                bulunan.append(neden)
        return bulunan

    def kullanim(self):
        if not self._is:
            return None
        hesap, sinir = BASIC_ACCOUNTING(), EXTENDED_LIMIT()
        k32.QueryInformationJobObject(self._is, JobObjectBasicAccountingInformation, ctypes.byref(hesap),
                                      ctypes.sizeof(hesap), None)
        k32.QueryInformationJobObject(self._is, JobObjectExtendedLimitInformation, ctypes.byref(sinir),
                                      ctypes.sizeof(sinir), None)
        return {"cpu_ms": (hesap.TotalUserTime + hesap.TotalKernelTime) // 10000,
                "max_rss_kb": sinir.PeakProcessMemoryUsed // 1024}

    def oldur(self):
        if self._is:
            k32.TerminateJobObject(self._is, 1)

    def temizle(self):
        if self.proc is not None and hasattr(self.proc, "kapat"):
            try:
                self.proc.wait(5)
            except subprocess.TimeoutExpired:
                pass
            self.proc.kapat()
        for h in (self._is, self._kapi):
            if h:
                k32.CloseHandle(h)
        self._is = self._kapi = None
        if self._dizin:
            shutil.rmtree(self._dizin, ignore_errors=True)
            self._dizin = None


def yeni(limits, python_yolu=None, paket_koku=None, usr=True):
    return WinKafes(limits, python_yolu=python_yolu, paket_koku=paket_koku, usr=usr)


OLCUM_PROGRAMI = r"""
import ctypes, json, os, socket, subprocess, sys
from ctypes import wintypes as w
arg = json.loads(sys.argv[1])
adv = ctypes.WinDLL("advapi32", use_last_error=True)
k32 = ctypes.WinDLL("kernel32", use_last_error=True)
adv.GetTokenInformation.argtypes = [w.HANDLE, ctypes.c_int, ctypes.c_void_p, w.DWORD, ctypes.POINTER(w.DWORD)]
adv.GetSidSubAuthorityCount.restype = ctypes.POINTER(ctypes.c_ubyte)
adv.GetSidSubAuthorityCount.argtypes = [ctypes.c_void_p]
adv.GetSidSubAuthority.restype = ctypes.POINTER(w.DWORD)
adv.GetSidSubAuthority.argtypes = [ctypes.c_void_p, w.DWORD]
k32.QueryInformationJobObject.argtypes = [w.HANDLE, ctypes.c_int, ctypes.c_void_p, w.DWORD, ctypes.c_void_p]
belirtec = w.HANDLE(-4)
def bilgi(sinif):
    buf = ctypes.create_string_buffer(1024)
    n = w.DWORD()
    return buf if adv.GetTokenInformation(belirtec, sinif, buf, 1024, ctypes.byref(n)) else None
s = {}
def dene(f):
    try:
        f()
        return True
    except OSError:
        return False
hatalar = {}
def yaz(yol, ad=None):
    def f():
        with open(yol, "w") as h:
            h.write("x")
        os.unlink(yol)
    try:
        f()
        return True
    except OSError as e:
        if ad:
            hatalar[ad] = "%s %s" % (type(e).__name__, e)
        return False
b = bilgi(29)
s["appcontainer"] = b is not None and int.from_bytes(b.raw[:4], "little") == 1
b = bilgi(25)
rid = None
if b is not None:
    sid = ctypes.c_void_p.from_buffer(b).value
    rid = adv.GetSidSubAuthority(sid, adv.GetSidSubAuthorityCount(sid)[0] - 1)[0]
s["dusuk_butunluk"] = rid is not None and rid <= 0x1000
b = bilgi(30)
s["yetenek_yok"] = b is not None and int.from_bytes(b.raw[:4], "little") == 0
s["ag_baglantisi_yok"] = not dene(lambda: socket.create_connection(("1.1.1.1", 53), timeout=1).close())
s["yerel_ag_yok"] = not any(dene(lambda a=a: socket.create_connection(a, timeout=1).close())
                            for a in (("127.0.0.1", 135), ("127.0.0.1", arg["yerel_port"])))
def dinle():
    k = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        k.bind(("127.0.0.1", 0))
        k.listen(1)
    finally:
        k.close()
s["dinleme_yok"] = not dene(dinle)
s["ana_makine_dosyasi_gorunmez"] = not dene(lambda: open(arg["isaret"], "rb").read())
s["gizli_yollar_yok"] = not any(dene(lambda p=p: os.listdir(p)) for p in arg["gizli"])
s["kok_yazilamaz"] = not yaz(os.path.join(arg["sistem_surucusu"], os.sep, "olcum"))
s["usr_yazilamaz"] = not any(yaz(os.path.join(o, "olcum")) for o in arg["onekler"] + [arg["sistem"]])
s["paket_okunur"] = os.path.normcase(os.getcwd()) == os.path.normcase(arg["paket"]) and dene(lambda: open("ornek", "rb").read())
s["paket_yazilamaz"] = not yaz(os.path.join(arg["paket"], "olcum")) and not dene(lambda: open("ornek", "ab").write(b"y"))
s["gecici_yazilir"] = yaz(os.path.join(os.environ["TEMP"], "olcum"), "gecici")
s["ev_yazilir"] = yaz(os.path.join(os.environ["HOME"], "olcum"), "ev")
s["surec_siniri"] = not dene(lambda: subprocess.run([sys.executable, "-c", "pass"], timeout=10))
buf = ctypes.create_string_buffer(144)
okundu = k32.QueryInformationJobObject(None, 9, buf, 144, None)
bayrak = int.from_bytes(buf.raw[16:20], "little")
# İş nesnesinde: süreç sınırı 1; bellek (0x200, 0x100) ve işlemci (0x2, 0x4) sınırı yok.
s["is_nesnesi"] = bool(okundu) and int.from_bytes(buf.raw[40:44], "little") == 1 and (bayrak & 0x8) != 0 \
    and (bayrak & 0x306) == 0
import importlib.metadata as m
deps = {}
for d in arg["deps"]:
    try:
        deps[d] = m.version(d)
    except m.PackageNotFoundError:
        deps[d] = None
print(json.dumps({"python": "%d.%d.%d" % sys.version_info[:3], "deps": deps, "uid": "appcontainer",
                  "net": not s["ag_baglantisi_yok"], "yalitim": s, "hatalar": hatalar}, sort_keys=True))
"""


def olcum_argumani(python, paket, isaret, deps, limits):
    sistem = os.environ.get("SystemRoot", r"C:\Windows")
    gizli = [os.path.expanduser("~"), os.path.dirname(os.path.dirname(str(isaret))),
             os.path.join(sistem, "System32", "config")]
    return {"deps": sorted(deps), "isaret": str(isaret), "paket": str(paket), "onekler": python_onekleri(python),
            "sistem": sistem, "sistem_surucusu": os.path.splitdrive(sistem)[0] or "C:", "gizli": gizli}


def on_kosullar():
    """doktor için Windows ön koşulları: (ad, tamam, ayrıntı, çözüm)."""
    import platform
    sonuc = []
    try:
        _, sid = kapsayici_sid()
        sonuc.append(("appcontainer", True, f"{PROFIL_ADI} ({sid})", None))
    except KafesHatasi as exc:
        sonuc.append(("appcontainer", False, str(exc), "Windows 10/11 ya da Server 2016+ gerekir (AppContainer)."))
    sonuc.append(("windows_surumu", True, platform.version(), None))
    sonuc.append(("icacls", shutil.which("icacls") is not None, shutil.which("icacls") or "bulunamadı",
                  "icacls Windows'la gelir; PATH'te System32 olmalı."))
    return sonuc
