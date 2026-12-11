"""F9 — API ve servis bağlantıları (PAT-16; PAT-49, PAT-50, PAT-51).

Servis adaptörü yürütücü katmanında çalışır, beceri işçisinde değil. Standart v3.0.0 §6 işçiye ağ,
dış veri ve kimlik bilgisi vermez; bu yüzden dış servisten gelen veri, zincire açık bir başlangıç
girdisi olarak girer (§6: "İş için gereken değer açık girdiden … gelir") ve özeti koşu kaydına
yazılır. İşçi yine ağsız kafeste çalışır. Standarda kural eklenmez.

Adaptörün sağladıkları:

* İzin listesi: yalnız yapılandırmada adı geçen servis ve onun adı geçen uçları çağrılabilir.
  Ana makine izin listesinde olmalı; `yalniz_yerel` servis yalnız geri döngü IP'sine bağlanır;
  yerel olmayan servis yalnız HTTPS ve yalnız genel adres (özel/yerel ağ adresi reddedilir).
  Bu sürümde yalnız GET (okuma) uçları tanımlanabilir. Yönlendirme izlenmez.
* Kimlik bilgisi: anahtar (varsayılan `Authorization: Bearer`, ya da yapılandırılan başlık ve önekle) ortam değişkeninden ya da sahibi bu kullanıcı olan, başkalarınca
  okunamayan (0600) ve depo dışındaki bir dosyadan, çağrı anında okunur. Anahtar kayda, hata
  metnine, repr çıktısına yazılmaz; koşu kaydı ayrıca anahtara karşı taranır.
* Kota: servis başına pencere içindeki gönderilmiş istek sayısı; sınır dolunca istek ağa çıkmaz.
* Harcama tavanı: ücretli serviste her gönderilen istek birim ücretle sayılır; tavanı aşacak
  istek gönderilmez. Ücretli servis için kota ve harcama tavanı zorunludur (F9 kabul kapısı);
  eksikse yapılandırma yüklenmez.
* Zaman aşımı, 429/Retry-After, 5xx için sınırlı yeniden deneme, yanıt boyutu sınırı, iptal.

Defter (kota ve harcama sayaçları) servis başına kalıcı bir JSON dosyasıdır; dosya kilidiyle
güncellenir. Kayıtlarda adres sorgusu, başlık, gövde veya anahtar yoktur.
"""

import base64
import datetime
import email.utils
try:
    import fcntl
except ImportError:  # Windows: defter kilidi msvcrt ile
    fcntl = None
    import msvcrt
import hashlib
import http.client
import ipaddress
import json
import os
import re
import socket
import ssl
import stat
import threading
import time
import urllib.parse
from decimal import Decimal, InvalidOperation
from pathlib import Path

CONFIG_FORMAT = "skillchain-servis/0.1"
LEDGER_FORMAT = "skillchain-servis-defter/0.1"
USER_AGENT = "skillchain-servis/0.1"
REPO_ROOT = Path(__file__).resolve().parents[2]

NAME_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,62}$")
ENV_RE = re.compile(r"^[A-Z][A-Z0-9_]{0,63}$")
SCOPE_RE = re.compile(r"^[a-z0-9:_.-]{1,64}$")
# Yol sabit ve yapılandırmadan gelir. '=' ve '&' RFC 3986'da yol bölümünde geçerli alt ayraçlardır; EVDS gibi
# servisler parametreyi yolun içinde ister (/series=X&startDate=...). '?', '#', '%', boşluk yine yasak.
PATH_RE = re.compile(r"^/[A-Za-z0-9._~/=&-]{0,255}$")
HEADER_RE = re.compile(r"^[A-Za-z][A-Za-z0-9-]{0,39}$")
PREFIX_RE = re.compile(r"^[A-Za-z][A-Za-z0-9-]{0,15}$")
# Kimlik bu başlıklara konamaz: bağlantıyı, gövdeyi, vekili veya çerezi etkilerler.
YASAK_BASLIKLAR = {"host", "content-length", "content-type", "transfer-encoding", "connection", "keep-alive", "te",
                   "trailer", "upgrade", "expect", "accept", "accept-encoding", "user-agent", "cookie",
                   "proxy-authorization", "proxy-connection", "forwarded", "x-forwarded-for"}
TOKEN_RE = re.compile(r"^[\x21-\x7e]{8,4096}$")  # görünür ASCII; CR/LF ve boşluk yok
ACCEPT_RE = re.compile(r"^[a-z]+/[a-z0-9.+-]{1,100}$")
DECIMAL_RE = re.compile(r"^(0|[1-9][0-9]{0,8})(\.[0-9]{1,6})?$")

MAX_TIMEOUT_MS = 10000
MAX_RESPONSE_BYTES = 65536
MAX_ATTEMPTS = 3
MAX_RETRY_AFTER_MS = 10000
MAX_BACKOFF_MS = 5000

