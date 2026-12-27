"""Isolated Runner + explicitly scoped file I/O, using synthetic temporary data.

Run in the same privileged Linux CI environment used for SP03 isolation tests.
"""
import json
from pathlib import Path
import sys
import tempfile

CHAIN = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CHAIN))
from skillchain.localfiles import Workspace
from skillchain.runner import Catalog, Environment, Runner
from skillchain.sozlesme import jcs

# Exact archives verified on main by workflow 52080384692.
PINS = {
    "text-search-bm25": "6a42dc8dcfc9e1bfb7b56e3a4887cd822a7c56f3891acbc92b8a086bc309cf6a",
    "file-rename-plan": "2d76e90feee6c6b3305dfc678e5bd59127887ed632fe317b96803b84ac802d1a",
    "file-sync-plan": "2196fb0b852b295384b34cad30a39236bfe6e1122b7d81df84d21f618a6e778e",
    "backup-manifest": "e566f7bb5c2750c597144559372bfc698eab08b45d201a4acbada053c071fbec",
    "directory-size-aggregate": "2d34553a40f6306910a40fcd39c039aebe84e70497692cca547c5779a47f4348",
}


def call(runner, name, request):
    code, output = runner.call(name, "0.1.0", PINS[name], jcs(request))
    body = json.loads(output)
    assert code == 0 and body["ok"], (name, code, body)
    return body["result"]


def hashes(workspace, directory):
    return {entry["path"]: entry["sha256"] for entry in workspace.stat(directory)["files"]}


def manifest(index):
    return [{"path": name, "sha256": sha} for name, sha in sorted(index.items())]


def main():
    with tempfile.TemporaryDirectory(prefix="skillpack-category02-") as folder:
        root = Path(folder)
        for name in ("source", "target", "backup", "source/nested"):
            (root / name).mkdir()
        (root / "source/a.txt").write_text("kedi süt", encoding="utf-8")
        (root / "source/nested/b.txt").write_text("köpek", encoding="utf-8")
        (root / "target/a.txt").write_bytes(b"old")
        (root / "target/keep.txt").write_bytes(b"keep")
        with Workspace(root) as workspace, Runner(Catalog(CHAIN / "catalog"), Environment(sys.executable)) as runner:
            docs = workspace.search("source", "*.txt", include_text=True)["documents"]
            found = call(runner, "text-search-bm25", {"documents": docs, "query": "Kedi", "top": 5})
            assert found == {"results": [{"id": "a.txt", "score": "0.609970"}]}

            plan = call(runner, "file-rename-plan", {"names": ["a.txt"], "prefix": "new-"})
            for item in plan["renames"]:
                workspace.move("source/" + item["from"], "source/" + item["to"])
            assert not (root / "source/a.txt").exists()
            assert (root / "source/new-a.txt").read_text(encoding="utf-8") == "kedi süt"

            source = hashes(workspace, "source")
            target = hashes(workspace, "target")
            plan = call(runner, "file-sync-plan", {"source": manifest(source), "target": manifest(target)})
            assert plan == {"copy": ["nested/b.txt", "new-a.txt"], "target_only": ["a.txt", "keep.txt"], "unchanged": []}
            copies = [{"path": path, "source_sha256": source[path], "target_sha256": target.get(path)}
                      for path in plan["copy"]]
            workspace.sync("source", "target", copies)
            assert (root / "target/keep.txt").read_bytes() == b"keep"
            assert (root / "target/a.txt").read_bytes() == b"old"
            assert all(hashes(workspace, "target")[path] == sha for path, sha in source.items())

            backup = call(runner, "backup-manifest", {"files": manifest(source)})
            assert backup["count"] == 2 and backup["files"] == manifest(source)
            workspace.backup("source", "backup", backup["files"])
            assert hashes(workspace, "backup") == source

            file_sizes = [{"directory": str(Path(row["path"]).parent), "bytes": row["bytes"]}
                          for row in workspace.stat("source", include_sha256=False)["files"]]
            grouped = call(runner, "directory-size-aggregate", {"files": file_sizes})
            assert grouped == {"directories": [{"directory": ".", "bytes": 9},
                                               {"directory": "nested", "bytes": 6}]}
    print("Category 02: search, move, sync, backup, storage aggregation chains PASS")


if __name__ == "__main__":
    main()
