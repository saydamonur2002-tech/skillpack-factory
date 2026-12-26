"""SP03 görevlerini atomik üretim kuyruğuna dönüştürür ve hazır tanımları üretir."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import zipfile
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor

HERE = Path(__file__).resolve().parent


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def load_catalog(path):
    catalog = read_json(path)
    tasks = catalog["tasks"]
    if len(tasks) != 241 or len({t["task_id"] for t in tasks}) != 241:
        raise ValueError("SP03 katalog 241 benzersiz görev içermeli")
    operations = {}
    references = defaultdict(list)
    for task in tasks:
        ids = set()
        if not task["operations"]:
            raise ValueError(f"{task['task_id']}: işlem yok")
        for operation in task["operations"]:
            name, kind = operation["id"], operation["kind"]
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
                raise ValueError(f"Geçersiz beceri adı: {name}")
            if name in ids or kind not in {"function", "environment"}:
                raise ValueError(f"{task['task_id']}: geçersiz işlem {name}")
            if name in operations and operations[name] != kind:
                raise ValueError(f"Çelişkili işlem türü: {name}")
            ids.add(name)
            operations[name] = kind
            references[name].append(task["task_id"])
    return catalog, operations, references


def definition_status(name):
    definition = HERE / "beceriler" / name
    record = HERE / "kayit" / name
    contract, tests, perform = (definition / file for file in ("sozlesme.md", "tanim.py", "perform.py"))
    if not all(path.is_file() for path in (contract, tests, perform)):
        return "design_required"
    lock_path = record / "kilit.json"
    if not lock_path.is_file():
        return "test_lock_required"
    lock = read_json(lock_path)
    if lock.get("tanim_sha256") != digest(tests) or lock.get("sozlesme_sha256") != digest(contract):
        return "test_lock_mismatch"
    judgment_path = record / "hukum.json"
    if not judgment_path.is_file():
        return "review_required"
    judgment = read_json(judgment_path)
    if (judgment.get("karar") == "PASS" and judgment.get("kilit") == digest(tests)
            and judgment.get("perform_sha256") == digest(perform)):
        return "verified_definition"
    return "review_required"


def stage_roles(stage, operations):
    """Yalnız üç ayrı rolün tamamladığı yeni sözleşmeleri ve kilitleri alır."""
    staged = []
    for name, kind in sorted(operations.items()):
        if kind != "function":
            continue
        contract = stage / "design" / name / "sozlesme.md"
        tests = stage / "kudus" / name / "tanim.py"
        perform = stage / "babil" / name / "perform.py"
        if not all(path.is_file() for path in (contract, tests, perform)):
            continue
        target = HERE / "beceriler" / name
        record = HERE / "kayit" / name
        if (record / "hukum.json").exists():
            continue
        target.mkdir(parents=True, exist_ok=True)
        for source in (contract, tests, perform):
            existing = target / source.name
            if existing.exists() and digest(existing) != digest(source):
                raise ValueError(f"{name}: rol çıktısı mevcut tanımla çelişiyor")
        if not (target / contract.name).exists():
            shutil.copyfile(contract, target / contract.name)
        lock = record / "kilit.json"
        if not lock.exists():
            if (target / perform.name).exists():
                raise ValueError(f"{name}: perform.py kilitten önce mevcut")
            subprocess.run([sys.executable, str(HERE / "hat.py"),
                            "kilitle", name, str(tests)], check=True)
        locked = read_json(lock)
        if (locked.get("perform_vardi") or locked.get("tanim_sha256") != digest(tests)
                or locked.get("sozlesme_sha256") != digest(contract)):
            raise ValueError(f"{name}: rol kilidi geçersiz")
        if not (target / perform.name).exists():
            shutil.copyfile(perform, target / perform.name)
        staged.append(name)
    return staged


def review_roles(names, output, wheels, offline, jobs=1):
    if not names:
        return 0

    def build(name):
        return name, run_factory([name], output, wheels, offline)

    with ThreadPoolExecutor(max_workers=jobs) as pool:
        builds = dict(pool.map(build, names))
    built = [name for name in names if builds[name] == 0]
    evidence = check_archives(built, output)

    def judge(name):
        if not evidence[name]["gate_pass"]:
            return 1
        judgment = subprocess.run([sys.executable, str(HERE / "hat.py"), "hakem",
                                   name, str(wheels), str(output)], check=False)
        return int(judgment.returncode != 0)

    with ThreadPoolExecutor(max_workers=jobs) as pool:
        judgments = list(pool.map(judge, built))
    return int(any(builds.values()) or any(judgments))


def run_factory(names, output, wheels, offline):
    if not names:
        return 0
    command = [sys.executable, str(HERE / "uret.py"),
               "--vendor-dir", str(wheels), "--cikti", str(output)]
    if offline:
        command.append("--offline")
    result = subprocess.run(command + names, check=False)
    if result.returncode:
        return result.returncode
    if not offline:
        command.append("--offline")
    return subprocess.run(command + ["--denetle"] + names, check=False).returncode


def check_archives(names, output):
    sys.path[:0] = [str(HERE.parent), str(HERE.parent / "kalite")]
    from kapi import Kapi
    from skillchain.runner import Catalog
    from uret import tanim_yukle

    if not names:
        return {}
    runtime_lock = Kapi()._kilit_oku(HERE.parent / "requirements-runtime.txt")
    catalog = Catalog(output)
    reports = {}
    for name in names:
        definition = tanim_yukle(name)
        archive = output / f"{name}-{definition.SURUM}.zip"
        checksum = digest(archive)
        catalog.resolve(name, definition.SURUM, checksum)
        gate = Kapi()
        gate._paket(archive, f"chain/catalog/{archive.name}", runtime_lock)
        blocking = [f for f in gate.bulgular
                    if f["onem"] in {"kritik", "yuksek"} and f["durum"] == "acik"]
        reports[name] = {"archive": archive.name, "sha256": checksum,
                         "gate_pass": not blocking, "findings": gate.bulgular}
    return reports


def check_isolated(evidence, output):
    from skillchain.runner import Catalog, Environment, Runner, RunnerError
    from skillchain.sozlesme import jcs

    environment = Environment(sys.executable)
    try:
        isolation = environment.check_isolation()
    except RunnerError as exc:
        return {"status": "blocked", "reason": str(exc), "packages": {}}
    checks = isolation.get("yalitim", {})
    if len(checks) != 19 or not all(checks.values()) or isolation.get("uid") != 65534 or isolation.get("net"):
        return {"status": "failed", "isolation": isolation, "packages": {}}
    packages = {}
    with Runner(Catalog(output), environment) as runner:
        for name, item in evidence.items():
            archive = output / item["archive"]
            with zipfile.ZipFile(archive) as bundle:
                manifest = json.loads(bundle.read(f"{name}/manifest.json"))
                vectors = json.loads(bundle.read(f"{name}/tests/vectors.json"))
            failures = []
            for vector in vectors:
                code, response = runner.call(name, manifest["version"], item["sha256"], jcs(vector["input"]))
                if code != vector["expected_exit"] or response != jcs(vector["expected"]) + b"\n":
                    failures.append(vector["id"])
            packages[name] = {"pass": len(vectors) - len(failures), "total": len(vectors), "failures": failures}
    status = "failed" if any(item["failures"] for item in packages.values()) else "passed"
    return {"status": status, "isolation": isolation, "packages": packages}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, default=HERE / "sp03-katalog.json")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--wheels", type=Path, default=HERE / ".wheelhouse")
    parser.add_argument("--report", type=Path, required=True)
    parser.add_argument("--build", action="store_true")
    parser.add_argument("--offline", action="store_true", help="kilitli wheel indirme; yalnız yerel önbellek")
    parser.add_argument("--stage-dir", type=Path, action="append", default=[], help="design/kudus/babil rol çıktıları; tekrarlanabilir")
    parser.add_argument("--stage-only", action="store_true", help="yalnız bu turda alınan yeni adayları üret ve doğrula")
    parser.add_argument("--jobs", type=int, default=4, help="bağımsız paketler için eşzamanlı işçi sayısı")
    parser.add_argument("--isolated", action="store_true", help="Runner kafesinde tüm kabul vektörlerini çalıştır")
    args = parser.parse_args()
    if args.isolated and not args.build:
        parser.error("--isolated için --build gerekli")
    if args.jobs < 1 or args.jobs > 16:
        parser.error("--jobs 1..16 olmalı")
    if args.stage_only and not args.stage_dir:
        parser.error("--stage-only için --stage-dir gerekli")
    catalog, operations, references = load_catalog(args.catalog)
    stage_exit = 0
    staged = []
    if args.stage_dir:
        if not args.build:
            parser.error("--stage-dir için --build gerekli")
        for directory in args.stage_dir:
            staged.extend(stage_roles(directory, operations))
        staged = sorted(set(staged))
        stage_exit = review_roles(staged, args.output, args.wheels, args.offline, args.jobs)
    rows = []
    for name, kind in sorted(operations.items()):
        status = "environment_required" if kind == "environment" else definition_status(name)
        rows.append({"id": name, "kind": kind, "task_ids": references[name], "status": status})
    ready = [row["id"] for row in rows if row["status"] == "verified_definition"]
    selected = [name for name in ready if name in staged] if args.stage_only else ready
    result = (0 if args.stage_only else run_factory(selected, args.output, args.wheels, args.offline)) if args.build else None
    if args.build and result == 0:
        evidence = check_archives(selected, args.output)
        for row in rows:
            if row["id"] in evidence:
                row["build_evidence"] = evidence[row["id"]]
        result = int(any(not value["gate_pass"] for value in evidence.values()))
    if args.build:
        result = int(bool(result or stage_exit))
    isolation = {"status": "not_requested"}
    if args.isolated:
        isolation = check_isolated(evidence, args.output) if result == 0 else {"status": "build_failed"}
    by_name = {row["id"]: row for row in rows}
    for task in catalog["tasks"]:
        task["catalog_source_status"] = "candidate_mapping_requires_verification"
        task["status_counts"] = dict(Counter(by_name[op["id"]]["status"] for op in task["operations"]))
    report = {**catalog, "operation_count": len(rows), "ready_definition_count": len(ready),
              "catalog_complete": len(ready) == len(rows), "selected_count": len(selected), "status_counts": dict(Counter(
        row["status"] for row in rows)), "build_exit": result, "runner": isolation, "operations": rows}
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report["status_counts"], ensure_ascii=False))
    return result or int(args.isolated and isolation["status"] != "passed")


if __name__ == "__main__":
    raise SystemExit(main())
