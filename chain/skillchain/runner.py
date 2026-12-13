"""Asgari Skill Runner (Standart v3.0.0 §5.3) — zincir yürütücüsünün kullandığı çağrı yolu.

Komut: python -m skillchain.runner run <name> <version> <archive-sha256>
İş verisi stdin'den okunur; yanıt stdout'a, çıkış kodu §5.2/§5.3 tablolarına göre.

Bu modül F3'teki runner prototipinin yerine geçmez; F5 zincirini aynı sözleşmeyle
çalıştırabilmek için yazıldı. Beceri adına göre dal veya veri dönüşümü içermez.
F7: işçi komutu ve ortam denetimi ekosistem adaptöründen gelir (adapters.py); çağrı sırası aynı.
"""

import hashlib
import io
import json
import os
import re
try:
    import resource
except ImportError:  # Windows: kaynak sınırları iş nesnesiyle (kafes_windows) uygulanır
    resource = None
import selectors
import shutil
import signal
import socket
import stat
import subprocess
import sys
import tempfile
import time
import zipfile
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath

import jsonschema

from . import kafes, kullanim
from .adapters import NATIVE_ELF, PYTHON
from .errors import RunnerError
from .sozlesme import Dogrulayici, desenleri_denetle, gecerli_mi, jcs, json_coz

STANDARD_VERSION = "3.0.0"
INPUT_LIMIT = 65536
WALL_LIMIT_MS = 10000
DRAFT = "https://json-schema.org/draft/2020-12/schema"

SKILL_MESSAGES = {
    "INPUT_TOO_LARGE": "Girdi boyut sınırını aştı.",
    "INVALID_JSON": "Girdi geçerli JSON değil.",
    "INVALID_INPUT": "Girdi koşulları karşılanmadı.",
    "TIMEOUT": "Çağrı süresi doldu.",
    "RESOURCE_LIMIT": "Çalışma kaynağı sınırı aşıldı.",
    "INTERNAL_ERROR": "İşlev tamamlanamadı.",
}
SKILL_EXIT = {"INPUT_TOO_LARGE": 2, "INVALID_JSON": 2, "INVALID_INPUT": 2,
              "TIMEOUT": 3, "RESOURCE_LIMIT": 3, "INTERNAL_ERROR": 3}
RUNNER_MESSAGES = {
    "RUNNER_USAGE": "Çalıştırıcı komutu geçersiz.",
    "PACKAGE_NOT_FOUND": "Beceri paketi bulunamadı.",
    "PACKAGE_REJECTED": "Beceri paketi doğrulanamadı.",
    "RUNNER_UNAVAILABLE": "Çalıştırma ortamı kullanılamıyor.",
}

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SEMVER_RE = re.compile(r"^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$")
SHA_RE = re.compile(r"^[0-9a-f]{64}$")
PATH_PART_RE = re.compile(r"^[A-Za-z0-9_][A-Za-z0-9._-]*$")

DEFAULT_CATALOG = Path(__file__).resolve().parent.parent / "catalog"


class CallCancelled(Exception):
    """Kullanıcı iptali: işçi (ve alt süreçleri) sonlandırıldı, çağrının sonucu yok."""


def _signal_name(number):
    try:
        return signal.Signals(number).name
    except ValueError:
        return f"SIG{number}"


def _jcs():
    import rfc8785  # RFC 8785 JCS; katalog ve plan doğrulaması bu kütüphane olmadan da çalışır
    return rfc8785


def canonical(value):
    return jcs(value) + b"\n"


