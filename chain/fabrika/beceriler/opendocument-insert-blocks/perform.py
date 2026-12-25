# Bağlama: Open Document Skills (https://github.com/leiverkus/open-document-skills commit 5c9986b360e1e318fd8eff5d3538509dfad62a3b) kaynağı ayrı kurulu
# bağımlılıktan (open-document-skills-odt 1.15.0) yüklenir ve skills/odt/scripts/insert_blocks.py betiğinin main() işlevi çağrılır.
# Bu dosyada kaynak kodu yoktur; yalnız girdi-çıktı uyarlamasıdır.
import base64
import contextlib
import io
import json
import sys
import tempfile
import zipfile
from pathlib import Path

import open_document_skills_odt


def perform(girdi):
    sys.path.insert(0, str(Path(list(open_document_skills_odt.__path__)[0]) / "skills" / "odt" / "scripts"))
    import insert_blocks as betik
    with tempfile.TemporaryDirectory() as gecici:
        dizin = Path(gecici)
        for dosya, veri in ({"girdi.odt": base64.b64decode(girdi["odt_base64"]), "blocks.json": json.dumps(girdi["blocks"], ensure_ascii=False).encode("utf-8")}).items():
            (dizin / dosya).write_bytes(veri)
        yazilan, sys.argv = io.StringIO(), ['insert_blocks.py'] + [str(dizin / "girdi.odt"), "--blocks", str(dizin / "blocks.json")] + (["--after-anchor", girdi["after_anchor"]] if "after_anchor" in girdi else []) + (["--before-anchor", girdi["before_anchor"]] if "before_anchor" in girdi else []) + (["--at", girdi["at"]] if "at" in girdi else []) + ["-o", str(dizin / "cikti.odt")]
        try:
            with contextlib.redirect_stdout(yazilan), contextlib.redirect_stderr(io.StringIO()):
                betik.main()
        except SystemExit as cikis:  # betiğin girdiyi reddi INVALID_INPUT olur
            if cikis.code not in (None, 0):
                raise ValueError(str(cikis.code)) from None
        kaynak, hedef = zipfile.ZipFile(dizin / "cikti.odt"), io.BytesIO()
        with zipfile.ZipFile(hedef, "w") as arsiv:  # arşiv girdilerinin tarihi sabit 1980-01-01 yazılır
            for uye in kaynak.infolist():
                arsiv.writestr(zipfile.ZipInfo(uye.filename, (1980, 1, 1, 0, 0, 0)), kaynak.read(uye),
                               compress_type=uye.compress_type)
        return {"odt_base64": base64.b64encode(hedef.getvalue()).decode("ascii")}
