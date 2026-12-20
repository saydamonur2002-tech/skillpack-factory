"""Zincir yürütücüsü (Standart v3.0.0 §10) — F6 ile hata yönetimi ve izlenebilirlik.

Plan çalıştırmadan önce doğrulanır; tek bir sorun varsa hiçbir adım çalışmaz.
Her adımın girdisi sabit parametrelerden ve önceki doğrulanmış çıktılardan
kurulur, adım Skill Runner ile çağrılır. Hata, eksik girdi, geçersiz başvuru veya
iptal sonrası sonraki adım çalıştırılmaz.

İzlenebilirlik (PAT-41): her koşunun bir kimliği (run_id) vardır; koşu, adım ve deneme
olayları aynı kimlikle, sıra numarası ve UTC zaman damgasıyla `events` listesine yazılır.
Adım özeti (`report`) başarılı/başarısız/atlandı/iptal durumlarını, deneme sayısını,
süreyi, hata sınıfını, nedeni ve yönlendirmeyi taşır.

Hata ve yeniden deneme (PAT-43): girdi hataları hiç yeniden denenmez. Yeniden deneme
varsayılan olarak kapalıdır; plan bir adım için `retry` ile açabilir (en çok 3 deneme,
yalnız TIMEOUT, INTERNAL_ERROR, RUNNER_UNAVAILABLE). Çıktı dosyaları yalnız bütün adımlar
başarıyla bittikten sonra ve bir kez yazılır; denemeler dosya yan etkisini çoğaltmaz.

Gizlilik (PAT-48): kayıt iş verisini ve sonucu içermez. Gizli işaretli girdilerin
değeri, özeti ve onlardan türeyen istek/yanıt/çıktı özetleri yazılmaz; kayıt diske
yazılmadan önce redact.scrub ile ayrıca taranır.
"""

import argparse
import base64
import binascii
import datetime
import hashlib
import json
import os
import secrets as _random
import signal
import sys
import threading
import time
from pathlib import Path

from . import kullanim, redact, servis as servis_mod
from .runner import (DEFAULT_CATALOG, Catalog, CallCancelled, Environment, Runner, RunnerError, parse_json_bytes,
                     runner_error)
from .sozlesme import Dogrulayici
from .validate import PlanOkunamadi, load_plan, validate_plan

LOG_FORMAT = "skillchain-run/0.2"

