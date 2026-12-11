"""Koşu raporu ve yerel hata inceleme aracı (F6: PAT-117, PAT-110, PAT-48).

Komut (chain/ içinden):
    python -m skillchain.report runs/<koşu>/run-log.json            # özet tablo + kök neden
    python -m skillchain.report runs/<koşu>/run-log.json --olaylar  # olay zaman çizelgesi
    python -m skillchain.report runs/<koşu>/run-log.json --sizinti  # kayıtta sır/kişisel veri deseni ara

Yalnız koşu kaydını okur; iş verisine erişmez. Çıktı yazılmadan önce redact ile ayrıca taranır.
Çıkış kodu: koşu tamamlandıysa 0, değilse 1; --sizinti ile sızıntı bulunursa 2.
"""

import argparse
import json
import sys
from pathlib import Path

from . import redact

STATUS_TR = {"completed": "TAMAMLANDI", "stopped": "DURDU", "rejected": "PLAN REDDEDİLDİ",
             "missing_input": "BAŞLANGIÇ GİRDİSİ EKSİK", "cancelled": "İPTAL EDİLDİ",
             "failed": "YÜRÜTÜCÜ HATASI", "service_failed": "SERVİS VERİSİ ALINAMADI"}
STEP_TR = {"basarili": "başarılı", "basarisiz": "başarısız", "atlandi": "atlandı", "iptal": "iptal"}


def _ms(value):
    return "-" if value is None else f"{value} ms"


def render(log):
    lines = []
    report = log.get("report", {})
    plan = log.get("plan", {})
    status = STATUS_TR.get(log.get("status"), str(log.get("status")))
    first = next((e for e in log.get("events", []) if e.get("event") == "run_started"), {})
    lines.append(f"Koşu {log.get('run_id', '?')}: {status}")
    lines.append(f"Plan {plan.get('name')} {plan.get('version')} · başlangıç {first.get('at', '?')} · "
                 f"toplam {_ms(report.get('total_wall_ms'))}")
    counts = report.get("counts", {})
    lines.append("Adımlar: " + ", ".join(f"{STEP_TR[k]} {counts.get(k, 0)}" for k in STEP_TR))
    lines.append("")
    header = ("Adım", "Beceri", "Durum", "Deneme", "Süre", "Hata")
    rows = [header]
    for r in report.get("steps", []):
        err = r.get("error_code", "-")
        if r.get("error_class"):
            err += f" ({r['error_class']}"
            err += f", {r['cause']})" if r.get("cause") else ")"
        rows.append((str(r.get("step")), str(r.get("skill", "-")), STEP_TR.get(r["status"], r["status"]),
                     str(r.get("attempts", 0)), _ms(r.get("wall_ms")), err))
    widths = [max(len(row[i]) for row in rows) for i in range(len(header))]
    for row in rows:
        lines.append("  ".join(cell.ljust(widths[i]) for i, cell in enumerate(row)).rstrip())
    failure = log.get("failure")
    if failure:
        lines.append("")
        where = failure.get("step") or failure.get("where") or "-"
        lines.append(f"Başarısız nokta: {where} · sınıf {failure.get('error_class')} · kod "
                     f"{failure.get('error_code', '-')}")
        if failure.get("cause_text"):
            lines.append(f"Kök neden: {failure['cause_text']} ({failure.get('cause')})")
        elif failure.get("cause"):
            lines.append(f"Kök neden: {failure['cause']}")
        for problem in log.get("validation", [])[:10]:
            lines.append(f"  [{problem['code']}] {problem['where']}: {problem['reason']}")
        lines.append(f"Ne yapmalı: {failure.get('guidance')}")
    if log.get("not_run"):
        lines.append(f"Çalıştırılmayan adımlar: {', '.join(log['not_run'])}")
    for out in log.get("outputs", []):
        lines.append(f"Çıktı: {out['file']} ({out['bytes']} bayt)")
    service = log.get("service")
    if service:  # F9: servis çağrıları, kota ve harcama
        lines.append("")
        for c in service.get("cagrilar", []):
            lines.append(f"Servis {c['servis']}/{c['uc']} deneme {c['deneme']}: {c.get('kod', '-')}"
                         + (f" · HTTP {c['http']}" if "http" in c else "")
                         + (f" · {c['sure_ms']} ms" if "sure_ms" in c else "")
                         + ("" if c.get("gonderildi") else " · gönderilmedi"))
        for name, st in service.get("durum", {}).items():
            parts = []
            if "kota" in st:
                parts.append(f"kota {st['kota']['kullanilan']}/{st['kota']['sinir']} ({st['kota']['pencere_s']} s)")
            if "harcama" in st:
                h = st["harcama"]
                parts.append(f"harcama {h['harcanan']}/{h['tavan']} {h['para_birimi']} ({h['donem']})")
            lines.append(f"Servis {name}: " + (", ".join(parts) or "sınırsız ücretsiz"))
    return "\n".join(lines)


def render_events(log):
    lines = []
    for e in log.get("events", []):
        extra = " ".join(f"{k}={e[k]}" for k in ("step", "attempt", "status", "error_code", "cause",
                                                   "skill", "skill_version", "will_retry", "output")
                         if k in e)
        lines.append(f"{e['seq']:>3} {e['at']} {e['event']:<16} {extra}".rstrip())
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="skillchain.report")
    parser.add_argument("log")
    parser.add_argument("--olaylar", action="store_true", help="olay zaman çizelgesini yaz")
    parser.add_argument("--sizinti", action="store_true", help="kayıtta sır ve kişisel veri deseni ara")
    args = parser.parse_args(argv)
    text = Path(args.log).read_text(encoding="utf-8")
    log = json.loads(text)
    if args.sizinti:
        leaks = redact.find_leaks(text)
        print("Sızıntı yok." if not leaks else "Olası sızıntı: " + ", ".join(sorted(set(leaks))))
        return 2 if leaks else 0
    out = render_events(log) if args.olaylar else render(log)
    print(redact.scrub_text(out))
    return 0 if log.get("status") == "completed" else 1


if __name__ == "__main__":
    sys.exit(main())
