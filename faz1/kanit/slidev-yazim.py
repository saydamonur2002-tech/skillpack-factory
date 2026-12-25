import ast, hashlib, json, subprocess
from pathlib import Path
C = "d6246eaf5087668cffa4756c9efa723a64fe4e96"
FAB = Path("/home/user/skillpack-factory/chain/fabrika")
BAG = Path("/home/user/skillpack-factory/faz1/bagimlilik")
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
QJS = next(BAG.glob("quickjs-*.whl")); SPJ = next(BAG.glob("slidev_parser_js-*.whl"))
ORNEKLER = {
    "gizli-ustveri": {"markdown": "<!--\n# Hidden\n![a](ghost.png)\n-->\n\n## Actual heading\n\n![b](/visible.png)\n\n<!-- Speaker note -->\n"},
    "kapanmamis-yorum": {"markdown": "## Actual heading\n<!--\n\n![hidden](ghost.png)"},
    "bolunmus-baslik": {"markdown": "## Actual<!-- hidden --> heading"},
    "acik-ustveri": {"markdown": "---\ntitle: Explicit\nlevel: 3\nimage: cover.png\n---\n# Other\n<!-- ![a](ghost.png) -->\n![b](visible.png)"},
    "pre-icerik": {"markdown": "<pre>\n~~~\n</pre>\n\n## Actual heading\n![actual](/actual.png)"},
    "tilde-kod-blogu": {"markdown": "# A\n\n~~~md\n---\ntitle: x\n---\n~~~\n\n---\n\n# B\n"},
}
ORACLE = '''"""Gerçek sembolün doğrudan çağrısı. Ortam: Node.js 22 ve değiştirilmemiş npm paketi @slidev/parser 53.5.2
(slidevjs/slidev commit %s). Kullanım:
    python upstream-oracle.py <içinde `npm install @slidev/parser@53.5.2` çalıştırılmış dizin>
Her örnek için `parseSync(markdown, "file.md")` çağrılır ve sonuç JSON olarak yazılır."""
import json, subprocess, sys
ORNEKLER = %s
JS = 'import { parseSync } from "@slidev/parser/core"; const o = JSON.parse(process.argv[1]); for (const [k, g] of Object.entries(o)) console.log(k + " " + JSON.stringify(parseSync(g.markdown, "file.md")))'
cikti = subprocess.run(["node", "--input-type=module", "-e", JS, json.dumps(ORNEKLER)], cwd=sys.argv[1], capture_output=True, text=True, check=True).stdout
for satir in cikti.splitlines():
    kimlik, _, deger = satir.partition(" ")
    print(kimlik, repr(json.loads(deger)))
''' % (C, json.dumps(ORNEKLER, ensure_ascii=True, indent=4))
Path("oracle-slidev.py").write_text(ORACLE, encoding="utf-8")
c = [subprocess.run(["/home/py312/bin/python", "oracle-slidev.py", "/tmp/claude-0/s/829310560760/scratchpad/f1/slidev-kur"], capture_output=True, text=True, check=True).stdout for _ in range(2)]
assert c[0] == c[1]; Path("oracle-slidev.txt").write_text(c[0], encoding="utf-8")
bek = {s.split(" ", 1)[0]: ast.literal_eval(s.split(" ", 1)[1]) for s in c[0].splitlines()}
KAPSAM = {"yorumlu-slayt": "Slayt metni HTML yorumu taşır; yorum içindeki başlık ve resimler slayt bilgisine girmez.",
          "ustverili-slayt": "Slayt, `---` arasında açık üstveri (title, level, image) taşır.",
          "kod-blogu": "Kod ya da pre bloğu içindeki ayırıcı ve başlıklar slayt sınırı ya da başlık sayılmaz."}
SINIF = {"gizli-ustveri": "yorumlu-slayt", "kapanmamis-yorum": "yorumlu-slayt", "bolunmus-baslik": "yorumlu-slayt",
         "acik-ustveri": "ustverili-slayt", "pre-icerik": "kod-blogu", "tilde-kod-blogu": "kod-blogu"}
V = [{"id": k, "case": "typical", "covers": [SINIF[k]], "oracle": f"upstream:{k}", "input": g, "expected": bek[k]} for k, g in ORNEKLER.items()]
V += [{"id": "gecersiz-fazla-alan", "case": "invalid", "oracle": "sozlesme", "input": {"markdown": "# A", "ek_alan": 1}},
      {"id": "gecersiz-eksik-alan", "case": "invalid", "oracle": "sozlesme", "input": {}},
      {"id": "gecersiz-tur", "case": "invalid", "oracle": "sozlesme", "input": {"markdown": 1}}]