# Sonuç kodları. Metinler sabittir; kullanıcı değeri, adres veya anahtar eklenmez.
MESSAGES = {
    "SERVIS_TANIMSIZ": "Servis veya uç yapılandırmada tanımlı değil.",
    "IZIN_DISI_ADRES": "Hedef adres izin listesinde değil.",
    "KIMLIK_YOK": "Servis kimlik bilgisi bulunamadı.",
    "KIMLIK_IZNI": "Kimlik dosyasının sahibi veya izinleri güvenli değil.",
    "KIMLIK_DEPODA": "Kimlik dosyası depo içinde olamaz.",
    "KIMLIK_BICIMI": "Kimlik bilgisi beklenen biçimde değil.",
    "KOTA_DOLDU": "Servis kotası doldu; istek gönderilmedi.",
    "HARCAMA_TAVANI": "Harcama tavanı aşılacaktı; istek gönderilmedi.",
    "SERVIS_KISITLADI": "Servis isteği sınırladı (429).",
    "YETKI_REDDI": "Servis kimliği veya kapsamı reddetti.",
    "ISTEK_REDDI": "Servis isteği reddetti.",
    "YONLENDIRME_REDDI": "Servis yönlendirme verdi; yönlendirme izlenmez.",
    "SERVIS_HATASI": "Servis hata verdi.",
    "ZAMAN_ASIMI": "Servis süre sınırında yanıt vermedi.",
    "BAGLANTI_HATASI": "Servise bağlanılamadı.",
    "YANIT_BUYUK": "Servis yanıtı boyut sınırını aştı.",
    "YANIT_BOZUK": "Servis yanıtı beklenen türde değil.",
    "IPTAL": "Servis çağrısı iptal edildi.",
}
RETRYABLE = {"SERVIS_KISITLADI", "SERVIS_HATASI", "ZAMAN_ASIMI", "BAGLANTI_HATASI"}


class YapilandirmaHatasi(Exception):
    def __init__(self, problems):
        super().__init__(f"{len(problems)} yapılandırma sorunu")
        self.problems = problems


class ServisHatasi(Exception):
    def __init__(self, kod, kayitlar=()):
        super().__init__(MESSAGES[kod])
        self.kod = kod
        self.kayitlar = list(kayitlar)


class Sir:
    """Kimlik bilgisini taşır; metne dönüştürüldüğünde değerini göstermez."""

    __slots__ = ("_deger",)

    def __init__(self, deger):
        self._deger = deger

    def deger(self):
        return self._deger

    def __repr__(self):
        return "Sir(***)"

    __str__ = __repr__


# --------------------------------------------------------------------------- yapılandırma

def _dec(text):
    try:
        return Decimal(text)
    except (InvalidOperation, TypeError):
        return None


def _int_in(value, low, high):
    return isinstance(value, int) and not isinstance(value, bool) and low <= value <= high


def _loopback_literal(host):
    try:
        return ipaddress.ip_address(host).is_loopback
    except ValueError:
        return False


