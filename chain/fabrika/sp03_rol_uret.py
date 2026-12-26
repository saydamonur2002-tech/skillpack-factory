"""Katalogdan ayrı Tasarım/KUDÜS/BABİL işlerini planlar ve fabrika kuyruğuna verir."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import shutil
import subprocess
import sys

from sp03_kuyruk import HERE, definition_status, load_catalog


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def prepare_role(stage, role, jobs):
    folder = stage / role
    folder.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(HERE / "ROLLER.md", folder / "ROLLER.md")
    shutil.copyfile(HERE.parent.parent / "SKILLPACK_STANDARDI-v3.0.0.md", folder / "STANDARD.md")
    write_json(folder / "jobs.json", jobs)
    if role != "design":
        for job in jobs:
            name = job["id"]
            destination = folder / "contracts" / name
            destination.mkdir(parents=True, exist_ok=True)
            source = stage / "design" / name
            shutil.copyfile(source / "sozlesme.md", destination / "sozlesme.md")
            if (source / "locks.json").is_file():
                shutil.copyfile(source / "locks.json", destination / "locks.json")
    if role == "kudus":
        shutil.copyfile(HERE / "beceriler" / "combinations-count" / "tanim.py", folder / "example-tanim.py")
    return folder


PROMPTS = {
    "design": (
        "Tasarım rolüsün. STANDARD.md, ROLLER.md ve jobs.json oku. Her işin gerçek atomik davranışı, "
        "JSON alanları, tipleri, sınırları, hata koşulları ve deterministik kaynak yöntemi için "
        "<id>/sozlesme.md yaz. Var olan sözleşmeyi değiştirme. Lisansı doğrulanamayan veya harici "
        "ortam/model gerektiren bir işte gerekçeyi <id>/blocked.json dosyasına yaz. "
        "Test veya yürütme kodu yazma. Bağımlılık sürümü/lisansı uydurma."),
    "kudus": (
        "KUDÜS rolüsün. STANDARD.md, ROLLER.md, jobs.json, contracts/<id>/sozlesme.md ve "
        "example-tanim.py biçimini kullan. Her <id>/tanim.py için gerçek bağımsız beklentiler, "
        "JSON şemaları, partition/boundary/edge/invalid kapsamı ve oracle başlıkları oluştur. "
        "Varsa contracts/<id>/locks.json içeriğini EK_BAGIMLILIK olarak aynen kullan. "
        "Girdi 65.536 baytı geçmesin, sentetik veri kullan. BABİL kodunu arama/okuma, "
        "başka role ait dosyaları değiştirme. Her işi tamamlandığında ayrı dosya yaz."),
    "babil": (
        "BABİL rolüsün. STANDARD.md, ROLLER.md, jobs.json ve contracts/<id>/sozlesme.md oku. "
        "Her <id>/perform.py dosyasında perform(request) gerçek sözleşme davranışını uygulasın, "
        "girdi ihlali ValueError versin. Varsa contracts/<id>/locks.json içindeki kesin sürümleri kullan. "
        "Deterministik ve izinli çalışma; "
        "KUDÜS testlerini arama/okuma, başka role ait dosyaları değiştirme."),
}


def run_agent(folder, role, command):
    log = folder / "agent.log"
    with log.open("a", encoding="utf-8") as output:
        result = subprocess.run([command, "exec", "-C", str(folder), "--sandbox", "workspace-write",
                                 "--skip-git-repo-check", "--no-subagents", PROMPTS[role]],
                                stdout=output, stderr=subprocess.STDOUT, check=False)
    return result.returncode


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, default=HERE / "sp03-katalog.json")
    parser.add_argument("--stage-dir", type=Path, required=True)
    parser.add_argument("--exclude-stage", type=Path, action="append", default=[])
    parser.add_argument("--batch-size", type=int, default=20)
    parser.add_argument("--execute", action="store_true", help="yerel Codex CLI ile ayrı rol oturumlarını çalıştır")
    parser.add_argument("--agent-command", default="codex")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--wheels", type=Path, default=HERE / ".wheelhouse")
    parser.add_argument("--report", type=Path, required=True)
    parser.add_argument("--jobs", type=int, default=4)
    args = parser.parse_args()
    if not 1 <= args.batch_size <= 100 or not 1 <= args.jobs <= 16:
        parser.error("batch-size 1..100 ve jobs 1..16 olmalı")
    stage = args.stage_dir.resolve()
    catalog, operations, refs = load_catalog(args.catalog)
    task_by_id = {task["task_id"]: task for task in catalog["tasks"]}
    excluded = {p.name for folder in args.exclude_stage for p in (folder / "design").glob("*")
                if (p / "sozlesme.md").is_file()}
    eligible = [name for name, kind in sorted(operations.items()) if kind == "function"
                and definition_status(name) == "design_required" and name not in excluded]
    jobs = [{"id": name, "tasks": [{key: task_by_id[task_id][key]
                                   for key in ("task_id", "task", "category", "catalog_core")
                                   if key in task_by_id[task_id]} for task_id in refs[name]]}
            for name in eligible[:args.batch_size]]
    stage.mkdir(parents=True, exist_ok=True)
    write_json(stage / "job-plan.json", {"eligible_count": len(eligible), "jobs": jobs})
    design = prepare_role(stage, "design", jobs)
    if not args.execute or not jobs:
        print(json.dumps({"eligible_count": len(eligible), "planned": len(jobs)}, ensure_ascii=False))
        return 0
    if any(not (design / job["id"] / "sozlesme.md").is_file()
           and not (design / job["id"] / "blocked.json").is_file() for job in jobs):
        if run_agent(design, "design", args.agent_command):
            return 1
    available = [job for job in jobs if (design / job["id"] / "sozlesme.md").is_file()
                 and not (design / job["id"] / "blocked.json").exists()]
    if not available:
        return 1
    roles = [("kudus", "tanim.py"), ("babil", "perform.py")]
    to_run = []
    for role, filename in roles:
        missing = [job for job in available if not (stage / role / job["id"] / filename).is_file()]
        if missing:
            to_run.append((prepare_role(stage, role, missing), role))
    with ThreadPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(lambda entry: run_agent(*entry, args.agent_command), to_run))
    subprocess_result = subprocess.run(
        [sys.executable, str(HERE / "sp03_kuyruk.py"), "--catalog", str(args.catalog), "--build",
         "--stage-only", "--stage-dir", str(stage), "--output", str(args.output), "--wheels", str(args.wheels),
         "--report", str(args.report), "--jobs", str(args.jobs)], check=False)
    return int(any(results) or subprocess_result.returncode != 0)


if __name__ == "__main__":
    raise SystemExit(main())