# Hata kodu -> hata sınıfı. Kodlar Standart §5.2/§5.3 tablolarından; sınıflar yalnız rapor içindir.
ERROR_CLASS = {
    "INPUT_TOO_LARGE": "girdi", "INVALID_JSON": "girdi", "INVALID_INPUT": "girdi",
    "TIMEOUT": "sure", "RESOURCE_LIMIT": "kaynak", "INTERNAL_ERROR": "beceri",
    "RUNNER_USAGE": "altyapi", "PACKAGE_NOT_FOUND": "altyapi", "PACKAGE_REJECTED": "altyapi",
    "RUNNER_UNAVAILABLE": "altyapi", "CANCELLED": "iptal",
}
GUIDANCE = {
    "girdi": "Adımın girdisi beceri şemasına uymuyor. Başlangıç verisini ve plandaki bağlantıları "
             "denetleyin; aynı girdiyle yeniden denemek aynı sonucu verir.",
    "sure": "Adım süre sınırını aştı. Girdiyi küçültün veya makine yükünü denetleyin; plan izin "
            "veriyorsa adım yeniden denenir.",
    "kaynak": "Adım bellek, işlemci veya çıktı sınırını aştı. Girdiyi küçültün; sınırlar paket "
              "künyesindedir.",
    "beceri": "Beceri sözleşmeye uygun yanıt vermedi. Neden alanına bakın ve paket sahibine bildirin.",
    "altyapi": "Katalog veya çalışma ortamı hazır değil. Paket özetini, katalogu ve işçi Python "
               "ortamını denetleyin.",
    "iptal": "Koşu kullanıcı tarafından durduruldu; sonraki adımlar ve çıktı yazımı yapılmadı.",
    "plan": "Plan çalıştırılmadan reddedildi; doğrulama listesindeki her sorunu düzeltin.",
    "baslangic": "Başlangıç girdisi eksik veya bildirilen şemaya uymuyor; plandaki inputs bölümüne bakın.",
    "cikti": "Adımlar bitti ama çıktı dosyası üretilemedi; çıktı eşlemesini ve kodlamasını denetleyin.",
    "yurutucu": "Yürütücüde beklenmeyen bir hata oldu; hata türüyle birlikte bildirin.",
    "servis": "Dış servisten başlangıç verisi alınamadı; adımlar çalışmadı. Koda bakın: kota veya "
              "harcama tavanı dolduysa bekleyin ya da sınırı bilinçli artırın; kimlik hatasında anahtar "
              "dosyasını ve izinlerini denetleyin; servis kısıtladıysa daha sonra deneyin.",
}
CAUSE_TEXT = {
    "input_rejected": "İstek işçi açılmadan girdi denetiminde reddedildi.",
    "skill_error": "Beceri sözleşmeye uygun bir hata yanıtı verdi.",
    "wall_timeout": "İşçi süre sınırında bitmedi ve süreç grubu sonlandırıldı.",
    "cpu_limit": "İşçi işlemci süresi sınırını aştı.",
    "killed": "İşçi gözetmen tarafından öldürüldü.",
    "output_too_large": "İşçi çıktısı künyedeki çıktı sınırını aştı.",
    "worker_crashed": "İşçi süreci bir sinyalle çöktü.",
    "empty_output": "İşçi yanıt yazmadan sonlandı.",
    "malformed_output": "İşçi çıktısı tek satır kanonik JSON değil (bozuk çıktı).",
    "output_schema_mismatch": "İşçi yanıtı paketin çıktı şemasına uymuyor.",
    "exit_code_mismatch": "İşçinin çıkış kodu yanıt gövdesiyle uyuşmuyor.",
    "unverified_operational_error": "İşçi gözetmenin doğrulamadığı bir süre/kaynak hatası bildirdi.",
    "prepare_failed": "Paket hazırlanamadı veya çalışma ortamı doğrulanamadı; işçi açılmadı.",
    "spawn_failed": "İşçi süreci başlatılamadı.",
    "cancelled": "İptal isteği geldi; işçi süreç grubu sonlandırıldı.",
    "cancelled_before_start": "İptal isteği adım başlamadan geldi.",
}

RETRYABLE = {"TIMEOUT", "INTERNAL_ERROR", "RUNNER_UNAVAILABLE"}
MAX_ATTEMPTS = 3


def _sha(data):
    return hashlib.sha256(data).hexdigest()


def _utc_now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"


def new_run_id(now=None):
    stamp = (now or datetime.datetime.now(datetime.timezone.utc)).strftime("%Y%m%dT%H%M%SZ")
    return f"run-{stamp}-{_random.token_hex(4)}"


def _lookup(ref, inputs, results):
    parts = ref.split(".")
    if parts[0] == "inputs":
        return inputs[parts[1]]
    value = results[parts[1]]
    for name in parts[3:]:
        value = value[name]
    return value


def _ref_tainted(ref, sensitive_inputs, tainted_steps):
    parts = ref.split(".")
    return parts[1] in (sensitive_inputs if parts[0] == "inputs" else tainted_steps)


class _Trace:
    """Olay kaydı: her olay run_id, sıra no ve UTC zaman damgası taşır."""

    def __init__(self, run_id, clock):
        self.run_id = run_id
        self.clock = clock
        self.events = []

    def emit(self, kind, **fields):
        event = {"run_id": self.run_id, "seq": len(self.events) + 1, "at": self.clock(), "event": kind}
        event.update({k: v for k, v in fields.items() if v is not None})
        self.events.append(event)
        return event


def _failure(error_class, code=None, cause=None, where=None):
    out = {"error_class": error_class}
    if code:
        out["error_code"] = code
    if cause:
        out["cause"] = cause
        if cause in CAUSE_TEXT:
            out["cause_text"] = CAUSE_TEXT[cause]
    if where:
        out["where"] = where
    out["guidance"] = GUIDANCE[error_class]
    return out