def dogrula_yapilandirma(cfg):
    """Yapılandırmayı denetler; sorunların listesini döndürür (boşsa geçerli)."""
    p = []

    def add(kod, yer, neden):
        p.append({"kod": kod, "yer": yer, "neden": neden})

    if not isinstance(cfg, dict):
        add("BICIM", "$", "kök nesne değil")
        return p
    if set(cfg) - {"format", "izinli_hostlar", "servisler"}:
        add("BILINMEYEN_ALAN", "$", "tanımsız alan")
    if cfg.get("format") != CONFIG_FORMAT:
        add("BICIM", "format", f"'{CONFIG_FORMAT}' olmalı")
    hosts = cfg.get("izinli_hostlar")
    if not (isinstance(hosts, list) and hosts and all(isinstance(h, str) and h for h in hosts)):
        add("IZIN_LISTESI", "izinli_hostlar", "boş olmayan ana makine listesi olmalı")
        hosts = []
    services = cfg.get("servisler")
    if not (isinstance(services, dict) and services):
        add("SERVIS_YOK", "servisler", "en az bir servis tanımlanmalı")
        return p
    allowed_keys = {"taban", "yalniz_yerel", "vekil", "kimlik", "uclar", "zaman_asimi_ms", "en_fazla_yanit_bayti",
                    "kota", "yeniden_deneme", "ucretli", "ucret", "defter"}
    for name, s in services.items():
        w = f"servisler.{name}"
        if not NAME_RE.match(name):
            add("AD", w, "servis adı küçük harf, rakam ve tire olmalı")
        if not isinstance(s, dict):
            add("BICIM", w, "nesne değil")
            continue
        if set(s) - allowed_keys:
            add("BILINMEYEN_ALAN", w, "tanımsız alan")
        local = s.get("yalniz_yerel")
        if not isinstance(local, bool):
            add("YEREL", f"{w}.yalniz_yerel", "true/false olmalı")
        base = s.get("taban")
        u = urllib.parse.urlsplit(base) if isinstance(base, str) else None
        if (u is None or u.scheme not in ("http", "https") or not u.hostname or u.username or u.password
                or u.query or u.fragment or u.path not in ("", "/")):
            add("TABAN", f"{w}.taban", "kimlik bilgisi, sorgu ve yol içermeyen http(s) kök adresi olmalı")
        else:
            if u.hostname not in hosts:
                add("IZIN_DISI_ADRES", f"{w}.taban", "ana makine izin listesinde değil")
            if local is True and not _loopback_literal(u.hostname):
                add("YEREL", f"{w}.taban", "yalnız yerel serviste geri döngü IP'si olmalı")
            if local is False and u.scheme != "https":
                add("TLS_GEREKLI", f"{w}.taban", "yerel olmayan servis yalnız HTTPS ile çağrılır")
            if local is False and _loopback_literal(u.hostname):
                add("YEREL", f"{w}.yalniz_yerel", "geri döngü adresi yalnız_yerel true ister")
        v = s.get("vekil", None)
        if v is not None:
            if local is not False:
                add("VEKIL", f"{w}.vekil", "vekil yalnız yerel olmayan serviste kullanılır")
            elif v != "ortam" and not _loopback_proxy(v):
                add("VEKIL", f"{w}.vekil", "'ortam' ya da http://<geri döngü IP>:<port> olmalı")
        k = s.get("kimlik")
        if k is not None:
            tasima = {"baslik", "onek"}
            if not isinstance(k, dict) or k.get("kaynak") not in ("env", "dosya"):
                add("KIMLIK", f"{w}.kimlik", "kaynak 'env' veya 'dosya' olmalı (ya da null)")
            elif k["kaynak"] == "env" and (set(k) - tasima != {"kaynak", "ad"} or not ENV_RE.match(str(k.get("ad")))):
                add("KIMLIK", f"{w}.kimlik", "env için yalnız büyük harfli ASCII 'ad' (A-Z, 0-9, _)")
            elif k["kaynak"] == "dosya":
                path = k.get("yol")
                if set(k) - tasima != {"kaynak", "yol"} or not isinstance(path, str) or not os.path.isabs(path):
                    add("KIMLIK", f"{w}.kimlik", "dosya için mutlak 'yol'")
                elif _under(Path(path), REPO_ROOT):
                    add("KIMLIK_DEPODA", f"{w}.kimlik", "kimlik dosyası depo içinde olamaz")
            if isinstance(k, dict):
                b = k.get("baslik")
                if "baslik" in k and not (isinstance(b, str) and HEADER_RE.match(b)
                                          and b.lower() not in YASAK_BASLIKLAR):
                    add("KIMLIK_BASLIGI", f"{w}.kimlik.baslik",
                        "harf ile başlayan, harf/rakam/tire başlık adı; bağlantı, gövde ve vekil başlıkları olamaz")
                o = k.get("onek")
                if "onek" in k and not (o is None or (isinstance(o, str) and PREFIX_RE.match(o))):
                    add("KIMLIK_BASLIGI", f"{w}.kimlik.onek", "null ya da tek sözcük (ör. Bearer, Token)")
        ends = s.get("uclar")
        if not (isinstance(ends, dict) and ends):
            add("UC_YOK", f"{w}.uclar", "en az bir uç tanımlanmalı")
            ends = {}
        for ename, e in ends.items():
            ew = f"{w}.uclar.{ename}"
            if not NAME_RE.match(ename) or not isinstance(e, dict):
                add("UC", ew, "geçersiz uç")
                continue
            if not {"yontem", "yol", "kapsam", "tur"} <= set(e) <= {"yontem", "yol", "kapsam", "tur", "kabul"}:
                add("UC", ew, "alanlar yontem, yol, kapsam, tur (isteğe bağlı kabul) olmalı")
            if "kabul" in e and not (isinstance(e["kabul"], str) and ACCEPT_RE.match(e["kabul"])):
                add("KABUL", f"{ew}.kabul", "tek bir medya türü (ör. application/vnd.github.raw) olmalı")
            if e.get("yontem") != "GET":
                add("YONTEM", f"{ew}.yontem", "bu sürümde yalnız GET (okuma) uçları tanımlanır")
            path = e.get("yol")
            if not (isinstance(path, str) and PATH_RE.match(path) and ".." not in path.split("/")):
                add("YOL", f"{ew}.yol", "'/' ile başlayan, sorgusuz, '..' içermeyen yol olmalı")
            if not (isinstance(e.get("kapsam"), str) and SCOPE_RE.match(e["kapsam"])):
                add("KAPSAM", f"{ew}.kapsam", "tek bir kapsam adı olmalı")
            if e.get("tur") not in ("metin", "json", "bayt"):
                add("TUR", f"{ew}.tur", "metin, json veya bayt olmalı")
        if not _int_in(s.get("zaman_asimi_ms"), 1, MAX_TIMEOUT_MS):
            add("ZAMAN_ASIMI", f"{w}.zaman_asimi_ms", f"1–{MAX_TIMEOUT_MS} tamsayı")
        if not _int_in(s.get("en_fazla_yanit_bayti"), 1, MAX_RESPONSE_BYTES):
            add("YANIT_SINIRI", f"{w}.en_fazla_yanit_bayti", f"1–{MAX_RESPONSE_BYTES} tamsayı")
        r = s.get("yeniden_deneme")
        if not (isinstance(r, dict) and set(r) == {"en_fazla_deneme", "bekleme_ms", "retry_after_tavani_ms"}
                and _int_in(r.get("en_fazla_deneme"), 1, MAX_ATTEMPTS)
                and _int_in(r.get("bekleme_ms"), 0, MAX_BACKOFF_MS)
                and _int_in(r.get("retry_after_tavani_ms"), 0, MAX_RETRY_AFTER_MS)):
            add("YENIDEN_DENEME", f"{w}.yeniden_deneme",
                f"en_fazla_deneme 1–{MAX_ATTEMPTS}, bekleme_ms 0–{MAX_BACKOFF_MS}, "
                f"retry_after_tavani_ms 0–{MAX_RETRY_AFTER_MS}")
        q = s.get("kota")
        if q is not None and not (isinstance(q, dict) and set(q) == {"cagri", "pencere_s"}
                                  and _int_in(q.get("cagri"), 1, 1000000)
                                  and _int_in(q.get("pencere_s"), 1, 31 * 86400)):
            add("KOTA", f"{w}.kota", "cagri ve pencere_s pozitif tamsayı")
        paid = s.get("ucretli")
        if not isinstance(paid, bool):
            add("UCRETLI", f"{w}.ucretli", "true/false olmalı (bilinmiyorsa true)")
        c = s.get("ucret")
        if paid is True:
            # F9 kabul kapısı: ücretli servis harcama tavanı ve kota olmadan yüklenmez.
            if q is None:
                add("KOTA_YOK", f"{w}.kota", "ücretli serviste kota zorunlu")
            if c is None:
                add("HARCAMA_TAVANI_YOK", f"{w}.ucret", "ücretli serviste birim ücret ve harcama tavanı zorunlu")
        if c is not None:
            ok = (isinstance(c, dict) and set(c) == {"birim", "para_birimi", "tavan", "donem"}
                  and isinstance(c.get("birim"), str) and DECIMAL_RE.match(c["birim"])
                  and isinstance(c.get("tavan"), str) and DECIMAL_RE.match(c["tavan"])
                  and isinstance(c.get("para_birimi"), str) and re.match(r"^[A-Z]{3}$", c["para_birimi"])
                  and c.get("donem") in ("kosu", "gun", "ay"))
            if not ok:
                add("UCRET", f"{w}.ucret", "birim ve tavan ondalık metin, para_birimi ISO 4217, donem kosu/gun/ay")
            elif _dec(c["birim"]) <= 0 or _dec(c["tavan"]) <= 0:
                add("UCRET", f"{w}.ucret", "birim ve tavan sıfırdan büyük olmalı")
            if paid is False:
                add("UCRET", f"{w}.ucret", "ücretsiz serviste ücret tanımı olamaz")
        needs_ledger = q is not None or (c is not None and c.get("donem") in ("gun", "ay"))
        d = s.get("defter")
        if needs_ledger:
            if not (isinstance(d, str) and os.path.isabs(d)):
                add("DEFTER", f"{w}.defter", "kota veya dönemlik tavan için mutlak defter yolu zorunlu")
            elif _under(Path(d), REPO_ROOT):
                add("DEFTER", f"{w}.defter", "defter depo içinde olamaz")
        elif d is not None:
            add("DEFTER", f"{w}.defter", "kota yokken defter tanımlanmaz")
    return p


