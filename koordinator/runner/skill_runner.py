"""Evrensel Beceri Çalıştırıcısı (Skill Runner), geliştirme uygulaması.

Komut: skill_runner.py run <name> <version> <archive-sha256>   (iş verisi stdin'den)

DÜRÜSTLÜK NOTU: Bu Runner ağ/dosya sistemi yalıtımı sağlamaz ve §7.4 uyumluluk kanıtı yoktur.
- SKILL_RUNNER_MOD=yayin (varsayılan): yalnız RELEASE_READY paket; yalıtım olmadığı için
  hazırlıkta RUNNER_UNAVAILABLE döner. Yani bu ortamda uygulama çağrısı yapılamaz.
- SKILL_RUNNER_MOD=aday: doğrulayıcının aday kaydı; güvenilen yerel paketler için, yalıtımsız.
Runner içinde beceri adına göre dal, veri dönüşümü veya algoritma yoktur.
"""
import hashlib
import json
import math
import os
import platform
import re
import resource
import signal
import subprocess
import sys
from pathlib import Path

import jsonschema

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ecma import EcmaDogrulayici  # noqa: E402

KOK = Path(__file__).resolve().parent.parent
KATALOG = Path(os.environ.get("SKILL_RUNNER_KATALOG", KOK / "katalog"))
MOD = os.environ.get("SKILL_RUNNER_MOD", "yayin")
YALITIM_VAR = False
SINIR, MAKS_TAM = 65536, 2 ** 53 - 1
PAKET_HATA = {"INPUT_TOO_LARGE": (2, "Girdi boyut sınırını aştı."), "INVALID_JSON": (2, "Girdi geçerli JSON değil."),
              "INVALID_INPUT": (2, "Girdi koşulları karşılanmadı."), "TIMEOUT": (3, "Çağrı süresi doldu."),
              "RESOURCE_LIMIT": (3, "Çalışma kaynağı sınırı aşıldı."), "INTERNAL_ERROR": (3, "İşlev tamamlanamadı.")}
RUNNER_HATA = {"RUNNER_USAGE": "Çalıştırıcı komutu geçersiz.", "PACKAGE_NOT_FOUND": "Beceri paketi bulunamadı.",
               "PACKAGE_REJECTED": "Beceri paketi doğrulanamadı.", "RUNNER_UNAVAILABLE": "Çalıştırma ortamı kullanılamıyor."}


def jcs(v):
    if v is None:
        return "null"
    if v is True:
        return "true"
    if v is False:
        return "false"
    if isinstance(v, int):
        if abs(v) > MAKS_TAM:
            raise ValueError
        return str(v)
    if isinstance(v, float):
        raise ValueError("ondalık JCS biçimlemesi bu geliştirme sürümünde desteklenmez")
    if isinstance(v, str):
        return json.dumps(v, ensure_ascii=False)
    if isinstance(v, list):
        return "[" + ",".join(jcs(x) for x in v) + "]"
    return "{" + ",".join(json.dumps(k, ensure_ascii=False) + ":" + jcs(v[k])
                          for k in sorted(v, key=lambda k: k.encode("utf-16-be"))) + "}"


def ayristir(ham):
    def nesne(c):
        d = {}
        for k, v in c:
            if k in d:
                raise ValueError
            d[k] = v
        return d

    def tam(s):
        n = int(s)
        if abs(n) > MAKS_TAM:
            raise ValueError
        return n

    def ondalik(s):
        x = float(s)
        if not math.isfinite(x):
            raise ValueError
        return x
    if ham.startswith(b"\xef\xbb\xbf"):
        raise ValueError
    v = json.loads(ham.decode("utf-8"), object_pairs_hook=nesne, parse_int=tam, parse_float=ondalik,
                   parse_constant=lambda _: (_ for _ in ()).throw(ValueError()))
    json.dumps(v, ensure_ascii=False).encode("utf-8")  # yalnız vekil karakterde hata
    return v


def cik(govde, kod, tani):
    sys.stderr.write(tani + "\n")
    sys.stdout.buffer.write((jcs(govde) + "\n").encode("utf-8"))
    sys.stdout.flush()
    sys.exit(kod)


def runner_hata(kod_adi):
    cik({"ok": False, "error": {"code": kod_adi, "message": RUNNER_HATA[kod_adi]}}, 4, "isci: baslatilmadi")


def paket_hata(kod_adi, isci="baslatilmadi"):
    kod, mesaj = PAKET_HATA[kod_adi]
    cik({"ok": False, "error": {"code": kod_adi, "message": mesaj}}, kod, f"isci: {isci}")


