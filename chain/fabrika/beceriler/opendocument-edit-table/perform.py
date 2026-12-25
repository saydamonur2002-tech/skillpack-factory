# Bağlama: https://github.com/leiverkus/open-document-skills commit 5c9986b360e1e318fd8eff5d3538509dfad62a3b
# skills/odt/scripts/edit_table.py betiği değiştirilmeden paketin references/upstream/ dizininden yüklenir; ortak bağlama
# (odt_baglama.py, bu dosyadan önce gömülür) betiğin main() işlevini çağırır. Bu dosya yalnız girdi-çıktı uyarlamasıdır.


def perform(girdi):
    return {"odt_base64": odt_betigi('edit_table', {"girdi.odt": base64.b64decode(girdi["odt_base64"])}, lambda dizin: [str(dizin / "girdi.odt"), "--table", girdi["table"], "--add-row"] + list(girdi["values"]) + ["-o", str(dizin / "cikti.odt")], "cikti.odt")}
