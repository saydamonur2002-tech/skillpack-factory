"""Explicit Linux workspace I/O for Category 02, outside the Skill Runner cage.

The caller grants a directory root. Each operation receives relative names; open-at
and no-follow operations keep access under that root. The returned records can be
fed to the deterministic file-* and directory-size SkillPacks.
"""
import argparse
from contextlib import contextmanager
import ctypes
import fnmatch
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import sys
import uuid

_MAX_FILE_BYTES = 64 * 1024 * 1024
_MAX_FILES = 1000
_MAX_DEPTH = 32
_DIR_FLAGS = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC
_FILE_FLAGS = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK | os.O_CLOEXEC
_SHA256 = re.compile(r"[0-9a-f]{64}")


def _parts(value, *, directory=False):
    if directory and value == ".":
        return ()
    if not isinstance(value, str) or not value or len(value) > 1024:
        raise ValueError("invalid workspace path")
    parts = value.split("/")
    if len(parts) > _MAX_DEPTH or any(
        not part or part in {".", ".."} or "\\" in part or ":" in part
        or any(ord(c) < 32 or ord(c) == 127 for c in part) for part in parts
    ):
        raise ValueError("invalid workspace path")
    return tuple(parts)


def _sha(value):
    if not isinstance(value, str) or not _SHA256.fullmatch(value):
        raise ValueError("invalid SHA-256")
    return value


def _rename_noreplace(src_fd, src_name, dst_fd, dst_name):
    # Linux renameat2 provides atomic no-clobber semantics; never emulate it
    # using a check followed by ordinary rename, which can overwrite a race.
    rename = ctypes.CDLL(None, use_errno=True).renameat2
    rename.argtypes = [ctypes.c_int, ctypes.c_char_p, ctypes.c_int, ctypes.c_char_p, ctypes.c_uint]
    rename.restype = ctypes.c_int
    if rename(src_fd, os.fsencode(src_name), dst_fd, os.fsencode(dst_name), 1):
        code = ctypes.get_errno()
        raise OSError(code, os.strerror(code))