def main(argv):
    # ---- komut sözleşmesi
    if (len(argv) != 4 or argv[0] != "run" or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", argv[1]) or len(argv[1]) > 64
            or not re.fullmatch(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)", argv[2])
            or not re.fullmatch(r"[a-f0-9]{64}", argv[3]) or MOD not in ("yayin", "aday")):
        runner_hata("RUNNER_USAGE")
    _, ad, surum, ozet = argv
    # ---- 1. paketi çöz
    try:
        katalog = json.loads((KATALOG / "katalog.json").read_text("utf-8"))
    except Exception:
        runner_hata("RUNNER_UNAVAILABLE")
    kayit = next((p for p in katalog["paketler"] if (p["name"], p["version"], p["archive_sha256"]) == (ad, surum, ozet)), None)
    if kayit is None:
        runner_hata("PACKAGE_NOT_FOUND")
    if MOD == "yayin" and kayit["karar"] != "RELEASE_READY":
        runner_hata("PACKAGE_REJECTED")
    if MOD == "aday" and kayit["karar"] == "REJECTED":
        runner_hata("PACKAGE_REJECTED")
    zip_yolu, kok = KATALOG / kayit["zip"], KATALOG / kayit["kok"]
    try:
        if hashlib.sha256(zip_yolu.read_bytes()).hexdigest() != ozet:
            runner_hata("PACKAGE_REJECTED")
        manifest_ham = (kok / "manifest.json").read_bytes()
        m = json.loads(manifest_ham)
        if (m.get("standard_version"), m.get("name"), m.get("version")) != ("3.0.0", ad, surum):
            runner_hata("PACKAGE_REJECTED")
        gercek = {str(p.relative_to(kok)) for p in kok.rglob("*") if p.is_file()} - {"manifest.json"}
        if gercek != set(m["files_sha256"]) or any(
                hashlib.sha256((kok / y).read_bytes()).hexdigest() != h for y, h in m["files_sha256"].items()):
            runner_hata("PACKAGE_REJECTED")
        # ---- 2. şemalar ve ortam (paket kodu yüklenmeden)
        girdi_sema = json.loads((kok / "schema/input.schema.json").read_text("utf-8"))
        cikti_sema = json.loads((kok / "schema/output.schema.json").read_text("utf-8"))
        jsonschema.Draft202012Validator.check_schema(girdi_sema)
        jsonschema.Draft202012Validator.check_schema(cikti_sema)
    except SystemExit:
        raise
    except Exception:
        runner_hata("PACKAGE_REJECTED")
    if MOD == "yayin" and not YALITIM_VAR:
        runner_hata("RUNNER_UNAVAILABLE")
    # İşçi yorumlayıcısı yapılandırmadan gelir; sürümü künyeyle aşağıda karşılaştırılır.
    python_yolu = os.environ.get("SKILL_RUNNER_PYTHON") or getattr(sys, "_base_executable", "") or ""
    if not os.path.isabs(python_yolu) or not os.access(python_yolu, os.X_OK):
        runner_hata("RUNNER_UNAVAILABLE")
    surum_cikti = subprocess.run([python_yolu, "-c", "import platform;print(platform.python_version())"],
                                 capture_output=True, text=True, env={}).stdout.strip()
    if surum_cikti != m["runtime"]["python"] or f"linux-{platform.machine()}" != m["runtime"]["platform"]:
        runner_hata("RUNNER_UNAVAILABLE")
    # ---- 3. girdiyi doğrula (hata durumunda işçi başlatılmaz)
    ham = sys.stdin.buffer.read(SINIR + 1)
    if len(ham) > SINIR:
        paket_hata("INPUT_TOO_LARGE")
    try:
        nesne = ayristir(ham)
    except Exception:
        paket_hata("INVALID_JSON")
    if not isinstance(nesne, dict) or not EcmaDogrulayici(girdi_sema).is_valid(nesne):
        paket_hata("INVALID_INPUT")
    # ---- 4. tek işçi
    sinir = m["limits"]

    def kisitla():
        resource.setrlimit(resource.RLIMIT_CPU, (math.ceil(sinir["cpu_ms"] / 1000),) * 2)
        resource.setrlimit(resource.RLIMIT_AS, (sinir["memory_bytes"],) * 2)
    isci = subprocess.Popen([python_yolu, "-B", "tool/main.py"], cwd=kok, stdin=subprocess.PIPE,
                            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, env={},
                            start_new_session=True, preexec_fn=kisitla)
    try:
        cikti, _ = isci.communicate(ham, timeout=sinir["wall_ms"] / 1000)
    except subprocess.TimeoutExpired:
        os.killpg(isci.pid, signal.SIGKILL)
        isci.wait()
        paket_hata("TIMEOUT", "baslatildi")
    if isci.returncode in (-signal.SIGXCPU, -signal.SIGKILL):
        paket_hata("RESOURCE_LIMIT", "baslatildi")
    if len(cikti) > sinir["output_bytes"]:
        paket_hata("RESOURCE_LIMIT", "baslatildi")
    # ---- 5. yanıtı doğrula
    try:
        yanit = ayristir(cikti)
        assert cikti == (jcs(yanit) + "\n").encode("utf-8")
        assert EcmaDogrulayici(cikti_sema).is_valid(yanit)
        if yanit["ok"]:
            assert isci.returncode == 0
        else:
            kod, mesaj = PAKET_HATA[yanit["error"]["code"]]
            assert (isci.returncode, yanit["error"]["message"]) == (kod, mesaj)
            assert yanit["error"]["code"] not in ("TIMEOUT", "RESOURCE_LIMIT")  # gözetmen doğrulamadı
    except Exception:
        paket_hata("INTERNAL_ERROR", "baslatildi")
    sys.stderr.write("isci: baslatildi\n")
    sys.stdout.buffer.write(cikti)
    sys.stdout.flush()
    sys.exit(isci.returncode)


if __name__ == "__main__":
    main(sys.argv[1:])
