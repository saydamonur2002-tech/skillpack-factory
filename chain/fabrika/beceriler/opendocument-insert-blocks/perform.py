# Bağlama: https://github.com/leiverkus/open-document-skills commit 5c9986b360e1e318fd8eff5d3538509dfad62a3b
# skills/odt/scripts/insert_blocks.py betiği değiştirilmeden paketin references/upstream/ dizininden yüklenir; ortak bağlama
# (odt_baglama.py, bu dosyadan önce gömülür) betiğin main() işlevini çağırır. Bu dosya yalnız girdi-çıktı uyarlamasıdır.
import json


def perform(girdi):
    return {"odt_base64": odt_betigi('insert_blocks', {"girdi.odt": base64.b64decode(girdi["odt_base64"]), "blocks.json": json.dumps(girdi["blocks"], ensure_ascii=False).encode("utf-8")}, lambda dizin: [str(dizin / "girdi.odt"), "--blocks", str(dizin / "blocks.json")] + (["--after-anchor", girdi["after_anchor"]] if "after_anchor" in girdi else []) + (["--before-anchor", girdi["before_anchor"]] if "before_anchor" in girdi else []) + (["--at", girdi["at"]] if "at" in girdi else []) + ["-o", str(dizin / "cikti.odt")], "cikti.odt")}
