"""İkinci hat kabulü: her reçete gerçek Runner kafesinde, kayıtlı örnekle koşturulur.

Her görev için `kabul.json` bir geçerli girdi, beklenen çıktılar ve zinciri bir adımda
durduran geçersiz bir girdi taşır. Plan iki kez koşturulur; çıktı dosyaları beklenenle ve
birbirleriyle bayt bayt karşılaştırılır. Geçersiz girdide zincir belirtilen adımda durmalı,
sonraki adımlar çalışmamalı ve hiçbir çıktı dosyası yazılmamalıdır. Bir işlemin girdi şeması
sözleşmesinin tamamını kapsıyorsa geçersiz örnek `stopped_at: "inputs"` ile verilir: girdi
başlangıç denetiminde reddedilmeli ve hiçbir adım çalışmamalıdır. Kafes yoksa koşu durur.
"""
import argparse
import base64
import json
import sys
import tempfile
from collections import Counter
from pathlib import Path

from skillchain.execute import run_plan
from skillchain.runner import Catalog, Environment, Runner
from fabrika.sp03_kuyruk import load_catalog
from fabrika.otomasyon.uret import CHAIN, HERE, compile_recipe, read, routes, stable, task_key


def expected_bytes(spec, value):
    if spec["encoding"] == "base64":
        return spec["file_name"], base64.b64decode(value, validate=True)
    return None, json.dumps(value, ensure_ascii=False, indent=2).encode("utf-8") + b"\n"


def check_task(tid, plan, example, runner, work):
    """Sorun listesi döner; boşsa görev kabul edildi."""
    if set(example) != {"input", "expected", "invalid"}:
        return ["kabul alanları input, expected, invalid olmalı"]
    if set(example["expected"]) != set(plan["outputs"]):
        return ["expected, planın bütün çıktılarını ve yalnız onları içermeli"]
    invalid = example["invalid"]
    if set(invalid) != {"input", "stopped_at"}:
        return ["invalid alanları input ve stopped_at olmalı"]
    ids = [step["id"] for step in plan["steps"]]
    if invalid["stopped_at"] != "inputs" and invalid["stopped_at"] not in ids:
        return ["stopped_at bir adım kimliği ya da inputs olmalı"]
    problems = []
    raw = stable(plan)
    runs = {}
    for attempt in ("a", "b"):
        out = work / attempt
        log = run_plan(plan, raw, example["input"], runner, out)
        if log["status"] != "completed":
            failure = log.get("failure", {})
            return [f"koşu {attempt}: {log['status']} {failure.get('where', '')} "
                    f"{failure.get('error_code', '')}".strip()]
        runs[attempt] = {p.name: p.read_bytes() for p in out.iterdir()}
    if runs["a"] != runs["b"]:
        problems.append("iki koşunun çıktıları bayt bayt aynı değil")
    for name, spec in plan["outputs"].items():
        file_name, data = expected_bytes(spec, example["expected"][name])
        file_name = file_name or f"{name}.json"
        if runs["a"].get(file_name) != data:
            problems.append(f"çıktı beklenenden farklı: {name}")
    out = work / "invalid"
    log = run_plan(plan, raw, invalid["input"], runner, out)
    if invalid["stopped_at"] == "inputs":
        # İşlemin girdi şeması sözleşmenin tamamını kapsıyorsa hata başlangıç denetiminde yakalanır.
        code = log.get("failure", {}).get("error_code")
        if log["status"] != "missing_input" or code != "INVALID_START_INPUT" or log["steps"]:
            problems.append(f"geçersiz girdi: başlangıçta reddedilmedi ({log['status']} {code})")
        after = None
    else:
        after = ids[ids.index(invalid["stopped_at"]) + 1:]
    if after is None:
        pass
    elif log["status"] != "stopped" or log.get("stopped_at") != invalid["stopped_at"]:
        problems.append(f"geçersiz girdi: beklenen durma {invalid['stopped_at']}, "
                        f"gözlenen {log['status']} {log.get('stopped_at', '')}".strip())
    elif log.get("not_run") != after:
        problems.append("geçersiz girdi: sonraki adımlar çalıştı")
    if out.exists() and list(out.iterdir()):
        problems.append("geçersiz girdi: çıktı dosyası yazıldı")
    return problems


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--linear-index", type=Path, default=HERE / "linear-index.json")
    parser.add_argument("--sp03", type=Path, default=CHAIN / "fabrika/sp03-katalog.json")
    parser.add_argument("--recipes", type=Path, default=HERE / "recipes.json")
    parser.add_argument("--kabul", type=Path, default=HERE / "kabul.json")
    parser.add_argument("--catalog", type=Path, default=CHAIN / "catalog")
    parser.add_argument("--report", type=Path, required=True)
    parser.add_argument("--only", nargs="*", help="Yalnız bu görev numaraları")
    args = parser.parse_args(argv)
    sp03, _, _ = load_catalog(args.sp03)
    mapping = routes(read(args.linear_index), sp03)
    recipes, examples = read(args.recipes), read(args.kabul)
    if set(recipes) - set(mapping) or set(examples) - set(recipes):
        raise ValueError("bilinmeyen görev numarası")
    selected = sorted(args.only or recipes, key=task_key)
    environment = Environment(sys.executable)
    isolation = environment.check_isolation()
    checks = isolation.get("yalitim", {})
    if len(checks) != 19 or not all(checks.values()) or isolation.get("uid") != 65534 or isolation.get("net"):
        raise RuntimeError("kafes 19/19 yalıtımı sağlamıyor")
    catalog = Catalog(args.catalog)
    rows = []
    with Runner(catalog, environment) as runner, tempfile.TemporaryDirectory() as tmp:
        for tid in selected:
            row = {"task_id": tid}
            if tid not in recipes:
                problems = ["reçete yok"]
            elif tid not in examples:
                problems = ["kabul örneği yok"]
            else:
                try:
                    plan = compile_recipe(tid, mapping[tid], recipes[tid], catalog)
                    row["steps"] = [step["skill"]["name"] for step in plan["steps"]]
                    problems = check_task(tid, plan, examples[tid], runner, Path(tmp) / tid)
                except Exception as exc:
                    problems = [f"{type(exc).__name__}: {exc}"]
            row["status"] = "failed" if problems else "passed"
            if problems:
                row["problems"] = problems
            rows.append(row)
    counts = dict(Counter(row["status"] for row in rows))
    report = {"format": "automation-factory-acceptance/1", "isolation_checks": len(checks),
              "task_count": len(rows), "status_counts": counts, "tasks": rows}
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_bytes(stable(report))
    print(json.dumps(counts, sort_keys=True))
    for row in rows:
        if row["status"] == "failed":
            print(row["task_id"], "; ".join(row["problems"]))
    return int(bool(counts.get("failed")))


if __name__ == "__main__":
    raise SystemExit(main())
