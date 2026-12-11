"""F9 kanıt koşuları: runs/f9-* altına servisten veri alan zincir koşusu, servis hatası koşusu ve
adaptörün sınır davranışları tablosunu yazar. Yalnız makine içi sahte servis kullanılır.

    SKILLCHAIN_WORKER_PYTHON=$PY $PY tests/f9_kanit.py runs
"""

import contextlib
import hashlib
import io
import json
import os
import shutil
import sys
import tempfile
import threading
import time
from pathlib import Path

CHAIN = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(CHAIN))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from sahte_servis import SahteServis  # noqa: E402
from skillchain import execute, redact, report  # noqa: E402
from skillchain.servis import ServisBaglantisi, ServisHatasi  # noqa: E402
from test_f9 import ANAHTAR, DAR_ANAHTAR, FIXTURE, PLAN, yapilandirma  # noqa: E402

PY = os.environ.get("SKILLCHAIN_WORKER_PYTHON", sys.executable)


def anahtar_dosyasi(gizli):
    fd = os.open(gizli / "anahtar", os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    os.write(fd, (ANAHTAR + "\n").encode())
    os.close(fd)


def zincir(runs, gizli, servis, ad, program=()):
    out = runs / ad
    shutil.rmtree(out, ignore_errors=True)
    cfg = gizli / f"{ad}.json"
    cfg.write_text(json.dumps(yapilandirma(servis.port, gizli)), encoding="utf-8")
    servis.program = list(program)
    with contextlib.redirect_stdout(io.StringIO()):
        execute.main([str(PLAN), "--out", str(out), "--worker-python", PY, "--servisler", str(cfg),
                      "--servis-girdisi", "csv_text=satis-sahte/aylik-satis"])
    log = json.loads((out / "run-log.json").read_text(encoding="utf-8"))
    (out / "rapor.txt").write_text(report.render(log) + "\n", encoding="utf-8")
    return out, log


def sinirlar(gizli, servis):
    satirlar = []

    def dene(ad, program=(), degisen=None, cancel_s=None, tekrar=1, **kw):
        servis.program = list(program)
        once = servis.sayi()
        b = ServisBaglantisi(yapilandirma(servis.port, gizli, **(degisen or {})), **kw)
        kodlar = []
        t0 = time.monotonic()
        for _ in range(tekrar):
            cancel = threading.Event()
            if cancel_s:
                threading.Timer(cancel_s, cancel.set).start()
            try:
                _, kayit = b.getir("satis-sahte", "aylik-satis", cancel)
                kodlar.append("TAMAM")
            except ServisHatasi as exc:
                kayit = exc.kayitlar
                kodlar.append(exc.kod)
        satirlar.append({"durum": ad, "sonuc": kodlar, "deneme_kodlari": [k["kod"] for k in kayit],
                         "servise_giden_istek": servis.sayi() - once,
                         "sure_ms": round((time.monotonic() - t0) * 1000), "ozet": b.ozet()["satis-sahte"]})
        (gizli / "defter.json").unlink(missing_ok=True)

    dene("normal")
    dene("429 Retry-After 1 s, tavan 2 s: bekler, ikinci deneme", [("durum", 429, {"Retry-After": "1"})])
    dene("429 Retry-After 30 s, tavan 2 s: beklemeden durur", [("durum", 429, {"Retry-After": "30"})])
    dene("500 sürekli: 3 deneme sınırı", [("durum", 500, {})] * 3)
    dene("yavaş servis, zaman aşımı 300 ms", [("uyku", 1.5)] * 3, {"zaman_asimi_ms": 300})
    dene("kota 2/60 s, 3 çağrı", tekrar=3, degisen={"kota": {"cagri": 2, "pencere_s": 60}})
    dene("harcama tavanı 1.00 USD, birim 0.40, 3 çağrı", tekrar=3,
         degisen={"ucret": {"birim": "0.40", "para_birimi": "USD", "tavan": "1.00", "donem": "gun"}})
    dene("kapsam dışı anahtar (en az ayrıcalık)", degisen={"kimlik": {"kaynak": "env", "ad": "DAR"}},
         environ={"DAR": DAR_ANAHTAR})
    dene("yönlendirme", [("durum", 302, {"Location": "http://127.0.0.2/"})])
    dene("yanıt 70000 bayt, sınır 65536", [("buyuk", 70000)])
    dene("iptal (Retry-After beklemesinde)", [("durum", 429, {"Retry-After": "2"})], cancel_s=0.3)
    os.chmod(gizli / "anahtar", 0o644)
    dene("anahtar dosyası 0644")
    os.chmod(gizli / "anahtar", 0o600)
    return satirlar


def main(argv=None):
    runs = Path((argv or sys.argv[1:] or ["runs"])[0])
    if not runs.is_absolute():
        runs = CHAIN / runs
    with tempfile.TemporaryDirectory(prefix="f9-kanit-") as tmp:
        gizli = Path(tmp)
        anahtar_dosyasi(gizli)
        with SahteServis({ANAHTAR: {"satis:oku"}, DAR_ANAHTAR: {"baska:oku"}}, FIXTURE.read_bytes()) as servis:
            out, log = zincir(runs, gizli, servis, "f9-servis-zincir", [("durum", 429, {"Retry-After": "1"})])
            xlsx = hashlib.sha256((out / "aylik-satis.xlsx").read_bytes()).hexdigest()
            (gizli / "defter.json").unlink(missing_ok=True)
            out2, log2 = zincir(runs, gizli, servis, "f9-servis-hatasi", [("durum", 403, {})])
            (gizli / "defter.json").unlink(missing_ok=True)
            tablo = sinirlar(gizli, servis)
        hedef = runs / "f9-sinirlar"
        hedef.mkdir(parents=True, exist_ok=True)
        (hedef / "sinirlar.json").write_text(json.dumps(tablo, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        sizinti = {}
        for p in sorted([*out.rglob("*"), *out2.rglob("*"), *hedef.rglob("*")]):
            if p.is_file():
                data = p.read_bytes()
                text = data.decode("utf-8", "replace")
                found = redact.find_leaks(text, [ANAHTAR, DAR_ANAHTAR]) if p.suffix != ".xlsx" else []
                if ANAHTAR.encode() in data or DAR_ANAHTAR.encode() in data:
                    found.append("anahtar_bayt")
                sizinti[str(p.relative_to(runs))] = found
        ozet = {"zincir_durumu": log["status"], "zincir_xlsx_sha256": xlsx,
                "zincir_servis_denemeleri": [c["kod"] for c in log["service"]["cagrilar"]],
                "hata_durumu": log2["status"], "hata_kodu": log2["failure"]["error_code"],
                "hata_isci_sayisi": log2["worker_starts"], "sizinti": sizinti}
        (hedef / "ozet.json").write_text(json.dumps(ozet, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({k: v for k, v in ozet.items() if k != "sizinti"}, ensure_ascii=False))
        print("sızıntı:", sum(len(v) for v in sizinti.values()))


if __name__ == "__main__":
    main()
