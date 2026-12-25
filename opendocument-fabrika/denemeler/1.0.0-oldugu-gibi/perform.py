# Bağlama: https://github.com/leiverkus/open-document-skills commit 5c9986b360e1e318fd8eff5d3538509dfad62a3b
# kaynağı değiştirilmeden paketin references/upstream/ dizininden yüklenir ve betiğin kendi main() işlevi çağrılır.
# Bu dosyadaki kodun tamamı bu pakete aittir (bağlama); upstream kodu burada kopyalanmamıştır.
import base64
import contextlib
import io
import sys
import tempfile
from pathlib import Path


def perform(girdi):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "references/upstream/skills/odt/scripts"))
    import create_from_markdown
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
