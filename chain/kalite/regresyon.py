"""F10 (PAT-52): tek komutla regresyon.

Altın dosyaları (fikstür, katalog arşivleri, uçtan uca XLSX) sabit özetlerle karşılaştırır, bütün test
takımlarını ayrı süreçlerde koşturur, lisans ve güvenlik kapısını çalıştırır ve sonucu bir dizine
yazar: `regresyon.json` (makinece okunur özet), her takımın tam çıktısı `log/<takim>.log`,
kapı raporu `kapi.json` ve `kapi.md`.

İki koşunun zamana bağlı olmayan alanları aynı olmalıdır; `--karsilastir` bunu denetler.

Kullanım (chain/ içinden, kök kullanıcıyla; F8 kafesi ad alanı ve cgroup ister):
    PY=/home/py312/bin/python
    $PY kalite/regresyon.py --python $PY --cikti runs/f10-regresyon-1
    $PY kalite/regresyon.py --python $PY --cikti runs/f10-regresyon-2
    $PY kalite/regresyon.py --karsilastir runs/f10-regresyon-1 runs/f10-regresyon-2
"""

import argparse
import hashlib
import json
import os
import platform
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

CHAIN = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CHAIN / "kalite"))
import kapi  # noqa: E402

TAKIMLAR = ["test_chain", "test_f6", "test_f7", "test_sozlesme", "test_f8", "test_f9", "test_f10", "test_kapi", "test_f11", "test_f0",
            "test_fabrika"]
ZAMAN_ASIMI_S = 1800
# Karşılaştırmada yok sayılan alanlar: süreler ve çalışma kopyasının dal adı (temiz kopya ayrık HEAD olabilir).
ZAMANA_BAGLI = {"sure_s", "baslangic", "bitis", "sure_toplam_s", "dal"}


def sha(yol):
    return hashlib.sha256(Path(yol).read_bytes()).hexdigest()


def altin_denetle(python, gecici):
    beklenen = json.loads((CHAIN / "kalite" / "altin.json").read_text(encoding="utf-8"))
    sonuc = {}
    for yol, ozet in sorted(beklenen["dosyalar"].items()):
        gercek = sha(CHAIN / yol) if (CHAIN / yol).is_file() else None
        sonuc[yol] = {"beklenen": ozet, "gercek": gercek, "durum": "tamam" if gercek == ozet else "farkli"}
    # Uçtan uca: test CSV'sinden XLSX üret, özeti ve içeriği denetle.
    cikti = Path(gecici) / "uctan-uca"
    p = subprocess.run([python, "-m", "skillchain.execute", "plans/satis-aylik-xlsx.plan.json",
                        "--input", "csv_text=@fixture/sales.csv", "--out", str(cikti), "--worker-python", python],
                       cwd=CHAIN, capture_output=True, text=True, timeout=600)
    xlsx = cikti / "aylik-satis.xlsx"
    gercek = sha(xlsx) if xlsx.is_file() else None
    kontrol = subprocess.run([python, "skillchain/xlsx_check.py", str(xlsx), "fixture/expected_monthly_totals.json"],
                             cwd=CHAIN, capture_output=True, text=True, timeout=120) if gercek else None
    sonuc["uctan_uca/aylik-satis.xlsx"] = {
        "beklenen": beklenen["uctan_uca_xlsx"], "gercek": gercek, "yurutucu_cikis": p.returncode,
        "icerik_denetimi_cikis": kontrol.returncode if kontrol else None,
        "durum": "tamam" if gercek == beklenen["uctan_uca_xlsx"] and kontrol and kontrol.returncode == 0
        else "farkli"}
    return sonuc


def takim_kos(ad, python, log_dizini):
    ortam = dict(os.environ, SKILLCHAIN_WORKER_PYTHON=python, PYTHONDONTWRITEBYTECODE="1")
    t0 = time.monotonic()
    try:
        p = subprocess.run([python, f"tests/{ad}.py", "-v"], cwd=CHAIN, env=ortam, capture_output=True,
                           text=True, timeout=ZAMAN_ASIMI_S)
        cikti, kod = p.stdout + p.stderr, p.returncode
    except subprocess.TimeoutExpired as e:
        cikti, kod = (e.stdout or b"").decode("utf-8", "replace") + "\nZAMAN_ASIMI\n", None
    sure = round(time.monotonic() - t0, 1)
    (log_dizini / f"{ad}.log").write_text(cikti, encoding="utf-8")
    m = re.search(r"^Ran (\d+) tests? in", cikti, re.M)
    son = re.search(r"^(OK|FAILED)(?: \((.*)\))?\s*$", cikti, re.M)
    ayrinti = dict(re.findall(r"(\w+)=(\d+)", son.group(2) or "")) if son else {}
    vakalar = sorted(set(re.findall(r"^(test_\w+) \(([\w.]+)\)", cikti, re.M)))
    return {"takim": ad, "cikis": kod, "test": int(m.group(1)) if m else 0,
            "sonuc": son.group(1) if son else "BELIRSIZ", "hata": int(ayrinti.get("errors", 0)),
            "basarisiz": int(ayrinti.get("failures", 0)), "atlanan": int(ayrinti.get("skipped", 0)),
            "vakalar": [s if s.endswith("." + t) else f"{s}.{t}" for t, s in vakalar], "sure_s": sure}