AD = "slidev-parse"
t = {
 "COMMIT": C, "AD": AD, "SURUM": "1.0.2",
 "ACIKLAMA": "Slidev ayrıştırıcısıyla (parseSync) bir sunum Markdown metnini slaytlara böler ve her slaydın başlığını, düzeyini, üstverisini, notunu ve resimlerini verir. Slidev biçimindeki bir sunum metninin slayt yapısının çıkarılması gerektiğinde seçilir.",
 "GOVDE": """## Görev

Bir Slidev sunum metni, Slidev'in kendi ayrıştırıcısıyla (`@slidev/parser`, `parseSync`) slaytlara ayrılır. Paket yalnız bu işi yapar.

## İşlev

`markdown` sunumun Markdown metnidir; çağrı `parseSync(markdown, "file.md")` biçimindedir. Sonuç ayrıştırıcının döndürdüğü
nesnedir: `filepath`, `raw` ve `slides` (her slayt için başlık, düzey, içerik, üstveri, not, resimler, satır konumları).
Kaynak JavaScript olarak kalır ve ayrı kurulan bağımlılıktan, QuickJS içinde çalışır.

## Sınırlar

- Girdi en çok 65.536 bayttır. Şemada olmayan alan ve tür kabul edilmez.
- Yalnız metin ayrıştırılır; dosya okunmaz, `src:` ile başka dosyadan slayt alma çözülmez. Dosya adı sabit `file.md` yazılır.
- Sunumun görüntüye çevrilmesi (Slidev'in asıl işi) tarayıcı ve sunucu ister; bu pakette yoktur.""",
 "GIRDI_SEMASI": {"type": "object", "additionalProperties": False, "required": ["markdown"], "properties": {"markdown": {"type": "string"}}},
 "SONUC_SEMASI": {"type": "object", "required": ["filepath", "raw", "slides"],
                  "properties": {"filepath": {"type": "string"}, "raw": {"type": "string"}, "slides": {"type": "array", "items": {"type": "object"}}}},
 "GOMULU": [],
 "EK_BAGIMLILIK": [
   {"ad": "quickjs", "surum": "1.19.4", "dagitim": QJS.name, "sha256": sha(QJS), "spdx": "MIT",
    "hak_sahibi": "quickjs Python paketi ve QuickJS yazarları", "lisans_dosyasi": "quickjs-1.19.4-LICENSE"},
   {"ad": "slidev-parser-js", "surum": "53.5.2", "dagitim": SPJ.name, "sha256": sha(SPJ), "spdx": "MIT",
    "hak_sahibi": "Anthony Fu (Slidev, @antfu/utils); Eemeli Aro (yaml, ISC)", "lisans_dosyasi": "slidev-parser-js-53.5.2-LICENSES.txt"}],
 "BOLUMLER": list(KAPSAM), "SINIRLAR": [], "UCLAR": [], "KAPSAM": KAPSAM,
 "BOS_GEREKCE": {"boundaries": "kaynağın testleri bu iş için sınır değeri örneği vermez.",
                 "known_edge_cases": "kaynağın testlerindeki örnekler girdi sınıfı olarak kapsanır."},
 "VEKTORLER": V, "ORNEK_GECERLI": "bolunmus-baslik", "ORNEK_GECERSIZ": "gecersiz-fazla-alan", "DOGRULUK": "sozlesme",
 "BEKLENEN_MD": f"# Beklenen sonuçlar\n\nGirdiler Slidev'in kendi testindeki örneklerdir (`test/parser.test.ts`, `parseSync(markdown, 'file.md')` çağrıları). "
                f"Beklenen değerler değiştirilmemiş npm paketi @slidev/parser 53.5.2 (commit {C}) Node.js ile ayrı süreçte çalıştırılarak, "
                "beceri koşusundan önce alınmıştır (references/upstream-oracle.py); kıyas iki koşuda aynı çıktıyı verdi. `gecersiz-…` girdileri girdi şemasına dayanır.\n",
 "KAYNAK": "Çalışan kod pakette değildir: `slidev-parser-js 53.5.2` bağımlılığı, npm'deki değiştirilmemiş @slidev/parser 53.5.2 paketinin ve iki bağımlılığının (@antfu/utils, yaml) esbuild ile tek dosyaya toplanmış halidir. references/upstream/ altındaki core.ts aynı commit'teki kaynak dosyadır.",
 "OGRETI": "Sonuç, Slidev'in `parseSync` işlevinin aynı metinle döndürdüğü nesnedir.",
 "UPSTREAM": {
   "yerel_kok": f"kaynaklar/slidev-{C}", "repository": "https://github.com/slidevjs/slidev", "commit": C,
   "entry_path": "packages/parser/src/core.ts", "symbol": "parseSync",
   "calisma_yolu": "kaynak, npm paketinden tek dosyaya toplanmış JavaScript olarak `slidev-parser-js 53.5.2` dağıtımından kurulur ve QuickJS (quickjs 1.19.4) içinde çalışır; pakete kopyalanmaz.",
   "kiyas_ortami": "Node.js 22 ve `npm install @slidev/parser@53.5.2` yapılmış bir dizinle; dizin argüman olarak verilir",
   "kopya_yollari": [],
   "esleme": "perform, JavaScript dosyasını QuickJS'e yükler, `parseSync(markdown, \"file.md\")` çağırır ve sonucu JSON olarak verir. Kaynak kod değiştirilmedi.",
   "files": [{"upstream_path": "packages/parser/src/core.ts", "role": "code"}, {"upstream_path": "test/parser.test.ts", "role": "test"},
             {"upstream_path": "LICENSE", "role": "license", "package_path": "licenses/slidev-LICENSE"}],
   "bilesen": "slidev", "spdx": "MIT",
   "bildirim": "Skillpack contributors · MIT\n"
               f"Bu paketin çağırdığı kod Slidev'den alınmıştır (https://github.com/slidevjs/slidev commit {C}, MIT). Copyright (c) 2020-PRESENT Anthony Fu\n"
               "Kaynak pakete kopyalanmadı; çalışma zamanı bağımlılığı slidev-parser-js 53.5.2 (lisans metinleri licenses/slidev-parser-js-53.5.2-LICENSES.txt) "
               "ve quickjs 1.19.4 (MIT, licenses/quickjs-1.19.4-LICENSE) olarak kurulur. Değiştirilmedi.\n"
               "Ortam bileşenleri (jsonschema, rfc8785 ve bağımlılıkları) künyenin license.components alanında.\n"},
 "ORACLE_BETIK": ORACLE,
}
Path(f"{AD}.py").write_text(f'"""{AD}: fabrika tanımı (Slidev ayrıştırıcısı, kaynak değişmeden)."""\n' + "".join(f"{k} = {v!r}\n" for k, v in t.items()), encoding="utf-8")
h = FAB / "beceriler" / AD; h.mkdir(parents=True, exist_ok=True)
(h / "perform.py").write_text(f'''# Bağlama: Slidev ayrıştırıcısı (https://github.com/slidevjs/slidev commit {C}, @slidev/parser 53.5.2) ayrı kurulu
# bağımlılıktan (slidev-parser-js) JavaScript olarak yüklenir ve QuickJS içinde çalışır. Bu dosyada kaynak kodu yoktur.
import json
from pathlib import Path

import quickjs
import slidev_parser_js


def perform(girdi):
    kaynak = (Path(list(slidev_parser_js.__path__)[0]) / "slidev-parser.bundle.js").read_text(encoding="utf-8")
    js = quickjs.Context()
    js.module(kaynak + '\\nglobalThis.beceri = function (markdown) {{ return JSON.stringify(SlidevParser.parseSync(markdown, "file.md")) }}')
    return json.loads(js.get("beceri")(girdi["markdown"]))
''', encoding="utf-8")
(h / "sozlesme.md").write_text(f"# {AD} sözleşmesi\n\nGörev: Slidev sunum Markdown metnini Slidev'in kendi ayrıştırıcısıyla slaytlara ayırmak (https://github.com/slidevjs/slidev commit {C}, `packages/parser/src/core.ts`, `parseSync`). Kaynak JavaScript olarak, değişmeden, ayrı bağımlılıktan çalışır. Girdi `markdown`; sonuç ayrıştırıcının nesnesi. Örnekler yalnız kaynağın `test/parser.test.ts` dosyasındandır.\n", encoding="utf-8")
print("yazıldı", len(V))
