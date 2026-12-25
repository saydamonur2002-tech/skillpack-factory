# Bağlama: https://github.com/leiverkus/open-document-skills commit 5c9986b360e1e318fd8eff5d3538509dfad62a3b
# skills/odt/scripts/add_reference.py betiği değiştirilmeden paketin references/upstream/ dizininden yüklenir; ortak bağlama
# (odt_baglama.py, bu dosyadan önce gömülür) betiğin main() işlevini çağırır. Bu dosya yalnız girdi-çıktı uyarlamasıdır.


def perform(girdi):
    return {"odt_base64": odt_betigi('add_reference', {"girdi.odt": base64.b64decode(girdi["odt_base64"])}, lambda dizin: [str(dizin / "girdi.odt"), "--ref-to", girdi["ref_to"], "--kind", girdi["kind"], "--anchor", girdi["anchor"]] + (["--display", str(girdi["display"])] if "display" in girdi else []) + ["-o", str(dizin / "cikti.odt")], "cikti.odt")}