def _loopback_proxy(value):
    u = urllib.parse.urlsplit(value) if isinstance(value, str) else None
    return bool(u and u.scheme == "http" and u.hostname and _loopback_literal(u.hostname) and u.port
                and not (u.username or u.password or u.query or u.fragment) and u.path in ("", "/"))


def _under(path, root):
    try:
        Path(os.path.realpath(path)).relative_to(os.path.realpath(root))
        return True
    except ValueError:
        return False


def yukle_yapilandirma(path):
    with open(path, "rb") as fh:
        cfg = json.loads(fh.read().decode("utf-8"))
    problems = dogrula_yapilandirma(cfg)
    if problems:
        raise YapilandirmaHatasi(problems)
    return cfg


# --------------------------------------------------------------------------- kimlik bilgisi

def oku_kimlik(spec, environ=None):
    """Kimlik bilgisini çağrı anında okur ve Sir olarak döndürür. Hata metni değer içermez."""
    environ = os.environ if environ is None else environ
    if spec["kaynak"] == "env":
        value = environ.get(spec["ad"])
        if not value:
            raise ServisHatasi("KIMLIK_YOK")
    else:
        path = spec["yol"]
        if _under(Path(path), REPO_ROOT):
            raise ServisHatasi("KIMLIK_DEPODA")
        if os.name == "nt":  # sahip ve 0600 izni denetlenemez; Windows'ta anahtar yalnız ortam değişkeninden
            raise ServisHatasi("KIMLIK_IZNI")
        try:
            fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_CLOEXEC)
        except FileNotFoundError:
            raise ServisHatasi("KIMLIK_YOK") from None
        except OSError:
            raise ServisHatasi("KIMLIK_IZNI") from None
        try:
            st = os.fstat(fd)
            if not stat.S_ISREG(st.st_mode) or st.st_uid != os.geteuid() or st.st_mode & 0o077:
                raise ServisHatasi("KIMLIK_IZNI")
            if st.st_size > 4097:
                raise ServisHatasi("KIMLIK_BICIMI")
            raw = os.read(fd, 4098)
        finally:
            os.close(fd)
        try:
            value = raw.decode("ascii")
        except UnicodeDecodeError:
            raise ServisHatasi("KIMLIK_BICIMI") from None
        if value.endswith("\n"):
            value = value[:-1]
    if not TOKEN_RE.match(value):
        raise ServisHatasi("KIMLIK_BICIMI")
    return Sir(value)


