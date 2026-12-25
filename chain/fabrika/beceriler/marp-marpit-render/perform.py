# Bağlama: Marp'ın çekirdeği Marpit (https://github.com/marp-team/marpit commit c481ff8687527169dcf5e87eedf06c9960759b00, @marp-team/marpit 3.0.0) ayrı kurulu
# bağımlılıktan (marpit-js) JavaScript olarak yüklenir ve QuickJS içinde çalışır. Bu dosyada kaynak kodu yoktur.
import json
from pathlib import Path

import marpit_js
import quickjs


def perform(girdi):
    kaynak = (Path(list(marpit_js.__path__)[0]) / "marpit.bundle.js").read_text(encoding="utf-8")
    js = quickjs.Context()
    js.module(kaynak + '\nglobalThis.beceri = function (markdown) { const r = new Marpit().render(markdown); return JSON.stringify({ html: r.html, css: r.css }) }')
    return json.loads(js.get("beceri")(girdi["markdown"]))
