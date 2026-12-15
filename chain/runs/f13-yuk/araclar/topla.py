"""F13 (PAT-63): koşu kayıtlarından iş başı kaynak tablosu. Kullanım: python3 topla.py <tur dizinlerinin kökü>"""
import json, statistics, sys, hashlib, os
from pathlib import Path
kok = Path(sys.argv[1])
satir = {}
for log in sorted(kok.glob("*/*/run-log.json")):
    sen = log.parent.name
    d = json.loads(log.read_text(encoding="utf-8"))
    s = json.loads((log.parent / "sonuc.json").read_text(encoding="utf-8"))
    r = d["resources"]
    disk = sum(f.stat().st_size for f in log.parent.rglob("*") if f.is_file())
    x = satir.setdefault(sen, {"karar": [], "sure_ms": [], "workers_cpu_ms": [], "workers_max_rss_kb": [],
                               "executor_cpu_ms": [], "executor_max_rss_kb": [], "output_bytes": [],
                               "disk_bytes": [], "external_calls": [], "xlsx_sha256": set(), "isci": []})
    x["karar"].append(s["karar"]); x["sure_ms"].append(s["sure_ms"]); x["isci"].append(s["isci"])
    for k in ("workers_cpu_ms", "workers_max_rss_kb", "executor_cpu_ms", "executor_max_rss_kb", "output_bytes", "external_calls"):
        x[k].append(r[k])
    x["disk_bytes"].append(disk)
    x["xlsx_sha256"].add(s.get("xlsx_sha256"))
out = {}
for sen, x in satir.items():
    o = {"kosu": len(x["karar"]), "eslesti": x["karar"].count("ESLESTI"), "isci": sorted(set(x["isci"])),
         "xlsx_sha256": sorted(v for v in x["xlsx_sha256"] if v) or None}
    for k in ("sure_ms", "workers_cpu_ms", "workers_max_rss_kb", "executor_cpu_ms", "executor_max_rss_kb", "output_bytes", "disk_bytes", "external_calls"):
        v = x[k]; o[k] = {"en_az": min(v), "orta": statistics.median(v), "en_cok": max(v)}
    out[sen] = o
print(json.dumps({"format": "f13-is-basi/0.1", "kok": str(kok), "senaryolar": out}, ensure_ascii=False, indent=1))
