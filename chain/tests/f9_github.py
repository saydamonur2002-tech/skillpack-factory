"""F9 gerçek servis kanıtı: GitHub REST API'ye (api.github.com) yalnız GET, yalnız HTTPS ve ortamın
yerel vekili üzerinden bağlanır; kullanıcının kendi deposundan satış CSV'sini alıp zinciri koşar.
Az istek atar (yaklaşık 8). Adaptör anahtar taşımaz; defter depo dışında geçici dizindedir.

    SKILLCHAIN_WORKER_PYTHON=$PY $PY tests/f9_github.py runs
"""

import contextlib
import hashlib
import io
import json
import os
import shutil
import sys
import tempfile
from pathlib import Path

CHAIN = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(CHAIN))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from skillchain import execute, report  # noqa: E402
from skillchain.servis import ServisBaglantisi, ServisHatasi, dogrula_yapilandirma  # noqa: E402
from test_f9 import FIXTURE, PLAN, XLSX_F6  # noqa: E402

PY = os.environ.get("SKILLCHAIN_WORKER_PYTHON", sys.executable)
CFG = CHAIN / "servis" / "servisler.github.json"
TUT = ("servis", "uc", "deneme", "gonderildi", "vekil", "http", "kod", "sure_ms", "yanit_bayti",
       "servis_kota_siniri", "servis_kalan_kota")


def yapilandirma(defter, **degisen):
    cfg = json.loads(CFG.read_text(encoding="utf-8"))
    s = cfg["servisler"]["github"]
    s["defter"] = str(defter)
    s.update(degisen)
    assert dogrula_yapilandirma(cfg) == [], dogrula_yapilandirma(cfg)
    return cfg


def dene(cfg, uc):
    b = ServisBaglantisi(cfg)
    try:
        deger, kayit = b.getir("github", uc)
        sonuc = {"kod": "TAMAM", "deger": deger}
    except ServisHatasi as e:
        kayit, sonuc = e.kayitlar, {"kod": e.kod}
    sonuc["denemeler"] = [{k: r[k] for k in TUT if k in r} for r in kayit]
    return sonuc


def main(argv):
    runs = Path(argv[0] if argv else "runs").resolve()
    out = runs / "f9-github"
    shutil.rmtree(out, ignore_errors=True)
    out.mkdir(parents=True)
    tmp = Path(tempfile.mkdtemp(prefix="f9-github-"))
    satirlar = {}

    # 1) Satış CSV'si gerçek servisten; içerik depodaki fikstürle aynı mı?
    r = dene(yapilandirma(tmp / "d1.json"), "satis-csv")
    beklenen = hashlib.sha256(FIXTURE.read_bytes()).hexdigest()
    alinan = hashlib.sha256(r.pop("deger").encode()).hexdigest() if r["kod"] == "TAMAM" else None
    r["icerik_fikstur_ile_ayni"] = alinan == beklenen
    satirlar["satis_csv"] = r

    # 2) Servisin kendi kota durumu (rate_limit çağrısı GitHub kotasından düşmez).
    r = dene(yapilandirma(tmp / "d2.json"), "kota-durumu")
    core = (r.pop("deger", None) or {}).get("resources", {}).get("core", {})
    r["github_core"] = {k: core.get(k) for k in ("limit", "remaining", "used")}
    satirlar["kota_durumu"] = r

    # 3) Olmayan dosya: 404 → ISTEK_REDDI, yeniden deneme yok.
    satirlar["olmayan_dosya"] = dene(yapilandirma(tmp / "d3.json"), "olmayan-dosya")

    # 4) Gerçek süre sınırı: 1 ms içinde yanıt gelemez → ZAMAN_ASIMI, tek deneme.
    satirlar["zaman_asimi"] = dene(
        yapilandirma(tmp / "d4.json", zaman_asimi_ms=1,
                     yeniden_deneme={"en_fazla_deneme": 1, "bekleme_ms": 0, "retry_after_tavani_ms": 0}),
        "satis-csv")

    # 5) Yerel kota 2 çağrı: üçüncü çağrı ağa çıkmaz.
    cfg = yapilandirma(tmp / "d5.json", kota={"cagri": 2, "pencere_s": 3600})
    yerel = [dene(cfg, "satis-csv") for _ in range(3)]
    for y in yerel:
        y.pop("deger", None)
    satirlar["yerel_kota"] = {"kodlar": [y["kod"] for y in yerel],
                              "gonderilen": sum(d["gonderildi"] for y in yerel for d in y["denemeler"])}

    # 6) Zincir: GitHub'dan gelen CSV, F6 planına başlangıç girdisi.
    cfg_yol = tmp / "zincir.json"
    cfg_yol.write_text(json.dumps(yapilandirma(tmp / "d6.json")), encoding="utf-8")
    zout = runs / "f9-github-zincir"
    shutil.rmtree(zout, ignore_errors=True)
    with contextlib.redirect_stdout(io.StringIO()):
        kod = execute.main([str(PLAN), "--out", str(zout), "--worker-python", PY, "--servisler", str(cfg_yol),
                            "--servis-girdisi", "csv_text=github/satis-csv"])
    log = json.loads((zout / "run-log.json").read_text(encoding="utf-8"))
    (zout / "rapor.txt").write_text(report.render(log) + "\n", encoding="utf-8")
    xlsx = sorted(zout.rglob("*.xlsx"))
    xsha = hashlib.sha256(xlsx[0].read_bytes()).hexdigest() if xlsx else None
    satirlar["zincir"] = {"cikis_kodu": kod, "durum": log.get("status"), "xlsx_sha256": xsha,
                          "f6_ile_ayni": xsha == XLSX_F6,
                          "servis_cagrilari": [{k: c[k] for k in TUT if k in c}
                                               for c in log["service"]["cagrilar"]]}

    # Sızıntı taraması: yetki başlığı veya token biçimi hiçbir çıktıda yok.
    imler = ("Authorization", "Bearer ", "ghs_", "ghp_", "gho_", "github_pat_", "x-access-token")
    bulunan = []
    for d in (out, zout):
        for f in d.rglob("*"):
            if f.is_file() and f.suffix in (".json", ".txt", ".log"):
                t = f.read_text(encoding="utf-8", errors="replace")
                bulunan += [f"{f.name}:{i}" for i in imler if i in t]
    satirlar["sizinti_taramasi"] = {"bakilan_im": list(imler), "bulunan": bulunan}

    (out / "github.json").write_text(json.dumps(satirlar, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    shutil.rmtree(tmp, ignore_errors=True)
    print(json.dumps(satirlar, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main(sys.argv[1:])
