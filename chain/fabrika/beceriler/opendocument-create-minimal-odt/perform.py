# Bağlama: https://github.com/leiverkus/open-document-skills commit 5c9986b360e1e318fd8eff5d3538509dfad62a3b
# skills/odt/scripts/create_minimal_odt.py betiği değiştirilmeden paketin references/upstream/ dizininden yüklenir; ortak bağlama
# (odt_baglama.py, bu dosyadan önce gömülür) betiğin main() işlevini çağırır. Bu dosya yalnız girdi-çıktı uyarlamasıdır.
import json


def perform(girdi):
    return {"odt_base64": odt_betigi('create_minimal_odt', {"spec.json": json.dumps(girdi["spec"], ensure_ascii=False).encode("utf-8")}, lambda dizin: [str(dizin / "spec.json"), str(dizin / "cikti.odt")], "cikti.odt")}
