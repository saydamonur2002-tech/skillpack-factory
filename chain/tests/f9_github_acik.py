"""F9 anahtarsız gerçek servis kanıtı: kullanıcının açık deposu saydamonur2002-tech/skillpack'ten,
sabit bir commit üzerinden, raw.githubusercontent.com'a yalnız GET ve HTTPS ile okur. Bu yolda ortamın
vekili yetki eklemez; bunu, aynı yoldan özel depodaki dosyanın 404 dönmesi gösterir. Yaklaşık 9 istek.

    SKILLCHAIN_WORKER_PYTHON=$PY $PY tests/f9_github_acik.py runs
"""

import contextlib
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
from test_f9 import PLAN  # noqa: E402

PY = os.environ.get("SKILLCHAIN_WORKER_PYTHON", sys.executable)
CFG = CHAIN / "servis" / "servisler.github-acik.json"
SERVIS = "github-acik"
# Depo b79d67a5 commit'inden yerel klonla hesaplanan özetler.
BEKLENEN = {
    "beni-oku": "f4cd480d64bdc7b0dc04ccf8f7f21ce9199014f0c70b00660dec1b991844d511",
    "paket-kunyesi": "3be122ea3289c9f2ef11cf7c98acba1ab9b3745ddccd3700973d88aca3cd2ebb",
    "agirlik-csv": "d64746c976f9f70ecd604d7be574fd541f5f4da03bcd41276ba07b39e2422016",
}
TUT = ("uc", "deneme", "gonderildi", "vekil", "http", "kod", "sure_ms", "yanit_bayti", "yanit_sha256",
       "servis_kota_siniri", "servis_kalan_kota")


def yapilandirma(defter, **degisen):
    cfg = json.loads(CFG.read_text(encoding="utf-8"))
    s = cfg["servisler"][SERVIS]
    s["defter"] = str(defter)
    s.update(degisen)
    assert dogrula_yapilandirma(cfg) == [], dogrula_yapilandirma(cfg)
    return cfg


def dene(cfg, uc):
    try:
        _, kayit = ServisBaglantisi(cfg).getir(SERVIS, uc)
        kod = "TAMAM"
    except ServisHatasi as e:
        kayit, kod = e.kayitlar, e.kod
    return {"kod": kod, "denemeler": [{k: r[k] for k in TUT if k in r} for r in kayit]}


def main(argv):
    runs = Path(argv[0] if argv else "runs").resolve()
    out = runs / "f9-github-acik"
    shutil.rmtree(out, ignore_errors=True)
    out.mkdir(parents=True)
    tmp = Path(tempfile.mkdtemp(prefix="f9-acik-"))
    sonuc = {}

    for i, uc in enumerate(BEKLENEN):
        r = dene(yapilandirma(tmp / f"d{i}.json"), uc)
        r["icerik_depo_ile_ayni"] = bool(r["denemeler"]) and r["denemeler"][-1].get("yanit_sha256") == BEKLENEN[uc]
        sonuc[uc] = r

    # Anahtarsızlık kanıtı: aynı yoldan özel depodaki dosya görünmez (yetki eklenmiyor).
    sonuc["ozel_depo_dosyasi"] = dene(yapilandirma(tmp / "d5.json"), "ozel-depo-dosyasi")
    sonuc["olmayan_dosya"] = dene(yapilandirma(tmp / "d6.json"), "olmayan-dosya")
    sonuc["zaman_asimi"] = dene(
        yapilandirma(tmp / "d7.json", zaman_asimi_ms=1,
                     yeniden_deneme={"en_fazla_deneme": 1, "bekleme_ms": 0, "retry_after_tavani_ms": 0}),
        "beni-oku")
    cfg = yapilandirma(tmp / "d8.json", kota={"cagri": 1, "pencere_s": 3600})
    yerel = [dene(cfg, "beni-oku") for _ in range(2)]
    sonuc["yerel_kota"] = {"kodlar": [y["kod"] for y in yerel],
                           "gonderilen": sum(d["gonderildi"] for y in yerel for d in y["denemeler"])}

    # Zincir: açık depodaki ağırlık CSV'si satış planına verilir. Sütunlar satış biçiminde değil;
    # beklenen, servisin başarılı olması ve hatanın becerinin girdi denetiminde yakalanması.
    cfg_yol = tmp / "zincir.json"
    cfg_yol.write_text(json.dumps(yapilandirma(tmp / "d9.json")), encoding="utf-8")
    zout = runs / "f9-github-acik-zincir"
    shutil.rmtree(zout, ignore_errors=True)
    with contextlib.redirect_stdout(io.StringIO()):
        kod = execute.main([str(PLAN), "--out", str(zout), "--worker-python", PY, "--servisler", str(cfg_yol),
                            "--servis-girdisi", f"csv_text={SERVIS}/agirlik-csv"])
    log = json.loads((zout / "run-log.json").read_text(encoding="utf-8"))
    rapor = report.render(log)
    (zout / "rapor.txt").write_text(rapor + "\n", encoding="utf-8")
    sonuc["zincir"] = {"cikis_kodu": kod, "durum": log.get("status"),
                       "servis_durumu": log["service"].get("durum"),
                       "hata": log.get("failure"),
                       "servis_cagrilari": [{k: c[k] for k in TUT if k in c} for c in log["service"]["cagrilar"]]}

    imler = ("Authorization", "Bearer ", "ghs_", "ghp_", "gho_", "github_pat_", "x-access-token")
    bulunan = [f"{f.name}:{i}" for d in (out, zout) for f in d.rglob("*") if f.is_file()
               and f.suffix in (".json", ".txt") for i in imler if i in f.read_text(encoding="utf-8", errors="replace")]
    sonuc["sizinti_taramasi"] = {"bulunan": bulunan}
    (out / "github-acik.json").write_text(json.dumps(sonuc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    shutil.rmtree(tmp, ignore_errors=True)
    print(json.dumps(sonuc, ensure_ascii=False, indent=1))
    print("----\n" + rapor)


if __name__ == "__main__":
    main(sys.argv[1:])
