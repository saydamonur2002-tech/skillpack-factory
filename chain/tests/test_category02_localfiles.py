"""Category 02 environment acceptance; every mutation uses pytest's temp directory."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from skillchain.localfiles import Workspace, dispatch


def digest(data):
    return hashlib.sha256(data).hexdigest()


@pytest.fixture
def tree(tmp_path):
    (tmp_path / "source" / "nested").mkdir(parents=True)
    (tmp_path / "target").mkdir()
    (tmp_path / "source" / "a.txt").write_bytes(b"new data")
    (tmp_path / "source" / "nested" / "b.bin").write_bytes(b"\x00\xff")
    (tmp_path / "target" / "a.txt").write_bytes(b"old")
    (tmp_path / "target" / "keep.txt").write_bytes(b"keep")
    return tmp_path


def test_search_and_stat(tree):
    with Workspace(tree) as workspace:
        assert workspace.search("source", "*.txt") == {"paths": ["a.txt"]}
        assert workspace.search("source", "nested/*") == {"paths": ["nested/b.bin"]}
        result = workspace.stat("source")
    assert result == {"files": [
        {"path": "a.txt", "bytes": 8, "sha256": digest(b"new data")},
        {"path": "nested/b.bin", "bytes": 2, "sha256": digest(b"\x00\xff")},
    ]}


def test_move_no_overwrite(tree):
    with Workspace(tree) as workspace:
        with pytest.raises(FileExistsError):
            workspace.move("source/a.txt", "target/a.txt")
        assert workspace.move("source/a.txt", "target/renamed.txt") == {
            "from": "source/a.txt", "to": "target/renamed.txt"}
        assert workspace.move("target/renamed.txt", "target/renamed.txt")["to"] == "target/renamed.txt"
    assert not (tree / "source/a.txt").exists()
    assert (tree / "target/a.txt").read_bytes() == b"old"
    assert (tree / "target/renamed.txt").read_bytes() == b"new data"


def test_sync_replacement_new_file_and_retry(tree):
    plan = [
        {"path": "a.txt", "source_sha256": digest(b"new data"), "target_sha256": digest(b"old")},
        {"path": "nested/b.bin", "source_sha256": digest(b"\x00\xff"), "target_sha256": None},
    ]
    with Workspace(tree) as workspace:
        assert workspace.sync("source", "target", plan) == {
            "copied": ["a.txt", "nested/b.bin"], "unchanged": []}
        assert workspace.sync("source", "target", plan) == {
            "copied": [], "unchanged": ["a.txt", "nested/b.bin"]}
    assert (tree / "target/a.txt").read_bytes() == b"new data"
    assert (tree / "target/nested/b.bin").read_bytes() == b"\x00\xff"
    assert (tree / "target/keep.txt").read_bytes() == b"keep"


def test_sync_stale_plan_and_duplicate_protected(tree):
    plan = [{"path": "a.txt", "source_sha256": digest(b"new data"), "target_sha256": digest(b"wrong")}]
    with Workspace(tree) as workspace:
        with pytest.raises(ValueError, match="target changed"):
            workspace.sync("source", "target", plan)
        with pytest.raises(ValueError, match="duplicate"):
            workspace.sync("source", "target", plan * 2)
        plan[0]["source_sha256"] = digest(b"not source")
        with pytest.raises(ValueError, match="source changed"):
            workspace.sync("source", "target", plan)
    assert (tree / "target/a.txt").read_bytes() == b"old"
    assert not list((tree / "target").glob(".skillpack-*"))


def test_backup_manifest_and_no_clobber(tree):
    manifest = [{"path": "a.txt", "sha256": digest(b"new data")},
                {"path": "nested/b.bin", "sha256": digest(b"\x00\xff")}]
    with Workspace(tree) as workspace:
        with pytest.raises(ValueError, match="target changed"):
            workspace.backup("source", "target", manifest)
        assert workspace.backup("source", "backup", manifest)["copied"] == ["a.txt", "nested/b.bin"]
        assert workspace.backup("source", "backup", manifest)["unchanged"] == ["a.txt", "nested/b.bin"]
        assert workspace.stat("backup") == workspace.stat("source")
    assert (tree / "target/a.txt").read_bytes() == b"old"


@pytest.mark.parametrize("path", ["../source/a.txt", "/etc/passwd", "source//a.txt", "source/./a.txt", "source\\a.txt"])
def test_path_rejection(tree, path):
    with Workspace(tree) as workspace:
        with pytest.raises(ValueError):
            workspace.move(path, "target/new.txt")


def test_symlink_hardlink_and_overlapping_trees(tree, tmp_path):
    outside = tmp_path / "outside.txt"
    outside.write_bytes(b"private fixture")
    (tree / "source/link.txt").symlink_to(outside)
    (tree / "alias").symlink_to(tree / "source", target_is_directory=True)
    with Workspace(tree) as workspace:
        with pytest.raises(ValueError):
            workspace.stat("source")
        with pytest.raises(OSError):
            workspace.stat("alias")
        with pytest.raises(ValueError, match="separate"):
            workspace.sync("source", "source/nested", [])
        (tree / "source/link.txt").unlink()
        os.link(outside, tree / "source/hard.txt")
        with pytest.raises(ValueError):
            workspace.stat("source")
    assert outside.read_bytes() == b"private fixture"


def test_cli_contract(tree):
    env = {**os.environ, "PYTHONPATH": str(Path(__file__).resolve().parents[1])}
    command = [sys.executable, "-m", "skillchain.localfiles", "--root", str(tree), "filesystem-search"]
    good = subprocess.run(command, input='{"directory":"source","pattern":"*.txt"}',
                          text=True, capture_output=True, env=env, check=True)
    assert json.loads(good.stdout) == {"ok": True, "result": {"paths": ["a.txt"]}}
    bad = subprocess.run(command, input='{"directory":"../","pattern":"*"}',
                         text=True, capture_output=True, env=env, check=False)
    assert bad.returncode == 2
    assert json.loads(bad.stdout) == {"ok": False, "error": "ValueError"}
    assert not bad.stderr
    with Workspace(tree) as workspace:
        with pytest.raises(ValueError):
            dispatch(workspace, "filesystem-search", {"directory": "source", "pattern": "*", "root": "/"})


def test_stat_large_file_without_hash(tree):
    path = tree / "source" / "large.bin"
    with path.open("wb") as file:
        file.truncate(128 * 1024 * 1024)
    with Workspace(tree) as workspace:
        assert "large.bin" in workspace.search("source", "*.bin")["paths"]
        sizes = workspace.stat("source", include_sha256=False)
        assert {"path": "large.bin", "bytes": 128 * 1024 * 1024} in sizes["files"]
        with pytest.raises(ValueError, match="size limit"):
            workspace.stat("source")


def test_search_collects_explicit_utf8_documents(tree):
    with Workspace(tree) as workspace:
        assert workspace.search("source", "*.txt", include_text=True) == {
            "paths": ["a.txt"], "documents": [{"id": "a.txt", "text": "new data"}]}
        with pytest.raises(UnicodeDecodeError):
            workspace.search("source", "*.bin", include_text=True)