def depo_durumu():
    def git(*a):
        return subprocess.run(["git", "-C", str(CHAIN.parent), *a], capture_output=True, text=True).stdout
    # F11: porcelain satırı " M yol" boşlukla başlar; bütün çıktıyı strip etmek ilk yolun ilk harfini düşürüyordu.
    return {"commit": git("rev-parse", "HEAD").strip(), "dal": git("rev-parse", "--abbrev-ref", "HEAD").strip(),
            "kirli_dosyalar": sorted(s[3:] for s in git("status", "--porcelain", "--untracked-files=no").splitlines()
                                     if s.strip())}


def kos(python, cikti_dizini):
    hedef = Path(cikti_dizini)
    log = hedef / "log"
    log.mkdir(parents=True, exist_ok=True)
    baslangic = time.strftime("%Y-%m-%dT%H:%M:%S%z")
    t0 = time.monotonic()
    surum = subprocess.run([python, "-c", "import sys;print(sys.version.split()[0])"], capture_output=True,
                           text=True).stdout.strip()
    with tempfile.TemporaryDirectory(prefix="regresyon-") as gecici:
        altin = altin_denetle(python, gecici)
    takimlar = [takim_kos(ad, python, log) for ad in TAKIMLAR]
    rapor_kapi = kapi.calistir(CHAIN.parent, CHAIN / "kalite" / "istisnalar.json")
    (hedef / "kapi.json").write_text(json.dumps(rapor_kapi, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
                                     encoding="utf-8")
    (hedef / "kapi.md").write_text(kapi.markdown(rapor_kapi), encoding="utf-8")
    gecti = (all(a["durum"] == "tamam" for a in altin.values())
             and all(t["sonuc"] == "OK" and t["cikis"] == 0 for t in takimlar)
             and rapor_kapi["ozet"]["karar"] == "GECTI")
    rapor = {
        "format": "skillchain-regresyon/0.1", "karar": "GECTI" if gecti else "KALDI",
        "baslangic": baslangic, "bitis": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "sure_toplam_s": round(time.monotonic() - t0, 1),
        "depo": depo_durumu(), "ortam": {"python": surum, "platform": platform.platform(), "uid": os.getuid()},
        "altin": altin, "takimlar": takimlar,
        "toplam": {"test": sum(t["test"] for t in takimlar), "takim": len(takimlar),
                   "gecen_takim": sum(t["sonuc"] == "OK" for t in takimlar)},
        "kapi": {"karar": rapor_kapi["ozet"]["karar"], "sayilar": rapor_kapi["ozet"]["sayilar"],
                 "bulgu_kimlikleri": sorted(b["id"] for b in rapor_kapi["bulgular"])},
    }
    (hedef / "regresyon.json").write_text(json.dumps(rapor, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return rapor


def zamansiz(o):
    if isinstance(o, dict):
        return {k: zamansiz(v) for k, v in o.items() if k not in ZAMANA_BAGLI}
    if isinstance(o, list):
        return [zamansiz(v) for v in o]
    return o


def farklar(a, b, yol=""):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            yield from farklar(a.get(k), b.get(k), f"{yol}.{k}")
    elif isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        for i, (x, y) in enumerate(zip(a, b)):
            yield from farklar(x, y, f"{yol}[{i}]")
    elif a != b:
        yield yol


def karsilastir(d1, d2):
    a = zamansiz(json.loads((Path(d1) / "regresyon.json").read_text(encoding="utf-8")))
    b = zamansiz(json.loads((Path(d2) / "regresyon.json").read_text(encoding="utf-8")))
    fark = list(farklar(a, b))
    print(json.dumps({"ayni": not fark, "farkli_alanlar": fark}, ensure_ascii=False))
    return 0 if not fark else 1


def main(argv=None):
    p = argparse.ArgumentParser(prog="regresyon")
    p.add_argument("--python", default=os.environ.get("SKILLCHAIN_WORKER_PYTHON", sys.executable))
    p.add_argument("--cikti")
    p.add_argument("--karsilastir", nargs=2, metavar=("DIZIN1", "DIZIN2"))
    a = p.parse_args(argv)
    if a.karsilastir:
        return karsilastir(*a.karsilastir)
    if not a.cikti:
        p.error("--cikti gerekli")
    r = kos(a.python, a.cikti)
    print(json.dumps({"karar": r["karar"], "toplam": r["toplam"], "kapi": r["kapi"]["karar"],
                      "altin": {k: v["durum"] for k, v in r["altin"].items()},
                      "takimlar": {t["takim"]: f"{t['sonuc']} {t['test']}" for t in r["takimlar"]}},
                     ensure_ascii=False))
    return 0 if r["karar"] == "GECTI" else 1


if __name__ == "__main__":
    raise SystemExit(main())
