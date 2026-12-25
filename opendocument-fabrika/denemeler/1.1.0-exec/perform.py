# Bağlama ve kayıtlı uyarlama: https://github.com/leiverkus/open-document-skills commit 5c9986b360e1e318fd8eff5d3538509dfad62a3b
# kaynağı değiştirilmeden paketin references/upstream/ dizininden yüklenir ve betiğin kendi main() işlevi çağrılır.
# Saat çıktıya girmesin diye iki tanımın aşağıdaki uyarlanmış kopyası, yüklenen modüllerde özgün tanımın yerine bağlanır:
#   1) build_meta: belgeye o anki saati yazan iki satır (194-195) çıkarıldı; öteki satırlar aynen kopyadır.
#   2) pack_dir_as_odf: iki archive.write çağrısı (134 ve 138-142), dosyanın yazılma anı yerine sabit 1980-01-01
#      tarihini taşıyan archive.writestr çağrılarıyla değiştirildi; öteki satırlar aynen kopyadır.
import base64
import contextlib
import io
import sys
import tempfile
from pathlib import Path

# ---- skills/odt/scripts/create_minimal_odt.py satır 185-193, 196 (194-195 çıkarıldı)
BUILD_META = r'''


def build_meta(title: str | None) -> ET.Element:
    """Build office:document-meta with optional dc:title and current UTC creation-date."""
    root = ET.Element(q("office", "document-meta"), {q("office", "version"): "1.3"})
    meta = ET.SubElement(root, q("office", "meta"))
    if title:
        title_el = ET.SubElement(meta, q("dc", "title"))
        title_el.text = title
    return root
'''

# ---- odf_lib/odf_common.py satır 119-133, 135-137 aynen; 134 ve 138-142 değiştirildi
PACK_DIR_AS_ODF = r'''
def pack_dir_as_odf(source_dir: Path, output_path: Path, mimetype_value: str) -> None:
    """Repack an extracted ODF directory into a valid ODF file.

    The mimetype file must exist in *source_dir* and is written first
    and uncompressed, as required by the ODF specification.

    Args:
        source_dir: Directory containing extracted ODF contents.
        output_path: Destination ODF file (overwritten).
        mimetype_value: The mimetype string (written to ``mimetype`` member).
    """
    mimetype: Path = source_dir / "mimetype"
    if not mimetype.exists():
        raise SystemExit(f"Missing mimetype file in {source_dir}")
    with zipfile.ZipFile(output_path, "w") as archive:
        archive.writestr(zipfile.ZipInfo("mimetype", (1980, 1, 1, 0, 0, 0)), mimetype.read_bytes(), compress_type=zipfile.ZIP_STORED)
        for path in sorted(source_dir.rglob("*")):
            if path.is_dir() or path == mimetype:
                continue
            archive.writestr(
                zipfile.ZipInfo(path.relative_to(source_dir).as_posix(), (1980, 1, 1, 0, 0, 0)),
                path.read_bytes(),
                compress_type=zipfile.ZIP_DEFLATED,
            )
'''


def perform(girdi):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "references/upstream/skills/odt/scripts"))
    import create_from_markdown
    import create_minimal_odt
    import odt_common
    import odf_lib.odf_common
    exec(BUILD_META, create_minimal_odt.__dict__)
    create_from_markdown.build_meta = create_minimal_odt.build_meta
    exec(PACK_DIR_AS_ODF, odf_lib.odf_common.__dict__)
    odt_common.pack_dir_as_odf = odf_lib.odf_common.pack_dir_as_odf
    with tempfile.TemporaryDirectory() as gecici:
        kaynak, hedef = Path(gecici) / "girdi.md", Path(gecici) / "cikti.odt"
        kaynak.write_text(girdi["markdown"], encoding="utf-8")
        eski, sys.argv = sys.argv, ["create_from_markdown.py", str(kaynak), str(hedef)]
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                create_from_markdown.main()
        finally:
            sys.argv = eski
        return {"odt_base64": base64.b64encode(hedef.read_bytes()).decode("ascii")}