def run_plan(plan, plan_bytes, inputs, runner, out_dir, *, cancel=None, run_id=None, clock=None,
             servis=None, extra_secrets=(), servis_hatasi=None):
    """Planı çalıştırır, koşu kaydını (sözlük) döndürür. Kayıt redact.scrub'tan geçmiştir.

    F9: `servis`, başlangıç girdilerini dış servisten getiren adaptörün kaydıdır (çağrılar, kota ve
    harcama özeti); kayda olduğu gibi eklenir. `extra_secrets` (servis anahtarları) kayıt taramasına girer.
    """
    clock = clock or _utc_now
    run_id = run_id or new_run_id()
    trace = _Trace(run_id, clock)
    started = time.monotonic()
    out_dir = Path(out_dir)
    sensitive = {n for n, d in plan.get("inputs", {}).items() if isinstance(d, dict) and d.get("sensitive")}
    secret_text = redact.secret_values(plan, inputs) + [s for s in extra_secrets if len(s) >= 4]

    log = {
        "log_format": LOG_FORMAT,
        "run_id": run_id,
        "plan": {"name": plan.get("name"), "version": plan.get("version"), "sha256": _sha(plan_bytes)},
        "inputs": {k: ({"masked": True} if k in sensitive
                       else {"sha256": _sha(json.dumps(v, ensure_ascii=False).encode("utf-8"))})
                   for k, v in inputs.items()},
        "validation": [],
        "steps": [],
        "outputs": [],
    }
    if servis is not None:
        log["service"] = servis
    trace.emit("run_started", plan=log["plan"]["name"], plan_version=log["plan"]["version"])

    def finish(status, failure=None, **extra):
        log["status"] = status
        log.update(extra)
        if failure:
            log["failure"] = dict(failure, run_id=run_id)
        log["report"] = _report(plan, log, time.monotonic() - started)
        trace.emit("run_finished", status=status, stopped_at=log.get("stopped_at"))
        log["events"] = trace.events
        return redact.scrub(log, secret_text)

    try:
        problems = validate_plan(plan, runner.catalog)
        if problems:
            log["validation"] = [{"code": p.code, "where": p.where, "reason": p.reason} for p in problems]
            return finish("rejected", _failure("plan", problems[0].code, where=problems[0].where))

        if servis_hatasi is not None:  # F9: başlangıç verisi servisten alınamadı; hiçbir adım çalışmaz
            name, kod = servis_hatasi
            log["not_run"] = [s["id"] for s in plan["steps"]]
            return finish("service_failed", _failure("servis", kod, where=f"inputs.{name}"))

        bilinmeyen = sorted(set(inputs) - set(plan["inputs"]))
        if bilinmeyen:  # F10: planın bildirmediği girdi sessizce yok sayılmaz (sunucu da reddeder)
            log["validation"] = [{"code": "UNKNOWN_START_INPUT", "where": f"inputs.{ad}",
                                  "reason": "plan bu başlangıç girdisini bildirmiyor"} for ad in bilinmeyen]
            return finish("missing_input",
                          _failure("baslangic", "UNKNOWN_START_INPUT", where=f"inputs.{bilinmeyen[0]}"))

        for name, decl in plan["inputs"].items():  # açık başlangıç verisi
            if name not in inputs:
                log["validation"] = [{"code": "MISSING_INPUT", "where": f"inputs.{name}",
                                      "reason": f"'{name}' başlangıç girdisi verilmedi"}]
                return finish("missing_input", _failure("baslangic", "MISSING_INPUT", where=f"inputs.{name}"))
            if not Dogrulayici(decl["schema"]).is_valid(inputs[name]):
                log["validation"] = [{"code": "INVALID_START_INPUT", "where": f"inputs.{name}",
                                      "reason": f"'{name}' bildirilen şemaya uymuyor"}]
                return finish("missing_input",
                              _failure("baslangic", "INVALID_START_INPUT", where=f"inputs.{name}"))

        results, tainted = {}, set()
        steps = plan["steps"]
        for index, step in enumerate(steps):
            entry, outcome = _run_step(step, inputs, results, runner, trace, cancel,
                                       sensitive, tainted)
            log["steps"].append(entry)
            if outcome == "ok":
                continue
            log["not_run"] = [s["id"] for s in steps[index + 1:]]
            for later in log["not_run"]:
                trace.emit("step_skipped", step=later)
            failure = _failure(entry["error_class"], entry.get("error_code"), entry.get("cause"),
                               where=f"steps.{step['id']}")
            failure["step"] = step["id"]
            if outcome == "cancelled":
                return finish("cancelled", failure, stopped_at=step["id"])
            return finish("stopped", failure, stopped_at=step["id"])

        if cancel is not None and cancel.is_set():  # son adımla çıktı yazımı arasında iptal
            return finish("cancelled", _failure("iptal", "CANCELLED", "cancelled_before_start",
                                                where="outputs"), stopped_at="outputs")

        produced = []
        for name, spec in plan["outputs"].items():
            value = _lookup(spec["from"], inputs, results)
            if spec["encoding"] == "base64":
                try:
                    data = base64.b64decode(value, validate=True)
                except (binascii.Error, ValueError):
                    return finish("stopped", _failure("cikti", "OUTPUT_DECODE", where=f"outputs.{name}"),
                                  stopped_at=f"outputs.{name}")
                file_name = spec["file_name"]
            else:
                data = json.dumps(value, ensure_ascii=False, indent=2).encode("utf-8") + b"\n"
                file_name = f"{name}.json"
            produced.append((name, file_name, data, _ref_tainted(spec["from"], sensitive, tainted)))

        out_dir.mkdir(parents=True, exist_ok=True)
        for name, file_name, data, masked in produced:  # bütün çıktılar hazır olunca, bir kez
            tmp = out_dir / f".{file_name}.{run_id}.tmp"
            tmp.write_bytes(data)
            os.replace(tmp, out_dir / file_name)
            record = {"name": name, "file": file_name, "bytes": len(data)}
            record.update({"sha256_masked": True} if masked else {"sha256": _sha(data)})
            log["outputs"].append(record)
            trace.emit("output_written", output=name, file=file_name)
        return finish("completed")
    except Exception as exc:  # beklenmeyen yürütücü hatası: mesaj değil yalnız tür (veri sızmasın)
        return finish("failed", _failure("yurutucu", "EXECUTOR_ERROR", type(exc).__name__))


