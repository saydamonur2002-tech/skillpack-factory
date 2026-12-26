"""F10 (PAT-57): lisans ve güvenlik kapısı.

Depoyu ve katalog arşivlerini paket koduna dokunmadan, yalnız standart kütüphaneyle tarar ve bir
bulgu listesi üretir. Her bulgunun kimliği, önem derecesi, yeri ve durumu (açık / istisna) vardır;
istisnalar `kalite/istisnalar.json` dosyasındaki gerekçeyle bağlanır.

Kapı kararı: açık `kritik` veya `yuksek` bulgu varsa KALDI (çıkış 1), yoksa GECTI (çıkış 0).

Taranan:
  K-ARSIV   katalog arşivi yolları güvenli mi, tek kök = paket adı, dosya adı = ad-sürüm
  K-OZET    files_sha256 her dosyayı bir kez kapsıyor ve özetler tutuyor mu
  K-LISANS  birinci taraf MIT, LICENSE/NOTICE var, bileşen SPDX'leri §4.4 izin listesinde, OR dalı seçilmiş
  K-KOKEN   source/implementation tutarlı; kaynak varsa kimliksiz HTTPS ve 40 haneli commit
  K-BAGIMLI bağımlılık sürüm + SHA-256 + dağıtım + lisans bileşeni; requirements-runtime.txt ile aynı
  K-IZIN    paket kodunda ağ, süreç, yerel kod yükleme (izin ihlali sinyalleri)
  K-ONAY    künyede usta_onayi `pending` (§3)
  D-SIR     depo ve arşiv içeriğinde sır / kişisel veri desenleri
  D-SERVIS  servis yapılandırmasında satır içi sır, kimliksiz düz HTTP, depo içi kimlik dosyası
  D-KILIT   requirements dosyasında sabitlenmemiş satır
  D-IZIN    depoda çalıştırılabilir / özel kipli dosya, sır dosyası adı
  O-LISANS  (isteğe bağlı, --ortam) kurulu dağıtımların lisans bildirimi künyeyle uyumlu mu

Kullanım (depo kökünden):
    python3 chain/kalite/kapi.py --rapor chain/runs/f10-kapi [--ortam /home/py312/bin/python]
"""

import argparse
import ast
import hashlib
import json
import re
import subprocess
import sys
import zipfile
from pathlib import Path, PurePosixPath

KOK = Path(__file__).resolve().parents[2]
CHAIN = KOK / "chain"
sys.path.insert(0, str(CHAIN))
from skillchain import vendor  # noqa: E402
KATALOGLAR = ("chain/catalog", "chain/catalog-deneysel", "chain/catalog-deney-ag")
IZINLI_SPDX = {"MIT", "BSD-2-Clause", "BSD-3-Clause", "Apache-2.0", "ISC", "PSF-2.0", "Python-2.0"}
ONEM_SIRASI = ["kritik", "yuksek", "orta", "dusuk", "bilgi"]
HEX40 = re.compile(r"^[0-9a-f]{40}$")
HEX64 = re.compile(r"^[0-9a-f]{64}$")
SURUM = re.compile(r"^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$")
YOL_BILESENI = re.compile(r"^[A-Za-z0-9_][A-Za-z0-9._-]*$")

# İzin ihlali sinyalleri: işlev §6'ya göre ağ, dış süreç ve yerel kod yüklemesi kullanamaz.
YASAK_MODUL = {
    "socket": "ag", "ssl": "ag", "http": "ag", "urllib": "ag", "ftplib": "ag", "smtplib": "ag",
    "requests": "ag", "httpx": "ag", "aiohttp": "ag", "subprocess": "surec", "multiprocessing": "surec",
    "pty": "surec", "ctypes": "yerel_kod", "cffi": "yerel_kod",
}
YASAK_CAGRI = {"system", "popen", "execv", "execve", "execvp", "spawnv", "fork", "eval", "exec"}

