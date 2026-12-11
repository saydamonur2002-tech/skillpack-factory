"""Zincir yürütücüsü (Standart v3.0.0 §10).

Plan çalıştırmadan önce doğrulanır; tek bir sorun varsa hiçbir adım çalışmaz.
Her adımın girdisi sabit parametrelerden ve önceki doğrulanmış çıktılardan
kurulur, adım Skill Runner ile çağrılır. Hata, eksik girdi veya geçersiz başvuru
sonrası sonraki adım çalıştırılmaz.

Çalışma kaydı iş verisini ve sonucu içermez; yalnız kimlikler, çıkış kodları,
hata kodları ve bayt özetleri yazılır.
"""

import argparse
import base64
import binascii
import hashlib
import json
import sys
import time
from pathlib import Path

import jsonschema

from .runner import Catalog, Environment, Runner, RunnerError, parse_json_bytes, runner_error
from .validate import load_plan, validate_plan


def _sha(data):
    return hashlib.sha256(data).hexdigest()


def _lookup(ref, inputs, results):
    parts = ref.split(".")
    if parts[0] == "inputs":
        return inputs[parts[1]]
    value = results[parts[1]]
    for name in parts[3:]:
        value = value[name]
    return value


def run_plan(plan, plan_bytes, inputs, runner, out_dir):
    out_dir = Path(out_dir)
    log = {
        "log_format": "skillchain-run/0.1",
        "plan": {"name": plan.get("name"), "version": plan.get("version"), "sha256": _sha(plan_bytes)},
        "inputs": {k: {"sha256": _sha(json.dumps(v, ensure_ascii=False).encode("utf-8"))} for k, v in inputs.items()},
        "validation": [],
        "steps": [],
        "outputs": [],
    }

    problems = validate_plan(plan, runner.catalog)
    if problems:
        log["status"] = "rejected"
        log["validation"] = [{"code": p.code, "where": p.where, "reason": p.reason} for p in problems]
        return log

    for name, decl in plan["inputs"].items():  # açık başlangıç verisi
        if name not in inputs:
            log["status"] = "missing_input"
            log["validation"] = [{"code": "MISSING_INPUT", "where": f"inputs.{name}",
                                  "reason": f"'{name}' başlangıç girdisi verilmedi"}]
            return log
        if not jsonschema.Draft202012Validator(decl["schema"]).is_valid(inputs[name]):
            log["status"] = "missing_input"
            log["validation"] = [{"code": "INVALID_START_INPUT", "where": f"inputs.{name}",
                                  "reason": f"'{name}' bildirilen şemaya uymuyor"}]
            return log

    results = {}
    for step in plan["steps"]:
        ref = step["skill"]
        request = dict(step.get("params", {}))
        for target, source in step.get("bind", {}).items():
            request[target] = _lookup(source, inputs, results)
        raw = json.dumps(request, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        started = time.monotonic()
        code, body = runner.call(ref["name"], ref["version"], ref["archive_sha256"], raw)
        entry = {"id": step["id"], "skill": dict(ref), "exit_code": code,
                 "request_sha256": _sha(raw), "request_bytes": len(raw),
                 "response_sha256": _sha(body), "response_bytes": len(body),
                 "wall_ms": round((time.monotonic() - started) * 1000)}
        try:
            response = parse_json_bytes(body[:-1])
        except Exception:
            response = None
        if code == 0 and response and response.get("ok") is True:
            results[step["id"]] = response["result"]
            entry["ok"] = True
            log["steps"].append(entry)
            continue
        entry["ok"] = False
        entry["error_code"] = (response or {}).get("error", {}).get("code", "INTERNAL_ERROR")
        log["steps"].append(entry)
        log["status"] = "stopped"
        log["stopped_at"] = step["id"]
        log["not_run"] = [s["id"] for s in plan["steps"][len(log["steps"]):]]
        return log

    out_dir.mkdir(parents=True, exist_ok=True)
    for name, spec in plan["outputs"].items():
        value = _lookup(spec["from"], inputs, results)
        if spec["encoding"] == "base64":
            try:
                data = base64.b64decode(value, validate=True)
            except (binascii.Error, ValueError):
                log["status"] = "stopped"
                log["stopped_at"] = f"outputs.{name}"
                return log
            file_name = spec["file_name"]
        else:
            data = json.dumps(value, ensure_ascii=False, indent=2).encode("utf-8") + b"\n"
            file_name = f"{name}.json"
        (out_dir / file_name).write_bytes(data)
        log["outputs"].append({"name": name, "file": file_name, "sha256": _sha(data), "bytes": len(data)})
    log["status"] = "completed"
    return log


def main(argv=None):
    parser = argparse.ArgumentParser(prog="skillchain")
    parser.add_argument("plan")
    parser.add_argument("--input", action="append", default=[], metavar="AD=@DOSYA|AD=DEĞER")
    parser.add_argument("--out", required=True)
    parser.add_argument("--catalog", default=None)
    parser.add_argument("--worker-python", default=sys.executable)
    args = parser.parse_args(argv)

    plan_bytes = Path(args.plan).read_bytes()
    plan = load_plan(args.plan)
    inputs = {}
    for item in args.input:
        name, _, value = item.partition("=")
        inputs[name] = Path(value[1:]).read_text(encoding="utf-8") if value.startswith("@") else value
    try:
        catalog = Catalog(args.catalog) if args.catalog else Catalog()
        runner = Runner(catalog, Environment(args.worker_python))
    except RunnerError as exc:
        sys.stdout.buffer.write(runner_error(exc.code)[1])
        return 4
    try:
        log = run_plan(plan, plan_bytes, inputs, runner, args.out)
    finally:
        runner.close()
    log["worker_starts"] = runner.workers_started
    Path(args.out).mkdir(parents=True, exist_ok=True)
    (Path(args.out) / "run-log.json").write_text(json.dumps(log, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": log["status"], "stopped_at": log.get("stopped_at"),
                      "problems": len(log["validation"]), "workers": runner.workers_started}, ensure_ascii=False))
    return 0 if log["status"] == "completed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
