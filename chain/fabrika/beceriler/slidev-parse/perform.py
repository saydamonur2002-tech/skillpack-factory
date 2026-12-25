# Bağlama: Slidev ayrıştırıcısı (https://github.com/slidevjs/slidev commit d6246eaf5087668cffa4756c9efa723a64fe4e96, @slidev/parser 53.5.2) ayrı kurulu
# bağımlılıktan (slidev-parser-js) JavaScript olarak yüklenir ve QuickJS içinde çalışır. Bu dosyada kaynak kodu yoktur.
import json
from pathlib import Path

import quickjs
import slidev_parser_js


def perform(girdi):
    kaynak = (Path(list(slidev_parser_js.__path__)[0]) / "slidev-parser.bundle.js").read_text(encoding="utf-8")
    js = quickjs.Context()
    js.module(kaynak + '\nglobalThis.beceri = function (markdown) { return JSON.stringify(SlidevParser.parseSync(markdown, "file.md")) }')
    return json.loads(js.get("beceri")(girdi["markdown"]))
