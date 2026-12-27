"""Real isolated format and package-plan chains using only disposable files."""
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import zipfile

CHAIN = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CHAIN))
from skillchain.localfiles import Workspace
from skillchain.localformats import (archive_create, archive_extract, classify, compress, convert_docx,
                                     convert_rgb, convert_text, join_archive, split_archive)
from skillchain.localpackages import PackageEnvironment
from skillchain.runner import Catalog, Environment, Runner
from skillchain.sozlesme import jcs
from test_category02_packages import fixture, check_site


def call(runner, name, digest, request):
    code, output = runner.call(name, "0.1.0", digest, jcs(request))
    body = json.loads(output)
    assert code == 0 and body["ok"], (name, code, body)
    return body["result"]


def format_chains(root, runner):
    (root / "docs").mkdir()
    pdf = b"%PDF-1.7\nsynthetic data"
    (root / "docs/a.pdf").write_bytes(pdf)
    (root / "docs/duplicate").write_bytes(pdf)
    (root / "docs/plain.txt").write_bytes(b"plain fixture")
    with Workspace(root) as workspace:
        result = classify(workspace, runner, "docs")
        assert [(entry["path"], entry["type"]) for entry in result["files"]] == [
            ("a.pdf", "pdf"), ("duplicate", "pdf"), ("plain.txt", "unknown")]
        assert result["duplicates"] == [{"sha256": hashlib.sha256(pdf).hexdigest(), "paths": ["a.pdf", "duplicate"]}]
        for format in ("zip", "tar"):
            name = f"archive.{format}"
            archive_create(workspace, runner, "docs", ["a.pdf", "plain.txt"], name, format)
            archive_extract(workspace, runner, name, f"extracted-{format}", format)
            assert (root / f"extracted-{format}/a.pdf").read_bytes() == pdf
            assert (root / f"extracted-{format}/plain.txt").read_bytes() == b"plain fixture"
        for format in ("gz", "bz2", "xz"):
            compress(workspace, runner, "docs/plain.txt", f"plain.{format}", format, "compress")
            compress(workspace, runner, f"plain.{format}", f"restored-{format}", format, "decompress")
            assert (root / f"restored-{format}").read_bytes() == b"plain fixture"
        parts = split_archive(workspace, runner, "archive.zip", "parts", 63)
        join_archive(workspace, runner, parts["paths"], "joined.zip")
        assert (root / "joined.zip").read_bytes() == (root / "archive.zip").read_bytes()

        # Known CP1252 Euro + CRLF + e-acute bytes, converted to UTF-8 and LF.
        (root / "text1252").write_bytes(bytes.fromhex("800d0ae9"))
        convert_text(workspace, runner, "text1252", "textutf8", "cp1252", "utf-8", "lf")
        assert (root / "textutf8").read_bytes() == bytes.fromhex("e282ac0ac3a9")
        (root / "rgb").write_bytes(bytes.fromhex("ff000000ff00"))
        convert_rgb(workspace, runner, "rgb", "image.pgm", 2, 1, "pgm")
        assert (root / "image.pgm").read_bytes() == b"P5\n2 1\n255\n" + bytes([77, 149])
        xml = ('<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
               '<w:body><w:p><w:r><w:t>A &amp; B</w:t></w:r></w:p></w:body></w:document>')
        with zipfile.ZipFile(root / "fixture.docx", "w") as archive:
            archive.writestr(zipfile.ZipInfo("word/document.xml", (2020, 1, 1, 0, 0, 0)), xml)
        convert_docx(workspace, runner, "fixture.docx", "fixture.html")
        assert (root / "fixture.html").read_bytes() == b"<p>A &amp; B</p>"


def package_chains(root, runner):
    environment_root, wheelhouse, dep, app, update = fixture(root)
    environment = PackageEnvironment(environment_root, wheelhouse)
    plan = call(runner, "package-dependency-resolve", "3e7bab9dd2d15bbc6af7ce8eb6e5fb8f1b967f8427112b30fd11dcbadc4e2be3",
                {"packages": [{"name": "fixture-app", "requires": ["fixture-dep"]},
                              {"name": "fixture-dep", "requires": []}], "roots": ["fixture-app"]})
    assert plan == {"install_order": ["fixture-dep", "fixture-app"]}
    index = {record["name"]: record for record in (dep, app)}
    initial = environment.install([index[name] for name in plan["install_order"]])
    check_site(environment, initial, "fixture_app", "1.0.0")
    plan = call(runner, "package-update-plan", "699a8361538d7cbbbb1b332106242f4ce7f716be719b7c563069c8008244abcb",
                {"installed": initial["packages"], "available": [{"name": "fixture-app", "version": "1.1.0"}]})
    assert plan == {"updates": [{"name": "fixture-app", "from": "1.0.0", "to": "1.1.0"}]}
    updated = environment.install([update])
    check_site(environment, updated, "fixture_app", "1.1.0")
    removed = environment.remove(["fixture-app", "fixture-dep"])
    assert removed["packages"] == []
    assert not list((environment.generations / removed["generation"] / "site").iterdir())


def main():
    with tempfile.TemporaryDirectory(prefix="skillpack-category02-package-format-") as temporary:
        root = Path(temporary)
        with Runner(Catalog(CHAIN / "catalog"), Environment(sys.executable)) as runner:
            format_chains(root, runner)
            package_chains(root, runner)
    print("Category 02: classification, archive and compression, format conversion, dependency install, update and removal PASS")


if __name__ == "__main__":
    main()