def kimlik_basligi(spec):
    """Anahtarın taşınacağı (başlık, önek). Varsayılan Authorization: Bearer; 'baslik' verilip 'onek'
    verilmezse önek yoktur (ör. EVDS: `key: <anahtar>`)."""
    if "baslik" not in spec:
        return "Authorization", spec.get("onek", "Bearer")
    return spec["baslik"], spec.get("onek")


# --------------------------------------------------------------------------- defter

class Defter:
    """Kota ve harcama sayaçları. Kalıcı dosya, kilitli oku-değiştir-yaz; dosya izni 0600."""

    def __init__(self, path):
        self.path = Path(path)

    def _load(self):
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
        except FileNotFoundError:
            return {"format": LEDGER_FORMAT, "servisler": {}}
        if data.get("format") != LEDGER_FORMAT:
            raise ValueError("defter biçimi tanınmıyor")
        return data

    def islem(self, fn):
        """fn(veri) -> sonuç; veri değiştirilirse kalıcı yazılır. Aynı defteri kullanan süreçler sıralanır."""
        self.path.parent.mkdir(parents=True, exist_ok=True)
        lock = os.open(str(self.path) + ".kilit", os.O_RDWR | os.O_CREAT | getattr(os, "O_CLOEXEC", 0), 0o600)
        try:
            if fcntl is not None:
                fcntl.flock(lock, fcntl.LOCK_EX)
            else:
                msvcrt.locking(lock, msvcrt.LK_LOCK, 1)
            data = self._load()
            before = json.dumps(data, sort_keys=True)
            result = fn(data)
            if json.dumps(data, sort_keys=True) != before:
                tmp = self.path.with_name(f".{self.path.name}.{os.getpid()}.tmp")
                fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC | getattr(os, "O_CLOEXEC", 0), 0o600)
                with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
                    fh.write(json.dumps(data, ensure_ascii=False, sort_keys=True, indent=1) + "\n")
                os.replace(tmp, self.path)
            return result
        finally:
            if fcntl is not None:
                fcntl.flock(lock, fcntl.LOCK_UN)
            else:
                os.lseek(lock, 0, 0)
                msvcrt.locking(lock, msvcrt.LK_UNLCK, 1)
            os.close(lock)


def _period_key(donem, now):
    t = datetime.datetime.fromtimestamp(now, datetime.timezone.utc)
    return t.strftime("%Y-%m-%d") if donem == "gun" else t.strftime("%Y-%m")


# --------------------------------------------------------------------------- bağlantı

class _PinnedHTTP(http.client.HTTPConnection):
    def __init__(self, host, port, ip, timeout):
        super().__init__(host, port, timeout=timeout)
        self._ip = ip

    def connect(self):
        self.sock = socket.create_connection((self._ip, self.port), self.timeout)


