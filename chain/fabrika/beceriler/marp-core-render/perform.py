# Bağlama: Marp Core (https://github.com/marp-team/marp-core commit 75ecf54b90775cd7fdf487bcfe8f62256fc94f2f, @marp-team/marp-core 4.0.0) ayrı kurulu
# bağımlılıktan (marp-core-js) JavaScript olarak yüklenir ve QuickJS içinde çalışır. Bu dosyada kaynak kodu yoktur.
import json
from pathlib import Path

import marp_core_js
import quickjs


def perform(girdi):
    kaynak = (Path(list(marp_core_js.__path__)[0]) / "marp-core.bundle.js").read_text(encoding="utf-8")
    js = quickjs.Context()
    js.module(kaynak + '\nglobalThis.beceri = function (markdown) { const r = new Marp().render(markdown); return JSON.stringify({ html: r.html, css: r.css }) }')
    return json.loads(js.get("beceri")(girdi["markdown"]))