def _fixed_body(code, message):
    # Sabit hata gövdeleri yalnız BMP metin ve boolean içerir; bu biçim JCS çıktısıyla aynı baytlardır.
    body = {"ok": False, "error": {"code": code, "message": message}}
    return json.dumps(body, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8") + b"\n"


def runner_error(code):
    return 4, _fixed_body(code, RUNNER_MESSAGES[code])


def skill_error(code):
    return SKILL_EXIT[code], _fixed_body(code, SKILL_MESSAGES[code])


def _unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate key")
        result[key] = value
    return result


def _reject_constant(value):
    raise ValueError(value)


def parse_json_bytes(raw):
    """§5.2 ayrıştırma: UTF-8, BOM yok, yinelenen anahtar yok, sonlu sayılar, |tamsayı| <= 2^53-1.

    İç içelik derinliği sınırsızdır (65536 baytlık girdiye sığan her geçerli JSON ayrıştırılır);
    sonuç Python sürümüne bağlı değildir.
    """
    if raw.startswith(b"\xef\xbb\xbf"):
        raise ValueError("bom")
    value = json_coz(raw.decode("utf-8"))
    jcs(value)  # aralık dışı sayıları ve eşsiz vekilleri reddeder
    return value


@dataclass
class Package:
    name: str
    version: str
    archive_sha256: str
    archive: Path
    manifest: dict
    input_schema: dict
    output_schema: dict
    root: Path = None
    adapter: object = PYTHON
    _tmp: object = field(default=None, repr=False)

    def success_result_schema(self):
        for branch in self.output_schema.get("oneOf", []):
            if branch.get("properties", {}).get("ok", {}).get("const") is True:
                return branch["properties"]["result"]
        raise RunnerError("PACKAGE_REJECTED")


def _sha256(data):
    return hashlib.sha256(data).hexdigest()


def _safe_members(zf, expected_root):
    names = []
    for info in zf.infolist():
        if info.is_dir():
            continue
        mode = (info.external_attr >> 16) & 0o170000
        if mode not in (0, stat.S_IFREG):
            raise RunnerError("PACKAGE_REJECTED")
        path = PurePosixPath(info.filename)
        parts = path.parts
        if path.is_absolute() or len(parts) < 2 or parts[0] != expected_root:
            raise RunnerError("PACKAGE_REJECTED")
        if any(not PATH_PART_RE.match(p) or p.endswith(".") for p in parts):
            raise RunnerError("PACKAGE_REJECTED")
        names.append(info.filename)
    lowered = [n.lower() for n in names]
    if len(set(lowered)) != len(lowered):
        raise RunnerError("PACKAGE_REJECTED")
    return names


class Catalog:
    """Yerel katalog: ad + sürüm + arşiv SHA-256 tam eşleşmesiyle paket bulur.

    `deneysel` verilirse o dizindeki arşivler yalnız yerel ELF adaptörüyle (F7, standart dışı)
    yüklenir. Aynı özet iki dizinde de varsa standart katalog geçerlidir.
    """

    def __init__(self, directory=DEFAULT_CATALOG, deneysel=None):
        self.directory = Path(directory)
        self._index = {}
        dirs = [(self.directory, PYTHON)]
        if deneysel is not None:
            dirs.append((Path(deneysel), NATIVE_ELF))
        for folder, adapter in dirs:
            if not folder.is_dir():
                raise RunnerError("RUNNER_UNAVAILABLE")
            for archive in sorted(folder.glob("*.zip")):
                digest = _sha256(archive.read_bytes())
                self._index.setdefault(digest, (archive, adapter))

    def resolve(self, name, version, archive_sha256):
        if not (NAME_RE.match(name or "") and SEMVER_RE.match(version or "")
                and SHA_RE.match(archive_sha256 or "")):
            raise RunnerError("RUNNER_USAGE")
        found = self._index.get(archive_sha256)
        if found is None:
            raise RunnerError("PACKAGE_NOT_FOUND")
        archive, adapter = found
        return self.load(archive, name, version, archive_sha256, adapter)

    def load(self, archive, name, version, archive_sha256, adapter=PYTHON):
        """Kodu yüklemeden künye, bütünlük ve şemaları doğrular (§5.3 adım 2)."""
        data = archive.read_bytes()
        if _sha256(data) != archive_sha256:
            raise RunnerError("PACKAGE_REJECTED")
        try:
            zf = zipfile.ZipFile(io.BytesIO(data))
            members = _safe_members(zf, name)
            files = {PurePosixPath(m).relative_to(name).as_posix(): zf.read(m) for m in members}
            manifest = json.loads(files["manifest.json"].decode("utf-8"), object_pairs_hook=_unique_keys)
            input_schema = json.loads(files["schema/input.schema.json"].decode("utf-8"))
            output_schema = json.loads(files["schema/output.schema.json"].decode("utf-8"))
        except (KeyError, ValueError, zipfile.BadZipFile):
            raise RunnerError("PACKAGE_REJECTED")
        if (manifest.get("name") != name or manifest.get("version") != version
                or manifest.get("standard_version") != STANDARD_VERSION
                or manifest.get("profile") != "function"):
            raise RunnerError("PACKAGE_REJECTED")
        inventory = manifest.get("files_sha256") or {}
        listed = set(inventory)
        present = set(files) - {"manifest.json"}
        if listed != present:
            raise RunnerError("PACKAGE_REJECTED")
        for rel, digest in inventory.items():
            if _sha256(files[rel]) != digest:
                raise RunnerError("PACKAGE_REJECTED")
        adapter.check_manifest(manifest, files)
        for schema in (input_schema, output_schema):
            if schema.get("$schema") != DRAFT:
                raise RunnerError("PACKAGE_REJECTED")
            try:
                Dogrulayici.check_schema(schema)
                desenleri_denetle(schema)
            except (jsonschema.SchemaError, ValueError):
                raise RunnerError("PACKAGE_REJECTED")
        if input_schema.get("type") != "object" or input_schema.get("additionalProperties") is not False:
            raise RunnerError("PACKAGE_REJECTED")
        return Package(name, version, archive_sha256, archive, manifest, input_schema, output_schema,
                       adapter=adapter)


@dataclass
class Environment:
    """İşçi ortamı: Python yolu ve kafes (F8). Yalıtım her hazırlıkta ölçülür (§6)."""
    python: str
    # Son yalıtım ölçümü (kanıt için); yalnız denetim adları ve sonuçları, yol içermez.
    last_isolation: dict = field(default_factory=dict)
    bilinen_aciklar: list = field(default_factory=list)
    son_olcum: dict = field(default_factory=dict)  # macOS/Windows ölçüm koşusunun durum bildirimi (teşhis)

    @staticmethod
    def _yerel_kapilar(paket):
        """macOS ve Windows ölçümü için gözetmenin açtığı iki yerel kapı (Linux ölçümü kendi kuralıyla kalır, Onur
        13 Aralık): geri döngüde dinleyen bir TCP soketi ve (Windows dışında) ölçüm paketinin içinde herkesin
        bağlanabileceği bir Unix soketi. Kafesten birine bağlanılabiliyorsa
        işçi aynı makinedeki servislere uzanabiliyor demektir (yerel_ag_yok, yerel_unix_soketi_yok)."""
        tcp = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        kapilar, bilgi = [tcp], {}
        try:
            tcp.bind(("127.0.0.1", 0))
            tcp.listen(1)
            bilgi["yerel_port"] = tcp.getsockname()[1]
            if os.name != "nt":
                yol = Path(paket) / "kapi"
                unix = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
                kapilar.append(unix)
                unix.bind(str(yol))
                unix.listen(1)
                os.chmod(yol, 0o666)
        except OSError:
            for k in kapilar:
                k.close()
            raise
        return bilgi, kapilar

    def _probe(self, deps, python=True):
        """Zararsız kontrol programını işçiyle aynı kafeste çalıştırır; bir denetim bile tutmazsa
        RUNNER_UNAVAILABLE (§6: yalıtım sağlanamazsa güvenilmeyen kod çalıştırılmaz)."""
        if kafes.PLATFORM != "linux":
            return self._probe_platform(deps)
        isaret_dizini = tempfile.mkdtemp(prefix=f"kafes-{os.getpid()}-isaret-")  # F10: sahipsiz temizliğe girer
        os.chmod(isaret_dizini, 0o755)
        isaret = Path(isaret_dizini) / "isaret"
        isaret.write_bytes(os.urandom(16))
        isaret.chmod(0o644)
        bos_paket = Path(isaret_dizini) / "paket"  # ölçüm için salt okunur bağlanan boş paket kökü
        bos_paket.mkdir(mode=0o755)
        (bos_paket / "ornek").write_bytes(b"x")
        try:
            onekler = kafes.python_onekleri(self.python)
            linkler = kafes.python_linkleri(self.python, onekler)
        except kafes.KafesHatasi:
            shutil.rmtree(isaret_dizini, ignore_errors=True)
            raise RunnerError("RUNNER_UNAVAILABLE") from None
        izinli = sorted(kafes.IZINLI_KOK_GIRDILERI | {PurePosixPath(p).parts[1] for p in onekler}
                        | {PurePosixPath(a).parts[1] for a, _ in linkler})
        arg = json.dumps({"deps": sorted(deps), "isaret": str(isaret), "izinli_kok": izinli})
        kafes_ = kafes.Kafes({"processes": 1, "memory_bytes": 268435456}, python_yolu=self.python,
                             paket_koku=bos_paket)
        try:
            command = kafes_.hazirla([self.python, "-I", "-c", kafes.OLCUM_PROGRAMI, arg], _clean_env(kafes.EV))
            proc = subprocess.Popen(command, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                    stderr=subprocess.DEVNULL, pass_fds=(kafes_.durum_w,), start_new_session=True)
            kafes_.baslatildi()
            try:
                stdout, _ = proc.communicate(timeout=30)
            except subprocess.TimeoutExpired:
                _kill_group(proc)
                proc.communicate()
                raise RunnerError("RUNNER_UNAVAILABLE")
            durum = kafes_.durum()
            info = json.loads(stdout)
        except (OSError, subprocess.SubprocessError, ValueError, kafes.KafesHatasi):
            raise RunnerError("RUNNER_UNAVAILABLE")
        finally:
            kafes_.temizle()
            shutil.rmtree(isaret_dizini, ignore_errors=True)
        yalitim = info.get("yalitim") or {}
        self.last_isolation = dict(yalitim)
        if (durum or {}).get("tur") != "cikis" or not yalitim or not all(yalitim.values()):
            raise RunnerError("RUNNER_UNAVAILABLE")
        if info["net"] or info["uid"] == 0:
            raise RunnerError("RUNNER_UNAVAILABLE")
        return info

    def _probe_platform(self, deps):
        """macOS ve Windows: aynı ölçüm, o işletim sisteminin kafesinde (kafes_macos / kafes_windows)."""
        modul = kafes.platform_modulu()
        if modul is None:
            raise RunnerError("RUNNER_UNAVAILABLE")
        limits = {"processes": 1, "memory_bytes": 268435456, "cpu_ms": 10000}
        isaret_dizini = tempfile.mkdtemp(prefix=f"kafes-{os.getpid()}-isaret-", dir=kafes.gecici_taban())
        # mkdtemp 0700 açar; nobody'ye düşen işçi cwd'nin (paket) üstünden geçemez ve os.getcwd() EPERM verir.
        # Yalnız geçiş izni (0711): içerik listelenmez; işaret dosyasını Seatbelt profili ayrıca gizler.
        os.chmod(isaret_dizini, 0o711)
        cage = None
        kapilar = []
        self.son_olcum = {}
        try:
            isaret = Path(isaret_dizini) / "isaret"
            isaret.write_bytes(os.urandom(16))
            bos_paket = Path(isaret_dizini) / "paket"
            bos_paket.mkdir()
            (bos_paket / "ornek").write_bytes(b"x")
            modul.paket_hazirla(bos_paket)
            arg = modul.olcum_argumani(self.python, bos_paket, isaret, deps, limits)
            kapi, kapilar = self._yerel_kapilar(bos_paket)  # paket_hazirla'dan sonra: Unix soketi 0666 kalsın
            arg["yerel_port"] = kapi["yerel_port"]
            if os.name != "nt":
                arg["unix_kapi"] = str((bos_paket / "kapi").resolve())
            cage = modul.yeni(limits, python_yolu=self.python, paket_koku=bos_paket)
            command = cage.hazirla([self.python, "-I", "-c", modul.OLCUM_PROGRAMI, json.dumps(arg)],
                                   _clean_env(kafes.EV))
            proc = cage.baslat(command, limits, subprocess.DEVNULL, subprocess.PIPE)
            cage.baslatildi(proc)
            try:
                stdout, _ = proc.communicate(timeout=30)
            except subprocess.TimeoutExpired:
                cage.oldur()
                proc.communicate()
                raise RunnerError("RUNNER_UNAVAILABLE")
            durum = cage.durum()
            self.son_olcum = {"durum": durum, "stdout": stdout[:2000].decode("utf-8", "replace")}
            info = json.loads(stdout)
        except (OSError, subprocess.SubprocessError, ValueError, modul.KafesHatasi) as exc:
            self.son_olcum.setdefault("hata", f"{type(exc).__name__}: {exc}"[:300])
            raise RunnerError("RUNNER_UNAVAILABLE")
        finally:
            if cage is not None:
                cage.oldur()
                cage.temizle()
            for k in kapilar:
                k.close()
            shutil.rmtree(isaret_dizini, ignore_errors=True)
        yalitim = info.get("yalitim") or {}
        self.last_isolation = dict(yalitim)
        # Platformun bilinen açıkları (yalnız kafes_windows'ta var) ölçülür ve raporlanır, kapıyı kapatmaz.
        bilinen = getattr(modul, "BILINEN_ACIKLAR", {})
        self.bilinen_aciklar = sorted(k for k in bilinen if yalitim.get(k) is False)
        zorunlu = {k: v for k, v in yalitim.items() if k not in bilinen}
        if (durum or {}).get("tur") != "cikis" or not zorunlu or not all(zorunlu.values()):
            raise RunnerError("RUNNER_UNAVAILABLE")
        if info["net"] or info["uid"] == 0:
            raise RunnerError("RUNNER_UNAVAILABLE")
        return info

    def check_isolation(self):
        """Kafesin bütün denetimleri (ağ, dosya sistemi, yetki, süreç sınırı) tutuyor mu?"""
        return self._probe([])

    def check(self, package):
        want = package.manifest.get("runtime", {}).get("python", "")
        deps = {d["name"]: d["version"] for d in package.manifest.get("runtime", {}).get("dependencies", [])
                if d.get("scope") == "runtime"}
        info = self._probe(sorted(deps))
        if info["python"].split(".")[:2] != want.split(".")[:2]:
            raise RunnerError("RUNNER_UNAVAILABLE")
        for dep, version in deps.items():
            if info["deps"].get(dep) != version:
                raise RunnerError("RUNNER_UNAVAILABLE")
        return info


def _clean_env(home):
    return {"PATH": "/usr/bin:/bin", "LANG": "C.UTF-8", "LC_ALL": "C.UTF-8", "HOME": home,
            "PYTHONHASHSEED": "0", "PYTHONDONTWRITEBYTECODE": "1", "TZ": "UTC"}


PR_SET_PDEATHSIG = 1
_libc_prctl = None


def _prctl_yukle():
    """ctypes, çatallanmadan önce ebeveynde yüklenir (preexec içinde içe aktarma yapılmaz)."""
    global _libc_prctl
    if _libc_prctl is None:
        import ctypes
        libc = ctypes.CDLL(None, use_errno=True)
        libc.prctl.argtypes = [ctypes.c_int, ctypes.c_ulong, ctypes.c_ulong, ctypes.c_ulong, ctypes.c_ulong]
        _libc_prctl = libc.prctl


def _pdeathsig(parent):
    """F10 (PAT-53): gözetmen (Runner süreci) ölürse kafes da ölür.

    unshare süreci, onu başlatan iş parçacığı bitince SIGKILL alır; unshare'in `--kill-child`
    seçeneği bunu kafesin pid 1'ine, o da ad alanındaki işçiye taşır. Böylece yürütücü
    SIGKILL ile öldürülse bile süre sınırını uygulayacak gözetmeni olmayan işçi kalmaz.
    fork ile prctl arasında ebeveyn ölmüşse çocuk hemen çıkar.
    """
    if _libc_prctl(PR_SET_PDEATHSIG, signal.SIGKILL, 0, 0, 0) != 0 or os.getppid() != parent:
        os._exit(127)


def _limits(manifest_limits):
    parent = os.getpid()
    _prctl_yukle()

    def apply():
        _pdeathsig(parent)
        os.setsid()
        # Bellek ve süreç sayısı süreç ağacına cgroup ile de uygulanır (kafes.py); rlimit ek korumadır.
        memory = int(manifest_limits["memory_bytes"])
        cpu_s = max(1, -(-int(manifest_limits["cpu_ms"]) // 1000))
        # F8: künyedeki bellek sınırı süreç ağacına cgroup ile uygulanır ve aşılması gözetmence
        # doğrulanır (RESOURCE_LIMIT). Adres alanı sınırı yalnız geniş bir yedek korumadır.
        address = max(4 * memory, 1 << 30)
        resource.setrlimit(resource.RLIMIT_AS, (address, address))
        resource.setrlimit(resource.RLIMIT_CPU, (cpu_s, cpu_s + 1))
        resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
    return apply


def _bekle(proc, timeout):
    """proc'u wait4 ile bekler; süreç ağacının kaynak kullanımını döner (F0, PAT-150 kaynak eşiği).

    wait4'ün verdiği kullanım, alt sürecin ve onun beklediği bütün torunlarının (kafes yardımcısı ve
    işçi) toplamıdır; en yüksek RSS ağaçtaki tek sürecin en yüksek değeridir. Süre dolarsa
    subprocess.TimeoutExpired yükselir; timeout None ise sonsuz bekler.
    """
    son = None if timeout is None else time.monotonic() + timeout
    while True:
        try:
            pid, durum, ru = os.wait4(proc.pid, 0 if son is None else os.WNOHANG)
        except ChildProcessError:  # başka bir yerde beklenmiş
            proc.wait()
            return None
        if pid:
            proc.returncode = os.waitstatus_to_exitcode(durum)
            return {"cpu_ms": round((ru.ru_utime + ru.ru_stime) * 1000), "max_rss_kb": kullanim.maxrss_kb(ru.ru_maxrss)}
        if time.monotonic() >= son:
            raise subprocess.TimeoutExpired(proc.args, timeout)
        time.sleep(0.002)


def _kill_group(proc):
    if not hasattr(os, "killpg"):  # Windows: iş nesnesi kafes.oldur() ile sonlandırılır
        return
    try:
        os.killpg(proc.pid, 9)
    except (ProcessLookupError, PermissionError):
        pass


def _make_readonly(root):
    for path in sorted(root.rglob("*"), reverse=True):
        path.chmod(0o555 if path.is_dir() else 0o444)
    root.chmod(0o555)


class Runner:
    def __init__(self, catalog, environment):
        try:
            _jcs()
        except ImportError:
            raise RunnerError("RUNNER_UNAVAILABLE")
        self.catalog = catalog
        self.environment = environment
        self.workers_started = 0
        self._checked = {}
        # Son çağrının teşhis bilgisi (F6). Girdi, sonuç veya yol içermez; yalnız neden etiketi,
        # işçi çıkış kodu/sinyali ve bayt sayıları. Protokol yanıtını değiştirmez.
        self.last_call = {}

    def prepare(self, name, version, archive_sha256):
        key = (name, version, archive_sha256)
        if key in self._checked:
            return self._checked[key]
        package = self.catalog.resolve(name, version, archive_sha256)
        package.adapter.check_environment(self.environment, package)
        tmp = tempfile.TemporaryDirectory(prefix=f"skillrun-{os.getpid()}-", dir=kafes.gecici_taban())
        os.chmod(tmp.name, 0o755)
        with zipfile.ZipFile(package.archive) as zf:
            for member in _safe_members(zf, name):
                target = Path(tmp.name) / member
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(zf.read(member))
        package.root = Path(tmp.name) / name
        package._tmp = tmp
        for rel, digest in package.manifest["files_sha256"].items():  # çalışma kopyasının bütünlüğü
            if _sha256((package.root / rel).read_bytes()) != digest:
                raise RunnerError("PACKAGE_REJECTED")
        _make_readonly(package.root)
        kafes.paket_hazirla(package.root)
        package.adapter.ready_copy(package.root, package)
        self._checked[key] = package
        return package

    def close(self):
        """Hazırlanan salt-okunur paket kopyalarını siler."""
        for package in self._checked.values():
            if package._tmp is not None:
                for path in [Path(package._tmp.name), *Path(package._tmp.name).rglob("*")]:
                    if path.is_dir():
                        path.chmod(0o755)
                package._tmp.cleanup()
                package._tmp = None
        self._checked.clear()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()

    def call(self, name, version, archive_sha256, raw, cancel=None):
        """Tek çağrı. (çıkış_kodu, stdout_baytları) döner.

        `cancel` bir threading.Event olabilir; işaretlenirse işçi süreç grubu öldürülür ve
        CallCancelled yükseltilir. İptal edilen çağrı için protokol yanıtı üretilmez.
        """
        self.last_call = {}
        if cancel is not None and cancel.is_set():
            self.last_call = {"cause": "cancelled_before_start"}
            raise CallCancelled()
        try:
            package = self.prepare(name, version, archive_sha256)
        except RunnerError as exc:
            self.last_call = {"cause": "prepare_failed"}
            return runner_error(exc.code)
        if len(raw) > INPUT_LIMIT:
            self.last_call = {"cause": "input_rejected"}
            return skill_error("INPUT_TOO_LARGE")
        try:
            request = parse_json_bytes(raw)
        except (ValueError, UnicodeDecodeError, OverflowError):
            self.last_call = {"cause": "input_rejected"}
            return skill_error("INVALID_JSON")
        if not isinstance(request, dict):
            self.last_call = {"cause": "input_rejected"}
            return skill_error("INVALID_INPUT")
        if not gecerli_mi(package.input_schema, request):
            self.last_call = {"cause": "input_rejected"}
            return skill_error("INVALID_INPUT")
        self._kullanim = None
        try:
            return self._run_worker(package, raw, cancel)
        finally:
            self.last_call.setdefault("runtime", package.adapter.describe(package))
            if self._kullanim is not None:  # F0: işçi süreç ağacının işlemci süresi ve en yüksek belleği
                self.last_call.update(self._kullanim)

    def _run_worker(self, package, raw, cancel=None):
        limits = package.manifest["limits"]
        wall_s = min(int(limits.get("wall_ms", WALL_LIMIT_MS)), WALL_LIMIT_MS) / 1000
        out_limit = int(limits["output_bytes"])
        adapter = package.adapter
        try:
            cage = kafes.yeni(limits, python_yolu=self.environment.python if adapter.python_view else None,
                              paket_koku=package.root, usr=adapter.python_view)
        except kafes.KafesHatasi:
            self.last_call = {"cause": "sandbox_unavailable"}
            return runner_error("RUNNER_UNAVAILABLE")
        try:
            command = cage.hazirla(adapter.command(self.environment, package, kafes.ICERDEKI_KOK),
                                   _clean_env(kafes.EV))
        except kafes.KafesHatasi:
            self.last_call = {"cause": "sandbox_unavailable"}
            return runner_error("RUNNER_UNAVAILABLE")
        self.workers_started += 1
        try:
            try:
                if cage.tur == "linux":
                    proc = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                            stderr=subprocess.DEVNULL, env=_clean_env("/nonexistent"),
                                            pass_fds=(cage.durum_w,), preexec_fn=_limits(limits))
                else:
                    proc = cage.baslat(command, limits, subprocess.PIPE, subprocess.PIPE)
            except OSError:
                self.last_call = {"cause": "spawn_failed"}
                return runner_error("RUNNER_UNAVAILABLE")
            cage.baslatildi(proc)
            pump = self._pump_thread if cage.tur == "windows" else self._pump
            outcome, stdout, usage = pump(proc, raw, wall_s, out_limit, cancel, cage)
            self._kullanim = usage
            status = cage.durum()
            violations = cage.ihlaller()
        finally:
            cage.oldur()
            cage.temizle()
        if outcome == "cancelled":
            self.last_call = {"cause": "cancelled", "worker_signal": "SIGKILL"}
            raise CallCancelled()
        if outcome == "timeout":
            self.last_call = {"cause": "wall_timeout", "wall_limit_ms": round(wall_s * 1000)}
            return skill_error("TIMEOUT")
        if outcome == "output_too_large":
            self.last_call = {"cause": "output_too_large", "stdout_bytes": len(stdout)}
            return skill_error("RESOURCE_LIMIT")
        if status is None or status.get("tur") == "kurulum_hatasi":
            self.last_call = {"cause": "sandbox_failed"}
            return runner_error("RUNNER_UNAVAILABLE")
        code = status["kod"] if status["tur"] == "cikis" else -int(status["sinyal"])
        diag = {"worker_exit": code, "stdout_bytes": len(stdout)}
        if code < 0:
            diag["worker_signal"] = _signal_name(-code)
        if violations:  # gözetmenin doğruladığı süreç/bellek ihlali önceliklidir (§5.3 adım 5)
            self.last_call = dict(diag, cause=violations[0])
            return skill_error("RESOURCE_LIMIT")
        if code < 0 and -code in (9, 24):  # SIGKILL / SIGXCPU: gözetmen sınırı
            self.last_call = dict(diag, cause="cpu_limit" if -code == 24 else "killed")
            return skill_error("RESOURCE_LIMIT")
        if len(stdout) > out_limit:
            self.last_call = dict(diag, cause="output_too_large")
            return skill_error("RESOURCE_LIMIT")
        result = self._check_response(package, code, stdout)
        self.last_call = dict(diag, cause=self._cause)
        return result

    @staticmethod
    def _pump(proc, raw, wall_s, out_limit, cancel, cage):
        """stdin'i yazar, stdout'u en çok out_limit+1 bayt okur. (sonuç, stdout) döner.

        Sonuç: "done", "timeout", "cancelled" veya "output_too_large". Sınır aşılınca, süre
        dolunca veya iptalde süreç grubu ve cgroup'taki bütün süreçler öldürülür.
        """
        deadline = time.monotonic() + wall_s
        sel = selectors.DefaultSelector()
        os.set_blocking(proc.stdin.fileno(), False)
        os.set_blocking(proc.stdout.fileno(), False)
        pending = memoryview(raw)
        if pending:
            sel.register(proc.stdin, selectors.EVENT_WRITE)
        else:
            proc.stdin.close()
        sel.register(proc.stdout, selectors.EVENT_READ)
        chunks, size, outcome = [], 0, "done"
        try:
            while sel.get_map():
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    outcome = "timeout"
                    break
                if cancel is not None and cancel.is_set():
                    outcome = "cancelled"
                    break
                for key, _ in sel.select(timeout=min(0.05, remaining)):
                    if key.fileobj is proc.stdin:
                        try:
                            written = os.write(proc.stdin.fileno(), pending[:65536])
                        except BrokenPipeError:
                            written = len(pending)
                        except BlockingIOError:
                            written = 0
                        pending = pending[written:]
                        if not pending:
                            sel.unregister(proc.stdin)
                            proc.stdin.close()
                    else:
                        data = os.read(proc.stdout.fileno(), 65536)
                        if not data:
                            sel.unregister(proc.stdout)
                            continue
                        chunks.append(data)
                        size += len(data)
                        if size > out_limit:
                            outcome = "output_too_large"
                            break
                if outcome != "done":
                    break
        finally:
            sel.close()
        stdout = b"".join(chunks)
        if outcome != "done":
            _kill_group(proc)
            cage.oldur()
        try:
            usage = _bekle(proc, max(0.1, deadline - time.monotonic()) if outcome == "done" else 5)
        except subprocess.TimeoutExpired:
            _kill_group(proc)
            cage.oldur()
            usage = _bekle(proc, None)
            if outcome == "done":
                outcome = "timeout"
        for stream in (proc.stdin, proc.stdout):
            if stream and not stream.closed:
                stream.close()
        return outcome, stdout, usage

    @staticmethod
    def _pump_thread(proc, raw, wall_s, out_limit, cancel, cage):
        """Windows: borular select ile beklenemez; yazma ve okuma ayrı iş parçacıklarında yürür.

        Sonuçlar _pump ile aynıdır. Süre dolunca, iptalde ya da çıktı sınırı aşılınca iş nesnesi
        (bütün süreçleriyle) sonlandırılır. Kullanım iş nesnesinin muhasebesinden okunur.
        """
        import threading
        deadline = time.monotonic() + wall_s
        chunks, state = [], {"size": 0, "too_large": False}

        def write():
            try:
                if raw:
                    proc.stdin.write(raw)
            except OSError:
                pass
            finally:
                try:
                    proc.stdin.close()
                except OSError:
                    pass

        def read():
            while True:
                try:
                    data = proc.stdout.read(65536)
                except OSError:
                    break
                if not data:
                    break
                chunks.append(data)
                state["size"] += len(data)
                if state["size"] > out_limit:
                    state["too_large"] = True
                    break
        writer = threading.Thread(target=write, daemon=True)
        reader = threading.Thread(target=read, daemon=True)
        writer.start()
        reader.start()
        outcome = "done"
        while reader.is_alive():
            if state["too_large"]:
                outcome = "output_too_large"
                break
            if time.monotonic() >= deadline:
                outcome = "timeout"
                break
            if cancel is not None and cancel.is_set():
                outcome = "cancelled"
                break
            reader.join(0.01)
        if state["too_large"]:
            outcome = "output_too_large"
        if outcome != "done":
            cage.oldur()
        try:
            proc.wait(max(0.1, deadline - time.monotonic()) if outcome == "done" else 5)
        except subprocess.TimeoutExpired:
            cage.oldur()
            proc.wait(None)
            if outcome == "done":
                outcome = "timeout"
        reader.join(5)
        writer.join(5)
        try:
            proc.stdout.close()
        except OSError:
            pass
        return outcome, b"".join(chunks), cage.kullanim()

    def _check_response(self, package, code, stdout):
        """Yanıtı §5.3 adım 5'e göre doğrular; teşhis etiketi self._cause'a yazılır."""
        self._cause = "ok"
        if code < 0:
            self._cause = "worker_crashed"
            return skill_error("INTERNAL_ERROR")
        if not stdout:
            self._cause = "empty_output"
            return skill_error("INTERNAL_ERROR")
        try:
            if not stdout.endswith(b"\n") or stdout.count(b"\n") != 1:
                raise ValueError("lf")
            response = parse_json_bytes(stdout[:-1])
            if canonical(response) != stdout:
                raise ValueError("not canonical")
        except (ValueError, UnicodeDecodeError, OverflowError):
            self._cause = "malformed_output"
            return skill_error("INTERNAL_ERROR")
        if not gecerli_mi(package.output_schema, response):
            self._cause = "output_schema_mismatch"
            return skill_error("INTERNAL_ERROR")
        if response["ok"] is True:
            if code == 0:
                return 0, stdout
            self._cause = "exit_code_mismatch"
            return skill_error("INTERNAL_ERROR")
        err = response["error"]
        name = err["code"]
        if name in ("TIMEOUT", "RESOURCE_LIMIT"):  # gözetmen doğrulamadıysa kabul edilmez
            self._cause = "unverified_operational_error"
            return skill_error("INTERNAL_ERROR")
        if SKILL_MESSAGES.get(name) != err["message"] or SKILL_EXIT.get(name) != code:
            self._cause = "exit_code_mismatch"
            return skill_error("INTERNAL_ERROR")
        self._cause = "skill_error"
        return code, stdout


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 4 or argv[0] != "run":
        code, body = runner_error("RUNNER_USAGE")
    else:
        python = os.environ.get("SKILLCHAIN_WORKER_PYTHON", sys.executable)
        try:
            with Runner(Catalog(), Environment(python)) as runner:
                raw = sys.stdin.buffer.read(INPUT_LIMIT + 1)
                code, body = runner.call(argv[1], argv[2], argv[3], raw)
        except RunnerError as exc:
            code, body = runner_error(exc.code)
    sys.stdout.buffer.write(body)
    return code


if __name__ == "__main__":
    raise SystemExit(main())