class _PinnedHTTPS(http.client.HTTPSConnection):
    def __init__(self, host, port, ip, timeout, context):
        super().__init__(host, port, timeout=timeout, context=context)
        self._ip = ip

    def connect(self):
        sock = socket.create_connection((self._ip, self.port), self.timeout)
        self.sock = self._context.wrap_socket(sock, server_hostname=self.host)


class _TunnelHTTPS(http.client.HTTPSConnection):
    """Geri döngüdeki çıkış vekili üzerinden CONNECT tüneli; TLS uçtan uca, sertifika doğrulanır."""

    def __init__(self, host, port, proxy, timeout, context):
        pu = urllib.parse.urlsplit(proxy)
        super().__init__(pu.hostname, pu.port, timeout=timeout, context=context)
        self.set_tunnel(host, port)


def _resolve(host, port, local, resolver):
    """Adresi çözer ve denetler; bağlanılacak tek IP'yi döndürür (DNS yeniden bağlama yok)."""
    if local:
        if not _loopback_literal(host):
            raise ServisHatasi("IZIN_DISI_ADRES")
        return host
    try:
        infos = resolver(host, port, type=socket.SOCK_STREAM)
    except OSError:
        raise ServisHatasi("BAGLANTI_HATASI") from None
    ips = []
    for info in infos:
        ip = ipaddress.ip_address(info[4][0])
        if not ip.is_global:
            raise ServisHatasi("IZIN_DISI_ADRES")
        ips.append(str(ip))
    if not ips:
        raise ServisHatasi("BAGLANTI_HATASI")
    return ips[0]


def _retry_after_ms(value, now):
    if value is None:
        return None
    value = value.strip()
    if value.isdigit():
        return int(value) * 1000
    try:
        when = email.utils.parsedate_to_datetime(value)
    except (TypeError, ValueError):
        return None
    if when is None:
        return None
    return max(0, round((when.timestamp() - now) * 1000))


