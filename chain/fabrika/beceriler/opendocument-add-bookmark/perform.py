# Bağlama: https://github.com/leiverkus/open-document-skills commit 5c9986b360e1e318fd8eff5d3538509dfad62a3b
# skills/odt/scripts/add_bookmark.py betiği değiştirilmeden paketin references/upstream/ dizininden yüklenir; ortak bağlama
# (odt_baglama.py, bu dosyadan önce gömülür) betiğin main() işlevini çağırır. Bu dosya yalnız girdi-çıktı uyarlamasıdır.


def perform(girdi):
    return {"odt_base64": odt_betigi('add_bookmark', {"girdi.odt": base64.b64decode(girdi["odt_base64"])}, lambda dizin: [str(dizin / "girdi.odt"), "--name", girdi["name"]] + (["--anchor", str(girdi["anchor"])] if "anchor" in girdi else []) + (["--start-anchor", str(girdi["start_anchor"])] if "start_anchor" in girdi else []) + (["--end-anchor", str(girdi["end_anchor"])] if "end_anchor" in girdi else []) + ["-o", str(dizin / "cikti.odt")], "cikti.odt")}
