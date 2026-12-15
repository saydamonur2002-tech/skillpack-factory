"""Skill Runner komutu: `skill_runner.py run <name> <version> <archive-sha256>` (iş verisi stdin'den).

İşçiyi bu dosya çalıştırmaz. Çözümleme, bütünlük, şema doğrulaması (ECMA-262 desenleri),
kafes (ad alanları, salt okunur kök, seccomp, cgroup), yalıtım ölçümü ve yanıt doğrulaması
deponun Runner'ındadır (`chain/skillchain/runner.py`, `kafes.py`). Kod çoğaltılmaz.

Bu katman yalnız §5.3 adım 1'deki kullanım yetkisini ekler (katalog/katalog.json `karar`):
- SKILL_RUNNER_MOD=yayin (varsayılan): yalnız RELEASE_READY. Yayın imzası (§9.2) bu katalogda
  bulunmadığı için pratikte her paket PACKAGE_REJECTED olur.
- SKILL_RUNNER_MOD=aday: doğrulayıcının aday kaydı; REJECTED dışındaki kararlar.

Ortam: SKILL_RUNNER_KATALOG (varsayılan koordinator/katalog), SKILL_RUNNER_PYTHON (işçi
yorumlayıcısı; varsayılan bu sürecin taban yorumlayıcısı). Kafes kök yetkisi ister.
Tanılama stderr'de: `isci: baslatildi` / `isci: baslatilmadi` (girdi veya sonuç içermez).
"""
import json
import os
import sys
from pathlib import Path

KOK = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KOK.parent / "chain"))
from skillchain.errors import RunnerError  # noqa: E402
from skillchain.runner import (INPUT_LIMIT, NAME_RE, SEMVER_RE, SHA_RE, Catalog,  # noqa: E402
                               Environment, Runner, runner_error)

KATALOG = Path(os.environ.get("SKILL_RUNNER_KATALOG", KOK / "katalog"))
MOD = os.environ.get("SKILL_RUNNER_MOD", "yayin")


def yetki(ad, surum, ozet):
    """§5.3 adım 1: kullanım yetkisi. Hata kodu ya da None."""
    try:
        kayitlar = json.loads((KATALOG / "katalog.json").read_text("utf-8"))["paketler"]
    except (OSError, ValueError, KeyError):
        return "RUNNER_UNAVAILABLE"
    kayit = next((p for p in kayitlar if (p["name"], p["version"], p["archive_sha256"]) == (ad, surum, ozet)), None)
    if kayit is None:
        return "PACKAGE_NOT_FOUND"
    if MOD == "yayin" and kayit["karar"] != "RELEASE_READY":
        return "PACKAGE_REJECTED"
    if MOD == "aday" and kayit["karar"] == "REJECTED":
        return "PACKAGE_REJECTED"
    return None


def main(argv):
    baslatildi = False
    # fullmatch: `$` Python'da sondaki LF'den önce de eşleşir; argüman "ad\n" RUNNER_USAGE olmalı.
    if (len(argv) != 4 or argv[0] != "run" or MOD not in ("yayin", "aday")
            or not (NAME_RE.fullmatch(argv[1]) and SEMVER_RE.fullmatch(argv[2]) and SHA_RE.fullmatch(argv[3]))):
        kod, govde = runner_error("RUNNER_USAGE")
    elif (hata := yetki(*argv[1:])) is not None:
        kod, govde = runner_error(hata)
    else:
        python = os.environ.get("SKILL_RUNNER_PYTHON") or getattr(sys, "_base_executable", "") or sys.executable
        try:
            with Runner(Catalog(KATALOG / "zip"), Environment(python)) as runner:
                ham = sys.stdin.buffer.read(INPUT_LIMIT + 1)
                kod, govde = runner.call(argv[1], argv[2], argv[3], ham)
                baslatildi = runner.workers_started > 0
        except RunnerError as exc:
            kod, govde = runner_error(exc.code)
    sys.stderr.write(f"isci: {'baslatildi' if baslatildi else 'baslatilmadi'}\n")
    sys.stdout.buffer.write(govde)
    sys.stdout.flush()
    return kod


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