class ServisBaglantisi:
    """Yapılandırılmış servislere izin listesi, kota, harcama tavanı ve sınırlarla erişir."""

    def __init__(self, cfg, *, environ=None, clock=time.time, monotonic=time.monotonic,
                 resolver=socket.getaddrinfo, ssl_context=None):
        problems = dogrula_yapilandirma(cfg)
        if problems:
            raise YapilandirmaHatasi(problems)
        self.cfg = cfg
        self.environ = environ
        self.clock = clock
        self.monotonic = monotonic
        self.resolver = resolver
        self.ssl_context = ssl_context or ssl.create_default_context()
        self.sirlar = []          # koşu kaydını taramak için okunan anahtarlar (yalnız bellekte)
        self.kayitlar = []        # bütün çağrı denemeleri
        self._run_spend = {}      # 'kosu' dönemli tavan için bu nesnenin harcaması

    # ---- kota ve harcama

    def _reserve(self, name, s):
        """İstek göndermeden önce kota ve harcama yerini ayırır; dolmuşsa ağa çıkmadan durdurur."""
        q, c, now = s.get("kota"), s.get("ucret"), self.clock()
        unit = _dec(c["birim"]) if c else Decimal(0)
        if c and c["donem"] == "kosu":
            spent = self._run_spend.get(name, Decimal(0))
            if spent + unit > _dec(c["tavan"]):
                raise ServisHatasi("HARCAMA_TAVANI")
        if q is None and not (c and c["donem"] in ("gun", "ay")):
            if c:
                self._run_spend[name] = self._run_spend.get(name, Decimal(0)) + unit
            return

        def update(data):
            rec = data["servisler"].setdefault(name, {"cagrilar": [], "harcama": {}})
            if q is not None:
                rec["cagrilar"] = [t for t in rec["cagrilar"] if t > now - q["pencere_s"]]
                if len(rec["cagrilar"]) >= q["cagri"]:
                    raise ServisHatasi("KOTA_DOLDU")
            if c and c["donem"] in ("gun", "ay"):
                key = _period_key(c["donem"], now)
                spent = _dec(rec["harcama"].get(key, "0"))
                if spent + unit > _dec(c["tavan"]):
                    raise ServisHatasi("HARCAMA_TAVANI")
                rec["harcama"] = {key: str(spent + unit)}
            if q is not None:
                rec["cagrilar"].append(now)

        Defter(s["defter"]).islem(update)
        if c and c["donem"] == "kosu":
            self._run_spend[name] = self._run_spend.get(name, Decimal(0)) + unit

    def ozet(self):
        """Servis başına kota ve harcama durumu (koşu kaydı için)."""
        out, now = {}, self.clock()
        for name, s in self.cfg["servisler"].items():
            q, c = s.get("kota"), s.get("ucret")
            rec = {"ucretli": s["ucretli"]}
            data = None
            if s.get("defter"):
                data = Defter(s["defter"]).islem(lambda d: json.loads(json.dumps(d)))
            srec = (data or {}).get("servisler", {}).get(name, {"cagrilar": [], "harcama": {}})
            if q is not None:
                used = sum(1 for t in srec["cagrilar"] if t > now - q["pencere_s"])
                rec["kota"] = {"kullanilan": used, "sinir": q["cagri"], "pencere_s": q["pencere_s"]}
            if c is not None:
                if c["donem"] == "kosu":
                    spent = self._run_spend.get(name, Decimal(0))
                else:
                    spent = _dec(srec["harcama"].get(_period_key(c["donem"], now), "0"))
                rec["harcama"] = {"donem": c["donem"], "harcanan": str(spent), "tavan": c["tavan"],
                                  "para_birimi": c["para_birimi"]}
            rec["gonderilen_istek"] = sum(1 for k in self.kayitlar if k["servis"] == name and k.get("gonderildi"))
            out[name] = rec
        return out

    # ---- çağrı

    def getir(self, servis, uc, cancel=None):
        """Tanımlı bir uçtan veriyi getirir. Dönüş: (değer, bu çağrının kayıtları)."""
        s = self.cfg["servisler"].get(servis)
        e = (s or {}).get("uclar", {}).get(uc)
        if s is None or e is None:
            raise ServisHatasi("SERVIS_TANIMSIZ")
        cancel = cancel or threading.Event()
        retry = s["yeniden_deneme"]
        start = len(self.kayitlar)
        attempt = 0
        while True:
            attempt += 1
            if cancel.is_set():
                self._record(servis, uc, attempt, kod="IPTAL", gonderildi=False)
                raise ServisHatasi("IPTAL", self.kayitlar[start:])
            kod, value, wait_ms = self._attempt(servis, uc, s, e, attempt, cancel)
            if kod is None:
                return value, self.kayitlar[start:]
            if kod not in RETRYABLE or attempt >= retry["en_fazla_deneme"]:
                raise ServisHatasi(kod, self.kayitlar[start:])
            if wait_ms is None:
                wait_ms = retry["bekleme_ms"] * attempt
            if wait_ms > retry["retry_after_tavani_ms"]:
                # Servisin istediği bekleme tavanı aşıyor: beklemeden dur.
                self.kayitlar[-1]["bekleme_tavani_asildi"] = True
                raise ServisHatasi(kod, self.kayitlar[start:])
            self.kayitlar[-1]["bekleme_ms"] = wait_ms
            if cancel.wait(wait_ms / 1000):
                self._record(servis, uc, attempt + 1, kod="IPTAL", gonderildi=False)
                raise ServisHatasi("IPTAL", self.kayitlar[start:])

    def _record(self, servis, uc, attempt, **fields):
        rec = {"servis": servis, "uc": uc, "deneme": attempt, "zaman": _utc(self.clock())}
        rec.update(fields)
        self.kayitlar.append(rec)
        return rec

    def _attempt(self, servis, uc, s, e, attempt, cancel):
        """Tek istek. Dönüş: (hata kodu veya None, değer, Retry-After ms veya None)."""
        u = urllib.parse.urlsplit(s["taban"])
        port = u.port or (443 if u.scheme == "https" else 80)
        unit = s["ucret"]["birim"] if s.get("ucret") else None
        t0 = self.monotonic()
        rec = self._record(servis, uc, attempt, yontem="GET", gonderildi=False)

        def done(kod, value=None, wait=None, **extra):
            rec["sure_ms"] = round((self.monotonic() - t0) * 1000)
            rec["kod"] = kod or "TAMAM"
            rec.update(extra)
            return kod, value, wait

        try:
            ip = _resolve(u.hostname, port, s["yalniz_yerel"], self.resolver)
        except ServisHatasi as exc:
            return done(exc.kod)
        headers = {"Host": u.netloc, "User-Agent": USER_AGENT, "Accept": e.get("kabul", "*/*"),
                   "Accept-Encoding": "identity", "Connection": "close"}
        if s.get("kimlik") is not None:
            try:
                sir = oku_kimlik(s["kimlik"], self.environ)
            except ServisHatasi as exc:
                return done(exc.kod)
            if sir.deger() not in self.sirlar:
                self.sirlar.append(sir.deger())
            name, prefix = kimlik_basligi(s["kimlik"])
            headers[name] = (prefix + " " if prefix else "") + sir.deger()
        try:  # adres ve kimlik hazır; kota ve harcama yeri ancak şimdi, istek gerçekten gidecekse ayrılır
            self._reserve(servis, s)
        except ServisHatasi as exc:
            return done(exc.kod)
        timeout = s["zaman_asimi_ms"] / 1000
        deadline = t0 + timeout
        proxy = s.get("vekil")
        if proxy == "ortam":
            proxy = (self.environ if self.environ is not None else os.environ).get("HTTPS_PROXY") \
                or (self.environ if self.environ is not None else os.environ).get("https_proxy")
            if not _loopback_proxy(proxy):
                return done("IZIN_DISI_ADRES")
        if proxy:
            # Vekil adı kendisi çözer; yerel çözümün genel adres verdiği yukarıda denetlendi.
            conn = _TunnelHTTPS(u.hostname, port, proxy, timeout, self.ssl_context)
            rec["vekil"] = True
        elif u.scheme == "https":
            conn = _PinnedHTTPS(u.hostname, port, ip, timeout, self.ssl_context)
        else:
            conn = _PinnedHTTP(u.hostname, port, ip, timeout)
        finished = threading.Event()
        cancelled = threading.Event()

        def watch():  # iptal veya toplam süre dolunca soketi kapatır
            while not finished.is_set():
                if cancel.wait(0.02):
                    cancelled.set()
                    break
                if self.monotonic() > deadline:
                    break
            if not finished.is_set():
                sock = conn.sock
                if sock is not None:
                    try:
                        sock.shutdown(socket.SHUT_RDWR)
                    except OSError:
                        pass

        watcher = threading.Thread(target=watch, daemon=True)
        watcher.start()
        try:
            try:
                conn.request("GET", e["yol"], headers=headers)
                rec["gonderildi"] = True
                if unit is not None:
                    rec["ucret"] = unit
                resp = conn.getresponse()
                status = resp.status
                rec["http"] = status
                for header, key in (("X-RateLimit-Limit", "servis_kota_siniri"),
                                    ("X-RateLimit-Remaining", "servis_kalan_kota")):
                    hv = resp.getheader(header)
                    if hv is not None and hv.isdigit():
                        rec[key] = int(hv)
                if (status == 403 and resp.getheader("X-RateLimit-Remaining") == "0"
                        and resp.getheader("X-RateLimit-Limit") != "0"):
                    # GitHub birincil sınırı 403 ile bildirir; sıfırlanma zamanı X-RateLimit-Reset'tedir.
                    # Sınır açıkça 0 ise kota bilgisi yoktur: EVDS kimlik hatalarında Limit/Remaining/Reset 0
                    # gönderir; bu kota değil yetki reddidir (yeniden denenmez).
                    reset = resp.getheader("X-RateLimit-Reset")
                    wait = None
                    if reset and reset.isdigit():
                        wait = max(0, round((int(reset) - self.clock()) * 1000))
                    ra = _retry_after_ms(resp.getheader("Retry-After"), self.clock())
                    wait = ra if ra is not None else wait
                    if wait is not None:
                        rec["retry_after_ms"] = wait
                    return done("SERVIS_KISITLADI", wait=wait)
                if status != 200:
                    wait = _retry_after_ms(resp.getheader("Retry-After"), self.clock()) \
                        if status in (429, 503) else None
                    if wait is not None:
                        rec["retry_after_ms"] = wait
                    if status == 429:
                        return done("SERVIS_KISITLADI", wait=wait)
                    if 300 <= status < 400:
                        return done("YONLENDIRME_REDDI")
                    if status in (401, 403):
                        return done("YETKI_REDDI")
                    if 400 <= status < 500:
                        return done("ISTEK_REDDI")
                    return done("SERVIS_HATASI", wait=wait)
                limit = s["en_fazla_yanit_bayti"]
                length = resp.getheader("Content-Length")
                if length is not None and (not length.isdigit() or int(length) > limit):
                    return done("YANIT_BUYUK")
                body = bytearray()
                while len(body) <= limit:
                    if self.monotonic() > deadline:
                        return done("ZAMAN_ASIMI")
                    chunk = resp.read(min(8192, limit + 1 - len(body)))
                    if not chunk:
                        break
                    body += chunk
                if len(body) > limit:
                    return done("YANIT_BUYUK")
            except (socket.timeout, TimeoutError):
                return done("IPTAL" if cancelled.is_set() else "ZAMAN_ASIMI")
            except (OSError, http.client.HTTPException):
                if cancelled.is_set():
                    return done("IPTAL")
                if self.monotonic() > deadline:
                    return done("ZAMAN_ASIMI")
                return done("BAGLANTI_HATASI")
        finally:
            finished.set()
            conn.close()
            watcher.join(1)
        if cancelled.is_set():
            return done("IPTAL")
        data = bytes(body)
        try:
            if e["tur"] == "metin":
                value = data.decode("utf-8")
            elif e["tur"] == "json":
                value = json.loads(data.decode("utf-8"))
            else:
                value = base64.b64encode(data).decode("ascii")
        except (UnicodeDecodeError, ValueError):
            return done("YANIT_BOZUK")
        return done(None, value, yanit_bayti=len(data), yanit_sha256=hashlib.sha256(data).hexdigest())


def _utc(ts):
    return datetime.datetime.fromtimestamp(ts, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"
