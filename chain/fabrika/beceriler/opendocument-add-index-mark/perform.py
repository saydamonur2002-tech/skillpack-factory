# Bağlama: https://github.com/leiverkus/open-document-skills commit 5c9986b360e1e318fd8eff5d3538509dfad62a3b
# skills/odt/scripts/add_index_mark.py betiği değiştirilmeden paketin references/upstream/ dizininden yüklenir; ortak bağlama
# (odt_baglama.py, bu dosyadan önce gömülür) betiğin main() işlevini çağırır. Bu dosya yalnız girdi-çıktı uyarlamasıdır.


def perform(girdi):
    return {"odt_base64": odt_betigi('add_index_mark', {"girdi.odt": base64.b64decode(girdi["odt_base64"])}, lambda dizin: [str(dizin / "girdi.odt")] + (["--anchor", str(girdi["anchor"])] if "anchor" in girdi else []) + (["--paragraph", str(girdi["paragraph"])] if "paragraph" in girdi else []) + ["--key1", girdi["key1"]] + (["--key2", str(girdi["key2"])] if "key2" in girdi else []) + (["--string-value", str(girdi["string_value"])] if "string_value" in girdi else []) + ["-o", str(dizin / "cikti.odt")], "cikti.odt")}
