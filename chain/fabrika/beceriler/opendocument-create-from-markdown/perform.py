# Bağlama: https://github.com/leiverkus/open-document-skills commit 5c9986b360e1e318fd8eff5d3538509dfad62a3b
# skills/odt/scripts/create_from_markdown.py betiği değiştirilmeden paketin references/upstream/ dizininden yüklenir; ortak bağlama
# (odt_baglama.py, bu dosyadan önce gömülür) betiğin main() işlevini çağırır. Bu dosya yalnız girdi-çıktı uyarlamasıdır.


def perform(girdi):
    return {"odt_base64": odt_betigi('create_from_markdown', {"girdi.md": girdi["markdown"].encode("utf-8")}, lambda dizin: [str(dizin / "girdi.md"), str(dizin / "cikti.odt")], "cikti.odt")}