# Sır ve kişisel veri desenleri; redact.py'deki desenlerden bağımsız olarak burada yeniden yazıldı.
SIR_DESENLERI = [
    ("ozel_anahtar", "kritik", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----")),
    ("api_anahtari", "kritik", re.compile(r"\b(?:ghp|gho|ghs|ghu|ghr)_[A-Za-z0-9]{30,}")),
    ("api_anahtari", "kritik", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{30,}")),
    ("api_anahtari", "kritik", re.compile(r"\bhf_[A-Za-z0-9]{30,}")),
    ("api_anahtari", "kritik", re.compile(r"\bsk-(?:ant-)?[A-Za-z0-9_-]{20,}")),
    ("api_anahtari", "kritik", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}")),
    ("api_anahtari", "kritik", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("bearer", "yuksek", re.compile(r"(?i)\bbearer\s+[A-Za-z0-9._~+/=-]{20,}")),
    ("atama", "yuksek", re.compile(
        r"(?i)\b(?:api[_-]?key|access[_-]?token|secret|password|parola|şifre)\b[\"']?\s*[:=]\s*[\"']?"
        r"(?!null\b|none\b|\$|<|\{|os\.environ)(?P<value>[A-Za-z0-9+/_.-]{12,})")),
    ("iban", "yuksek", re.compile(r"(?<![0-9A-Za-z])TR[0-9]{2}(?: ?[0-9]{4}){5} ?[0-9]{2}(?![0-9A-Za-z])")),
    ("kart", "yuksek", re.compile(r"(?<![0-9A-Za-z.])(?:4[0-9]{3}|5[1-5][0-9]{2})(?:[ -]?[0-9]{4}){3}(?![0-9A-Za-z])")),
    ("eposta", "orta", re.compile(r"(?<![A-Za-z0-9._%+-])[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")),
    ("telefon", "orta", re.compile(r"(?<![0-9A-Za-z])(?:\+90|0)[ (]*5[0-9]{2}[ )]*[0-9]{3}[ -]?[0-9]{2}[ -]?[0-9]{2}(?![0-9A-Za-z])")),
]
# Kural gereği zararsız: birinci taraf yazar adresi ve örnek alan adları.
ZARARSIZ_EPOSTA = re.compile(r"@(?:example\.(?:com|org|net)|anthropic\.com|users\.noreply\.github\.com)$")
SIR_DOSYA_ADI = re.compile(r"(?i)(?:^|/)(?:\.env(?:\..*)?|id_rsa|id_ed25519|.*\.pem|.*\.key|.*\.p12|"
                           r".*\.anahtar|kimlikler\.json|credentials\.json)$")


def _tc_gecerli(s):
    """TC kimlik no sağlama toplamı: yalnız geçerli olanlar bulgu olur (rastgele 11 hane değil)."""
    d = [int(c) for c in s]
    if d[0] == 0:
        return False
    return (((d[0] + d[2] + d[4] + d[6] + d[8]) * 7 - (d[1] + d[3] + d[5] + d[7])) % 10 == d[9]
            and sum(d[:10]) % 10 == d[10])


TCKN = re.compile(r"(?<![0-9A-Za-z])[1-9][0-9]{10}(?![0-9A-Za-z])")


def _python_symbol_assignments(text):
    """AST ile kanıtlanan, düz metin yerine isim/çağrı olan atamaları bul."""
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return set()
    lines = text.splitlines(keepends=True)
    start = [0]
    for line in lines:
        start.append(start[-1] + len(line))
    symbols = set()
    for node in ast.walk(tree):
        if not isinstance(node, (ast.Assign, ast.AnnAssign, ast.NamedExpr, ast.keyword)):
            continue
        value = node.value
        if isinstance(value, ast.Call):
            value = value.func
        if not isinstance(value, (ast.Name, ast.Attribute)) or value.lineno != value.end_lineno:
            continue
        # AST sütunları UTF-8 baytı, regex konumu ise karakter sayısıdır.
        column = len(lines[value.lineno - 1].encode("utf-8")[:value.col_offset].decode("utf-8"))
        symbols.add((start[value.lineno - 1] + column, ast.get_source_segment(text, value)))
    return symbols


def _attribution_email(text, match, kind):
    """Yalnız doğrulanmış upstream iletişim ve telif satırlarını ayır."""
    start = text.rfind("\n", 0, match.start()) + 1
    end = text.find("\n", match.end())
    line = text[start:end if end != -1 else len(text)]
    header_end = re.search(r"\r?\n\r?\n", text) if kind == "metadata" else None
    if kind == "metadata" and (header_end is None or start < header_end.start()) and re.match(r"(?i)^(?:Author|Maintainer)-email:", line):
        return True
    if kind in ("license", "metadata") and re.match(r"(?i)^\s*copyright\b", line):
        return True
    if kind in ("authors", "metadata"):
        # Yaygın CONTRIBUTORS/AUTHORS listeleri ve paket açıklamasındaki yazar kayıtları.
        contact = re.match(r"^\s*[-*]\s+[^<>]+<([^<>]+)>", line) or re.search(r"(?i)\bwas written by\b[^<>]+<([^<>]+)>", line)
        if kind == "authors" and contact is None:
            contact = re.search(r"(?i)\bmailing list\s*\(([^()]+)\)", line)
        if contact and contact.start(1) <= match.start() - start and match.end() - start <= contact.end(1):
            return True
    return False


def _attribution_kind(path):
    name = PurePosixPath(path).name.casefold()
    if path.endswith(".dist-info/METADATA"):
        return "metadata"
    if name.startswith(("authors", "contributors")):
        return "authors"
    if name.startswith(("license", "licence", "copying", "notice")):
        return "license"
    return None


class Kapi:
    def __init__(self, kok=KOK, istisnalar=None):
        self.kok = Path(kok)
        self.bulgular = []
        self.istisnalar = istisnalar if istisnalar is not None else []
        self.taranan = {"arsiv": 0, "dosya": 0, "arsiv_icerigi": 0, "upstream_atif_eposta": 0}
        self._verified_license_texts = {}

    # ------------------------------------------------------------------ kayıt
    def ekle(self, kontrol, onem, yer, mesaj, iz=None):
        kimlik = hashlib.sha256(f"{kontrol}|{yer}|{iz or mesaj}".encode("utf-8")).hexdigest()[:12]
        sahip = ("paket " + yer.split(":")[0].rsplit("/", 1)[-1]) if kontrol.startswith("K-") else \
            ("ortam" if kontrol.startswith("O-") else "depo")
        bulgu = {"id": f"{kontrol}-{kimlik}", "kontrol": kontrol, "onem": onem, "yer": yer, "mesaj": mesaj,
                 "durum": "acik", "sahip": sahip,
                 "karar": "duzelt" if onem in ("kritik", "yuksek") else "incele",
                 "kanit": f"kapi.py {kontrol} taraması, yer {yer}"}
        for ist in self.istisnalar:
            if ist["kontrol"] == kontrol and re.fullmatch(ist["yer"], yer) and \
                    (ist.get("mesaj") is None or re.search(ist["mesaj"], mesaj)):
                bulgu.update(durum="istisna", karar="istisna", gerekce=ist["gerekce"],
                             onaylayan=ist.get("onaylayan", ""), kanit=ist.get("kanit", bulgu["kanit"]))
                ist["_kullanildi"] = True
                break
        if bulgu not in self.bulgular:
            self.bulgular.append(bulgu)

    # ------------------------------------------------------------------ paketler
    def paketleri_tara(self):
        kilit = self._kilit_oku(self.kok / "chain" / "requirements-runtime.txt")
        for katalog in KATALOGLAR:
            for arsiv in sorted((self.kok / katalog).glob("*.zip")):
                self.taranan["arsiv"] += 1
                self._paket(arsiv, f"{katalog}/{arsiv.name}", kilit)

    def _paket(self, arsiv, yer, kilit):
        try:
            zf = zipfile.ZipFile(arsiv)
            uyeler = zf.infolist()
        except (zipfile.BadZipFile, OSError):
            self.ekle("K-ARSIV", "kritik", yer, "arşiv açılamadı")
            return
        adlar = [u.filename for u in uyeler]
        kokler = {PurePosixPath(a).parts[0] for a in adlar if a}
        for u in uyeler:
            parcalar = PurePosixPath(u.filename).parts
            if u.filename.startswith("/") or ".." in parcalar or u.is_dir() or \
                    not all(YOL_BILESENI.match(p) and not p.endswith(".") for p in parcalar):
                self.ekle("K-ARSIV", "kritik", f"{yer}:{u.filename}", "güvensiz veya standart dışı arşiv yolu")
            if (u.external_attr >> 16) & 0o170000 not in (0, 0o100000):
                self.ekle("K-ARSIV", "kritik", f"{yer}:{u.filename}", "normal dosya olmayan girdi (bağlantı/özel)")
            if u.flag_bits & 0x1:
                self.ekle("K-ARSIV", "kritik", f"{yer}:{u.filename}", "şifreli girdi")
        if len(adlar) != len({a.lower() for a in adlar}):
            self.ekle("K-ARSIV", "kritik", yer, "büyük/küçük harf duyarsız yinelenen yol")
        if len(kokler) != 1:
            self.ekle("K-ARSIV", "kritik", yer, "arşivde tek üst dizin yok")
            return
        kok = kokler.pop()
        try:
            manifest = json.loads(zf.read(f"{kok}/manifest.json"))
        except (KeyError, ValueError):
            self.ekle("K-ARSIV", "kritik", yer, "manifest.json okunamadı")
            return
        ad, surum = manifest.get("name"), manifest.get("version")
        if ad != kok or arsiv.name != f"{ad}-{surum}.zip" or not SURUM.match(str(surum)):
            self.ekle("K-ARSIV", "yuksek", yer, "arşiv adı, kök dizin ve künye kimliği uyuşmuyor")

        # K-OZET
        envanter = manifest.get("files_sha256", {})
        dosyalar = {a[len(kok) + 1:]: a for a in adlar if a != f"{kok}/manifest.json"}
        for eksik in sorted(set(dosyalar) - set(envanter)):
            self.ekle("K-OZET", "yuksek", f"{yer}:{eksik}", "dosya künye envanterinde yok")
        for fazla in sorted(set(envanter) - set(dosyalar)):
            self.ekle("K-OZET", "yuksek", f"{yer}:{fazla}", "envanterdeki dosya arşivde yok")
        for yol in sorted(set(dosyalar) & set(envanter)):
            if hashlib.sha256(zf.read(dosyalar[yol])).hexdigest() != envanter[yol]:
                self.ekle("K-OZET", "kritik", f"{yer}:{yol}", "dosya özeti künyeyle uyuşmuyor")

        # K-LISANS
        lisans = manifest.get("license", {})
        if lisans.get("first_party") != "MIT" or manifest.get("author") != "Skillpack contributors":
            self.ekle("K-LISANS", "yuksek", yer, "birinci taraf lisansı MIT / yazar 'Skillpack contributors' değil")
        for zorunlu in ("LICENSE", "NOTICE"):
            if zorunlu not in dosyalar:
                self.ekle("K-LISANS", "yuksek", f"{yer}:{zorunlu}", "zorunlu lisans dosyası yok")
        if "LICENSE" in dosyalar and b"MIT License" not in zf.read(dosyalar["LICENSE"]) and \
                b"Permission is hereby granted, free of charge" not in zf.read(dosyalar["LICENSE"]):
            self.ekle("K-LISANS", "yuksek", f"{yer}:LICENSE", "LICENSE MIT metnini içermiyor")
        bilesenler = {}
        for b in lisans.get("components", []):
            bid = b.get("id")
            if bid in bilesenler:
                self.ekle("K-LISANS", "orta", f"{yer}:{bid}", "yinelenen lisans bileşeni kimliği")
            bilesenler[bid] = b
            etkin = b.get("effective_spdx") or []
            if not etkin:
                self.ekle("K-LISANS", "yuksek", f"{yer}:{bid}", "etkin SPDX boş", iz=bid)
            for spdx in etkin:
                if spdx not in IZINLI_SPDX:
                    self.ekle("K-LISANS", "yuksek", f"{yer}:{bid}", f"izin listesi dışı lisans: {spdx}", iz=spdx)
            beyan = b.get("declared_expression", "")
            if " OR " in beyan:
                try:
                    choices = vendor._license_choices(vendor._license_tokens(beyan))
                except vendor.LicenseError:
                    choices = set()
                if frozenset(s.casefold() for s in etkin) not in choices:
                    self.ekle("K-LISANS", "orta", f"{yer}:{bid}", "OR ifadesinde tek dal seçilmemiş")
            dallar = set(re.split(r"\s+(?:OR|AND)\s+|[()]", beyan)) - {""}
            if etkin and not set(etkin) <= dallar:
                self.ekle("K-LISANS", "yuksek", f"{yer}:{bid}", "etkin lisans beyan edilen ifadede yok")
            if b.get("scope") == "skill":
                for metin in b.get("texts", []) + b.get("paths", []):
                    if metin not in dosyalar:
                        self.ekle("K-LISANS", "yuksek", f"{yer}:{bid}", f"lisans/yol kaydı pakette yok: {metin}")
                if not b.get("texts"):
                    self.ekle("K-LISANS", "yuksek", f"{yer}:{bid}", "pakete alınan bileşenin lisans metni yok")
            elif b.get("scope") == "environment" and (b.get("texts") or b.get("paths")):
                self.ekle("K-LISANS", "orta", f"{yer}:{bid}", "ortam bileşeninde paths/texts boş olmalı")

        # K-KOKEN
        tur = manifest.get("implementation", {}).get("kind")
        kaynak = manifest.get("source")
        if tur == "original" and kaynak is not None:
            self.ekle("K-KOKEN", "yuksek", yer, "original türde source null olmalı")
        if tur in ("upstream_direct", "upstream_adapted"):
            if not isinstance(kaynak, dict):
                self.ekle("K-KOKEN", "yuksek", yer, "kaynaklı türde source kaydı yok")
            else:
                depo = str(kaynak.get("repository", ""))
                if not depo.startswith("https://") or "@" in depo.split("/")[2] or "?" in depo:
                    self.ekle("K-KOKEN", "yuksek", yer, "kaynak deposu kimliksiz HTTPS adresi değil")
                if not HEX40.match(str(kaynak.get("commit", ""))):
                    self.ekle("K-KOKEN", "yuksek", yer, "kaynak commit 40 haneli tam kimlik değil")
        elif tur != "original":
            self.ekle("K-KOKEN", "yuksek", yer, f"bilinmeyen implementation.kind: {tur}")
        if manifest.get("implementation", {}).get("path") not in dosyalar:
            self.ekle("K-KOKEN", "yuksek", yer, "implementation.path pakette yok")

        # K-BAGIMLI
        verified_text_paths = {}
        try:
            for d in vendor.dependencies(manifest, dosyalar):
                wheel = vendor.wheel_files(zf.read(dosyalar[d["path"]]), d)
                attribution_paths = {}
                try:
                    vendor.verify_license(wheel, d, manifest, lambda p: zf.read(dosyalar[p]))
                    _, evidence = vendor.wheel_license_evidence(wheel)
                    attribution_paths = {p: _attribution_kind(p) for p in evidence}
                    attribution_paths.update({p: "metadata" for p in wheel if p.endswith(".dist-info/METADATA")})
                    for p in bilesenler[d["component_id"]]["texts"]:
                        data = zf.read(dosyalar[p])
                        kind = next((attribution_paths[n] for n, raw in evidence.items() if raw == data), None)
                        if kind:
                            verified_text_paths[p] = kind
                            self._verified_license_texts[hashlib.sha256(data).hexdigest()] = kind
                except vendor.LicenseError as exc:
                    self.ekle("K-LISANS", "yuksek", f"{yer}:{d['path']}", str(exc))
                for path, data in sorted(wheel.items()):
                    self._sir_tara(data, f"{yer}:{d['path']}:{path}", attribution=attribution_paths.get(path))
        except (ValueError, KeyError, TypeError, OSError, zipfile.BadZipFile) as exc:
            self.ekle("K-BAGIMLI", "yuksek", yer, f"vendor doğrulaması başarısız: {exc.__class__.__name__}")
        for d in manifest.get("runtime", {}).get("dependencies", []):
            dyer = f"{yer}:{d.get('name')}"
            if not d.get("version") or not HEX64.match(str(d.get("sha256", ""))) or not d.get("distribution"):
                self.ekle("K-BAGIMLI", "orta", dyer, "bağımlılık sürüm, dağıtım ve SHA-256 ile sabitlenmemiş")
            if d.get("component_id") not in bilesenler:
                self.ekle("K-BAGIMLI", "orta", dyer, "bağımlılığın lisans bileşeni kaydı yok")
            if d.get("path") is not None:
                continue
            if d.get("scope") == "runtime" and kilit and d.get("name") in kilit:
                surum, ozetler = kilit[d["name"]]
                if surum != d.get("version") or d.get("sha256") not in ozetler:
                    self.ekle("K-BAGIMLI", "orta", dyer, "requirements-runtime.txt ile sürüm/özet farklı")
            elif d.get("scope") == "runtime" and kilit:
                self.ekle("K-BAGIMLI", "dusuk", dyer, "çalışma bağımlılığı requirements-runtime.txt içinde yok")

        # K-IZIN
        for yol, tam in sorted(dosyalar.items()):
            if yol.startswith("tool/") and yol.endswith(".py"):
                self._izin_tara(zf.read(tam), f"{yer}:{yol}")
            elif yol.startswith("tool/") and zf.read(tam)[:4] == b"\x7fELF":
                self.ekle("K-IZIN", "orta", f"{yer}:{yol}",
                          "derlenmiş ikili: kaynakla bağı ve sistem çağrıları statik taranamadı")

        # K-ONAY
        if manifest.get("usta_onayi") != "pending":
            self.ekle("K-ONAY", "orta", yer, "künyede usta_onayi 'pending' olmalı (§3)")

        # D-SIR arşiv içeriği
        for yol, tam in sorted(dosyalar.items()):
            self.taranan["arsiv_icerigi"] += 1
            self._sir_tara(zf.read(tam), f"{yer}:{yol}", attribution=verified_text_paths.get(yol))

    def _izin_tara(self, kaynak, yer):
        try:
            agac = ast.parse(kaynak)
        except SyntaxError:
            self.ekle("K-IZIN", "yuksek", yer, "kaynak ayrıştırılamadı")
            return
        for dugum in ast.walk(agac):
            moduller = []
            if isinstance(dugum, ast.Import):
                moduller = [a.name for a in dugum.names]
            elif isinstance(dugum, ast.ImportFrom) and dugum.module:
                moduller = [dugum.module]
            elif isinstance(dugum, ast.Call):
                f = dugum.func
                ad = f.attr if isinstance(f, ast.Attribute) else (f.id if isinstance(f, ast.Name) else "")
                if ad in YASAK_CAGRI:
                    self.ekle("K-IZIN", "yuksek", yer, f"yasak çağrı: {ad}", iz=ad)
                if ad == "__import__":
                    self.ekle("K-IZIN", "yuksek", yer, "dinamik içe aktarma", iz=ad)
            for m in moduller:
                tur = YASAK_MODUL.get(m.split(".")[0])
                if tur:
                    self.ekle("K-IZIN", "yuksek", yer, f"{tur}: {m} içe aktarılıyor", iz=m)

    # ------------------------------------------------------------------ depo
    def depoyu_tara(self):
        try:
            cikti = subprocess.run(["git", "-C", str(self.kok), "ls-files", "-s", "-z"], capture_output=True,
                                   check=True).stdout.decode("utf-8")
            girdiler = [s.split("\t", 1) for s in cikti.split("\0") if s]
            dosyalar = [(bas.split()[0], yol) for bas, yol in girdiler]
        except (OSError, subprocess.CalledProcessError):
            dosyalar = [("100644", str(p.relative_to(self.kok))) for p in self.kok.rglob("*")
                        if p.is_file() and ".git" not in p.parts]
        for kip, yol in sorted(dosyalar, key=lambda x: x[1]):
            self.taranan["dosya"] += 1
            if kip not in ("100644", "100755"):
                self.ekle("D-IZIN", "yuksek", yol, f"normal dosya olmayan depo girdisi (kip {kip})")
            elif kip == "100755":
                self.ekle("D-IZIN", "dusuk", yol, "çalıştırılabilir kipli dosya")
            if SIR_DOSYA_ADI.search(yol):
                self.ekle("D-IZIN", "yuksek", yol, "sır dosyası adı depoda")
            tam = self.kok / yol
            try:
                veri = tam.read_bytes()
            except OSError:
                continue
            if yol.endswith(".zip"):
                if not any(yol.startswith(k + "/") for k in KATALOGLAR):
                    self._zip_sir_tara(veri, yol)
                continue
            attribution = self._verified_license_texts.get(hashlib.sha256(veri).hexdigest()) if yol.startswith("chain/fabrika/lisanslar/") else None
            self._sir_tara(veri, yol, attribution=attribution)
        for yol in sorted((self.kok / "chain" / "servis").glob("*.json")):
            self._servis(yol)
        self._kilit_denetle(self.kok / "chain" / "requirements-runtime.txt")

    def _zip_sir_tara(self, veri, yer):
        import io
        try:
            zf = zipfile.ZipFile(io.BytesIO(veri))
            for u in zf.infolist():
                if not u.is_dir() and u.file_size <= 8 << 20:
                    self.taranan["arsiv_icerigi"] += 1
                    self._sir_tara(zf.read(u), f"{yer}:{u.filename}")
        except (zipfile.BadZipFile, OSError, RuntimeError):
            self.ekle("D-SIR", "orta", yer, "arşiv içeriği taranamadı")

    def _sir_tara(self, veri, yer, *, attribution=None):
        if b"\0" in veri[:4096]:
            return  # ikili dosya
        metin = veri.decode("utf-8", "replace")
        symbols = None
        for tur, onem, desen in SIR_DESENLERI:
            for m in desen.finditer(metin):
                parca = m.group(0)
                if tur == "eposta" and ZARARSIZ_EPOSTA.search(parca):
                    continue
                if tur == "eposta" and attribution and _attribution_email(metin, m, attribution):
                    self.taranan["upstream_atif_eposta"] += 1
                    continue
                if tur == "atama" and yer.endswith(".py"):
                    if symbols is None:
                        symbols = _python_symbol_assignments(metin)
                    if (m.start("value"), m.group("value")) in symbols:
                        continue
                iz = hashlib.sha256(parca.encode("utf-8")).hexdigest()[:16]
                self.ekle("D-SIR", onem, yer, f"{tur} deseni (değer gösterilmez, özet {iz})", iz=iz)
        for m in TCKN.finditer(metin):
            if _tc_gecerli(m.group(0)):
                iz = hashlib.sha256(m.group(0).encode()).hexdigest()[:16]
                self.ekle("D-SIR", "yuksek", yer, f"geçerli TC kimlik no deseni (özet {iz})", iz=iz)

    def _servis(self, yol):
        yer = str(yol.relative_to(self.kok))
        try:
            cfg = json.loads(yol.read_text(encoding="utf-8"))
        except ValueError:
            self.ekle("D-SERVIS", "yuksek", yer, "yapılandırma JSON değil")
            return
        for ad, s in cfg.get("servisler", {}).items():
            taban = str(s.get("taban", ""))
            yerel = re.match(r"^http://(?:127\.0\.0\.1|localhost|\[::1\])(?::\d+)?$", taban)
            if not taban.startswith("https://") and not yerel:
                self.ekle("D-SERVIS", "yuksek", f"{yer}:{ad}", "yerel olmayan serviste düz HTTP")
            k = s.get("kimlik")
            if k is not None:
                if not isinstance(k, dict) or k.get("kaynak") not in ("env", "dosya"):
                    self.ekle("D-SERVIS", "kritik", f"{yer}:{ad}", "kimlik satır içi değer olabilir")
                elif set(k) - {"kaynak", "ad", "yol", "baslik", "onek"}:
                    self.ekle("D-SERVIS", "kritik", f"{yer}:{ad}", "kimlik kaydında beklenmeyen alan")
                elif k["kaynak"] == "dosya":
                    hedef = Path(str(k.get("yol", "")))
                    try:
                        hedef.resolve().relative_to(self.kok)
                        self.ekle("D-SERVIS", "kritik", f"{yer}:{ad}", "kimlik dosyası depo içinde")
                    except ValueError:
                        pass
            ucret = s.get("ucret") if isinstance(s.get("ucret"), dict) else {}
            if s.get("ucretli") and not (s.get("kota") and ucret.get("birim") and ucret.get("tavan")):
                self.ekle("D-SERVIS", "yuksek", f"{yer}:{ad}", "ücretli serviste kota/harcama tavanı yok")

    @staticmethod
    def _kilit_oku(yol):
        kilit = {}
        if yol.is_file():
            for satir in yol.read_text(encoding="utf-8").splitlines():
                # Bir sürüme birden çok özet olabilir (her işletim sistemi/mimari için ayrı tekerlek).
                m = re.match(r"^([A-Za-z0-9_.-]+)==([^\s]+)((?:\s+--hash=sha256:[0-9a-f]{64})+)$", satir.strip())
                if m:
                    kilit[m.group(1).lower()] = (m.group(2), frozenset(re.findall(r"[0-9a-f]{64}", m.group(3))))
        return kilit

    def _kilit_denetle(self, yol):
        if not yol.is_file():
            self.ekle("D-KILIT", "orta", str(yol), "kilit dosyası yok")
            return
        for no, satir in enumerate(yol.read_text(encoding="utf-8").splitlines(), 1):
            s = satir.strip()
            if s and not s.startswith("#") and not re.match(
                    r"^[A-Za-z0-9_.-]+==[^\s]+(\s+--hash=sha256:[0-9a-f]{64})+$", s):
                self.ekle("D-KILIT", "orta", f"{yol.relative_to(self.kok)}:{no}", "satır sürüm ve özetle sabitlenmemiş")

    # ------------------------------------------------------------------ ortam (isteğe bağlı)
    def ortami_tara(self, python):
        prog = ("import json,importlib.metadata as m\n"
                "o={}\n"
                "for d in m.distributions():\n"
                " md=d.metadata\n"
                " o[md['Name'].lower()]={'surum':d.version,'ifade':md.get('License-Expression'),"
                "'lisans':(md.get('License') or '')[:80],"
                "'siniflar':[c for c in md.get_all('Classifier') or [] if c.startswith('License')]}\n"
                "print(json.dumps(o))")
        try:
            kurulu = json.loads(subprocess.run([python, "-I", "-c", prog], capture_output=True, check=True,
                                               timeout=60).stdout)
        except (OSError, ValueError, subprocess.SubprocessError):
            self.ekle("O-LISANS", "orta", python, "ortam okunamadı")
            return {}
        beyan = {}
        for katalog in KATALOGLAR[:1]:
            for arsiv in sorted((self.kok / katalog).glob("*-0.1.1.zip")):
                zf = zipfile.ZipFile(arsiv)
                ad = zf.namelist()[0].split("/")[0]
                m = json.loads(zf.read(f"{ad}/manifest.json"))
                for b in m["license"]["components"]:
                    beyan[b["id"].lower()] = b
        sonuc = {}
        for ad, b in sorted(beyan.items()):
            k = kurulu.get(ad)
            if k is None:
                continue  # test kapsamlı bileşen (pytest vb.) bu ortamda kurulu olmayabilir
            sinyal = " ".join(filter(None, [k["ifade"], k["lisans"], *k["siniflar"]]))
            sonuc[ad] = {"surum": k["surum"], "kunye": b["declared_expression"], "sinyal": sinyal}
            esleme = {"MIT": "MIT", "Apache-2.0": "Apache", "BSD-2-Clause": "BSD", "BSD-3-Clause": "BSD",
                      "PSF-2.0": "Python Software Foundation", "ISC": "ISC"}
            if not any(esleme.get(spdx, spdx).lower() in sinyal.lower() for spdx in b["effective_spdx"]) and \
                    not any(spdx in sinyal for spdx in b["effective_spdx"]):
                self.ekle("O-LISANS", "orta", f"ortam:{ad}",
                          f"kurulu dağıtımın lisans bildirimi künyedeki {b['effective_spdx']} ile eşleşmedi")
        return sonuc

    # ------------------------------------------------------------------ özet
    def ozet(self):
        sayac = {o: {"acik": 0, "istisna": 0} for o in ONEM_SIRASI}
        for b in self.bulgular:
            sayac[b["onem"]][b["durum"]] += 1
        acik_engel = sum(sayac[o]["acik"] for o in ("kritik", "yuksek"))
        kullanilmayan = [i["gerekce"][:60] for i in self.istisnalar if not i.get("_kullanildi")]
        return {"karar": "GECTI" if acik_engel == 0 else "KALDI", "sayilar": sayac, "taranan": self.taranan,
                "kullanilmayan_istisna": kullanilmayan}


def istisnalari_oku(yol):
    if yol and Path(yol).is_file():
        return json.loads(Path(yol).read_text(encoding="utf-8"))["istisnalar"]
    return []


def markdown(rapor):
    o = rapor["ozet"]
    satirlar = [f"# Lisans ve güvenlik kapısı: {o['karar']}", "",
                f"Taranan: {o['taranan']['arsiv']} katalog arşivi, {o['taranan']['dosya']} depo dosyası, "
                f"{o['taranan']['arsiv_icerigi']} arşiv içi dosya.", "",
                "| Önem | Açık | İstisna |", "| --- | --- | --- |"]
    for onem, s in o["sayilar"].items():
        satirlar.append(f"| {onem} | {s['acik']} | {s['istisna']} |")
    satirlar += ["", "Karar: `duzelt` açık kritik/yüksek bulgudur ve kapıyı kapatır; `incele` açık orta/düşük "
                 "bulgudur; `istisna` gerekçe, onaylayan ve kanıtla kayıtlıdır (kalite/istisnalar.json).", "",
                 "| Kimlik | Önem | Karar | Sahip | Yer | Bulgu | Gerekçe ve kanıt |",
                 "| --- | --- | --- | --- | --- | --- | --- |"]
    for b in sorted(rapor["bulgular"], key=lambda b: (ONEM_SIRASI.index(b["onem"]), b["durum"], b["yer"])):
        ek = f"{b['gerekce']} Onaylayan: {b['onaylayan']}. Kanıt: {b['kanit']}" if b.get("gerekce") else b["kanit"]
        satirlar.append(f"| {b['id']} | {b['onem']} | {b['karar']} | {b['sahip']} | `{b['yer']}` | {b['mesaj']} | {ek} |")
    return "\n".join(satirlar) + "\n"


def calistir(kok=KOK, istisna_yolu=None, ortam=None):
    kapi = Kapi(kok, istisnalari_oku(istisna_yolu))
    kapi.paketleri_tara()
    kapi.depoyu_tara()
    ortam_sonuc = kapi.ortami_tara(ortam) if ortam else None
    rapor = {"format": "skillchain-kapi/0.1", "ozet": kapi.ozet(),
             "bulgular": sorted(kapi.bulgular, key=lambda b: (ONEM_SIRASI.index(b["onem"]), b["id"]))}
    if ortam_sonuc is not None:
        rapor["ortam_lisanslari"] = ortam_sonuc
    return rapor


def main(argv=None):
    p = argparse.ArgumentParser(prog="kapi")
    p.add_argument("--kok", default=str(KOK))
    p.add_argument("--istisnalar", default=str(Path(__file__).with_name("istisnalar.json")))
    p.add_argument("--ortam", default=None, help="lisans sinyalleri okunacak işçi Python'u")
    p.add_argument("--rapor", default=None, help="kapi.json ve kapi.md yazılacak dizin")
    a = p.parse_args(argv)
    rapor = calistir(a.kok, a.istisnalar, a.ortam)
    metin = json.dumps(rapor, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    if a.rapor:
        hedef = Path(a.rapor)
        hedef.mkdir(parents=True, exist_ok=True)
        (hedef / "kapi.json").write_text(metin, encoding="utf-8")
        (hedef / "kapi.md").write_text(markdown(rapor), encoding="utf-8")
    o = rapor["ozet"]
    print(json.dumps({"karar": o["karar"], "sayilar": o["sayilar"]}, ensure_ascii=False))
    return 0 if o["karar"] == "GECTI" else 1


if __name__ == "__main__":
    raise SystemExit(main())