class Workspace:
    """Explicitly granted directory; no absolute paths in operation requests."""

    def __init__(self, root):
        if sys.platform != "linux":
            raise OSError("local workspace adapter requires Linux")
        self._root = os.open(root, _DIR_FLAGS)

    def __enter__(self):
        return self

    def __exit__(self, *_):
        os.close(self._root)

    @contextmanager
    def _directory(self, parts, *, create=False):
        fd = os.dup(self._root)
        try:
            for name in parts:
                if create:
                    try:
                        os.mkdir(name, 0o700, dir_fd=fd)
                    except FileExistsError:
                        pass
                child = os.open(name, _DIR_FLAGS, dir_fd=fd)
                os.close(fd)
                fd = child
            yield fd
        finally:
            os.close(fd)

    @staticmethod
    def _regular(fd, leaf):
        info = os.stat(leaf, dir_fd=fd, follow_symlinks=False)
        if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
            raise ValueError("not a singly linked regular workspace file")
        return info

    @staticmethod
    def _signature(info):
        return (info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns)

    def _read(self, parent, leaf):
        before = self._regular(parent, leaf)
        if before.st_size > _MAX_FILE_BYTES:
            raise ValueError("file exceeds workspace size limit")
        fd = os.open(leaf, _FILE_FLAGS, dir_fd=parent)
        with os.fdopen(fd, "rb") as source:
            if self._signature(os.fstat(fd)) != self._signature(before):
                raise ValueError("file changed before read")
            data = source.read(_MAX_FILE_BYTES + 1)
            if len(data) > _MAX_FILE_BYTES or self._signature(os.fstat(fd)) != self._signature(before):
                raise ValueError("file changed or exceeded size limit")
        return data

    @contextmanager
    def open_file(self, path):
        """Open a scoped regular file for stable, read-only binary access."""
        parts = _parts(path)
        with self._directory(parts[:-1]) as parent:
            before = self._regular(parent, parts[-1])
            fd = os.open(parts[-1], _FILE_FLAGS, dir_fd=parent)
            with os.fdopen(fd, "rb") as source:
                if self._signature(os.fstat(fd)) != self._signature(before):
                    raise ValueError("file changed before read")
                yield source
                if self._signature(os.fstat(fd)) != self._signature(before):
                    raise ValueError("file changed during read")

    @contextmanager
    def create_file(self, path, *, parents=False):
        """Publish a new 0600 file atomically after a successful body; no clobber."""
        parts = _parts(path)
        with self._directory(parts[:-1], create=parents) as parent:
            temporary = ".skillpack-" + uuid.uuid4().hex
            fd = os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_CLOEXEC,
                         0o600, dir_fd=parent)
            try:
                with os.fdopen(fd, "wb") as output:
                    yield output
                    output.flush()
                    os.fsync(output.fileno())
                _rename_noreplace(parent, temporary, parent, parts[-1])
                os.fsync(parent)
            finally:
                try:
                    os.unlink(temporary, dir_fd=parent)
                except FileNotFoundError:
                    pass

    def _walk(self, parts):
        rows = []
        def visit(fd, prefix):
            if len(prefix) > _MAX_DEPTH:
                raise ValueError("workspace tree too deep")
            for leaf in sorted(os.listdir(fd)):
                _parts(leaf)
                path = prefix + (leaf,)
                info = os.stat(leaf, dir_fd=fd, follow_symlinks=False)
                if stat.S_ISDIR(info.st_mode):
                    child = os.open(leaf, _DIR_FLAGS, dir_fd=fd)
                    try:
                        visit(child, path)
                    finally:
                        os.close(child)
                else:
                    self._regular(fd, leaf)
                    rows.append(path)
                    if len(rows) > _MAX_FILES:
                        raise ValueError("too many workspace files")
        with self._directory(parts) as fd:
            visit(fd, ())
        return sorted(rows)

    def search(self, directory, pattern, include_text=False):
        """Match case-sensitive Unix glob patterns against relative file names."""
        if not isinstance(pattern, str) or not pattern or len(pattern) > 256:
            raise ValueError("invalid search pattern")
        if type(include_text) is not bool:
            raise ValueError("include_text must be boolean")
        parts = _parts(directory, directory=True)
        paths = [path for path in self._walk(parts) if fnmatch.fnmatchcase("/".join(path), pattern)]
        result = {"paths": ["/".join(path) for path in paths]}
        if include_text:
            if len(paths) > 500:
                raise ValueError("too many documents for content search")
            documents = []
            for path in paths:
                identifier = "/".join(path)
                if len(identifier) > 100:
                    raise ValueError("document id exceeds skill limit")
                with self._directory(parts + path[:-1]) as parent:
                    data = self._read(parent, path[-1])
                documents.append({"id": identifier, "text": data.decode("utf-8")})
                if len(json.dumps(documents, ensure_ascii=False).encode("utf-8")) > 48 * 1024:
                    raise ValueError("documents exceed content search limit")
            result["documents"] = documents
        return result

    def stat(self, directory, include_sha256=True):
        """Collect sizes and, optionally, SHA-256 from scoped regular files."""
        if type(include_sha256) is not bool:
            raise ValueError("include_sha256 must be boolean")
        parts = _parts(directory, directory=True)
        records = []
        for path in self._walk(parts):
            with self._directory(parts + path[:-1]) as parent:
                if include_sha256:
                    data = self._read(parent, path[-1])
                    entry = {"path": "/".join(path), "bytes": len(data),
                             "sha256": hashlib.sha256(data).hexdigest()}
                else:
                    info = self._regular(parent, path[-1])
                    entry = {"path": "/".join(path), "bytes": info.st_size}
            records.append(entry)
        return {"files": records}

    def move(self, source, target):
        """Move one regular file atomically; a pre-existing target is refused."""
        src = _parts(source)
        dst = _parts(target)
        with self._directory(src[:-1]) as src_fd, self._directory(dst[:-1]) as dst_fd:
            self._regular(src_fd, src[-1])
            if src != dst:
                _rename_noreplace(src_fd, src[-1], dst_fd, dst[-1])
        return {"from": source, "to": target}

    def _copy(self, source, target, expected_source, expected_target):
        with self._directory(source[:-1]) as source_fd:
            data = self._read(source_fd, source[-1])
        if hashlib.sha256(data).hexdigest() != expected_source:
            raise ValueError("source changed since planning")
        with self._directory(target[:-1], create=True) as destination_fd:
            name = target[-1]
            try:
                previous = self._read(destination_fd, name)
            except FileNotFoundError:
                previous = None
            previous_sha = hashlib.sha256(previous).hexdigest() if previous is not None else None
            if previous_sha == expected_source:
                return False
            if previous_sha != expected_target:
                raise ValueError("target changed since planning")
            temporary = ".skillpack-" + uuid.uuid4().hex
            fd = os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_CLOEXEC,
                         0o600, dir_fd=destination_fd)
            try:
                with os.fdopen(fd, "wb") as output:
                    output.write(data)
                    output.flush()
                    os.fsync(output.fileno())
                if expected_target is None:
                    _rename_noreplace(destination_fd, temporary, destination_fd, name)
                else:
                    current = self._read(destination_fd, name)
                    if hashlib.sha256(current).hexdigest() != expected_target:
                        raise ValueError("target changed during copy")
                    os.replace(temporary, name, src_dir_fd=destination_fd, dst_dir_fd=destination_fd)
                os.fsync(destination_fd)
            finally:
                try:
                    os.unlink(temporary, dir_fd=destination_fd)
                except FileNotFoundError:
                    pass
        return True

    def _trees(self, source_directory, target_directory):
        source = _parts(source_directory, directory=True)
        target = _parts(target_directory, directory=True)
        if source[:len(target)] == target or target[:len(source)] == source:
            raise ValueError("source and target trees must be separate")
        return source, target

    def sync(self, source_directory, target_directory, copies):
        """Apply explicit, digest-bound sync plan; never remove target-only files.

        Each copy gives path, source_sha256 and expected target_sha256 (null if
        absent). Completed entries can be safely retried after an interruption.
        The caller must exclusively control the destination for replacement.
        """
        source, target = self._trees(source_directory, target_directory)
        if not isinstance(copies, list) or len(copies) > _MAX_FILES:
            raise ValueError("invalid copy plan")
        plan = []
        seen = set()
        for item in copies:
            if not isinstance(item, dict) or set(item) != {"path", "source_sha256", "target_sha256"}:
                raise ValueError("invalid copy plan entry")
            path = _parts(item["path"])
            if path in seen:
                raise ValueError("duplicate copy path")
            seen.add(path)
            old_sha = None if item["target_sha256"] is None else _sha(item["target_sha256"])
            plan.append((path, _sha(item["source_sha256"]), old_sha))
        with self._directory(source):
            pass
        with self._directory(target, create=True):
            pass
        copied, unchanged = [], []
        for path, source_sha256, target_sha256 in plan:
            changed = self._copy(source + path, target + path, source_sha256, target_sha256)
            (copied if changed else unchanged).append("/".join(path))
        return {"copied": sorted(copied), "unchanged": sorted(unchanged)}

    def backup(self, source_directory, target_directory, manifest):
        """Copy a manifest snapshot to a separate tree, with no replacement."""
        if not isinstance(manifest, list) or len(manifest) > _MAX_FILES:
            raise ValueError("invalid backup manifest")
        copies = []
        for item in manifest:
            if not isinstance(item, dict) or set(item) != {"path", "sha256"}:
                raise ValueError("invalid backup manifest entry")
            copies.append({"path": item["path"], "source_sha256": item["sha256"], "target_sha256": None})
        return self.sync(source_directory, target_directory, copies)


_OPERATIONS = {
    "filesystem-search": (Workspace.search, {"directory", "pattern"}),
    "filesystem-move": (Workspace.move, {"source", "target"}),
    "filesystem-stat": (Workspace.stat, {"directory"}),
    "filesystem-sync": (Workspace.sync, {"source_directory", "target_directory", "copies"}),
    "filesystem-backup": (Workspace.backup, {"source_directory", "target_directory", "manifest"}),
}


def dispatch(workspace, operation, request):
    method, fields = _OPERATIONS[operation]
    optional = {"filesystem-stat": {"include_sha256"}, "filesystem-search": {"include_text"}}.get(operation, set())
    if not isinstance(request, dict) or not fields <= set(request) <= fields | optional:
        raise ValueError("unexpected workspace operation fields")
    return method(workspace, **request)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path, help="explicitly granted workspace directory")
    parser.add_argument("operation", choices=sorted(_OPERATIONS))
    args = parser.parse_args(argv)
    try:
        request = json.load(sys.stdin)
        with Workspace(args.root) as workspace:
            result = dispatch(workspace, args.operation, request)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(json.dumps({"ok": False, "error": type(exc).__name__}, sort_keys=True))
        return 2
    print(json.dumps({"ok": True, "result": result}, ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
