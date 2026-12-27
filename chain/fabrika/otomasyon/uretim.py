"""Kabulü tamamlanmış otomasyonlardan çalıştırılabilir Linux iş kataloğu üret."""
import argparse
import base64
import hashlib
import json
import os
from collections import Counter
from pathlib import Path
import selectors
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
import zipfile

from fabrika.otomasyon.uret import CHAIN, HERE, read, stable, task_key
from fabrika.otomasyon.kabul import expected_bytes
from skillchain.runner import Catalog
from skillchain.validate import validate_plan


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def build(accepted, dest):
    report = read(accepted / "report.json")
    acceptance = read(accepted / "kabul.json")
    rows = report["tasks"]
    ready = {r["task_id"]: r for r in rows if r["status"] == "plan_validated"}
    recipes = read(HERE / "recipes.json")
    require(report["task_count"] == len(rows) == len({r["task_id"] for r in rows}) == 241,
            "görev kapsamı yanlış")
    require(dict(Counter(r["status"] for r in rows)) == report["status_counts"]
            and set(report["status_counts"]) <= {"plan_validated", "recipe_required"},
            "üretim raporunda hata")
    require(set(ready) == set(recipes) and len(ready) == 221, "hazır reçete kapsamı yanlış")
    checks = acceptance["tasks"]
    require(acceptance["isolation_checks"] == 19
            and acceptance["task_count"] == len(checks) == len(ready)
            and {r["task_id"] for r in checks} == set(ready)
            and all(r["status"] == "passed" for r in checks)
            and acceptance["status_counts"] == {"passed": len(ready)}, "tam kabul yok")
    require({p.name for p in accepted.glob("*.plan.json")} == {r["plan"] for r in ready.values()},
            "plan dosyaları kapsamı yanlış")
    dest.mkdir(parents=True, exist_ok=False)
    for folder in ("catalog", "plans", "sunucu", "evidence"):
        (dest / folder).mkdir()
    for folder in ("skillchain", "schema"):
        shutil.copytree(CHAIN / folder, dest / folder, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    shutil.copyfile(CHAIN / "requirements-runtime.txt", dest / "requirements-runtime.txt")
    shutil.copyfile(CHAIN.parent / "SKILLPACK_STANDARDI-v3.0.0.md", dest / "SKILLPACK_STANDARDI-v3.0.0.md")
    shutil.copyfile(HERE / "URETIM.md", dest / "README.md")
    source = Catalog(CHAIN / "catalog")
    archives = {}
    jobs = []
    for tid in sorted(ready, key=task_key):
        row = ready[tid]
        name = "sp03-" + tid.replace(".", "-")
        require(row["plan"] == name + ".plan.json", "plan adı uyuşmuyor")
        path = accepted / row["plan"]
        require(digest(path) == row["sha256"], "plan özeti uyuşmuyor: " + tid)
        plan = read(path)
        require(plan["name"] == name and not validate_plan(plan, source), "geçersiz plan: " + tid)
        for step in plan["steps"]:
            spec = step["skill"]
            key = spec["archive_sha256"]
            if key not in archives:
                package = source.resolve(spec["name"], spec["version"], key)
                filename = package.archive.name
                target = dest / "catalog" / filename
                if target.exists():
                    require(digest(target) == key, "arşiv adı çakışması")
                else:
                    shutil.copyfile(package.archive, target)
                require(digest(target) == key, "arşiv özeti uyuşmuyor")
                archives[key] = filename
        shutil.copyfile(path, dest / "plans" / path.name)
        jobs.append({"is": name, "plan": "../plans/" + path.name, "plan_sha256": row["sha256"]})
    (dest / "sunucu/isler.json").write_bytes(stable({"isler": jobs}))
    for name in ("report.json", "kabul.json"):
        shutil.copyfile(accepted / name, dest / "evidence" / name)
    packaged = Catalog(dest / "catalog")
    for row in jobs:
        plan = read(dest / "sunucu" / row["plan"])
        require(not validate_plan(plan, packaged), "paketlenmiş plan doğrulanamadı")
    (dest / "evidence/uretim.json").write_bytes(stable({
        "format": "automation-runtime-bundle/1", "jobs": len(jobs),
        "archive_count": len(archives), "archives": archives,
        "acceptance_sha256": digest(dest / "evidence/kabul.json"),
        "source_commit": os.environ.get("ACCEPTED_SHA", "unspecified"),
        "build_commit": os.environ.get("GITHUB_SHA", "unspecified")
    }))
    print(json.dumps({"jobs": len(jobs), "archives": len(archives)}, sort_keys=True))


def request(url, key=None, payload=None):
    headers = {}
    if key:
        headers["Authorization"] = "Bearer " + key
    data = None
    if payload is not None:
        headers["Content-Type"] = "application/json"
        data = stable(payload)
    r = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.build_opener(urllib.request.ProxyHandler({})).open(r, timeout=20) as reply:
        return reply.status, json.load(reply)


def smoke(bundle):
    fixture = read(HERE / "kabul.json")
    jobs = read(bundle / "sunucu/isler.json")["isler"]
    by_id = {j["is"]: j for j in jobs}
    require(len(by_id) == len(jobs) == 221, "iş kaydı kapsamı")
    require(set(by_id) == {"sp03-" + tid.replace(".", "-") for tid in fixture}, "iş kaydı kimlikleri")
    results = []
    with tempfile.TemporaryDirectory(prefix="otomasyon-api-") as tmp:
        tmp = Path(tmp)
        key = subprocess.check_output([sys.executable, "-m", "skillchain.sunucu", "anahtar-ekle",
            "--kimlikler", str(tmp / "kimlik.json"), "--ad", "uretim-kanit",
            "--kapsam", "kosu:baslat", "--kapsam", "kosu:oku"],
            cwd=bundle, text=True).strip()
        with (tmp / "server.log").open("w+b") as err:
            proc = subprocess.Popen([sys.executable, "-m", "skillchain.sunucu", "calistir",
                "--kimlikler", str(tmp / "kimlik.json"), "--isler", str(bundle / "sunucu/isler.json"),
                "--veri", str(tmp / "runs"), "--adres", "127.0.0.1", "--port", "0",
                "--worker-python", sys.executable], cwd=bundle, stdout=subprocess.PIPE,
                stderr=err, text=True, start_new_session=True)
            try:
                with selectors.DefaultSelector() as sel:
                    sel.register(proc.stdout, selectors.EVENT_READ)
                    require(bool(sel.select(timeout=120)), "sunucu açılış zaman aşımı")
                    startup = json.loads(proc.stdout.readline())
                require(startup["dinliyor"].startswith("127.0.0.1:"), "sunucu geri döngüde değil")
                url = "http://" + startup["dinliyor"]
                status, health = request(url + "/v1/saglik")
                require(status == 200 and health["yalitim_gecti"] and health["durum"] == "hazir",
                        "sunucu yalıtım kabulü yok")
                status, visible = request(url + "/v1/isler", key)
                require(status == 200 and len(visible["isler"]) == len(by_id)
                        and {r["is"] for r in visible["isler"]} == set(by_id), "API iş listesi hatalı")
                for tid in sorted(fixture, key=task_key):
                    name = "sp03-" + tid.replace(".", "-")
                    plan = read(bundle / "sunucu" / by_id[name]["plan"])
                    sample = fixture[tid]
                    status, started = request(url + "/v1/kosular", key, {"is": name, "girdiler": sample["input"]})
                    require(status == 202, "başlatma başarısız: " + tid)
                    job_url = url + "/v1/kosular/" + started["kosu_id"]
                    deadline = time.monotonic() + 180
                    while True:
                        status, current = request(job_url, key)
                        require(status == 200, "koşu durumu okunamadı: " + tid)
                        if current["durum"] in {"tamamlandi", "basarisiz", "iptal"}:
                            break
                        require(time.monotonic() < deadline, "koşu zaman aşımı: " + tid)
                        time.sleep(0.1)
                    require(current["durum"] == "tamamlandi", "koşu başarısız: " + tid)
                    status, result = request(job_url + "/sonuc", key)
                    require(status == 200 and set(result["ciktilar"]) == set(plan["outputs"]),
                            "çıktı kapsamı: " + tid)
                    for out, spec in plan["outputs"].items():
                        name, expected = expected_bytes(spec, sample["expected"][out])
                        returned = result["ciktilar"][out]
                        observed = base64.b64decode(returned["icerik_base64"], validate=True)
                        require(returned["dosya"] == (name or out + ".json")
                                and observed == expected
                                and returned["sha256"] == hashlib.sha256(observed).hexdigest(),
                                "çıktı eşleşmedi: " + tid + "/" + out)
                    results.append({"task_id": tid, "status": "passed"})
                    print("API PASS", tid, flush=True)
            finally:
                proc.terminate()
                try:
                    proc.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    proc.kill()
                    proc.wait()
    (bundle / "evidence/api-kabul.json").write_bytes(stable({
        "format": "automation-runtime-api-acceptance/1", "task_count": len(results),
        "status_counts": {"passed": len(results)}, "tasks": results
    }))
    print(json.dumps({"api_passed": len(results)}, sort_keys=True))


def pack(bundle, dest):
    report = read(bundle / "evidence/api-kabul.json")
    require(report["task_count"] == 221 and report["status_counts"] == {"passed": 221}
            and len(report["tasks"]) == 221 and all(r["status"] == "passed" for r in report["tasks"]),
            "API kabulü tamamlanmadı")
    require(not dest.exists(), "arşiv zaten var")
    files = sorted(p for p in bundle.rglob("*") if p.is_file() and "__pycache__" not in p.parts
                   and p.suffix != ".pyc")
    manifest = {p.relative_to(bundle).as_posix(): digest(p) for p in files}
    (bundle / "SHA256SUMS.json").write_bytes(stable(manifest))
    with zipfile.ZipFile(dest, "x", compression=zipfile.ZIP_STORED) as z:
        for p in sorted(files + [bundle / "SHA256SUMS.json"]):
            i = zipfile.ZipInfo(p.relative_to(bundle).as_posix(), (1980, 1, 1, 0, 0, 0))
            i.create_system = 3
            i.external_attr = 0o100644 << 16
            z.writestr(i, p.read_bytes())
    with zipfile.ZipFile(dest) as z:
        require(set(z.namelist()) == set(manifest) | {"SHA256SUMS.json"}, "arşiv kapsamı yanlış")
        for name, sha in manifest.items():
            require(hashlib.sha256(z.read(name)).hexdigest() == sha, "arşiv özeti: " + name)
    dest.with_suffix(dest.suffix + ".sha256").write_text(digest(dest) + "  " + dest.name + "\n")
    print(json.dumps({"package": dest.name, "sha256": digest(dest), "files": len(manifest) + 1}))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="command", required=True)
    a = sub.add_parser("build")
    a.add_argument("--accepted", type=Path, required=True)
    a.add_argument("--out", type=Path, required=True)
    b = sub.add_parser("smoke")
    b.add_argument("--bundle", type=Path, required=True)
    c = sub.add_parser("pack")
    c.add_argument("--bundle", type=Path, required=True)
    c.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    if args.command == "build":
        build(args.accepted.resolve(), args.out.resolve())
    elif args.command == "smoke":
        smoke(args.bundle.resolve())
    else:
        pack(args.bundle.resolve(), args.out.resolve())


if __name__ == "__main__":
    main()