def _run_step(step, inputs, results, runner, trace, cancel, sensitive, tainted):
    ref = step["skill"]
    sid = step["id"]
    retry = step.get("retry") or {}
    max_attempts = min(int(retry.get("max_attempts", 1)), MAX_ATTEMPTS)
    retry_on = set(retry.get("on", [])) & RETRYABLE
    request = dict(step.get("params", {}))
    for target, source in step.get("bind", {}).items():
        request[target] = _lookup(source, inputs, results)
    raw = json.dumps(request, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    is_tainted = any(_ref_tainted(src, sensitive, tainted) for src in step.get("bind", {}).values())
    if is_tainted:
        tainted.add(sid)

    entry = {"id": sid, "skill": dict(ref), "request_bytes": len(raw), "attempts": []}
    entry.update({"hashes_masked": True} if is_tainted else {"request_sha256": _sha(raw)})
    step_started = time.monotonic()
    start_event = trace.emit("step_started", step=sid, skill=ref["name"], skill_version=ref["version"],
                             archive_sha256=ref["archive_sha256"], max_attempts=max_attempts)
    entry["started_at"] = start_event["at"]

    outcome = None
    for attempt in range(1, max_attempts + 1):
        trace.emit("attempt_started", step=sid, attempt=attempt)
        t0 = time.monotonic()
        try:
            code, body = runner.call(ref["name"], ref["version"], ref["archive_sha256"], raw, cancel=cancel)
        except CallCancelled:
            diag = dict(runner.last_call)
            rec = {"attempt": attempt, "error_code": "CANCELLED", "cause": diag.get("cause", "cancelled"),
                   "wall_ms": round((time.monotonic() - t0) * 1000)}
            entry["attempts"].append(rec)
            trace.emit("attempt_finished", step=sid, attempt=attempt, status="iptal",
                       error_code="CANCELLED", cause=rec["cause"])
            outcome = "cancelled"
            break
        diag = dict(runner.last_call)
        rec = {"attempt": attempt, "exit_code": code, "response_bytes": len(body),
               "wall_ms": round((time.monotonic() - t0) * 1000)}
        if not is_tainted:
            rec["response_sha256"] = _sha(body)
        for key in ("cause", "worker_exit", "worker_signal", "wall_limit_ms", "runtime", "cpu_ms", "max_rss_kb"):
            if key in diag:
                rec[key] = diag[key]
        try:
            response = parse_json_bytes(body[:-1])
        except Exception:
            response = None
        if code == 0 and response and response.get("ok") is True:
            results[sid] = response["result"]
            entry["attempts"].append(rec)
            trace.emit("attempt_finished", step=sid, attempt=attempt, status="basarili", exit_code=code)
            outcome = "ok"
            break
        rec["error_code"] = (response or {}).get("error", {}).get("code", "INTERNAL_ERROR")
        entry["attempts"].append(rec)
        will_retry = rec["error_code"] in retry_on and attempt < max_attempts and code != 2
        trace.emit("attempt_finished", step=sid, attempt=attempt, status="basarisiz", exit_code=code,
                   error_code=rec["error_code"], cause=rec.get("cause"), will_retry=will_retry or None)
        if not will_retry:
            outcome = "failed"
            break
        if cancel is not None and cancel.is_set():
            outcome = "failed"
            break

    last = entry["attempts"][-1]
    entry["wall_ms"] = round((time.monotonic() - step_started) * 1000)
    olculen = [a for a in entry["attempts"] if "cpu_ms" in a]
    if olculen:  # F0 kaynak kaydı: adımın bütün denemelerinin işlemci süresi ve en yüksek belleği
        entry["cpu_ms"] = sum(a["cpu_ms"] for a in olculen)
        entry["max_rss_kb"] = max(a["max_rss_kb"] for a in olculen)
    entry["ok"] = outcome == "ok"
    entry["status"] = {"ok": "basarili", "cancelled": "iptal"}.get(outcome, "basarisiz")
    if "exit_code" in last:
        entry["exit_code"] = last["exit_code"]
    if "runtime" in last:
        entry["runtime"] = last["runtime"]
    if not is_tainted and "response_sha256" in last:
        entry["response_sha256"] = last["response_sha256"]
    if outcome != "ok":
        entry["error_code"] = last["error_code"]
        entry["error_class"] = ERROR_CLASS.get(last["error_code"], "beceri")
        if "cause" in last:
            entry["cause"] = last["cause"]
    end_event = trace.emit("step_finished", step=sid, status=entry["status"], attempts=len(entry["attempts"]),
                           error_code=entry.get("error_code"), error_class=entry.get("error_class"),
                           wall_ms=entry["wall_ms"])
    entry["finished_at"] = end_event["at"]
    return entry, outcome


def kaynak_ozeti(log):
    """F0 (PAT-150) kaynak eşiği: koşunun işlemci süresi, en yüksek belleği ve çıktı boyutu.

    İşçi değerleri her denemede wait4 ile ölçülür (adım kayıtlarında da var); yürütücü değerleri bu
    sürecin kendi kullanımıdır. Ücretli çağrı sayısı servis defterinden gelir (servis yoksa 0).
    """
    adimlar = [s for s in log.get("steps", []) if isinstance(s, dict)]
    cpu_ms, rss_kb = kullanim.kendi()
    servis = log.get("service") if isinstance(log.get("service"), dict) else {}
    return {
        "workers_cpu_ms": sum(s.get("cpu_ms", 0) for s in adimlar),
        "workers_max_rss_kb": max((s.get("max_rss_kb", 0) for s in adimlar), default=0),
        "executor_cpu_ms": cpu_ms,
        "executor_max_rss_kb": rss_kb,
        "output_bytes": sum(o.get("bytes", 0) for o in log.get("outputs", []) if isinstance(o, dict)),
        "external_calls": len(servis.get("cagrilar", []) or []),
    }


def _report(plan, log, elapsed_s):
    """Adım özeti: her plan adımı için durum, deneme, süre ve hata; başarısız adım ve kök neden."""
    by_id = {s["id"]: s for s in log["steps"]}
    rows = []
    for step in plan.get("steps", []) if isinstance(plan.get("steps"), list) else []:
        if not isinstance(step, dict):
            continue
        skill = step.get("skill") if isinstance(step.get("skill"), dict) else {}
        row = {"step": step.get("id"), "skill": f"{skill.get('name')} {skill.get('version')}"}
        s = by_id.get(step.get("id"))
        if s is None:
            row.update(status="atlandi", attempts=0)
        else:
            row.update(status=s["status"], attempts=len(s["attempts"]), wall_ms=s["wall_ms"])
            for key in ("error_code", "error_class", "cause"):
                if key in s:
                    row[key] = s[key]
        rows.append(row)
    counts = {k: sum(1 for r in rows if r["status"] == k) for k in ("basarili", "basarisiz", "atlandi", "iptal")}
    report = {"total_wall_ms": round(elapsed_s * 1000), "counts": counts, "steps": rows}
    failed = next((r["step"] for r in rows if r["status"] in ("basarisiz", "iptal")), None)
    if failed:
        report["failed_step"] = failed
    return report


def fetch_service_inputs(plan, runner, cfg, specs, inputs, cancel, baglanti=None):
    """F9: `AD=SERVIS/UÇ` girdilerini servis adaptörüyle getirir ve `inputs`'a koyar.

    Plan önce doğrulanır; bozuk planda servise hiç istek gitmez. Dönüş: (servis kaydı, anahtarlar,
    hata). Hata varsa (girdi adı, kod) döner ve sonraki girdiler getirilmez. Gizli işaretli girdiden
    gelen yanıtın özeti kayda yazılmaz.
    """
    if validate_plan(plan, runner.catalog):
        return None, [], None
    baglanti = baglanti or servis_mod.ServisBaglantisi(cfg)
    declared = plan.get("inputs", {})
    sensitive = {n for n, d in declared.items() if isinstance(d, dict) and d.get("sensitive")}
    fetched, failure = [], None
    for item in specs:
        name, _, target = item.partition("=")
        sname, _, uc = target.partition("/")
        if name not in declared or name in inputs:
            failure = (name, "SERVIS_TANIMSIZ")
            break
        try:
            value, recs = baglanti.getir(sname, uc, cancel)
        except servis_mod.ServisHatasi as exc:
            recs, failure = exc.kayitlar, (name, exc.kod)
        for rec in recs:
            rec["girdi"] = name
            if name in sensitive:
                rec.pop("yanit_sha256", None)
        if failure:
            break
        inputs[name] = value
        fetched.append({"girdi": name, "servis": sname, "uc": uc})
    servis_log = {"format": servis_mod.CONFIG_FORMAT, "girdiler": fetched, "cagrilar": baglanti.kayitlar,
                  "durum": baglanti.ozet()}
    return servis_log, list(baglanti.sirlar), failure


def _install_cancel_handlers(cancel):
    def handler(signum, _frame):
        cancel.set()
    for sig in (signal.SIGINT, signal.SIGTERM):
        signal.signal(sig, handler)


class CliHatasi(Exception):
    """F10 (PAT-53): komut satırı girdisi okunamadı; iz (traceback) yerine kod ve yer verilir."""

    def __init__(self, code, where):
        super().__init__(code)
        self.code, self.where = code, where


CLI_GIRDI_LIMITI = 1 << 24  # @DOSYA için üst sınır (16 MiB); beceri sınırı ayrıca runner'da uygulanır


def _cli_girdileri(args):
    try:
        plan = load_plan(args.plan)
        plan_bytes = Path(args.plan).read_bytes()
    except PlanOkunamadi as exc:
        raise CliHatasi(exc.code, "plan") from None
    except OSError:
        raise CliHatasi("PLAN_UNREADABLE", "plan") from None
    inputs = {}
    for item in args.input:
        name, esit, value = item.partition("=")
        if not esit or not name:
            raise CliHatasi("INPUT_ARGUMENT_INVALID", f"--input {name[:40]}")
        if name in inputs:
            raise CliHatasi("INPUT_DUPLICATE", f"inputs.{name}")
        if value.startswith("@"):
            try:
                with open(value[1:], "rb") as fh:
                    raw = fh.read(CLI_GIRDI_LIMITI + 1)
            except FileNotFoundError:
                raise CliHatasi("INPUT_FILE_NOT_FOUND", f"inputs.{name}") from None
            except OSError:
                raise CliHatasi("INPUT_FILE_UNREADABLE", f"inputs.{name}") from None
            if len(raw) > CLI_GIRDI_LIMITI:
                raise CliHatasi("INPUT_FILE_TOO_LARGE", f"inputs.{name}")
            try:
                value = raw.decode("utf-8")
            except UnicodeDecodeError:
                raise CliHatasi("INPUT_NOT_UTF8", f"inputs.{name}") from None
        inputs[name] = value
    return plan, plan_bytes, inputs


def main(argv=None):
    for akis in (sys.stdout, sys.stderr):  # Windows'ta borulu çıktı cp1252 olabilir
        if (getattr(akis, "encoding", "") or "").lower().replace("-", "") != "utf8":
            try:
                akis.reconfigure(encoding="utf-8")
            except (AttributeError, ValueError):
                pass
    parser = argparse.ArgumentParser(prog="skillchain")
    parser.add_argument("plan")
    parser.add_argument("--input", action="append", default=[], metavar="AD=@DOSYA|AD=DEĞER")
    parser.add_argument("--out", required=True)
    parser.add_argument("--catalog", default=None)
    parser.add_argument("--deneysel-katalog", default=None,
                        help="F7: standart dışı yerel ELF paketlerinin katalog dizini (varsayılan kapalı)")
    parser.add_argument("--worker-python", default=sys.executable)
    parser.add_argument("--servisler", default=None, help="F9: servis yapılandırması (skillchain-servis/0.1)")
    parser.add_argument("--servis-girdisi", action="append", default=[], metavar="AD=SERVIS/UÇ",
                        help="F9: başlangıç girdisini tanımlı bir servis ucundan getirir")
    parser.add_argument("--ag-izinli", action="append", default=[], metavar="AD@SURUM@ARSIV_SHA256",
                        help="kafes-ag-paket dalı: yalnız bu paketin kafesinde ağ açık (HTTPS_PROXY, SSL_CERT_FILE)")
    args = parser.parse_args(argv)
    ag_izinli = {}
    for oge in args.ag_izinli:
        parca = oge.split("@")
        if len(parca) != 3 or not all(parca) or not (os.environ.get("HTTPS_PROXY") and os.environ.get("SSL_CERT_FILE")):
            parser.error("--ag-izinli AD@SURUM@ARSIV_SHA256 ister; HTTPS_PROXY ve SSL_CERT_FILE tanımlı olmalı")
        ag_izinli[tuple(parca)] = {"vekil": os.environ["HTTPS_PROXY"], "ca": os.environ["SSL_CERT_FILE"]}
    if args.servis_girdisi and not args.servisler:
        parser.error("--servis-girdisi için --servisler gerekli")

    try:
        plan, plan_bytes, inputs = _cli_girdileri(args)
    except CliHatasi as exc:
        print(json.dumps({"status": "cli_rejected", "problems": [{"code": exc.code, "where": exc.where}]},
                         ensure_ascii=False))
        return 2
    try:
        catalog = Catalog(args.catalog or DEFAULT_CATALOG, deneysel=args.deneysel_katalog)
        runner = Runner(catalog, Environment(args.worker_python), ag_izinli=ag_izinli)
    except RunnerError as exc:
        sys.stdout.buffer.write(runner_error(exc.code)[1])
        return 4
    cancel = threading.Event()
    _install_cancel_handlers(cancel)  # Ctrl-C / SIGTERM: kontrollü iptal
    servis_log, extra_secrets, servis_hatasi = None, [], None
    if args.servis_girdisi:
        try:
            cfg = servis_mod.yukle_yapilandirma(args.servisler)
        except servis_mod.YapilandirmaHatasi as exc:
            print(json.dumps({"status": "service_config_rejected", "problems": exc.problems}, ensure_ascii=False))
            runner.close()
            return 2
        servis_log, extra_secrets, servis_hatasi = fetch_service_inputs(
            plan, runner, cfg, args.servis_girdisi, inputs, cancel)
    try:
        log = run_plan(plan, plan_bytes, inputs, runner, args.out, cancel=cancel, servis=servis_log,
                       extra_secrets=extra_secrets, servis_hatasi=servis_hatasi)
    finally:
        runner.close()
    log["worker_starts"] = runner.workers_started
    log["resources"] = kaynak_ozeti(log)
    try:
        Path(args.out).mkdir(parents=True, exist_ok=True)
        (Path(args.out) / "run-log.json").write_text(json.dumps(log, ensure_ascii=False, indent=2) + "\n",
                                                     encoding="utf-8", newline="\n")
    except OSError:
        print(json.dumps({"run_id": log["run_id"], "status": "log_write_failed", "where": "out"},
                         ensure_ascii=False))
        return 3
    print(json.dumps({"run_id": log["run_id"], "status": log["status"], "stopped_at": log.get("stopped_at"),
                      "problems": len(log["validation"]), "workers": runner.workers_started},
                     ensure_ascii=False))
    return 0 if log["status"] == "completed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
