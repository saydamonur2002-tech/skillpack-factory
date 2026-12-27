"""Read-only validation of the existing accepted production bundle before startup."""
import argparse, hashlib, json
from pathlib import Path

def require(condition, msg):
    if not condition:
        raise SystemExit(msg)
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def read(path):
    return json.loads(path.read_text(encoding="utf-8"))

p=argparse.ArgumentParser(description=__doc__)
p.add_argument("runtime",type=Path)
args=p.parse_args()
base=args.runtime.resolve(strict=True)
data=Path(__file__).resolve().parent/"data"
require(digest(data/"factory-routes.json")==read(data/"INTEGRITY.json")["files"]["factory-routes.json"],"Coordinator routes changed")
routes=read(data/"factory-routes.json")
meta=read(base/"evidence/uretim.json")
require(meta["source_commit"]==routes["source_commit"] and meta["build_commit"]==routes["build_commit"],"Bundle source commit mismatch")
manifest=read(base/"SHA256SUMS.json")
for name,sha in manifest.items():
    path=base/name
    require(not path.is_symlink() and path.resolve().is_relative_to(base) and path.is_file() and digest(path)==sha,"Bundle file mismatch: "+name)
jobs=read(base/"sunucu/isler.json")["isler"]
by_job={r["is"]:r for r in jobs}
require(len(jobs)==len(by_job)==221 and set(by_job)=={r["job"] for r in routes["routes"].values()},"Job list mismatch")
for r in routes["routes"].values():
    row=by_job[r["job"]]
    path=base/"plans"/(r["job"]+".plan.json")
    require(row["plan"]=="../plans/"+path.name and row["plan_sha256"]==r["plan_sha256"] and digest(path)==r["plan_sha256"],"Plan mismatch: "+r["job"])
    plan=read(path)
    require([{"id":s["id"],**s["skill"]} for s in plan["steps"]]==r["steps"],"Step mismatch: "+r["job"])
    for s in r["steps"]:
        archive=s["name"]+"-"+s["version"]+".zip"
        require(manifest.get("catalog/"+archive)==s["archive_sha256"],"Skill archive mismatch: "+archive)
require(read(base/"evidence/kabul.json")["status_counts"]=={"passed":221} and read(base/"evidence/api-kabul.json")["status_counts"]=={"passed":221},"Acceptance missing")
print(json.dumps({"verified":True,"jobs":221,"archive_count":meta["archive_count"],"manifest_files":len(manifest),"build_commit":meta["build_commit"]}))
