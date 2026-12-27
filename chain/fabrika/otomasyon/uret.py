"""İkinci fabrika hattı: Linear kimliği -> SP03 -> açık reçete -> Skillchain planı."""
import argparse
import hashlib
import json
from pathlib import Path
import re
from collections import Counter

from skillchain.runner import Catalog, RunnerError
from skillchain.validate import validate_plan
from fabrika.sp03_kuyruk import load_catalog

HERE = Path(__file__).resolve().parent
CHAIN = HERE.parent.parent


def read(path):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("duplicate JSON key")
            result[key] = value
        return result
    def reject_constant(_):
        raise ValueError("non-finite JSON")
    return json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=unique,
                      parse_constant=reject_constant)


def stable(value):
    # Üretim dosyası biçimi; işlev paketi JCS protokolünün yerine geçmez.
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
                       allow_nan=False) + "\n").encode("utf-8")


def task_key(task_id):
    if not isinstance(task_id, str) or not re.fullmatch(r"[1-9][0-9]*\.[1-9][0-9]*", task_id):
        raise ValueError("invalid task_id")
    return tuple(map(int, task_id.split(".")))


def routes(index, sp03):
    if index.get("format") != "linear-task-index/1":
        raise ValueError("unknown index format")
    groups = index["categories"]
    if sorted(g["category"] for g in groups) != list(range(1, 18)):
        raise ValueError("expected 17 categories")
    if len({g["coordinator_issue"] for g in groups}) != 9:
        raise ValueError("expected 9 coordinators")
    result = {}
    for group in groups:
        for tid in group["task_ids"]:
            if task_key(tid)[0] != group["category"] or tid in result:
                raise ValueError("duplicate or misplaced task")
            result[tid] = {"category": group["category"],
                           "coordinator_issue": group["coordinator_issue"]}
    if len(result) != 241 or set(result) != {t["task_id"] for t in sp03["tasks"]}:
        raise ValueError("Linear / SP03 task set mismatch")
    for task in sp03["tasks"]:
        result[task["task_id"]]["operations"] = sorted(task["operations"], key=lambda x: x["id"])
    return result


def compile_recipe(tid, route, recipe, catalog):
    """Açık ve sürüm/özet sabitli reçeteyi var olan normatif plana dönüştürür."""
    if set(recipe) != {"version", "inputs", "steps", "outputs"}:
        raise ValueError("invalid recipe fields")
    allowed = {op["id"]: op["kind"] for op in route["operations"]}
    steps = []
    for spec in recipe["steps"]:
        if not {"id", "operation", "version", "archive_sha256"} <= set(spec) or not set(spec) <= {
                "id", "operation", "version", "archive_sha256", "bind", "params"}:
            raise ValueError("invalid step fields")
        if allowed.get(spec["operation"]) != "function":
            raise ValueError("operation not allowed as function for this task")
        step = {"id": spec["id"], "skill": {"name": spec["operation"], "version": spec["version"],
                                            "archive_sha256": spec["archive_sha256"]}}
        step.update({k: spec[k] for k in ("bind", "params") if k in spec})
        steps.append(step)
    plan = {"plan_format": "skillchain-plan/0.1", "name": "sp03-" + tid.replace(".", "-"),
            "version": recipe["version"], "inputs": recipe["inputs"], "steps": steps,
            "outputs": recipe["outputs"]}
    problems = validate_plan(plan, catalog)
    if problems:
        raise ValueError("; ".join(f"{p.code}:{p.where}" for p in problems))
    return plan


def build(index, sp03, recipes, catalog):
    mapping = routes(index, sp03)
    if set(recipes) - set(mapping):
        raise ValueError("unknown recipe task IDs")
    plans = {}
    rows = []
    for tid in sorted(mapping, key=task_key):
        route = mapping[tid]
        row = {"task_id": tid, **route}
        if tid not in recipes:
            row["status"] = "recipe_required"
        else:
            try:
                plan = compile_recipe(tid, route, recipes[tid], catalog)
                data = stable(plan)
                plans[tid] = data
                row.update(status="plan_validated", plan=plan["name"] + ".plan.json",
                           sha256=hashlib.sha256(data).hexdigest())
            except (ValueError, RunnerError, KeyError, TypeError) as exc:
                row.update(status="blocked", reason=str(exc))
        rows.append(row)
    return {"format": "automation-factory-report/1", "project": index["project"],
            "catalog": sp03["catalog"], "task_count": len(rows),
            "status_counts": dict(Counter(row["status"] for row in rows)),
            "tasks": rows}, plans


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--linear-index", type=Path, default=HERE / "linear-index.json")
    parser.add_argument("--sp03", type=Path, default=CHAIN / "fabrika/sp03-katalog.json")
    parser.add_argument("--recipes", type=Path, default=HERE / "recipes.json")
    parser.add_argument("--catalog", type=Path, default=CHAIN / "catalog")
    parser.add_argument("--output", type=Path, required=True, help="Yeni, mevcut olmayan çıktı dizini")
    parser.add_argument("--strict", action="store_true", help="Eksik reçete varsa da başarısız")
    args = parser.parse_args(argv)
    sp03, _, _ = load_catalog(args.sp03)
    report, plans = build(read(args.linear_index), sp03, read(args.recipes), Catalog(args.catalog))
    args.output.mkdir(parents=True, exist_ok=False)
    for tid, data in plans.items():
        (args.output / ("sp03-" + tid.replace(".", "-") + ".plan.json")).write_bytes(data)
    (args.output / "report.json").write_bytes(stable(report))
    counts = report["status_counts"]
    print(json.dumps(counts, sort_keys=True))
    return int(bool(counts.get("blocked") or (args.strict and counts.get("recipe_required"))))


if __name__ == "__main__":
    raise SystemExit(main())
