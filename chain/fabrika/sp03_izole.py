"""Sabit arşivleri gerçek Linux Runner kafesinde kabul vektörleriyle doğrula."""
import argparse
import json
from pathlib import Path
import sys

from sp03_kuyruk import check_isolated, digest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", type=Path, required=True)
    parser.add_argument("--report", type=Path, required=True)
    parser.add_argument("archives", nargs="+", help="Arşiv dosya adları (ad-sürüm.zip)")
    args = parser.parse_args()
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    evidence = {}
    import zipfile
    for filename in args.archives:
        if Path(filename).name != filename:
            parser.error(f"Arşiv adı bekleniyor: {filename}")
        archive = args.catalog / filename
        with zipfile.ZipFile(archive) as bundle:
            manifest_path = next(p for p in bundle.namelist() if p.endswith("/manifest.json"))
            manifest = json.loads(bundle.read(manifest_path))
        name = manifest["name"]
        if name in evidence or filename != f"{name}-{manifest['version']}.zip":
            parser.error(f"Çakışan veya geçersiz arşiv adı: {filename}")
        evidence[name] = {"archive": filename, "sha256": digest(archive)}
    result = check_isolated(evidence, args.catalog)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(result, ensure_ascii=False))
    return 0 if result["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
