"""F6 kanıt koşuları: deneme paketiyle hata türlerini çalıştırır, kayıt ve raporu runs/ altına yazar.

Çalıştırma (depo kökünden):
    SKILLCHAIN_WORKER_PYTHON=<python3.12 ortamı> <aynı python> chain/tests/f6_kosular.py chain/runs

Her koşu için <hedef>/f6-<ad>/run-log.json ve rapor.txt yazılır. İş çıktısı (sonuc.json)
kanıt olarak tutulmaz; gizli-girdi koşusunda sırrı taşıdığı için silinir.
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
from pathlib import Path

CHAIN = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(CHAIN))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import testpack  # noqa: E402
from skillchain import report  # noqa: E402
from skillchain.execute import run_plan  # noqa: E402
from skillchain.runner import Catalog, Environment, Runner  # noqa: E402

PY = os.environ.get("SKILLCHAIN_WORKER_PYTHON", sys.executable)
SECRET_INPUTS = {"api_token": "sk-test-GIZLI-0123456789abcdefABCDEF",
                 "musteri_eposta": "ayse.yilmaz@example.com", "not_metni": "herkese açık"}


def save(target, name, log):
    folder = Path(target) / f"f6-{name}"
    if folder.exists():
        shutil.rmtree(folder)
    folder.mkdir(parents=True)
    (folder / "run-log.json").write_text(json.dumps(log, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (folder / "rapor.txt").write_text(report.render(log) + "\n\n" + report.render_events(log) + "\n",
                                      encoding="utf-8")
    print(f"f6-{name}: {log['status']} {log.get('stopped_at') or ''}".rstrip())


def main(target):
    target = Path(target).resolve()
    with tempfile.TemporaryDirectory() as catalog_dir:
        _, sha = testpack.build(catalog_dir)
        cases = [
            ("zaman-asimi", testpack.plan(sha, "sleep"), {}, None),
            ("bozuk-cikti", testpack.plan(sha, "garbage"), {}, None),
            ("cokme", testpack.plan(sha, "crash"), {}, None),
            ("retry-sinirli", testpack.plan(sha, "sleep", retry={"max_attempts": 2, "on": ["TIMEOUT"]}), {}, None),
            ("gizli-girdi", testpack.plan(sha, "leak", secret=True), SECRET_INPUTS, None),
            ("iptal", testpack.plan(sha, "sleep"), {}, 0.3),
        ]
        for name, plan, inputs, cancel_after in cases:
            runner = Runner(Catalog(catalog_dir), Environment(PY))
            cancel = None
            if cancel_after:
                cancel = threading.Event()
                threading.Timer(cancel_after, cancel.set).start()
            with tempfile.TemporaryDirectory() as out:
                log = run_plan(plan, json.dumps(plan, ensure_ascii=False).encode("utf-8"), inputs, runner, out,
                               cancel=cancel)
            runner.close()
            log["worker_starts"] = runner.workers_started
            save(target, name, log)

    # CLI üzerinden gerçek zincir: tam koşu, girdi hatası ve SIGINT ile iptal yok (zincir çok kısa)
    fixture = CHAIN / "fixture" / "sales.csv"
    bad = Path(tempfile.mkdtemp()) / "sales-bozuk.csv"
    bad.write_text(fixture.read_text(encoding="utf-8").replace("2026-02-28", "2026-02-30"), encoding="utf-8")
    for name, csv_path in (("tam-kosu", fixture), ("girdi-hatasi", bad)):
        folder = Path(target) / f"f6-{name}"
        if folder.exists():
            shutil.rmtree(folder)
        subprocess.run([PY, "-m", "skillchain.execute", "plans/satis-aylik-xlsx.plan.json",
                        "--input", f"csv_text=@{csv_path}", "--out", str(folder), "--worker-python", PY],
                       cwd=CHAIN, check=False)
        log = json.loads((folder / "run-log.json").read_text(encoding="utf-8"))
        (folder / "rapor.txt").write_text(report.render(log) + "\n\n" + report.render_events(log) + "\n",
                                          encoding="utf-8")
    shutil.rmtree(bad.parent)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else str(CHAIN / "runs"))
